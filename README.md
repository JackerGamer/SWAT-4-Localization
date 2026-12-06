# SWAT 4 中文本地化

《SWAT 4》及资料片《The Stetchkov Syndicate》的中文本地化文本，以及生成中文字体包的工具。

## 目录结构

| 路径 | 说明 |
| --- | --- |
| `sch/` | 简体中文译文（`.sch`） |
| `int/` | 英文原文（`.int`），翻译依据 |
| `tch/` | 繁体中文译文（`.tch`），在原版繁中译文基础上修订 |
| `<语言>/base/` | 原版，9 个文件 + `maps/` 30 个，对应游戏的 `Content/System/` |
| `<语言>/expansion/` | 资料片，15 个文件 + `maps/` 44 个，对应游戏的 `ContentExpansion/System/` |
| `STYLE_GUIDE.md` | 风格指南与术语表 |
| `build_fonts.py` | 生成中文字体包 `SwatFonts.sch_utx`、`SwatFonts.tch_utx` |

语言目录名即游戏的语言代码（`Language=sch`）。

## 安装

1. 备份游戏文件。
2. 将 `sch/base/` 和 `sch/expansion/` 中的文件（连同 `maps/` 中的文件）分别平铺复制到游戏的 `Content/System/` 和 `ContentExpansion/System/`；繁体中文改用 `tch/`。
3. 按下文生成字体包，并放入游戏的 `Content/Textures/`（资料片也从这里读取）。
4. 将游戏配置中的 `Language` 设为 `sch`（繁体中文为 `tch`）。

## 生成字体

仓库不含任何字体文件，生成的字体包放在本地的 `fonts/` 目录，该目录已被 Git 忽略。

需要：Python 3 与 [`fonttools`](https://github.com/fonttools/fonttools)、[Pillow](https://python-pillow.org/)、[NumPy](https://numpy.org/)，[MiSans](https://hyperos.mi.com/font/)（Regular、Demibold、Bold），以及已安装的 SWAT 4。

```powershell
py -m pip install fonttools pillow numpy
py build_fonts.py --game "<SWAT 4 安装目录>" --install
```

脚本直接按游戏的 Unreal 包格式写出 `fonts/SwatFonts.sch_utx` 和 `fonts/SwatFonts.tch_utx`，不需要 `ucc`，也不需要安装字体或先复制译文：

- `Swat`、`pix`、`pixbd` 系列由 MiSans Bold、Regular、Demibold 绘制，行高与英文原版一致，字号和基线在脚本的 `FONTS` 中调整。界面文字框大致只显示英文大写字母所占的高度，`Swat` 系列不宜超出太多。
- `SwatLCD` 系列（只用于数字）从游戏的 `Content/Textures/SwatFonts.utx` 原样复制。
- 字符集取自 `sch/`（或 `tch/`）中原版和资料片的全部译文，同一个字体包两边通用。

`--install` 把字体包复制到游戏的 `Content/Textures/`，不加则只生成到 `fonts/`。可以只生成一种语言，如 `py build_fonts.py sch --game ...`。MiSans 默认从系统和当前用户的字体目录查找，可用 `--font-dir` 另行指定；游戏目录也可以用 `SWAT4_DIR` 环境变量指定。

## 参与翻译

先阅读 [`STYLE_GUIDE.md`](STYLE_GUIDE.md)，并注意：

- 以英文原文为准，简体和繁体不要直接互相转换。
- 保持 UTF-16 LE（带 BOM）编码和 CRLF 换行。
- 含中文的文本里，空格用不换行空格（U+00A0），否则游戏不能在中文处换行，详见风格指南。
- 保留标记、占位符、资源路径和配置语法。
- `GUI`、`SwatAmmo`、`SwatProtectiveEquipment` 由原版和资料片共用，`base/` 与 `expansion/` 中的两份须保持一致。
- 新增字符后要重新生成字体，否则游戏中会显示为空白。

欢迎通过 Issue 或 Pull Request 报告和修正问题。

## 许可

- 脚本与工具：[MIT](LICENSE)。
- 简体中文译文（`sch/`）与 `STYLE_GUIDE.md`：[CC BY-NC-SA 4.0](LICENSE-TRANSLATIONS)。
- `int/` 来自原版游戏；`tch/` 基于原版繁中译文修订。原文权利归原权利人所有。

本项目为非官方玩家作品，与《SWAT 4》的权利人无关联。
