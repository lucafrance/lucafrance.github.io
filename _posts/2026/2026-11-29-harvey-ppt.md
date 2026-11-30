---
title: Different ways to put Harvey balls in PowerPoint ⭘ ◔ ◑ ◕ ⬤
tags: [English en, Microsoft Office, Windows]
excerpt: ⭘ ◔ ◑ ◕ ⬤
mastodon: https://mastodon.social/@lucafeu/117699037344284337
---

## Unicode characters

Copy/paste the Unicode characters representing Harvey balls.
You can find the characters in the *Insert > Symbol* menu, but it is much more practical to copy them from a reference.

| Character | Unicode code |
|---|---|
| ⭘ | [2B58 - HEAVY CIRCLE](https://www.unicode.org/Public/18.0.0/charts/nameslist/2b00/#2b58) |
| ◔ | [25D4 - CIRCLE WITH UPPER RIGHT QUADRANT BLACK](https://www.unicode.org/Public/18.0.0/charts/nameslist/25a0/#25d4) |
| ◑ | [25D1 - CIRCLE WITH RIGHT HALF BLACK](https://www.unicode.org/Public/18.0.0/charts/nameslist/25a0/#25d1) |
| ◕ | [25D5 - CIRCLE WITH ALL BUT UPPER LEFT QUADRANT BLACK](https://www.unicode.org/Public/18.0.0/charts/nameslist/25a0/#25d5) |
| ⬤ | [2B24 - BLACK LARGE CIRCLE](https://www.unicode.org/Public/18.0.0/charts/nameslist/2b00/#2b24) |

I use this [AutoHotkey](https://www.autohotkey.com/) configuration to enter them directly.

```
::harvey0::⭘
::harvey1::◔
::harvey2::◑
::harvey3::◕
::harvey4::⬤
```

This is my preferred solution.
I put one character per cell on a table.
The Harvey balls are automatically aligned through the table's formatting.

![PowerPoint slide with Harvey balls as Unicode characters](/assets/2026/harvey-ppt/ppt-unicode.png)

## SVG icons

There are Harvey ball icons [available with Microsoft 365](https://support.microsoft.com/en-us/powerpoint/insert-icons-in-microsoft-365)[^ms-support-archive].
Alternatively, there are plenty of free and/or freely licensed options online, like [these ones](/assets/2026/harvey-ppt/boxicons-harvey-balls.zip) by [Boxicons](https://boxicons.com) on [GitHub](https://github.com/box-icons/boxicons-core/tree/36275f54e2e221e8e39f0571ef5bb221872188a2)[^copy-repository].
Copy the icons on the slide and click *Graphics Format* > *Convert to Shape* to use them.

![PowerPoint ribbon showing the *Graphics Format* > *Convert to Shape* position](/assets/2026/harvey-ppt/ppt-convert-to-shape.png)

[^ms-support-archive]: [Copy of the page](/assets/2026/harvey-ppt/2026-11-29-insert-icons-ms-365-miccrosoft-support.html)
[^copy-repository]: [Copy of the entire repository](/assets/2026/harvey-ppt/2026-11-29-boxicons-core.zip)

A set of template icons can then be kept outside of the visible area of the slide.

![PowerPoint's "Harvey balls with SVG icons" slide shows a Phase 1 to Phase 4 table of Harvey ball icons, and above the slide's visible area sit five template icons (empty, quarter, half, three-quarter, full circle) beside the text "← template icons to copy."](/assets/2026/harvey-ppt/template-icons.png)

I don't like this solution.
The result looks very similar to the Unicode version, but is much more laborious.
The icons need to be aligned individually and can't be integrated cleanly with a table.
Each edited ball needs to be copied from the template and re-aligned.

![PowerPoint slide with Harvey balls as SVG icons](/assets/2026/harvey-ppt/ppt-icons.png)

## Excel table with conditional formatting

Use integers from 0 to 4 to represent the different stages in Excel.
Apply this conditional formatting rule to see the corresponding Harvey balls.
Copy/paste the table as image or as embedded object to keep the Harvey balls visible in PowerPoint.

{:refdef: style="text-align: center;"}
![Excel's Edit Formatting Rule window sets an icon-only Harvey-ball scale where values of 4 or more show a full circle, 3 a three-quarter circle, 2 a half circle, 1 a quarter circle, and below 1 an empty circle.](/assets/2026/harvey-ppt/conditional-formatting-harvey-balls.png){: width="70%" }
{: refdef}

I don't like this solution either, because the format can't be edited in PowerPoint.
In the situations where the poor format of this solution is acceptable, the Excel file is probably more practical as reporting document.

![PowerPoint slide with Harvey balls copied from Excel](/assets/2026/harvey-ppt/ppt-excel.png)

## Downloads

- [PowerPoint example](/assets/2026/harvey-ppt/harvey-balls.pptx)
- [Excel example](/assets/2026/harvey-ppt/harvey-balls.xlsx)

## Footnotes
