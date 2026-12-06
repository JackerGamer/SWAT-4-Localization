# SWAT 4 中文本地化风格指南

## 翻译说明

- 以英文原文为准，简体和繁体各自对照英文翻译，不要直接互相转换。
- 繁体中文沿用现有繁中译文的用语，只更正明显错误。
- 标记、占位符、资源路径、配置语法等按原格式保留。
- 中文语句使用全角标点，英文语句则使用半角标点。
- 简体中文和英文、数字、半角标点之间须添加空格；繁体中文沿用原有写法，不加空格。
- 含中文的文本里，空格一律用不换行空格（U+00A0）；键位标记 `[k=…]` 内和数组引号外保持普通空格。游戏自动换行时，一行里出现普通空格后就只在空格处断行。
- 乘号用“×”（如 5.7×28 毫米、C2（×3））；分辨率选项保留“x”。
- 弹药口径照英文写法，保留 .45、.357、.223 前的点；mm 译作“毫米”，gauge 简体译作“铅径”，繁体译作“號”。

## 按键写法

| 英文 | 简体中文 | 繁体中文 | 备注 |
|---|---|---|---|
| Space Key | 空格键 | 空白鍵 | 完整键名中文化。 |
| Backspace | 退格键 | 退格鍵 | 完整键名中文化。 |
| Control Key | 控制键 | Ctrl鍵 | 完整键名中文化。 |
| Ctrl | Ctrl | Ctrl | 组合键中保留缩写。 |
| Shift | Shift | Shift | 组合键中保留。 |
| Alt | Alt | Alt | 组合键中保留。 |

## 核心术语

| 英文 | 简体中文 | 繁体中文 | 备注 |
|---|---|---|---|
| SWAT | SWAT | SWAT |  |
| Suspect | 嫌犯 | 嫌犯 |  |
| Officer | 警员 | 警官 |  |
| Civilian | 平民 | 市民 |  |
| Hostage | 人质 | 人質 |  |
| VIP | VIP | VIP | 标签括注用 `（VIP）`。 |
| Element | 小队 | 分隊 | 指红队和蓝队组成的整体队伍。 |
| Red Team | 红队 | 紅隊 |  |
| Blue Team | 蓝队 | 藍隊 |  |
| Leader | 队长 | 領隊 |  |
| Reinforcements | 增援 | 援軍 |  |
| Mission | 任务 | 任務 |  |
| Objective | 任务目标 | 任務目標 |  |
| Campaign | 战役 | 行動 | 主线/生涯进度语境。 |
| Career | 生涯 | 人物 / 職業生涯 | 主菜单/战役入口。 |
| Playthrough | 流程 | 遊戲流程 | 战役进度语境。 |
| Procedure | 程序 | 程序 | 评分/流程规范语境。 |
| Scenario | 场景 | 劇本 | 自定义任务语境。 |
| Pack / Mission Pack | 任务包 | 檔案夾 / 任務檔案 | 自定义任务/场景分组语境。 |
| Expansion Pack | 扩展包 | 資料片 | 内容资料片语境，不译作任务包。 |
| Loadout | 装备配置 | 配備 |  |
| Primary Weapon | 主武器 | 主要武器 |  |
| Primary Ammo | 主武器弹药 | 主要彈藥 | 装备槽位。 |
| Backup Weapon / Secondary Weapon | 副武器 | 次要武器 |  |
| Backup Ammo | 副武器弹药 | 次要彈藥 | 装备槽位。 |
| Evidence | 证据 | 證據 | 动词用 `收集`。 |
| Weapon secured | 武器已收缴 | 武器已收繳 |  |
| Secure Evidence | 收集证据 | 收繳證據 | 动作反馈。 |
| Report status to TOC | 向 TOC 报告状态 | 回報狀況給TOC |  |
| TOC | TOC | TOC | Tactical Operations Center，战术行动中心。 |
| Command Post | 指挥所 | 指揮所 | 调度/行动现场语境。 |
| CP | 指挥所 / 封锁线 | 指揮所 / 封鎖線 | 依上下文判断：`Command Post` 译 `指挥所`；`Containment Perimeter` 译 `封锁线`。 |
| Adam | A | 亞當 / A車 | 呼号字母；`32 Adam` 译 `32A`，单独出现译 `A 车`。 |
| Boy | B | B車 | 呼号字母；单独出现译 `B 车`。 |
| Truck 1 | 1 号卡车 | 1號卡車 | 呼号。 |
| DOA | 死亡 / 死者 | 已死亡 | 按语境译；`looks DOA` 译“疑似死亡”。 |
| Downed officer | 倒下的警员 | 倒地的警官 |  |
| Dead | 死亡 | 死亡 | 状态。 |
| Restrained | 已约束 | 已逮捕 / 已羈押 | 已用手铐控制的状态。 |
| Compliant / Complied | 已服从 | 聽從指示 | 指角色已听从命令。 |
| Incapacitated | 丧失行动能力 | 喪失行動能力 |  |
| Injured | 受伤 | 受傷 |  |
| Healthy | 健康 | 健康 |  |
| Neutralized | 已制伏 | 制伏 | 对象死亡时用 `杀死` / `击杀`。 |
| Morale | 士气 | 士氣 | AI 服从机制。 |
| Arrest | 逮捕 | 逮捕 |  |
| Capture | 抓住 | 抓住 | VIP 模式中指嫌犯控制 VIP。 |
| Kill | 杀死 / 击杀 | 殺死 | 规则、剧情用 `杀死`；多人/对战用 `击杀`。 |
| Rescue | 营救 | 解救 | 任务目标短文案；简报正文可用 `救出`、`解救`。 |
| Escort | 护送 | 護送 |  |
| Escape point | 撤离点 | 逃離點 | VIP 语境。 |
| Exit | 出口 | 出口 | Smash and Grab 语境。 |
| Briefcase / Case | 公文包 | 公事包 | Smash and Grab 目标物。 |
| Bomb | 炸弹 | 炸彈 |  |
| Defuse / Disarm | 拆除 | 拆除 | 炸弹语境。 |
| Disable | 解除 | 拆除 | 陷阱/装置语境。 |
| Vote / Voting / Referendum | 投票 | 投票 | 可组成 `发起投票`、`投票通过`。 |
| Admin | 管理员 | 管理者 |  |
| Server | 服务器 | 伺服器 |  |
| Dedicated server | 专用服务器 | 專用伺服器 |  |
| Round | 回合 | 回合 |  |
| Score / Scores | 分数 | 分數 |  |
| Ranking | 评级 | 等級 |  |
| Penalty | 扣分 | 減分 |  |
| Bonus | 加分 | 加分 |  |

## 游戏模式与任务类型

| 英文 | 简体中文 | 繁体中文 | 备注 |
|---|---|---|---|
| Barricaded Suspects | 据守嫌犯 | 嫌犯躲藏於建築物內 / 警匪槍戰 | 多人 TDM 模式。 |
| Hostage Rescue | 人质救援 | 解救人質 | 任务类型。 |
| High Risk Warrant | 高风险令状 | 高危險逮捕行動 | 任务类型。 |
| High Risk Warrant Service | 高风险令状执行 | 高危險逮捕行動 | 调度/任务类型。 |
| VIP Escort | VIP 护送 | 護送VIP |  |
| Rapid Deployment | 快速部署 | 快速部署 | 炸弹模式。 |
| CO-OP / COOP | 合作模式 | 合作模式 |  |
| COOP QMM | 合作模式 QMM | COOP QMM |  |
| Smash And Grab | 夺包撤离 | 搶劫 | 扩展包多人模式。 |
| Training | 训练 | 訓練 |  |
| Custom | 自定义 | 自訂 |  |
| Quick Mission Maker | 快速任务制作器 | 快速任務產生器 | 可缩写为 QMM。 |
| Instant Action | 快速行动 | 快速行動 | 主菜单入口。 |
| Single Player Game | 单人游戏 | 單人任務 |  |
| Multiplayer Game | 多人游戏 | 多人連線遊戲 |  |
| Join Game | 加入游戏 | 加入遊戲 | 多人菜单。 |
| Host Game | 创建游戏 | 建立遊戲 / 主持遊戲 | 多人菜单。 |
| Campaign Objectives | 战役目标 | 行動目標 |  |
| Time limit | 时间限制 | 時間限制 |  |
| Spawn point | 重生点 | 重生點 | 多人模式的出生位置；任务入口使用 `突入点`。 |
| Primary spawn point | 主要重生点 | 主要重生點 |  |
| Secondary spawn point | 次要重生点 | 次要重生點 |  |
| Entry point | 突入点 | 入口點 | 任务入口。 |
| Primary Entry Point | 主要突入点 | 主要入口點 |  |
| Secondary Entry Point | 次要突入点 | 次要入口點 |  |

## 武器

| 英文 | 简体中文 | 繁体中文 | 备注 |
|---|---|---|---|
| Remington 700 Sniper rifle | 雷明顿 700 狙击步枪 | 雷明頓700狙擊步槍 |  |
| C2 breaching charge | C2 破门炸药 | C2爆破裝置 |  |
| C2 | C2 | C2 | 单独出现时保留。 |
| C2 (x3) | C2（×3） | C2(×3) |  |
| C2 Explosion | C2 爆炸 | C2爆炸 | 伤害类型/事件名。 |
| 9mm SMG / 9mm Sub-Machine Gun | 9 毫米冲锋枪 | 9毫米衝鋒槍 |  |
| Suppressed 9mm SMG / Silenced 9mm Sub-Machine Gun | 消音 9 毫米冲锋枪 | 9毫米滅音衝鋒槍 |  |
| .45 SMG | .45 冲锋枪 | .45口徑衝鋒槍 |  |
| Colt M4A1 Carbine | 柯尔特 M4A1 卡宾枪 | 科特M4A1卡賓槍 |  |
| Colt M4 Carbine | 柯尔特 M4 卡宾枪 | 科特M4卡賓槍 |  |
| GB36s Assault Rifle | GB36s 突击步枪 | GB36s突擊步槍 |  |
| Benelli M4 Super90 / Super 90 | 贝内利 M4 超级 90 | 貝內利M4超級90 |  |
| Benelli M1 Super90 / Super 90 | 贝内利 M1 超级 90 | 貝內利M1超級90 |  |
| Nova Pump Shotgun | 新星泵动式霰弹枪 | 超新星散彈槍 |  |
| Less Lethal Shotgun | 低致命性霰弹枪 | 非致命散彈槍 | 不用 `非致命性`。 |
| Pepper-ball / Pepper-ball Gun | 辣椒球枪 | 胡椒球槍 | `Pepper` 统一译为 `辣椒`。 |
| Colt M1911 Handgun | 柯尔特 M1911 手枪 | 科特M1911自動手槍 |  |
| VIP Colt M1911 Handgun | VIP 柯尔特 M1911 手枪 | VIP科特M1911自動手槍 |  |
| 9mm Handgun | 9 毫米手枪 | 9毫米自動手槍 |  |
| Taser Stun Gun | 泰瑟电击枪 | 泰瑟電擊槍 | 单独的 `Taser` 译作 `泰瑟枪`。 |
| Cobra Stun Gun | 眼镜蛇电击枪 | 眼鏡蛇震撼槍 | 正式装备名。 |
| Stingray | 眼镜蛇 | 眼鏡蛇 | 内部类名和语音旧称，与 `Cobra Stun Gun` 指同一武器。 |
| 40mm Grenade Launcher | 40 毫米榴弹发射器 | 40毫米榴彈發射器 |  |
| 5.7x28mm Submachine Gun | 5.7×28 毫米冲锋枪 | 5.7×28毫米衝鋒槍 |  |
| Colt Accurized Rifle | 柯尔特精准步枪 | 科特精準型步槍 | 描述中简称 CAR。 |
| Mark 19 Semi-Automatic Pistol | 马克 19 半自动手枪 | 馬克19半自動手槍 |  |
| 5.56mm Light Machine Gun | 5.56 毫米轻机枪 | 5.56毫米輕機槍 |  |
| 9mm Machine Pistol | 9 毫米冲锋手枪 | 9毫米自動手槍 |  |
| MAC-10 Machine Pistol | MAC-10 冲锋手枪 | MAC-10自動手槍 |  |
| Colt Python | 柯尔特蟒蛇 | 科特巨蟒 |  |
| Skorpion Machine Pistol | 蝎式冲锋手枪 | 蝎式衝鋒槍 |  |
| Sawed-off Shotgun | 短管霰弹枪 | 鋸短式散彈槍 |  |
| Rifle Grip Pump Shotgun | 步枪握把泵动式霰弹枪 | 步槍握把滑桿式散彈槍 |  |
| Pistol Grip Pump Shotgun | 手枪握把泵动式霰弹枪 | 手槍握把滑桿式散彈槍 |  |
| Gal Sub-machinegun | 加尔冲锋枪 | Gal衝鋒槍 |  |
| AK-47 Machinegun | AK-47 步枪 | AK-47步槍 | 原文为 Machinegun，但 AK 应为步枪。 |
| In service | 仍在使用 | 仍在使用 | 武器语境。 |
| AK74 | AK-74 | AK74 | 按常见枪名规范化。 |
| AK74su | AKS-74U | AK74su | 按常见枪名规范化。 |
| GB53 | GB53 | GB53 | 虚构/改名武器，保留游戏内名称。 |
| SLP 40 | SLP 40 | SLP 40 | 虚构/改名武器，保留游戏内名称。 |
| Cheetah N9 | 猎豹 N9 | Cheetah N9 | 虚构/改名武器，意译。 |

## 装备与战术工具

| 英文 | 简体中文 | 繁体中文 | 备注 |
|---|---|---|---|
| Door Wedge / Wedge | 门楔 | 門楔 / 楔子 |  |
| Optiwand / opti-wand | 窥视镜 | 影像識別器 |  |
| Pepper Spray | 辣椒喷雾 | 胡椒粉噴霧 |  |
| Stinger / Sting Grenade | 刺痛弹 | 震撼彈 / 震撼手榴彈 |  |
| CS Gas / CS Gas Grenade | 催泪弹 | 催淚瓦斯 / 催淚瓦斯彈 |  |
| Tear gas | 催泪气体 | 催淚瓦斯 |  |
| Flashbang / Flashbang Grenade | 闪光弹 | 閃光彈 |  |
| Breaching Shotgun | 破门霰弹枪 | 破門散彈槍 |  |
| Shotgun | 霰弹枪 | 散彈槍 |  |
| Toolkit | 工具钳 | 工具箱 | 开锁、拆弹、移除门楔。 |
| Zip-cuffs / ZipCuff | 手铐 | 束帶 | 描述材质时写作 `塑料手铐`。 |
| Tactical Aid | 战术辅助 | 戰術性支援 | 装备槽位。 |
| Breaching Device | 破门装备 | 爆破裝置 | 装备槽位。 |
| Head Protection | 头部防护 | 頭部防護 | 装备槽位。 |
| The Detonator | 引爆器 | 引爆器 |  |
| Lightstick | 荧光棒 | 螢光棒 |  |
| Ammo Pouch | 弹药袋 | 彈袋 |  |
| Gas Mask | 防毒面具 | 防毒面罩 |  |
| Helmet | 头盔 | 頭盔 |  |
| Kevlar Helmet | 凯夫拉头盔 | 克維拉頭盔 |  |
| ProArmor Helmet | ProArmor 头盔 | ProArmor頭盔 |  |
| Heavy Armor | 重型护甲 | 重型護甲 |  |
| Light Armor | 轻型护甲 | 輕型護甲 |  |
| No Armor | 无护甲 | 無護甲 |  |
| NIGHT VISION / NVGs | 夜视镜 | 夜視鏡 |  |
| Tactical flashlight | 战术手电筒 | 戰術用手電筒 |  |
| Tactical eyewear | 战术眼镜 | 戰術用護眼工具 |  |
| Body armor | 防弹衣 | 護甲 |  |

## 弹药与弹道术语

| 英文 | 简体中文 | 繁体中文 | 备注 |
|---|---|---|---|
| Ammo / Ammunition | 弹药 | 彈藥 |  |
| FMJ | FMJ | 全金屬包覆彈 | 物品名保留 `FMJ`。 |
| Full Metal Jacket | 全金属被甲弹 | 全金屬包覆彈 | 说明文本可展开。 |
| JHP | JHP | 中空彈尖包覆彈 | 物品名保留 `JHP`。 |
| Jacketed Hollow Point | 被甲空尖弹 | 中空彈尖包覆彈 |  |
| 9mm FMJ | 9 毫米 FMJ | 9毫米全金屬包覆彈 |  |
| 9mm JHP | 9 毫米 JHP | 9毫米中空彈尖包覆彈 |  |
| .223 FMJ | .223 FMJ | .223全金屬包覆彈 |  |
| .223 JHP | .223 JHP | .223中空彈尖包覆彈 |  |
| .45 FMJ | .45 FMJ | .45全金屬包覆彈 |  |
| .45 JHP | .45 JHP | .45中空彈尖包覆彈 |  |
| .357 Magnum FMJ | .357 马格南 FMJ | .357麥格農全金屬包覆彈 |  |
| .357 Magnum JHP | .357 马格南 JHP | .357麥格農中空彈尖包覆彈 |  |
| .50 AE FMJ | .50 AE FMJ | .50AE全金屬包覆彈 |  |
| .50 AE JHP | .50 AE JHP | .50AE中空彈尖包覆彈 |  |
| 00 Buck / 00 Buckshot | 00 鹿弹 | 00鉛彈 |  |
| 12 Gauge Slug | 12 铅径独头弹 | 12號獨頭彈 |  |
| Frangible Breaching Shot | 易碎破门弹 | 易碎爆破彈 |  |
| OC-Ball | 辣椒球 | OC-球 |  |
| Beanbags | 豆袋弹 | 豆袋彈 |  |
| Cartridge | 电击弹匣 | 電極棒 | 电击枪专用。 |
| Baton | 警棍弹 | 鎮暴用塑膠子彈 | 40mm 弹药。 |
| Armor piercing | 穿甲 | 穿甲 |  |
| Penetration | 穿透力 | 穿透力 |  |
| Stopping power | 制止力 | 制止力 |  |
| Muzzle velocity | 枪口初速 | 初速 |  |
| Rate of fire | 射速 | 射速 |  |
| Magazine | 弹匣 | 彈匣 |  |
| Shell | 霰弹 | 子彈 | 空壳语境用 `弹壳`。 |
| Slug | 独头弹 | 獨頭彈 |  |
| Buckshot pellet | 鹿弹弹丸 | 鉛彈彈丸 |  |
| Blunt-force trauma | 钝力创伤 | 鈍擊 |  |
| Blunt force impact | 钝力冲击 | 鈍擊 |  |

## 命令与操作

| 英文 | 简体中文 | 繁体中文 | 备注 |
|---|---|---|---|
| Classic | 经典 | 標準 | 命令界面模式。 |
| Graphic | 图形 | 圖像 | 命令界面模式。 |
| Open Menus | 打开菜单 | 開啟選單 |  |
| Close Menus | 关闭菜单 | 關閉選單 |  |
| Fire | 开火 | 射擊 | 武器操作；火灾语境另译。 |
| Melee | 近战 | 肉搏 / 近身攻擊 |  |
| Reload | 重新装填 | 裝填子彈 |  |
| Equip Handcuffs | 装备手铐 | 裝備手銬 |  |
| Change Firing Mode | 更改射击模式 | 更換射擊模式 |  |
| Burst | 点射 | 點放 | 射击模式标签；说明中可写两发点射、三发点射。 |
| Zoom | 缩放 | 縮放 |  |
| Toggle Flashlight | 切换手电筒 | 切換手電筒開關 |  |
| Use | 使用 | 使用 |  |
| Deploy | 部署 | 使用 | 键位和菜单用；语音按动作译作 `投掷`、`安放`、`放置` 或 `使用`。 |
| Breaching | 破门 | 破門 |  |
| Throw Lightstick | 投掷荧光棒 | 丟出螢光棒 |  |
| Command group | 命令组 | 命令隊伍 | 指切换红队、蓝队或全队的命令目标。 |
| Viewport | 视窗 | 視點 | 队员或狙击手的画面窗口。 |
| Sniper View | 狙击手视窗 | 狙擊手視角 |  |
| Reticle / Crosshair | 准星 | 準星 | HUD 瞄准/互动提示。 |
| Reticle Accuracy | 准星精度 | 準星準確度 | 训练说明。 |
| Accuracy | 精度 | 準確度 | 射击、投掷语境。 |
| Accurate fire | 精准射击 | 精準射擊 |  |
| Objectives & Scores | 任务目标与分数 | 目標&分數 |  |
| Graphic Command Interface | 图形命令界面 | 圖像命令介面 |  |
| Quick Command | 快速命令 | 快速命令 |  |
| Initiate | 执行 | 行動 | 暂存命令语境，不译作 `开始`。 |
| Hold Command | 暂存命令 | 暫存命令 | 扩展包的暂存/执行机制。 |
| Stack Up | 列队 | 集合 | 门口战术命令。 |
| Fall In | 跟随 | 跟隨 | 快速命令。 |
| Clear | 清场 | 確認安全 / 安全 | 命令译作 `清场`；回应或状态报告译作 `安全`。 |
| Clear a room | 清查房间 | 確認房間安全 | `Clear` 后接具体场景/区域时用 `清查`。 |
| Clear the building | 清查建筑 | 確認建築物安全 |  |
| Area clear | 区域安全 | 區域安全 | 状态报告。 |
| Room clear | 房间安全 | 房間安全 | 状态报告。 |
| All clear | 现场安全 | 全區安全 | 状态报告。 |
| Move and Clear | 前进并清场 | 前進並確認安全 | 战术命令。 |
| Open and Clear | 开门并清场 | 開門並確認安全 | 战术命令。 |
| Bang and Clear | 投掷闪光弹并清场 | 丟擲閃光彈並確認安全 | 战术命令。 |
| Exit Menu | 退出菜单 | 離開選單 | 命令菜单。 |
| Yell for compliance | 喊话要求服从 | 威喝 | 训练说明。 |
| Comply | 服从 | 配合 |  |
| Restrain | 约束 | 逮捕 / 羈押 | 使用手铐控制角色。 |
| Cuff | 上铐 | 銬起來 | 动词，避免写成 `上手铐`。 |
| Interact | 互动 | 互動 |  |
| Pick up Equipment | 拾取装备 | 撿取裝備 | 动作反馈。 |
| Pick Lock | 开锁 | 開鎖 | 工具钳动作。 |
| Mirror Under Door | 窥视门后 | 查看門後方的情況 | 窥视镜指令。 |
| Breach Door | 破门 | 破門 | 动作反馈。 |
| Set Charge | 安放炸药 | 安裝爆破裝置 | C2 动作。 |
| Remove C2 Charge | 移除 C2 炸药 | 移除C2爆破裝置 |  |
| Remove Wedge | 移除门楔 | 移除楔子 |  |
| Release VIP | 释放 VIP | 釋放VIP |  |
| Exit Mission | 退出任务 | 退出任務 | 门/出口动作。 |
| Voice over IP | IP 语音 | IP網路通訊 | 展开写法。 |
| VoIP | VoIP | IP網路通訊 | 缩写保留。 |
| VSync | 垂直同步 | 垂直刷新同步 | 视频设置。 |
| Move Forward | 前进 | 前進 |  |
| Move Backward | 后退 | 後退 |  |
| Sidestep Left | 向左侧移 | 左側步 |  |
| Sidestep Right | 向右侧移 | 右側步 |  |
| Lean Left | 向左倾身 | 向左傾身 |  |
| Lean Right | 向右倾身 | 向右傾身 |  |
| Run | 奔跑 | 跑 |  |
| Walk | 行走 | 走 |  |
| Crouch | 蹲下 | 蹲下 |  |
| Say | 全体聊天 | 一般頻道 |  |
| Team Say | 队伍聊天 | 隊伍頻道 |  |
| Scroll Chat | 滚动聊天 | 交談捲軸 |  |

## 无线电与现场口令

| 英文 | 简体中文 | 繁体中文 | 备注 |
|---|---|---|---|
| Copy / Roger / Roger that | 收到 | 收到 |  |
| Understood | 明白 | 了解 |  |
| On it | 马上办 | 進行中 | 独立回应；句中可按语气写作 `正在处理`。 |
| Affirmative | 是 | 收到 |  |
| Negative | 不行 / 无法执行 | 不行 | 无线电否定回应；按失败原因调整。 |
| Stand by | 稍候 / 待命 | 待命 | 对通话对象说时译 `稍候`；要求单位等待时译 `待命`。 |
| Standing by | 待命 | 待命 |  |
| In position | 已就位 | 已就定位 |  |
| Moving | 正在移动 | 前進中 | 命令回应；可结合方向译作 `正在前进`、`正在赶来`。 |
| On our way | 正在前往 | 前進中 |  |
| Be advised | 注意 | 請注意 | 无线电提示语。 |
| Reporting | 报告 / 报到 | 報告 / 回報 | 汇报情况用 `报告`；人员自报到场用 `报到`。 |
| A to B | A 呼叫 B | A呼叫B | 无线电呼叫格式。 |
| This is A | 这里是 A | 這裡是A |  |
| Gold | 金队 | 全隊 | 口头呼号，指红蓝两队组成的全队；界面功能标签用 `全队`。 |
| Lead | 队长 | 隊長 | 作为称呼或呼号时，指玩家控制的小队指挥者。 |
| Contact | 目标 / 人员 | 目標 | 身份未明的可见人员。 |
| Contact spotted | 发现目标 | 發現目標 |  |
| Contact has complied | 目标已服从 | 目標願意聽從我們的指示 | 身份确认后可按角色改为 `嫌犯` 或 `平民`。 |
| Secured | 已控制 / 已收缴 / 已收集 | 已逮捕 / 已收繳 | 分别用于人员、武器、证据。 |
| Down | 倒下 | 倒地 | 状态报告，不擅自判断死亡或受伤。 |
| Officer down | 警员倒下 | 有警官倒地 |  |
| Suspect down | 嫌犯倒下 | 嫌犯倒地 |  |
| Civilian down | 平民倒下 | 有市民倒地 |  |
| Ready for evac | 准备后送 | 準備好撤離 | 伤员或倒下警员等待医疗后送。 |
| Evac / evacuation | 后送 / 撤离 | 撤離 | 伤员送医用 `后送`；一般人员离场用 `撤离`。 |
| Ready for transport | 待转移 / 待押送 | 準備好被運送 | 按对象区分。 |
| Medical attention | 医疗处置 | 醫療照護 |  |
| Breacher | 破门手 | 爆破者 |  |
| Trailers | 后队 / 接应人员 | 後隊 / 後續接應人員 | 随队行动时指后队；TOC 回应中指后续接应人员。 |
| Drop your weapon(s) | 放下武器 | 放下武器 |  |
| Get down | 趴下 | 跪下 |  |
| Hands up | 把手举起来 | 把手舉高 |  |
| Stay down | 趴着别动 | 跪下 / 保持低姿態 |  |
| Don't move | 别动 | 不要動 |  |
| Get back | 后退 | 退後 |  |
| Door's locked | 门锁着 | 門鎖住了 |  |
| Door's unlocked | 门没锁 / 门已解锁 | 門鎖已經解開了 | 依状态或完成语境。 |

## 界面与状态

| 英文 | 简体中文 | 繁体中文 | 备注 |
|---|---|---|---|
| Waiting for other players | 正在等待其他玩家 | 等待其他玩家中 |  |
| Searching for available maps | 正在搜索可用地图 | 搜尋可使用的地圖中 |  |
| Mission completed | 任务完成 | 任務完成 |  |
| Mission failed | 任务失败 | 任務失敗 |  |
| In Progress | 正在进行 | 進行中 |  |
| Completed | 已完成 | 完成 |  |
| Failed | 已失败 | 失敗 |  |
| Ready | 已就绪 | 就緒 |  |
| Not Ready | 未就绪 | 未就緒 |  |
| Not Available / Unavailable | 不可用 | 無法提供 / 無法使用 | 状态标签可写作 `【不可用】`。 |
| Loading | 正在加载 | 載入中 |  |
| Connecting | 正在连接 | 連結中 |  |
| Downloading | 正在下载 | 下載中 |  |
| Main Menu | 主菜单 | 主選單 |  |
| Mission Results | 任务结果 | 任務結果 |  |
| Briefing | 简报 | 簡報 |  |
| Entry | 突入 | 入口 | 简报分页。 |
| Timeline | 时间线 | 時間表 | 简报分页。 |
| Event | 事件 | 事件 | 时间线列名。 |
| Detail | 详情 | 細節 | 时间线列名。 |
| Mission Audio | 任务音频 | 任務音效 |  |
| 911 Call | 911 报警电话 | 911電話 |  |
| Back | 返回 | 返回 |  |
| Continue | 继续 | 繼續 |  |
| Resume | 继续游戏 | 繼續遊戲 |  |
| Abort | 中止 | 中止 |  |
| End Game | 结束游戏 | 結束遊戲 |  |
| Debrief | 汇报 | 任務報告 | 任务结算界面。 |
| Apply | 应用 | 套用 |  |
| Cancel | 取消 | 取消 |  |
| OK | 确定 | 確定 |  |
| Save | 保存 | 儲存 |  |
| Delete | 删除 | 刪除 |  |
| Reset Defaults | 恢复默认 | 重置為預設值 |  |
| Assign to All | 分配给所有人 | 指定給大家使用 | 装备配置。 |
| Disconnect | 断开连接 | 中斷連線 | 多人服务器。 |
| Launch | 启动 | 啟動 | 创建服务器按钮。 |
| Quit | 退出 | 離開遊戲 / 離開 |  |
| Start Server | 启动服务器 | 啟動伺服器 |  |
| Restart Server | 重新启动服务器 | 重新啟動伺服器 |  |
| Admin Login | 管理员登录 | 以管理者權限登入 |  |
| Admin Password | 管理员密码 | 管理者密碼 |  |
| Player Name | 玩家名称 | 玩家名稱 |  |
| Server Name | 服务器名称 | 伺服器名稱 |  |
| Password | 密码 | 密碼 |  |
| IP address | IP 地址 | IP位置 |  |
| Game Type | 游戏类型 | 遊戲類型 |  |
| Max Ping | 最大延迟 | Ping值上限 |  |
| Ping | 延迟 | Ping值 |  |
| LAN/Internet | 局域网/互联网 | 區域網路/網際網路 |  |
| Hide Incompatible Mods | 隐藏不兼容模组 | 隱藏不相容的Mods |  |
| Hide Incompatible Versions | 隐藏不兼容版本 | 隱藏不相容的版本 |  |
| Hide Full Servers | 隐藏已满服务器 | 隱藏人數已滿的伺服器 |  |
| Hide Password Protected | 隐藏有密码的服务器 | 隱藏密碼保護 |  |
| Disable Respawn | 禁用重生 | 關閉重生設定 |  |
| Number of Rounds | 回合数 | 回合數 |  |
| Round Time | 回合时间 | 回合時間 |  |
| Time between Rounds | 回合间隔 | 回合間隔時間 |  |
| Mission Ready Time | 任务准备时间 | 任務準備時間 |  |
| Max Players | 最大玩家数 | 人數上限 |  |
| Show Teammate Names | 显示队友名称 | 顯示隊友名稱 |  |
| Show Enemy Names | 显示敌人名称 | 顯示敵人名稱 |  |
| Quick Round Reset | 快速回合重置 | 快速回合重置 |  |
| Allow Voting | 允许投票 | 允許投票 |  |
| Enable Stat Tracking | 启用统计追踪 | 開啟統計追蹤 |  |
| Friendly Fire | 友军伤害 | 友方攻擊 |  |
| Arrests Only (disable damage) | 仅限逮捕（禁用伤害） | 僅限逮捕模式(關閉傷害) | 服务器设置。 |
| Enable Team Specific Weapons | 启用队伍专属武器 | 開啟隊伍特殊武器 | 服务器设置。 |
| Enable COOP Leaders | 启用合作模式队长 | 開啟合作模式領隊 | 服务器设置。 |
| Additional Respawn Time | 额外重生时间 | 額外的重生時間 | 服务器设置。 |
| Arrest Time Deduction | 逮捕时间扣减 | 逮捕扣除時間 | Smash And Grab 服务器设置。 |
| Time before round begins | 回合开始倒计时 | 回合開始的剩餘時間 |  |
| Time before next round | 下一回合倒计时 | 到下一回合的剩餘時間 |  |
| Version | 版本 | 版本 |  |
| Mod | 模组 | MOD | 游戏模组。 |
| Map | 地图 | 地圖 |  |
| Level | 关卡 | 關卡 | 在 `Level: %2 Mode: %1` 中比 `等级` 更准确。 |
| Mode | 模式 | 模式 |  |
| Author | 作者 | 作者 |  |
| Recommended Players | 建议玩家数 | 建議玩家數 |  |
| Easy | 简单 | 簡易 |  |
| Normal | 普通 | 標準 |  |
| Hard | 困难 | 困難 |  |
| Elite | 精英 | 精英 |  |
| Low | 低 | 低 |  |
| Medium | 中 | 中 |  |
| High | 高 | 高 |  |
| Very High | 非常高 | 非常高 |  |
| None | 无 | 無 |  |
| Any | 任意 | 任何 |  |
| Default | 默认 | 預設 |  |
| CD Key | CD 密钥 | CD序號 |  |
| GameSpy | GameSpy | GameSpy |  |
| Stat-tracking | 统计追踪 | 統計追蹤 |  |
| Profile | 个人资料 | 資料檔 / 個人資料 |  |

## 流程与评分

| 英文 | 简体中文 | 繁体中文 | 备注 |
|---|---|---|---|
| Complete Mission | 完成任务 | 完成任務 |  |
| Score of A required to advance | 需要 A 分才能过关 | 需要獲得A分，才能進階 |  |
| Required score: A | 所需分数：A | 所需分數：A |  |
| Suspects arrested | 已逮捕嫌犯 | 逮捕嫌犯 |  |
| Suspects incapacitated | 嫌犯丧失行动能力 | 嫌犯無法行動 |  |
| Suspects neutralized | 已制伏嫌犯 | 嫌犯已死亡 |  |
| No suspects neutralized | 未制伏嫌犯 | 沒有嫌犯死亡 |  |
| No civilians injured | 无平民受伤 | 沒有市民受傷 |  |
| No officers down | 无警员倒下 | 沒有警官倒地 |  |
| Player uninjured | 玩家未受伤 | 玩家沒有受傷 |  |
| All weapons secured | 已收缴所有武器 | 收繳所有武器 |  |
| All evidence secured | 已收集所有证据 | 收繳所有證據 |  |
| Unauthorized use of deadly force | 未经授权使用致命武力 | 未經許可使用致命武力 |  |
| Unauthorized use of force | 未经授权使用武力 | 未經許可使用武力 |  |
| Failed to report a downed officer | 未报告倒下的警员 | 沒有回報倒地的警官 |  |
| Failed to prevent destruction of evidence | 未阻止证据被销毁 | 阻止證據被摧毀失敗 |  |
| Failed to apprehend fleeing suspect | 未逮捕逃跑的嫌犯 | 逮捕逃跑的嫌犯失敗 |  |
| Rank | 名次 | 排名 | 多人统计提示；不同于评级。 |
| Arrests | 逮捕数 | 逮捕數 | 多人统计提示。 |
| Times Arrested | 被逮捕次数 | 被逮捕數 | 多人统计提示。 |
| Kills | 击杀数 | 殺人數 | 多人统计提示；作动词译为 `击杀`。 |
| Deaths | 死亡数 | 死亡數 | 多人统计提示。 |

## 警衔与评级

| 英文 | 简体中文 | 繁体中文 | 备注 |
|---|---|---|---|
| Recruit | 新人 | 新進警員 |  |
| Non-sworn Officer | 文职人员 | 未宣誓的警官 |  |
| Reserve Officer | 预备警员 | 預備警官 |  |
| Patrol Officer | 巡逻警员 | 巡邏警官 |  |
| Sergeant | 警长 | 警佐 |  |
| Lieutenant | 警督 | 副隊長 |  |
| Captain | 警司 | 隊長 |  |
| Inspector | 警监 | 督察 |  |
| Chief Inspector | 总警监 | 總督察 |  |
| Washout | 失败者 | 淘汰者 | 低分评级。 |
| Vigilante | 私刑者 | 義務警員 | 违规/低分评级。 |
| Menace | 危害者 | 搗蛋者 | 违规/低分评级。 |
| Cheater | 作弊者 | 作弊者 | 违规/低分评级。 |

## 简报与任务文本

| 英文 | 简体中文 | 繁体中文 | 备注 |
|---|---|---|---|
| Dispatch | 调度中心 | 派遣中心 / 派遣員 |  |
| Code 2 | 二级响应 | 代號2 | 响应状态代码 |
| Code 3 | 三级响应 | 3號代碼 / 代號3 | 同上 |
| Code 996A | 996A 警情 | 代號996A | 炸弹警情代码。 |
| Emergency services | 紧急服务部门 | 緊急服務 |  |
| Forensic team | 法医团队 | 法醫小組 |  |
| CNT | CNT | CNT | Crisis Negotiation Team，危机谈判小组。 |
| Negotiator | 谈判员 | 談判專家 |  |
| TCC | TCC | TCC | Tactical Command Center，战术指挥中心。 |
| HUD building | 公共住宅楼 | 國宅 | 美国公共住房。 |
| DA | 地方检察官 | 地方檢察官 | District Attorney。 |
| OCCB | OCCB | OCCB | Organized Crime Control Bureau，有组织犯罪控制局。 |
| Vice | 风化组 | 風化組 | 警方部门语境。 |
| Handler | 联络人 | 聯絡人 | 卧底/线人联络语境。 |
| Sierra One | S1 | 山脈一號 | 狙击手/观察点呼号。 |
| Sierra Two | S2 | 山脈二號 | 狙击手/观察点呼号。 |
| Visual | 目视 | 位置 | 狙击手/观察点无线电语境，如 `Lost visual` 译作 `失去目视`。 |
| Entry team | 突入小队 | 突入小隊 |  |
| Tactical entry | 战术突入 | 戰術作戰 | 任务时间线和无线电语境。 |
| Go tactical | 采取战术行动 | 採取戰術行動 |  |
| Containment perimeter / Perimeter | 封锁线 | 封鎖線 / 周邊 |  |
| High ground | 制高点 | 制高點 / 狙擊手 |  |
| Cover / Coverage | 监视 | 掩護 | 制高点（狙击手）支援语境。 |
| Arrest warrant | 逮捕令 | 逮捕令 |  |
| Search warrant | 搜查令 | 搜索令 |  |
| Warrant | 令状 | 逮捕行動 / 令狀 | 无前缀时用中性译法。 |
| Shots fired | 发生枪击 | 傳出槍聲 | 调度/时间线语境。 |
| Ransom | 赎金 | 贖金 |  |
| Demand | 要求 | 要求 | 谈判语境。 |
| Deadline | 期限 | 期限 | 谈判语境。 |
| Negotiations | 谈判 | 協商 |  |
| Surround and call out | 包围并喊话 | 包圍並呼籲投案 |  |
| Hostage exchanged | 交换人质 | 交換人質 | 时间线语境。 |
| Wounded victim | 受伤人员 | 受傷人員 | 简报语境。 |
| Accurate count | 确切人数 | 確切人數 |  |
| Precise numbers are unknown | 具体人数不详 | 確切人數不明 |  |
| Side A, Level B | 第 A 面第 B 层 | B樓的第A面 |  |
| Sex | 性别 | 性別 | 人物资料字段，写作 `性别：男/女`。 |
| Descent | 族裔 | 血統 | 人物资料字段，写作 `族裔：欧洲人/亚洲人/西班牙人`。 |
| Hair | 头发 | 髮色 | 人物资料字段。 |
| Eyes | 眼睛 | 眼睛 | 人物资料字段。 |
| DOB | 出生日期 | 生日 | 日期写作 `1999 年 1 月 1 日`。 |
| Height | 身高 | 身高 | 英制身高写作 `1 英尺 1 英寸`。 |
| Weight | 体重 | 體重 | 人物资料字段，数值后加 `磅`。 |
| Age | 年龄 | 年齡 | 人物资料字段，数值后加 `岁`。 |

## 专名、地点与外观

| 英文 | 简体中文 | 繁体中文 | 备注 |
|---|---|---|---|
| Steven Reynolds | 史蒂文·雷诺兹 | 史蒂芬‧雷諾斯 |  |
| Reynolds | 雷诺兹 | 雷諾斯 | 队员姓氏。 |
| Anthony Girard | 安东尼·吉拉德 | 安東尼‧吉羅德 |  |
| Girard | 吉拉德 | 吉羅德 | 队员姓氏。 |
| Zachary Fields | 扎卡里·菲尔兹 | 札克瑞‧費爾斯 |  |
| Fields | 菲尔兹 | 費爾斯 | 队员姓氏。 |
| Allen Jackson | 艾伦·杰克逊 | 艾倫‧傑克森 |  |
| Jackson | 杰克逊 | 傑克森 | 队员姓氏。 |
| Hanson | 汉森 | 漢森 | 训练关警员姓氏。 |
| Wilson | 威尔逊 | 威爾遜 | 训练关学员姓氏。 |
| Jeremy Walsh | 杰里米·沃尔什 | 傑洛米‧瓦爾斯 |  |
| Detective Walsh | 沃尔什警探 | 瓦爾斯警探 | 职衔称呼。 |
| Louie Baccus | 路易·巴克斯 | 路易‧貝克斯 |  |
| Allen Kruse | 艾伦·克鲁斯 | 艾倫‧克魯斯 |  |
| Simon Gowan / Simon Grover | 西蒙·高恩 | 賽門‧高文 | 英文源拼写不一。 |
| Collins | 柯林斯 | 柯林斯 |  |
| Lieutenant Bonds | 邦兹警督 | 邦德副隊長 | 职衔称呼。 |
| Sonny Bonds | 桑尼·邦兹 | Sonny Bonds |  |
| Jean Trouffant | 让·特鲁方 | 吉恩‧崔佛特 |  |
| Theodore Sturgeon / Theodore Sterling | 西奥多·斯特金 | 西奧多‧史特金 | 英文源拼写不一。 |
| James Betincourt / James Bettencourt | 詹姆斯·贝廷库尔 | 詹姆斯‧貝田庫特 | 英文源拼写不一。 |
| Kevin Halskey | 凯文·哈尔斯基 | 凱文‧哈斯基 |  |
| Charles Betincourt | 查尔斯·贝廷库尔 | 查爾斯‧貝田庫特 |  |
| Lawrence Adams | 劳伦斯·亚当斯 | 羅倫斯‧亞當斯 |  |
| Hadeon Koshka | 哈迪恩·科什卡 | 哈迪恩‧柯斯卡 |  |
| Clark Jennings | 克拉克·詹宁斯 | 克拉克‧傑寧斯 |  |
| Detective Jennings | 詹宁斯警探 | 傑寧斯警探 | 职衔称呼。 |
| Hyun-Jun Park | 朴贤俊 | 朴鉉濬 |  |
| Andrew Taronne | 安德鲁·塔隆 | 安得魯‧泰羅尼 |  |
| Taronnians | 塔隆人 | 泰羅尼安人 | 安德鲁·塔隆追随者的自称。 |
| Warren Rooney | 沃伦·鲁尼 | 華倫‧魯尼 |  |
| Gary Altman | 加里·奥特曼 | 蓋瑞‧奧特曼 |  |
| Alice Jenkins | 爱丽丝·詹金斯 | 愛麗絲‧詹肯斯 |  |
| Willis Fischer / Willis Fillinger | 威利斯·菲舍尔 | 威利斯‧費其爾 | 英文源拼写不一。 |
| Heidi Rosenstein | 海蒂·罗森斯坦 | 海蒂‧羅森史帝恩 |  |
| Kim Dong Yin | 金东寅 | 金東寅 |  |
| Lawrence Fairfax | 劳伦斯·费尔法克斯 | 羅倫斯‧費爾法斯 |  |
| Melinda Kline | 梅琳达·克莱恩 | 茉琳達‧克萊恩 |  |
| Gladys Fairfax | 格拉迪斯·费尔法克斯 | 葛萊蒂絲‧費爾法斯 |  |
| Angela Karey | 安吉拉·凯里 | 安琪拉‧凱瑞 |  |
| Rachel Polson | 蕾切尔·波尔森 | 瑞秋‧波森 |  |
| Emmet Duran | 埃米特·杜兰 | 艾米特‧杜恩 |  |
| Alex Jimenez | 亚历克斯·希门尼斯 | 亞力士‧傑米尼茲 |  |
| Carl Sheary | 卡尔·希里 | 卡爾‧雪瑞 |  |
| Detective Sheary | 希里警探 | 雪瑞警探 | 职衔称呼。 |
| Lian Niu | 牛连 | 連牛 | 台湾人名；按英文名在前、姓在后的顺序还原。 |
| Kiril Stetchkov | 基里尔·斯捷奇科夫 | 可瑞‧斯代奇柯夫 |  |
| Todor Stetchkov | 托多尔·斯捷奇科夫 | 吉夫‧斯代奇柯夫 |  |
| Judge Rainer | 雷纳法官 | 雷德法官 | 职衔称呼。 |
| Anton Georgiev | 安东·格奥尔基耶夫 | 安敦‧喬治亞 |  |
| Officer Wilkins | 威尔金斯警员 | 威爾金斯警官 | 职衔称呼。 |
| Wilkins | 威尔金斯 | 威爾金斯 |  |
| Rita Winston | 丽塔·温斯顿 | 麗達‧溫士頓 |  |
| Andrew Norman | 安德鲁·诺曼 | 安德魯‧諾曼 |  |
| Lionel Macarthur | 莱昂内尔·麦克阿瑟 | 賴恩內爾‧麥克阿瑟 |  |
| Javier Arias | 哈维尔·阿里亚斯 | 傑佛‧艾爾 |  |
| Oscar Bogard | 奥斯卡·博加德 | 奧斯卡‧巴格達 |  |
| Tertiary Exports Limited | 第三出口有限公司 | 第三級出口有限公司 | 公司名。 |
| Citizens Against Satanic Music | 反撒旦音乐公民 | 反撒旦音樂市民聯盟 | 组织名。 |
| CASM | CASM | CASM | 组织缩写，保留。 |
| Devil's Playthings | 魔鬼的玩物 | 惡魔玩具 | 乐队名。 |
| Die For The Devil | 为魔鬼而死 | 為惡魔而死 | 专辑名。 |
| Food Wall Restaurant | 食墙餐厅 | 食牆餐廳 |  |
| Fairfax Residence | 费尔法克斯住宅 | 費爾法斯的住所 |  |
| Qwik Fuel Convenience Store | 快克燃料便利店 | 魁客加油站便利商店 |  |
| A-Bomb Nightclub | 原子弹夜总会 | 原子彈夜總會 |  |
| Victory Imports Auto Center | 胜利进口汽车中心 | 勝利進口汽車維修中心 |  |
| Red Library Offices | 红色图书馆办公室 | 紅色圖書館辦公室 |  |
| Northside Vending and Amusements | 北区售货与游戏厅 | 北方銷售與娛樂有限公司 |  |
| Northside Vending | 北区售货 | 北方銷售與娛樂有限公司 | 短名。 |
| Westfield | 韦斯特菲尔德 | 威斯特弗 | 地名音译。 |
| DuPlessis Wholesale Diamond Center | 杜普莱西斯钻石批发中心 | 杜波理斯鑽石中心 |  |
| Children of Taronne Tenement | 塔隆之子公寓 | 泰羅尼之子公寓 |  |
| St. Michael's Medical Center | 圣迈克尔医疗中心 | 聖麥可醫療中心 | `St.` 为 Saint。 |
| The Wolcott Projects | 沃尔科特住宅项目 | 沃考特國宅 | `Projects` 为公共住宅区语境。 |
| Old Granite Hotel | 老花岗岩酒店 | 老花崗岩旅館 |  |
| Mt. Threshold Research Center | 门槛山研究中心 | 特瑞斯霍山研究中心 | `Mt.` 为 Mount。 |
| FunTime Amusements | 欢乐时光游戏厅 | 歡樂時光遊樂場 |  |
| Sisters of Mercy Hostel | 慈悲修女会旅舍 | 瑪西姊妹旅館 |  |
| Our Sisters of Mercy Halfway House | 慈悲修女会中途之家 | 我們的瑪西姊妹中途之家 |  |
| Sellers Street Auditorium | 塞勒斯街礼堂 | 銷售員街的劇院 |  |
| Department of Agriculture | 农业部 | 農業科 |  |
| Drug Lab | 毒品实验室 | 毒品工廠 |  |
| Fresnal St. Station | 弗雷斯纳尔街站 | 佛瑞斯納街車站 | `St.` 为 Street。 |
| Stetchkov Warehouse | 斯捷奇科夫仓库 | 斯代奇柯夫工廠 |  |
| Harrington Rd. | 哈林顿路 | 哈閏頓路 | `Rd.` 为 Road。 |
| Tovanen St. | 托瓦宁街 | 托溫街 | `St.` 为 Street。 |
| Geddy Avenue | 盖迪大道 | 格迪大道 |  |
| Sellers St | 塞勒斯街 | 銷售員街 | `St` 为 Street。 |
| Newbury St. | 纽伯里街 | 紐堡街 | `St.` 为 Street。 |
| Gower Street | 高尔街 | 古爾街 |  |
| Front Door / Front Entrance | 前门 | 前門 | 突入点。 |
| Back Door / Rear Entrance | 后门 | 後門 / 背面入口 | 突入点。 |
| Rear Alley | 后巷 | 巷道背面 | 突入点。 |
| Main Entrance | 正门 | 主要入口 | 突入点，具体入口门时使用。 |
| Side Entrance | 侧门 | 側門 | 突入点。 |
| Service Entrance | 服务入口 | 貨物搬運專用入口 / 送貨入口 | 突入点。 |
| Main Lobby | 主大厅 | 主要大廳 |  |
| Side Dock Entrance | 侧装卸区入口 | 碼頭旁入口 | 突入点。 |
| Fresnal Street Entrance | 弗雷斯纳尔街入口 | 佛瑞斯納街入口 | 突入点。 |
| Maxwell Street Entrance | 麦克斯韦街入口 | 麥斯威爾街入口 | 突入点。 |
| Rear Loading Dock | 后侧装卸区 | 後方貨運碼頭 | 突入点。 |
| Delivery Entrance | 送货入口 | 送貨入口 | 突入点。 |
| Stairwell | 楼梯间 | 樓梯井 |  |
| Fire Escape Door | 消防通道门 | 火災逃生門 |  |
| Roof Access Door | 屋顶通道门 | 屋頂入口 |  |
| Parking Area | 停车区 | 停車場 |  |
| Loading Zone | 装卸区 | 裝卸區 |  |
| Foyer | 门厅 | 大廳 / 前廳 |  |
| Default skin | 默认皮肤 | 預設制服 |  |
| GIGN | GIGN | 憲兵特勤隊 |  |
| Taiwan | 台湾 | 台灣 |  |
| Urban camouflage | 城市迷彩 | 都市迷彩 |  |
| Woodland camouflage | 林地迷彩 | 叢林迷彩 |  |
