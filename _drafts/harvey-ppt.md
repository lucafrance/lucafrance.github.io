---
title: Different ways to put Harvey balls in PowerPoint ⭘ ◔ ◑ ◕ ⬤
tags: [English en, Microsoft Office, Windows]
mastodon: 
---

## Unicode characters

Copy/paste the Unicode characters.
You can find the characters also in the *Insert > Symbol* menu, but it is much more practical to copy them from a reference.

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

This is the most practical way in my opinion.
Just put the characters in a table, one per cell.
The Harvey Balls can be aligned automatically

## SVG icons

If you have Microsoft 365, you can use the [included Harvey balls icons](https://support.microsoft.com/en-us/powerpoint/insert-icons-in-microsoft-365).

https://icon-sets.iconify.design/boxicons/circle/
https://icon-sets.iconify.design/boxicons/circle-quarter-filled/
https://icon-sets.iconify.design/boxicons/circle-half-filled/
https://icon-sets.iconify.design/boxicons/circle-three-quarter-filled/
https://icon-sets.iconify.design/boxicons/circle-filled/
License https://github.com/box-icons/boxicons-core/tree/36275f54e2e221e8e39f0571ef5bb221872188a2
Tutti i file vengono da qui, posso linkare direttamente: https://github.com/box-icons/boxicons-core/tree/main/svg/filled

I don't like this option.


## Excel table with conditional formatting

Use conditional formatting configure like this for 0 to 4 to show the balls.

Screenshot Excel

You need to copy over and fix the formatting, or use embedded object which is not as practical.
