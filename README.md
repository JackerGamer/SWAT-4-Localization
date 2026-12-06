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
| `build_fonts.py` | 由 MiSans 生成 `Pix`、`PixBd`、`Swat` 字体 |
| `ConvertChineseFonts.bat`、`ChineseFonts.exec` | 用 `ucc` 生成字体包 |

语言目录名即游戏的语言代码（`Language=sch`）。

## 安装

1. 备份游戏文件。
2. 将 `sch/base/` 和 `sch/expansion/` 中的文件（连同 `maps/` 中的文件）分别平铺复制到游戏的 `Content/System/` 和 `ContentExpansion/System/`；繁体中文改用 `tch/`。
3. 按下文为原版和资料片各生成一份字体包。
4. 将游戏配置中的 `Language` 设为 `sch`（繁体中文为 `tch`）。

## 生成字体

仓库不含任何字体文件；字体放在本地的 `fonts/` 目录，该目录已被 Git 忽略。

需要：Python 3 与 [`fonttools`](https://github.com/fonttools/fonttools)、[MiSans](https://hyperos.mi.com/font/)（Regular、Demibold、Bold）、`DS-Digital`，以及能运行 `ucc` 的 SWAT 4。

```powershell
py -m pip install fonttools
py build_fonts.py
```

脚本默认从 `%LOCALAPPDATA%\Microsoft\Windows\Fonts\` 读取 MiSans，可用 `MISANS_DIR` 环境变量另行指定。它会根据 `sch/` 中用到的字符调整字形度量，输出 `fonts/Pix.ttf`、`fonts/PixBd.ttf`、`fonts/Swat.ttf`。

安装这三个字体和 `DS-Digital`，将 `ConvertChineseFonts.bat`、`ChineseFonts.exec` 复制到游戏的 `System` 目录，然后运行 `ConvertChineseFonts.bat`，生成简体字体包 `..\Textures\SwatFonts.sch_utx` 和繁体字体包 `..\Textures\SwatFonts.tch_utx`。

字体包只包含所在 `System` 目录中 `*.sch`（或 `*.tch`）用到的字符，因此要先复制译文，再在 `Content/System/` 和 `ContentExpansion/System/` 中各运行一次。资料片有一百多个原版没有的字，不能共用原版的字体包。

## 参与翻译

先阅读 [`STYLE_GUIDE.md`](STYLE_GUIDE.md)，并注意：

- 以英文原文为准，简体和繁体不要直接互相转换。
- 保持 UTF-16 LE（带 BOM）编码和 CRLF 换行。
- 保留标记、占位符、资源路径和配置语法。
- `GUI`、`SwatAmmo`、`SwatProtectiveEquipment` 由原版和资料片共用，`base/` 与 `expansion/` 中的两份须保持一致。
- 新增字符后要重新生成字体，否则游戏中会显示为空白。

欢迎通过 Issue 或 Pull Request 报告和修正问题。

## 许可

- 脚本与工具：[MIT](LICENSE)。
- 简体中文译文（`sch/`）与 `STYLE_GUIDE.md`：[CC BY-NC-SA 4.0](LICENSE-TRANSLATIONS)。
- `int/` 来自原版游戏；`tch/` 基于原版繁中译文修订。原文权利归原权利人所有。

本项目为非官方玩家作品，与《SWAT 4》的权利人无关联。
