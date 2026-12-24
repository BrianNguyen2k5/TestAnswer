# Sử dụng Python 3.12 slim làm base image
FROM python:3.12-slim

# Thiết lập thư mục làm việc trong container
WORKDIR /app

# Cài đặt curl và Node.js (để chạy script scraper)
RUN apt-get update && apt-get install -y \
    curl \
    gnupg \
    && curl -fsSL https://deb.nodesource.com/setup_22.x | bash - \
    && apt-get install -y nodejs \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# Sao chép các file cấu hình dependency trước để tận dụng Docker layer cache
COPY package*.json ./
COPY Ex2-AIAssistant/requirements.txt ./Ex2-AIAssistant/requirements.txt

# Cài đặt các package của Node.js và Python
RUN npm ci --omit=dev
RUN pip install --no-cache-dir -r Ex2-AIAssistant/requirements.txt

# Sao chép toàn bộ mã nguồn dự án vào container
COPY . .

# Lệnh chạy mặc định của Container
CMD ["python", "Ex3-Deploy/main.py"]
