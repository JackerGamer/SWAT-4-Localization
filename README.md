# SWAT 4 中文本地化

《SWAT 4》及资料片《The Stetchkov Syndicate》的中文本地化文本，以及生成中文字体包的工具。

## 目录结构

| 路径 | 说明 |
| --- | --- |
| `sch/` | 简体中文译文 |
| `tch/` | 繁体中文译文，在原版繁中译文基础上修订 |
| `int/` | 英文原文，翻译依据 |
| `<语言>/base/` | 原版，对应游戏的 `Content/System/` |
| `<语言>/expansion/` | 资料片，对应游戏的 `ContentExpansion/System/` |
| `STYLE_GUIDE.md` | 风格指南与术语表 |
| `build_fonts.py` | 生成中文字体包 |

语言目录名即游戏的语言代码。

## 安装

可以从 [Releases](https://github.com/JackerGamer/SWAT-4-Localization/releases) 下载对应语言的压缩包（已含字体包），解压到游戏目录后完成下面第 3、4 步；也可以从仓库安装：

1. 将 `sch/base/` 和 `sch/expansion/` 中的文件（连同 `maps/` 中的文件）分别平铺复制到游戏的 `Content/System/` 和 `ContentExpansion/System/`；繁体中文改用 `tch/`。
2. 按下文生成字体包并装入游戏。
3. 将 `Content/System/Swat4.ini` 和 `ContentExpansion/System/Swat4X.ini` 中的 `Language` 设为 `sch`（繁体中文为 `tch`）。
4. 在 `Swat4X.ini` 的 `[Engine.Engine]` 下加一行 `SpeechLanguage=int`，否则资料片没有语音和音乐。

### 可选：任务中打开设置时不播放音乐

游戏原本在任何场景打开设置界面都会播放音乐。在 `Content/System/SoundEffects.ini` 和 `ContentExpansion/System/SoundEffects.ini` 的 `[PlayerControllerUIMenuLoop_SettingsMenu]` 末尾加一行 `Context=Level_swat_splashscene`，即只在主菜单播放。

## 生成字体

需要 Python 3、[MiSans](https://hyperos.mi.com/font/)（Regular、Demibold、Bold）和已安装的 SWAT 4：

```powershell
py -m pip install fonttools pillow numpy
py build_fonts.py --game "<SWAT 4 安装目录>" --install
```

脚本用 MiSans 绘制中文字体，从游戏自带的 `SwatFonts.utx` 复制数字字体，生成 `fonts/SwatFonts.sch_utx` 和 `fonts/SwatFonts.tch_utx`；`--install` 再将其复制到游戏的 `Content/Textures/`，原版和资料片共用。字符集取自仓库中的全部译文。

只生成一种语言时写 `py build_fonts.py sch ...`。MiSans 默认从系统和当前用户的字体目录查找，可用 `--font-dir` 指定；游戏目录也可用 `SWAT4_DIR` 环境变量指定。

## 参与翻译

先阅读 [`STYLE_GUIDE.md`](STYLE_GUIDE.md)，并注意：

- 以英文原文为准，简体和繁体不要直接互相转换。
- 保持 UTF-16 LE（带 BOM）编码和 CRLF 换行。
- 含中文的文本里，空格用不换行空格（U+00A0），否则游戏不能在中文处换行。
- 保留标记、占位符、资源路径和配置语法。
- `GUI`、`SwatAmmo`、`SwatProtectiveEquipment` 由原版和资料片共用，`base/` 与 `expansion/` 中的两份须保持一致。
- 用到新字符后要重新生成字体，否则游戏中显示为空白。

欢迎通过 Issue 或 Pull Request 报告和修正问题。

## 许可

- 脚本与工具：[MIT](LICENSE)。
- 简体中文译文（`sch/`）与 `STYLE_GUIDE.md`：[CC BY-NC-SA 4.0](LICENSE-TRANSLATIONS)。
- `int/` 来自原版游戏；`tch/` 基于原版繁中译文修订。原文权利归原权利人所有。

本项目为非官方玩家作品，与《SWAT 4》的权利人无关联。
