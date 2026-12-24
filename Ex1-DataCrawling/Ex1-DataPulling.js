import TurndownService from "turndown";
import { gfm } from "turndown-plugin-gfm";
import fs from "fs/promises";
import path from "path";
import { fileURLToPath } from "url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const MARKDOWN_DIR = path.join(__dirname, "data");
const MANIFEST_PATH = path.join(MARKDOWN_DIR, "manifest.json");

const delay = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

// Loại bỏ ảnh base64 nội tuyến để file Markdown gọn nhẹ ngay từ bước scrape
function stripBase64Images(text) {
  if (!text) return "";
  return text
    .replace(
      /!\[[^\]]*\]\(data:image\/[a-zA-Z+-]+;base64,[^)]+\)/g,
      "[Embedded Image Removed]",
    )
    .replace(
      /src="data:image\/[a-zA-Z+-]+;base64,[^"]+"/g,
      'src="[Embedded Image Removed]"',
    )
    .replace(
      /src='data:image\/[a-zA-Z+-]+;base64,[^']+'/g,
      "src='[Embedded Image Removed]'",
    );
}

// Helper tự động lấy tất cả các trang kết quả (pagination)
async function fetchAllPages(url, dataKey) {
  let items = [];
  let currentUrl = url;

  while (currentUrl) {
    const response = await fetch(currentUrl);

    if (!response.ok) {
      throw new Error(`HTTP Error: ${response.status} ${response.statusText}`);
    }

    const data = await response.json();

    // Nếu giá trị trả về rỗng => Hết trang
    if (data[dataKey] && Array.isArray(data[dataKey])) {
      items = items.concat(data[dataKey]);
    }

    currentUrl = data.next_page;
  }

  return items;
}

// Loại bỏ các dấu bị cấm khi đặt tên file (slug) của window (\ / : * ? " < > |) thành dấu -
function sanitizeFilename(name) {
  return name.replace(/[\\/:*?"<>|]/g, "-");
}

// Lấy Dòng text cuối cùng của htmlUlr làm tên file .md cho từng article
function getSlugFromUrl(htmlUrl, id) {
  if (!htmlUrl) return String(id);
  const match = htmlUrl.match(/\/articles\/([^\/\?]+)/);
  if (match && match[1]) {
    try {
      return decodeURIComponent(match[1]);
    } catch {
      return match[1];
    }
  }
  return String(id);
}

// Làm gọn nội dung bên trong ô bảng (<th>, <td>) để không sinh xuống dòng làm vỡ bảng GFM
function cleanTableCellHtml(cellHtml) {
  return cellHtml
    .replace(/<\/p>\s*<p[^>]*>/gi, "<br>")
    .replace(/<\/div>\s*<div[^>]*>/gi, "<br>")
    .replace(/<\/?(?:p|div|h[1-6])[^>]*>/gi, "")
    .replace(/\r?\n/g, " ")
    .replace(/\s{2,}/g, " ")
    .trim();
}

// Kiểm tra node có nằm trong ô bảng hay không (tương thích DOM của Turndown)
function isInsideTableCell(node) {
  let current = node.parentNode;
  while (current) {
    if (current.nodeName === "TD" || current.nodeName === "TH") return true;
    current = current.parentNode;
  }
  return false;
}

// Loại bỏ các thẻ <colgroup> và <col> trong html, chuẩn hóa ô bảng,
// sau đó chuyển đổi hàng đầu tiên của bảng <tr><td></td></tr> thành thẻ <tr><th></th></tr>
function convertTablesFirstRowToHeader(html) {
  if (!html) return "";

  // Loại bỏ thẻ rác <colgroup> và <col>
  let cleanedHtml = html.replace(/<colgroup[\s\S]*?<\/colgroup>/gi, "");
  cleanedHtml = cleanedHtml.replace(/<col[\s\S]*?>/gi, "");

  return cleanedHtml.replace(
    /<table([\s\S]*?)>([\s\S]*?)<\/table>/gi,
    (match, attrs, content) => {
      let normalizedContent = content.replace(
        /<(td|th)([^>]*)>([\s\S]*?)<\/\1>/gi,
        (_, tag, cellAttrs, cellHtml) =>
          `<${tag}${cellAttrs}>${cleanTableCellHtml(cellHtml)}</${tag}>`,
      );

      if (normalizedContent.toLowerCase().includes("<th")) {
        return `<table${attrs}>${normalizedContent}</table>`;
      }

      let firstTrFound = false;
      const newContent = normalizedContent.replace(
        /<tr([\s\S]*?)>([\s\S]*?)<\/tr>/gi,
        (trMatch, trAttrs, trContent) => {
          if (firstTrFound) {
            return trMatch;
          }
          firstTrFound = true;
          const newTrContent = trContent.replace(
            /<td([\s\S]*?)>([\s\S]*?)<\/td>/gi,
            (tdMatch, tdAttrs, tdContent) => {
              return `<th${tdAttrs}>${tdContent}</th>`;
            },
          );
          return `<tr${trAttrs}>${newTrContent}</tr>`;
        },
      );
      return `<table${attrs}>${newContent}</table>`;
    },
  );
}

async function main() {
  console.log("Starting Zendesk help center scraper...");

  // Tạo thư mục markdown
  await fs.mkdir(MARKDOWN_DIR, { recursive: true });

  // Khởi tạo Turndown
  const turndownService = new TurndownService({
    headingStyle: "atx",
    codeBlockStyle: "fenced",
  });
  turndownService.use(gfm);
  turndownService.addRule("tableCellBr", {
    filter: (node) => node.nodeName === "BR" && isInsideTableCell(node),
    replacement: () => "<br>",
  });

  // 1. Lấy dữ liệu các Category
  const categoriesUrl =
    "https://support.optisigns.com/api/v2/help_center/en-us/categories.json?sort_by=position&sort_order=asc&per_page=100";
  const categories = await fetchAllPages(categoriesUrl, "categories");
  console.log(`Successfully fetched ${categories.length} categories.`);
  // Lấy category id + tên
  const categoryMap = new Map();
  for (const cat of categories) {
    categoryMap.set(cat.id, cat.name);
  }

  // 2. Lấy dữ liệu các Section
  const sections = [];
  for (const cat of categories) {
    const sectionsUrl = `https://support.optisigns.com/api/v2/help_center/en-us/categories/${cat.id}/sections?sort_by=position&sort_order=desc&per_page=100`;
    try {
      const catSections = await fetchAllPages(sectionsUrl, "sections");
      sections.push(...catSections);
      await delay(100);
    } catch (err) {
      console.error(
        `Error fetching sections for category ${cat.id}: ${err.message}`,
      );
    }
  }
  console.log(`Successfully fetched ${sections.length} sections.`);
  // Lấy section id + tên + category_id nó thuộc về
  const sectionMap = new Map();
  for (const sec of sections) {
    sectionMap.set(sec.id, { name: sec.name, categoryId: sec.category_id });
  }

  // 3. Lấy dữ liệu các Article
  const articles = [];
  for (const sec of sections) {
    const articlesUrl = `https://support.optisigns.com/api/v2/help_center/en-us/sections/${sec.id}/articles?sort_by=position&sort_order=desc&per_page=100`;
    try {
      const secArticles = await fetchAllPages(articlesUrl, "articles");
      articles.push(...secArticles);
      await delay(100);
    } catch (err) {
      console.error(
        `Error fetching articles for section ${sec.id}: ${err.message}`,
      );
    }
  }
  console.log(`Successfully fetched ${articles.length} articles.`);

  // 4. Xử lý và tạo file markdown
  const manifestArticles = {};

  let count = 0;
  for (const article of articles) {
    // Duyệt từng article để tạo file markdown
    if (article.draft) {
      // Không lấy article là bản nháp (draft: true)
      console.log(
        `Skipped draft article: "${article.name}" (ID: ${article.id})`,
      );
      continue;
    }

    const sectionInfo = sectionMap.get(article.section_id) || {};
    const categoryName = categoryMap.get(sectionInfo.categoryId) || "";
    const sectionName = sectionInfo.name || "";

    // Lấy tên file readme bằng hàm getSlugFromUrl() đã tạo
    const slug = getSlugFromUrl(article.html_url, article.id);
    const sanitizedSlug = sanitizeFilename(slug);
    const filename = `${sanitizedSlug}.md`; // Tạo tên file <slug>.md
    const filePath = path.join(MARKDOWN_DIR, filename); // tạo đường dẫn vào folder Ex1-DataCrawling/data

    // Chuyển phần code html <body></body> qua file clean Markdown
    const htmlContent = article.body || "";
    const processedHtml = convertTablesFirstRowToHeader(htmlContent).replace(
      /&nbsp;/g,
      " ",
    );
    const markdownBody = stripBase64Images(
      turndownService.turndown(processedHtml),
    );

    // Thiết kế file markdown
    const markdownContent = `---
id: ${article.id}
title: "${article.name.replace(/"/g, '\\"')}"
url: ${article.html_url}
category: "${categoryName.replace(/"/g, '\\"')}"
section: "${sectionName.replace(/"/g, '\\"')}"
updated_at: ${article.updated_at}
---

# ${article.name}

**Article URL:** ${article.html_url}

## Metadata
- **Category:** ${categoryName}
- **Section:** ${sectionName}

---

${markdownBody}
`;

    // Viết nội dung markdownContent vào filePath đã tạo
    await fs.writeFile(filePath, markdownContent, "utf8");

    // Lưu thông tin chung của bài viết sang file .json
    manifestArticles[article.id] = {
      title: article.name,
      url: article.html_url,
      category_id: sectionInfo.categoryId,
      category_name: categoryName,
      section_id: article.section_id,
      section_name: sectionName,
      updated_at: article.updated_at,
      file_name: filename,
    };

    count++;
  }

  // Dọn các file .md cũ không còn nằm trong manifest (chỉ chạy khi scrape có dữ liệu hợp lệ)
  let removedCount = 0;
  if (count > 0) {
    const activeFiles = new Set(
      Object.values(manifestArticles).map((article) => article.file_name),
    );
    const existingEntries = await fs.readdir(MARKDOWN_DIR);
    for (const entry of existingEntries) {
      if (entry.endsWith(".md") && !activeFiles.has(entry)) {
        await fs.unlink(path.join(MARKDOWN_DIR, entry));
        removedCount++;
      }
    }
  }

  // Tạo file manifest
  const manifest = {
    articles: manifestArticles,
    last_scraped_at: new Date().toISOString(),
  };
  await fs.writeFile(MANIFEST_PATH, JSON.stringify(manifest, null, 2), "utf8");

  console.log(`\nScraping completed successfully!`);
  console.log(`Total articles processed: ${count}`);
  if (removedCount > 0) {
    console.log(`Stale markdown files removed: ${removedCount}`);
  }
  console.log(`Manifest file updated at: ${MANIFEST_PATH}`);
}

main().catch((err) => {
  console.error("Critical error running scraper:", err);
  process.exit(1);
});
