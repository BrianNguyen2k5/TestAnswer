---
id: 360024859713
title: "How to Display Microsoft Power BI Dashboards & Reports with OptiSigns"
url: https://support.optisigns.com/hc/en-us/articles/360024859713-How-to-Display-Microsoft-Power-BI-Dashboards-Reports-with-OptiSigns
category: "Apps & Integrations"
section: "Microsoft Apps"
updated_at: 2026-12-28T18:19:51Z
---

# How to Display Microsoft Power BI Dashboards & Reports with OptiSigns

**Article URL:** https://support.optisigns.com/hc/en-us/articles/360024859713-How-to-Display-Microsoft-Power-BI-Dashboards-Reports-with-OptiSigns

## Metadata
- **Category:** Apps & Integrations
- **Section:** Microsoft Apps

---

### In this article, we'll show you how to display Microsoft Power BI reports and dashboards on your OptiSigns screens.

*   [What You'll Need and How It Works](#WhatYoullNeed)
*   [Prepare Your Report in Power BI](#PrepareYourReportInPowerBI)
*   [Create a Power BI App in OptiSigns](#CreateAPowerBIAppInOptiSigns)
*   [Filter a Report](#FilterAReport)
*   [Troubleshooting and Frequently Asked Questions](#Troubleshooting)

With the Power BI app, you can show a Power BI report or dashboard on any OptiSigns screen. You can rotate through the pages of a report, turn a report into a touch dashboard, or filter one report so each screen shows its own data.

* * *

## What You'll Need

*   An OptiSigns account on the [Pro Plus plan or higher](https://www.optisigns.com/pricing)
*   An [OptiSigns-enabled device](https://support.optisigns.com/hc/en-us/articles/360021855653), set up and paired with a screen ([see our Getting Started guide](https://support.optisigns.com/hc/en-us/articles/18823504383891))
*   A report or dashboard in the Power BI service (app.powerbi.com or Microsoft Fabric)
*   A way to connect to Microsoft, either **Direct Login** or a **Service Principal**

**Direct Login** uses a Microsoft account that can open the report in Power BI. A **Service Principal** is an app registration in Microsoft Azure, set up for Power BI. See [How to Set Up a Power BI Service Principal for Use in OptiSigns](https://support.optisigns.com/hc/en-us/articles/32860569148819).

* * *

## How It Works

You create a Power BI app in OptiSigns, connect it to Microsoft, and choose a report or dashboard. Your screens then show it and check for updated data on the interval you set.

A report can play in one of three ways:

*   **One page** - The screen shows a single page of the report.
*   **Rotating pages** - The screen cycles through the pages you select, and you set how long each one stays up.
*   **Kiosk Mode** - The report becomes a touch dashboard. Viewers tap to filter it and switch pages themselves.

A dashboard has no pages, so it always shows as a single view.

* * *

## Prepare Your Report in Power BI

If your report is already in the Power BI service, you can skip this section and pick it with **Browse** when you create the app. If you would rather paste a link, copy it as shown below.

### Copy the Link to a Report

Open the report in your browser and copy the URL from the address bar. Do not use a **Share** link.

![Power BI report open in a browser with the URL in the address bar highlighted](https://support.optisigns.com/hc/article_attachments/59044613872403)

### Publish a Report from Power BI Desktop

A report that exists only on your computer has to be published first. In Power BI Desktop, click **Publish** on the **Home** ribbon.

![Power BI Desktop Home ribbon with the Publish button highlighted](https://support.optisigns.com/hc/article_attachments/59044607001491)

Choose the workspace to publish to and click **Select**.

![Publish to Power BI dialog listing the workspaces to choose from](https://support.optisigns.com/hc/article_attachments/59044613876883)

| **IMPORTANT** |
| --- |
| If you plan to connect with a Service Principal, do not publish to **My workspace**. Microsoft does not allow service principals to open reports there. Use a shared workspace instead. |

When publishing finishes, click the **Open** link to open the report in Power BI. You can then copy its URL from the address bar.

![Publishing to Power BI success dialog with the Open in Power BI link highlighted](https://support.optisigns.com/hc/article_attachments/59044613879059)

For more, see Microsoft's guide [Publish and share in Power BI](https://docs.microsoft.com/en-us/power-bi/guided-learning/publishingandsharing?tutorial-step=11).

* * *

## Create a Power BI App in OptiSigns

In the OptiSigns portal, go to **Files/Assets** and click **Apps**.

![OptiSigns Files/Assets page with the Apps button highlighted](https://support.optisigns.com/hc/article_attachments/59044613879827)

Search for **Power BI** and select it.

![Add App dialog searched for Power BI, with the Power BI app tile highlighted](https://support.optisigns.com/hc/article_attachments/59044607019027)

The app opens with four sections: **Connect**, **Dashboard**, **Filters**, and **Display**. Under **Choose Authentication Method**, select **Direct Login** or **Service Principal**.

![Power BI app form with the Choose Authentication Method options highlighted](https://support.optisigns.com/hc/article_attachments/59044607020947)

### Connect with Direct Login

Click **Sign in with Microsoft** and sign in with an account that can open the report. When it works, the button reads **Authorized with Microsoft as**, followed by your name.

![Button reading Authorized with Microsoft as OptiSigns Demo after signing in](https://support.optisigns.com/hc/article_attachments/59044607022483)

| **NOTE** |
| --- |
| OptiSigns asks Microsoft only for read access to your reports, dashboards, workspaces, and datasets. The first time someone in your organization connects, a Microsoft admin may need to approve OptiSigns. |

### Connect with a Service Principal

A service principal is not tied to one person's Microsoft account, so your screens keep working when someone leaves or changes their password.

Select **Service Principal**, then choose your connection under **Select Service Principal Integration**.

![Power BI app form with Service Principal selected and the integration dropdown below it](https://support.optisigns.com/hc/article_attachments/59044607026323)

If you have not added a connection yet, open the dropdown and click **New Power BI connection**.

![Service Principal dropdown open with New Power BI connection highlighted](https://support.optisigns.com/hc/article_attachments/59044607027603)

| **NOTE** |
| --- |
| Only an account Owner, Super Admin, or Admin, or a Teamspace owner or admin, can add a connection. |

You can also add one from the Integrations page. Click your avatar at the top right, then **More**, then **Integrations**, and click **Add Connection**.

![OptiSigns Integrations page with the Add Connection button highlighted](https://support.optisigns.com/hc/article_attachments/59044613891347)

Search for **Power BI** and select it.

![Add a connection dialog searched for Power BI, with the Power BI option highlighted](https://support.optisigns.com/hc/article_attachments/59044613893267)

Either way, you will see the **Add Azure Service Principal** form. Fill it in with the details from your Azure app registration:

*   **Name** - Anything that helps you recognize this connection.
*   **Application (client) ID** - The ID of the app registration.
*   **Application (client) Secret** - The secret you created for it.
*   **Directory (tenant) ID** - The ID of your Microsoft organization.

Click **Add**.

![Add Azure Service Principal form with fields for name, client ID, client secret and tenant ID](https://support.optisigns.com/hc/article_attachments/59044607032467)

Your service principal also needs access to the workspace your report is in, and that workspace needs to be on a dedicated capacity (Microsoft Fabric or Premium).

### Choose Your Report or Dashboard

In the **Dashboard** section, click **Browse** and pick a workspace.

![Select a report dialog listing Power BI workspaces, with My Workspace highlighted](https://support.optisigns.com/hc/article_attachments/59044607036179)

Choose the report or dashboard and click **Select**.

![Reports in My Workspace with the Competitive Marketing Analysis report highlighted](https://support.optisigns.com/hc/article_attachments/59044607039763)

OptiSigns fills in the URL. It also fills in **Name** if you left it blank. The name is what you will see in your Files/Assets list, and you can change it.

![Dashboard section with the report URL and name filled in after choosing a report](https://support.optisigns.com/hc/article_attachments/59044607042707)

You can also paste a link into **Select report or Enter URL**. Links from app.powerbi.com and Microsoft Fabric both work.

### Rotate Through Report Pages

Under **Select Pages**, select each page you want to show and enter how many seconds it stays on screen. A page starts at 120 seconds, and the minimum is 30. You can select up to 20 pages, and they play in the order they have in the report.

![Select Pages list with two report pages selected, each set to 60 seconds](https://support.optisigns.com/hc/article_attachments/59044613898899)

To show one page only, leave every page unselected. The screen shows the page your link points to, or the report's default page.

### Turn On Kiosk Mode

Turn on **Enable Kiosk Mode** to let viewers tap the report to filter it and switch pages. Under **Page Tabs**, choose whether the page tabs appear at the **Bottom** or on the **Left**.

![Enable Kiosk Mode switched on, with the Page Tabs options Bottom and Left below it](https://support.optisigns.com/hc/article_attachments/59044613899923)

| **IMPORTANT** |
| --- |
| Screens that play a Kiosk Mode report need the Engage add-on. Kiosk Mode works with reports, not dashboards, and cannot be combined with rotating pages. |

### Set the Update Interval

Click **Display** and set **Update Interval**, which is how often the app checks for updated data. The default is 600 seconds (10 minutes), which is also the fastest setting.

![Display section with the Update Interval field set to 600 seconds](https://support.optisigns.com/hc/article_attachments/59044613900691)

If you selected any pages, **Update Interval** is greyed out. Each page updates on its own page time instead.

### Save and Assign the App to a Screen

Click **Save**. The app stays open, and the preview appears after the first save.

Then go to **Screens** and click **Edit** on the screen you want to use. Set **Content Type** to **Asset**, choose your Power BI app, and click **Save**.

You can also add the app to a [Playlist](https://support.optisigns.com/hc/en-us/articles/28295104605843) or [Schedule](https://support.optisigns.com/hc/en-us/articles/360016981853). A Kiosk Mode report cannot go in a playlist, so assign it to the screen directly.

* * *

## Filter a Report

Filters let a report show only the data a screen needs. For example, a sales report can show only the Central region. Filters work with reports, not dashboards.

### Find the Table, Column, and Value

Each filter needs a **Table**, a **Column**, and a **Value** from your report. To find them, open the report in Power BI and click **Edit** (the pencil icon).

![Power BI report toolbar with the pencil Edit button highlighted](https://support.optisigns.com/hc/article_attachments/59044613901971)

In the **Data** pane, each group is a table, and each field inside it is a column. Select a column to see its values in the **Filters** pane. In this example, **Manufacturer** is the table, the **Manufacturer** field inside it is the column, and names such as **Abbas** are the values.

![Power BI Data pane with the Manufacturer table and column, and its values in the Filters pane](https://support.optisigns.com/hc/article_attachments/59044607053203)

### Create a Filter

In the Power BI app, click **Filters**, then **Add Your First Filter**.

![Empty Filters section with the Add Your First Filter button highlighted](https://support.optisigns.com/hc/article_attachments/59044607054355)

Enter the table, column, and value exactly as they appear in Power BI. Here, the report shows only rows where **Region** in the **Account** table is **Central**.

![Filter row with table Account, column Region, operator Is and value Central](https://support.optisigns.com/hc/article_attachments/59044607057171)

To match values another way, change **Is** to a different operator, such as **Contains**, **Starts With**, or **Greater Than**. **Is Blank** and **Is Not Blank** do not need a value.

![Filter operator dropdown listing Is, Contains, Is Not and other operators](https://support.optisigns.com/hc/article_attachments/59044607057811)

To check the same column for more than one thing, click **+** to add a condition. Then choose **AND** or **OR** next to **Condition Logic**.

![Filter with two conditions and the Condition Logic dropdown highlighted](https://support.optisigns.com/hc/article_attachments/59044607058579)

To filter on a different column, click **Add New Filter**. Each filter is numbered in order.

![Filters section with a second filter on the Industry column highlighted](https://support.optisigns.com/hc/article_attachments/59044613910803)

Click **Save** when you are done. OptiSigns leaves out any filter that is missing a table, a column, or a value, so check that each one is complete.

### Show Different Data on Each Screen

One Power BI app can show different data on different screens. You give each screen an attribute, such as its location, and use that attribute as the filter value.

Go to **Screens** and click **Edit** on the screen. Open **Advanced**, then **More**, and click the wrench icon (**Device Additional Attributes**).

![Edit Screen dialog with the wrench icon for Device Additional Attributes highlighted](https://support.optisigns.com/hc/article_attachments/59044607061139)

Click **New Attribute**.

![Empty Device Additional Attributes dialog with the New Attribute button highlighted](https://support.optisigns.com/hc/article_attachments/59044613912851)

Enter a key and a value, such as **Location** and **Central**. Keys cannot contain spaces, and each screen can have up to 10 attributes.

![Device Additional Attributes dialog with the key Location and the value Central](https://support.optisigns.com/hc/article_attachments/59044607065107)

Click **Update**, then click **Save** on the **Edit Screen** dialog. The attribute is not stored until you save the screen. Repeat this for each screen, with its own value.

In the Power BI app, enter the key in double curly braces as the filter **Value**, such as `{{Location}}`. Each screen then fills in its own value.

![Filter row with the Value field set to the Location placeholder in double curly braces](https://support.optisigns.com/hc/article_attachments/59044607066131)

| **NOTE** |
| --- |
| The preview in the portal does not use these filters, so it shows unfiltered data. Check the result on a screen. A screen that does not have the attribute will not match any data. |

For more about attributes, see [Edit Screen Options](https://support.optisigns.com/hc/en-us/articles/360048914673#attributes).

### Save and Reuse Filters

To use the same filters in another Power BI app, click **Save Filter**.

![Filters section with the Save Filter button highlighted](https://support.optisigns.com/hc/article_attachments/59044613921043)

Enter a **Filter Name** and, if you like, a **Description**. Then click **Save My Filters**. Everyone who builds Power BI apps in your account can use the saved filter.

![Save Your Filter Settings dialog with the Filter Name field highlighted](https://support.optisigns.com/hc/article_attachments/59044613923091)

In the other app, click **Load Filter** and choose the filter from the list. This replaces any filters already in that app.

![Load Filter list showing a saved filter with its edit and delete icons](https://support.optisigns.com/hc/article_attachments/59044607071379)

To change a saved filter, click the pencil icon next to it, make your changes, and click **Update Filter**. To delete it, click the trash icon.

![Edit Filter dialog with the Update Filter button highlighted](https://support.optisigns.com/hc/article_attachments/59044613924755)

| **IMPORTANT** |
| --- |
| Updating a saved filter does not change apps that already use it. In each of those apps, load the filter again and click **Save**. |

* * *

## Troubleshooting

Here are a few of the more common issues our customers may face when using the Power BI app, and how to solve them.

#### "Please enter a valid Power BI or Fabric URL"

The link must start with `https://app.powerbi.com/` or `https://app.fabric.microsoft.com/`. Copy it from your browser's address bar, or use **Browse** instead.

#### "This link doesn't point to a report or dashboard."

The link is from Power BI but opens something else, such as a workspace. Open the report itself and copy that URL. You can still save the app with this message showing, but it will have nothing to display.

#### Browse Is Greyed Out

Connect to Microsoft first. In the **Connect** section, sign in with **Direct Login** or choose a Service Principal connection.

#### "Could not load workspaces."

With **Direct Login**, sign in to Microsoft again. With a **Service Principal**, check in Power BI that it has access to the workspace.

#### "No pages found for this report."

Check that the report opens in Power BI, then click **Reload** next to **Select Pages**.

#### "These pages are no longer in this report:"

A page you selected has been deleted from the report in Power BI. To clear the message, create a new Power BI app for the report and select the pages you want to show.

#### Enable Kiosk Mode Is Greyed Out

Kiosk Mode is not available for dashboards, or while two or more pages are selected. Clear the extra pages under **Select Pages** and try again. If you already saved the app with two or more pages, create a new Power BI app for Kiosk Mode.

#### "Ask a team admin to add a Power BI connection"

Your role cannot add connections. Ask an account admin or Teamspace admin to add one, as shown in [Connect with a Service Principal](#ConnectWithAServicePrincipal).

#### My Screen Says My Power BI Access or Sign-In Has Expired

Microsoft has ended the sign-in, often because of a password change or a new security policy. Open the Power BI app in OptiSigns, click **Authorized with Microsoft as**, sign in again, and click **Save**. To avoid this in future, connect with a Service Principal.

#### My Screen Says the Workspace Is on Shared Capacity

A Service Principal can only show reports from a workspace on a dedicated capacity. Ask your Power BI admin to move the workspace to Microsoft Fabric or Premium, or change the app to **Direct Login**.

#### My Report Shows in the Portal but Not on My Screen

This is usually a network issue. Check that the screen's network allows Microsoft's Power BI sites. An older smart TV may also have a browser that is too old for Power BI. In that case, connect an [OptiSigns Android Player](https://www.optisigns.com/product/hardware/android-player) to the TV.

#### My Report Is Slow or Crashes

Large reports need more memory and processing power than many built-in TV players have. We recommend the [OptiSigns Pro Player](https://www.optisigns.com/product/hardware/pro-digital-signage-player) or [ProMax Player](https://www.optisigns.com/product/hardware/promax-digital-signage-player) for them.

* * *

## Frequently Asked Questions

#### Should I Use Direct Login or a Service Principal?

**Direct Login** is quicker to set up. Your screens depend on that person's Microsoft account, so the report stops if the account is disabled or its password changes.

A **Service Principal** takes more setup in Azure, but it does not depend on one person. It suits organizations with many screens.

#### How Do I Make a Report Fit My Screen?

In Power BI, open the report and click **Edit**. Then click **View**, choose **Fit to page**, and save the report.

![Power BI View menu open with Fit to page highlighted](https://support.optisigns.com/hc/article_attachments/59044613925907)

#### Is My Microsoft Account Safe?

Yes. You sign in on Microsoft's own page, so OptiSigns never sees your password. OptiSigns asks only for read access, and the access tokens it keeps are encrypted. Your Microsoft admin can review or remove that access at any time. See [How to Approve OptiSigns as an Enterprise App on Microsoft Azure](https://support.optisigns.com/hc/en-us/articles/4403616315539).

#### Does This Work with Power BI for US Government?

No. The Power BI app does not accept links from Power BI for US Government (GCC or GCC High). As a workaround, you can show the report through the [SharePoint app](https://support.optisigns.com/hc/en-us/articles/4414539282067).

* * *

## Contact Support

Visit the [OptiSigns Help Center](https://support.optisigns.com/hc/en-us) or contact [support@optisigns.com](mailto:support@optisigns.com) for additional help with the Power BI app.

* * *

## Related Articles

*   [How to Set Up a Power BI Service Principal for Use in OptiSigns](https://support.optisigns.com/hc/en-us/articles/32860569148819?ref=related)
*   [How to approve OptiSigns as Enterprise App on Microsoft Azure (for Power BI, Calendar, etc. access)](https://support.optisigns.com/hc/en-us/articles/4403616315539?ref=related)
*   [Displaying SharePoint Sites on OptiSigns](https://support.optisigns.com/hc/en-us/articles/4414539282067?ref=related)
*   [How to Use Microsoft PowerPoint with OptiSigns](https://support.optisigns.com/hc/en-us/articles/4414355658899?ref=related)
*   [Broadcast: Send Scheduled Snapshots of Your Dashboards](https://support.optisigns.com/hc/en-us/articles/55416185869331?ref=related)
