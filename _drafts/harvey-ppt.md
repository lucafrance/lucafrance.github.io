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

This is my preferred solution.
I put the characters into a table, one per cell.
The Harvey balls are automatically aligned with the table settings.

![PowerPoint slide with Harvey balls as Unicode characters](/assets/2026/harvey-ppt/ppt-unicode.png)

## SVG icons

If you have Microsoft 365, you can use the [included Harvey balls icons](https://support.microsoft.com/en-us/powerpoint/insert-icons-in-microsoft-365)[^ms-support-archive].

[^ms-support-archive]: [Copy of the page](/assets/2026/harvey-ppt/2026-11-29-insert-icons-ms-365-miccrosoft-support.html)

If not, there are plenty of free and/or freely licensed options online;
like [these ones](/assets/2026/harvey-ppt/boxicons-harvey-balls.zip) by [Boxicons](https://boxicons.com) on [GitHub](https://github.com/box-icons/boxicons-core/tree/36275f54e2e221e8e39f0571ef5bb221872188a2)[^copy-repository].
Click on *Graphics Format* > *Convert to Shape* command to use them.

[^copy-repository]: [Copy of the repository](/assets/2026/harvey-ppt/2026-11-29-boxicons-core.zip)

![PowerPoint ribbon showing the *Graphics Format* > *Convert to Shape* position](/assets/2026/harvey-ppt/ppt-convert-to-shape.png)

A set of template icons can be kept outside of the visible area of the slide.

I don't like this solution.
The result looks very similar to using the Unicode characters, but is much more laborious.
The icons need to be aligned individually and can't be integrated cleanly with a table.
For every update each updated balls needs to be copied and re-aligned.

![PowerPoint slide with Harvey balls as SVG icons](/assets/2026/harvey-ppt/ppt-icons.png)

## Excel table with conditional formatting

Enter 0 to 4 integers in Excel to represent the different stages.
Apply this conditional formatting rules to see the corresponding Harvey balls

{:refdef: style="text-align: center;"}
![Excel's Edit Formatting Rule window sets an icon-only Harvey-ball scale where values of 4 or more show a full circle, 3 a three-quarter circle, 2 a half circle, 1 a quarter circle, and below 1 an empty circle.](/assets/2026/harvey-ppt/conditional-formatting-harvey-balls.png){: width="70%" }
{: refdef}

To keep the Harvey balls visible in PowerPoint, copy the table as image or as embedded object.
The format can't be edited in PowerPoint with this solution.
If the format does not matter, then this approach is fine.
But if the format does not matter, you might as well use the Excel file as reporting document directly.

![PowerPoint slide with Harvey balls copied from Excel](/assets/2026/harvey-ppt/ppt-excel.png)

## Downloads

- [PowerPoint example](/assets/2026/harvey-ppt/harvey-balls.pptx)
- [Excel example](/assets/2026/harvey-ppt/harvey-balls.xlsx)

## Footnotes
