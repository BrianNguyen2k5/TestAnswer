---
id: 20062273670163
title: "How to Control and Schedule Playlist Items"
url: https://support.optisigns.com/hc/en-us/articles/20062273670163-How-to-Control-and-Schedule-Playlist-Items
category: "Advanced Features"
section: "Playback Control & Campaign Management"
updated_at: 2026-12-30T21:39:55Z
---

# How to Control and Schedule Playlist Items

**Article URL:** https://support.optisigns.com/hc/en-us/articles/20062273670163-How-to-Control-and-Schedule-Playlist-Items

## Metadata
- **Category:** Advanced Features
- **Section:** Playback Control & Campaign Management

---

### In this article, we'll choose which screens play a playlist item and schedule when it plays.

*   [What You'll Need](#WhatYoullNeed)
*   [Open the Item Options](#OpenTheItemOptions)
*   [Choose Which Screens Play an Item](#ChooseWhichScreensPlayAnItem)
*   [Schedule When an Item Plays](#ScheduleWhenAnItemPlays)
*   [Troubleshooting](#Troubleshooting)

* * *

## What You'll Need

*   A playlist with at least one item. See [How to Create & Use Playlists](https://support.optisigns.com/hc/en-us/articles/28295104605843).
*   Permission to edit that playlist.
*   To choose which screens play an item, an OptiSigns account on the [Pro Plus plan or higher](https://www.optisigns.com/pricing).

* * *

## Open the Item Options

Click **Playlists** in the top navigation bar, then click your playlist to open it.

Click the gear icon on the item you want to change. You can also right-click the item and click **Item options**.

![Gear icon highlighted on the first item of an open playlist](https://support.optisigns.com/hc/article_attachments/59125117997331)

The **Asset Options** window opens. If the item is a sub-playlist, the window is called **Playlist Options**.

![Asset Options window with the playback settings, Target tags, Item Schedule and Play Every fields](https://support.optisigns.com/hc/article_attachments/59125117998227)

This article covers **Adv. playback settings apply to** and **Item Schedule**. For the other settings, see:

*   [Advanced Playlist Item Playback Control & Campaign Management](https://support.optisigns.com/hc/en-us/articles/22474034993043) for **Play Every**, **Resume on next play** and sub-playlist control
*   [How to Use Content Tags in The Playlist](https://support.optisigns.com/hc/en-us/articles/20879903340947) for **Target tags**

* * *

## Choose Which Screens Play an Item

One playlist can run on many screens and still play some items only where you want them. For example, keep one global playlist for all your locations and add an item that plays only in one region.

Click the **Adv. playback settings apply to** field and choose one of these:

*   **All** - The item follows the playlist's own setting. If the playlist has none, the item plays on every screen.
*   **Play on** - The item plays only on the screens you select.
*   **Not play on** - The item plays on every screen except the ones you select.

![Adv. playback settings apply to list open, showing All, Play on and Not play on](https://support.optisigns.com/hc/article_attachments/59125117999251)

If you choose **Play on** or **Not play on**, more fields appear. In **Target Screens**, choose how to pick your screens:

*   **Screens** - Pick screens by name. Click the **Screens** field and click each screen you want.
*   **Tags** - Pick screens by their screen tags. Click the **Screen tags** field and click each tag you want. A screen matches if it has at least one of the tags.

![Play on selected, Target Screens set to Screens, and one screen named OptiStick picked](https://support.optisigns.com/hc/article_attachments/59125114473491)

Click **Save**. Screens that don't match skip the item and move on to the next one.

| **TIP** |
| --- |
| Use **Tags** if your screens change often. When you add a tag to a new screen, it follows the same rule without another change to the playlist. See [Tagging in OptiSigns](https://support.optisigns.com/hc/en-us/articles/38062664690195). |

To set one rule for every item in a playlist, use the same setting in the playlist's own options. An item with its own setting overrides it. See [How to Manage and Edit Your Playlist Settings](https://support.optisigns.com/hc/en-us/articles/28295074995859).

* * *

## Schedule When an Item Plays

An item with a schedule plays only during that schedule. The rest of the time, the playlist skips it. For example, show a breakfast menu only on weekday mornings.

### Create a Schedule for an Item

In the item's options, click the **Item Schedule** field, then click **\+ New**. For a sub-playlist, the field is called **Sub-Playlist Schedule**.

![Item Schedule list open with the + New choice highlighted](https://support.optisigns.com/hc/article_attachments/59125118001427)

The **New Schedule** window opens. Fill in these fields:

*   **Name** - A name that helps you recognize the schedule later.
*   **Start** and **End** - The date and time the item starts and stops playing.
*   **Repeat** - How often that time slot repeats. It starts on **Does not repeat**.

For example, to play an item from 7:00 AM to 11:00 AM every weekday, set **Start** and **End** to those times on the same day, then set **Repeat** to **Every weekday (Monday to Friday)**.

![New Schedule window set to 7:00 AM to 11:00 AM, repeating every weekday](https://support.optisigns.com/hc/article_attachments/59125114475411)

Click **Save**. The new schedule is now selected in **Item Schedule**.

![Item Schedule field showing the new schedule, with the Save button highlighted](https://support.optisigns.com/hc/article_attachments/59125118003475)

Click **Save** in the options window to apply the schedule to the item.

| **NOTE** |
| --- |
| Schedule times are clock times. Each screen follows the schedule in its own local time, so 7:00 AM means 7:00 AM wherever the screen is. |

### Set a Custom Repeat

The **Repeat** list has daily, weekly, monthly, weekday and weekend choices. For any other pattern, click **Custom…**. In **Custom Recurrence**, set:

*   **Repeat** - **Daily**, **Weekly**, **Monthly** or **Yearly**.
*   **Every** - How many days, weeks, months or years between repeats.
*   **On these days** - The days of the week. This field appears for **Weekly**. For **Monthly** and **Yearly**, you choose the day of the month instead.
*   **Ends** - **Never**, **On** a date, or **After** a number of occurrences.

The **Preview** line spells out the pattern in words. Click **Done**.

![Custom Recurrence window set to every 2 weeks on Tuesday and Thursday](https://support.optisigns.com/hc/article_attachments/59125118004115)

### Reuse, Edit, or Remove a Schedule

*   **Reuse a schedule** - Click the **Item Schedule** field and choose a schedule you've already created. Schedules you create for one item are available to your other playlist items too.
*   **Edit a schedule** - Click the pencil icon next to the field, make your changes and click **Save**.
*   **Remove a schedule from an item** - Click the **X** next to the field, or choose **No Schedule**, then click **Save**. The item plays at any time again. The schedule itself is kept.
*   **Delete a schedule** - Click the pencil icon, then click **Delete** and confirm. This can't be undone.

| **IMPORTANT** |
| --- |
| Editing or deleting a schedule affects every playlist item that uses it. To change one item only, create a new schedule for it. |

* * *

## Troubleshooting

Here are a few of the more common issues you may see when you control and schedule playlist items, and how to solve them.

#### I don't see "Adv. playback settings apply to"

This setting needs the Pro Plus plan or higher. See [OptiSigns Pricing](https://www.optisigns.com/pricing).

#### The Save button is greyed out

If you chose **Play on** or **Not play on**, select at least one screen or one screen tag. Until you do, the window shows **At least one screen is required** or **At least one screen tag is required**. **Save** also stays greyed out until you change something.

#### An item doesn't play on a screen

Open the item's options and check both settings. An item with a screen rule and a schedule plays only when both match. Then check that:

*   The screen is selected, or has one of the tags you selected.
*   The current time on the screen is inside the schedule. The screen's own clock and time zone are what count.
*   The screen's content tag rule doesn't filter the item out. See [How to Use Content Tags in The Playlist](https://support.optisigns.com/hc/en-us/articles/20879903340947).

#### I want the whole playlist to follow a schedule

Item schedules are for items inside a playlist. To change what a screen plays through the day, see [Creating and Using Schedules with OptiSigns](https://support.optisigns.com/hc/en-us/articles/360016981853).

* * *

## Contact Support

Visit the [OptiSigns Help Center](https://support.optisigns.com/hc/en-us) or contact [support@optisigns.com](mailto:support@optisigns.com) for additional help with playlist items.

* * *

## Related Articles

*   [Creating and Using Schedules with OptiSigns](https://support.optisigns.com/hc/en-us/articles/360016981853?ref=related)
*   [How to Set an Asset to Go Live or Expire at a Specific Time](https://support.optisigns.com/hc/en-us/articles/360042736794?ref=related)
*   [How to Use Content Tags in The Playlist](https://support.optisigns.com/hc/en-us/articles/20879903340947?ref=related)
*   [Advanced Playlist Item Playback Control & Campaign Management](https://support.optisigns.com/hc/en-us/articles/22474034993043?ref=related)
*   [How to Manage and Edit Your Playlist Settings](https://support.optisigns.com/hc/en-us/articles/28295074995859?ref=related)
