---
title: Different ways to put Harvey balls in PowerPoint ⭘ ◔ ◑ ◕ ⬤
tags: [English en, Microsoft Office, Windows]
mastodon: 
---

## Unicode characters

Copy/paste the Unicode characters.
You can find the characters in the *Insert > Symbol* menu, but it is much more practical to copy them from a reference.

| Character | Unicode code |
|---|---|
| ⭘ | [2B58 - HEAVY CIRCLE](https://www.unicode.org/Public/18.0.0/charts/nameslist/2b00/#2b58) |
| ◔ | [25D4 - CIRCLE WITH UPPER RIGHT QUADRANT BLACK](https://www.unicode.org/Public/18.0.0/charts/nameslist/25a0/#25d4) |
| ◑ | [25D1 - CIRCLE WITH RIGHT HALF BLACK](https://www.unicode.org/Public/18.0.0/charts/nameslist/25a0/#25d1) |
| ◕ | [25D5 - CIRCLE WITH ALL BUT UPPER LEFT QUADRANT BLACK](https://www.unicode.org/Public/18.0.0/charts/nameslist/25a0/#25d5) |
| ⬤ | [2B24 - BLACK LARGE CIRCLE](https://www.unicode.org/Public/18.0.0/charts/nameslist/2b00/#2b24) |

I use this AutoHotkey configuration to enter them directly.

```
::harvey0::⭘
::harvey1::◔
::harvey2::◑
::harvey3::◕
::harvey4::⬤
```

This is my preferred option.
I put the characters into a table, one per cell.
The Harvey balls are automatically aligned with the table settings.

< screenshot slide>

## SVG icons

If you have Microsoft 365, you can use the [included Harvey balls icons](https://support.microsoft.com/en-us/powerpoint/insert-icons-in-microsoft-365).

If not, there are plenty of free and/or freely licensed options online;
like [these ones](/assets/2026/harvey-ppt/boxicons-harvey-balls.zip) by [Boxicons](https://boxicons.com) on [GitHub](https://github.com/box-icons/boxicons-core/tree/36275f54e2e221e8e39f0571ef5bb221872188a2).
Click on *Graphics Format* > *Convert to Shape* command to use them.

![PowerPoint ribbon showing the *Graphics Format* > *Convert to Shape* position](/assets/2026/harvey-ppt/ppt-convert-to-shape.png)

A set of template icons can be kept outside of the visible area of the slide.

I don't like this option.
The result looks very similar to using the Unicode characters, but is much more laborious.
The icons need to be aligned individually and can't be integrated cleanly with a table.
For every update each updated balls needs to be copied and re-aligned.


< screenshot slide>

## Excel table with conditional formatting

Use conditional formatting configure like this for 0 to 4 to show the balls.

Screenshot Excel

You need to copy over and fix the formatting, or use embedded object which is not as practical.
