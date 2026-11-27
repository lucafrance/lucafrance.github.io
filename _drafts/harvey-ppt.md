---
title: Different ways to put Harvey balls in PowerPoint
tags: []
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


My favourite way.
Put balls in a table
Table background can be invisible

You can copy from Wikipedia: https://en.wikipedia.org/w/index.php?title=Harvey_balls&oldid=1304304566

AutoHotkey configuration

## PowerPoint icons

Not recommended. For every change you must delete the shape and re-align it with the rest.


## Excel table with conditional formatting

Use conditional formatting configure like this for 0 to 4 to show the balls.

Screenshot Excel

You need to copy over and fix the formatting, or use embedded object which is not as practical.
