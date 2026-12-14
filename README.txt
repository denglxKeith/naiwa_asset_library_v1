奶蛙生态素材库 v1
整理日期：2026-11-13
最近补充于 2026-11-19

一、当前内容
本版含 2,865 条素材文件索引，其中 2,154 个媒体和模型文件已保存，约 480.2 MiB。
已保存 2,052 个图片、动图和视频文件（含单独收录的动画 PNG）、2 个静态模型文件和 100 个音频文件。主档案保留 1,971 个文件，附录收录透明角色图、静态 3D 模型、四视图、连续动作及声音。
表情包栏目收录 2,058 张静图和 486 段动图，均有预览，1,923 项保存原文件。「愁眉苦脸」主题精选了 18 个奶蛙表情，其中 3 个为动图。
动作分解已收录奶蛋 8 组、奶鼠 9 组、幼年奶蛙 8 组。奶蛋与奶鼠共拆出 334 张参考帧，包含经典造型与透明桌宠动画。幼年奶蛙使用 TarelX/Milk-Frog 的 64 张透明 PNG。
另有 711 条来源索引。只保存预览的表情包也可从详情打开上游原图或原动图。
数量按文件记录计算，不表示独立原创作品数。序列帧与原视频、GLB与BLEND可能是同一作品的不同表达；work_group与source_file_role保留这种关系。

二、开始使用
解压完整文件夹，双击 index.html。默认显示已保存素材，可按角色、实际外形、变体和媒介筛选。
详情页提供本地原文件、来源页面、远程原文件、引用ID和单项JSON。
独立 naiwa_catalog.html 内嵌缩略图和短音频，可以离线搜索、试听；完整图片、动图、视频和模型原件存放在完整ZIP中。
打开“表情包”可按角色、表情主题和静图或动图筛选。选“愁眉苦脸”可查看奶蛙垂头、瘪嘴和皱眉的表情，打开详情可播放已保存的原动图。
打开“音效”，点击音频名称即可播放，也可以在各分类内搜索“嘎嘎滴辣夏”“安迪”等台词。播放器可暂停，重新点击同一名称可从头试听。暂无本地文件的条目在“来源线索”中。
打开“动作分解”，先选奶蛋、奶鼠或奶蛙，再选动作。可按原时序播放，也可用“上一帧”“下一帧”、进度条或缩略图定位。奶蛋与奶鼠的“保存当前帧”下载无损 WebP，“查看源动图”打开原 GIF/APNG 的详情。幼年奶蛙可打开单张 PNG 对应的详情。
“音效 → 动作拟音”可按角色、类别搜索、离线试听和下载 WAV。点“建议配音位置”可跳到对应动作帧。在“动作分解”里勾选“同步音效”并播放，可以听到音效贴在画面上的效果。
“音效 → 来源音频”收录本次补录的 22 个文件。大于 1 MiB 的音轨由完整素材包中的本地文件播放，移动目录时请将 assets/ 和 index.html 一起保留。

三、文件说明
index.html                  离线可筛选目录
manifest.json               全部索引、来源总表、统计与字段说明
assets.jsonl                每行一条素材记录，便于Agent或检索系统读取
assets/                     按来源角色系列整理的原文件
appendix/                   多角度模型、桌宠动作样本与音频，以及对应来源说明
previews/                   浏览缩略图、视频取样帧和逐帧查看使用的 WebP
provenance/                 上游清单快照、权利说明及本次检索记录
video_references.json       原作者视频线索，部分只收录链接
audio_catalog.json          已保存音频与待核对版本的独立索引
README_audio.txt            动作拟音用法、来源及原声版本说明
shot_reference_example.json 一个使用现有素材ID的分镜参考记录
reference_overview.jpg      代表素材预览
SHA256SUMS                  本包文件校验值
tools/rebuild_catalog.py    从 manifest.json 更新目录内嵌数据、JSONL、音频索引、来源总表和校验值
tools/export_pages.py       将网页与预览媒体导出到空目录，供 GitHub Pages 发布

补录时先在 manifest.json 添加记录和对应的素材、预览文件。运行 python tools/rebuild_catalog.py 同步索引，或加 --check 检查派生文件是否一致。
运行 python tools/export_pages.py <空目录> 生成公开网页。

四、分类原则
保留经典奶蛙、奶蛋、奶鼠，也保留物种、体型、色彩、材质、服装、人脸融合、跨界与场景二创。
例如 dot-naiwa-1678 同时记为“来源系列：奶鼠”“实际外形：马形”“变体：生肖系列/物种变形”。
原始角色归属与画面外形是两条信息，不因角色变成马、蛇、长肢形就删去。
豆奶中的人脸融合、毛绒睡帽奶蛋、像素桌宠、同人3D重建都有独立标签。
多源完全相同的文件按SHA-256合并并保留别名/来源；相似构图、不同裁切、换装和动作仍保留。

五、用于AI关键帧与视频的建议
1. 先选本镜头使用的角色版本：经典奶鼠、马形奶鼠或其他变体。
2. 从同一版本挑1—3张角色外形参考，必要时补侧面或背面；避免无意混用彼此不同的脸型、手脚和材质。
3. 用GIF/视频确定动作起点、峰值和收尾；将动作与背景参考分开记录。
4. 场景图用于构图、道具、光照和角色关系；小主体或强字幕图更适合作为梗图、构图线索。
5. 每个镜头记录素材ID、角色归属、实际外形、动作参考、场景参考。需要搞怪变形时明确写出变形前后的版本。
6. 先固定关键帧，再据动作参考生成片段；对照参考检查绿眼圈、嘴型、肚皮、四肢、耳朵与尾巴是否符合本次选定版本。
这些是本项目的制作组织建议，不是对某个生成模型效果的保证。
在“动作分解”中可从同一序列选取开场姿势、动作变化和收尾帧。manifest.json 的 motion_sequences 保留素材 ID、逐帧停留毫秒数、重复帧和循环起点。GIF/APNG 的 frame_index 从 0 开始，对应原动图帧号。拆出的 WebP 在 previews/motion/，统计时仍以原动图为一条素材。

六、声音素材
本版含 100 个可离线试听音频文件，另有 10 条来源与版本线索。
动作拟音共 56 段 48 kHz、16 位单声道 WAV，覆盖 25 组动作。其中最近补录的 48 段包含 39 段本库合成拟音与 9 段 CC0 来源选段，可用于转身、布面脚步、摸头、翻页、碰杯、泡泡破裂及吞咽。
音效的 motion_cues 按序列 ID 和从 0 开始的播放步号标记配音位置。标为 preview: false 的位置在页面显示为“备选”，供单独试听或剪辑选用。
嘎jio se：保存奶蛙桌宠 gajiaosei.mp3 短版，以及对应“花蝶扇”的原游戏语音对照。
嘎嘎滴辣夏（嘎嘎滴辣虾、噶噶滴辣虾）：保存奶蛙桌宠短版，以及对应“放马过来”的原游戏语音对照。
欧拉：最接近“ほら／吼啦、がんばって”家族，保存“来啊，加油”原语音、ganbadie 桌宠短版与 SNK 官方异版本对照；没有用户音频样本，具体录音仍未确认。安迪单列，不改名成欧拉。
东南苦行山＋植物大战僵尸已收录橡皮糖还可以《屋顶上的东南山》及各场景合集的 9 个分 P。宋千企nb的抖音音频帖目前保留链接，两个平台的录音关系待核对。
来源音频还收录殷正洋原唱、《奶爱》DJ 版原帖音轨、奶蛙语音模组的 6 段独立语音和 4 段正式发行试听，详见 README_audio.txt。
补充了不同长度笑声、开始爬行提示音、动画音轨，以及原游戏语音对照。并非每条游戏台词都已确认是奶蛙热门用法。
音频文件已核对格式、时长、SHA-256；尚未逐耳听辨。文件名与文字证据支持语音家族，不等于确认每个抖音变速/降调/混剪版本。目录中的波形由实际文件生成。

七、核验与限制
主档案保留的下载文件已逐个比对上游SHA-256，补充下载文件亦已记录并校验哈希。保存的图片已做解码与尺寸核对，视频/音频读取了实际媒体参数。
视觉审核状态写在每个素材的 visual_review 中。接触图检查仅代表缩略图层面，不代表GIF所有帧或视频全片都已观看。
透明标记表示取样帧包含透明像素；不代表边缘已达到专业合成质量。LynnShaw动作帧存在白底/边缘残留。
gyz6666模型是同人静态重建版，实测GLB无骨骼、无动画；适合角度与构图参考，角色动画仍需后续绑定。
部分分类标签通过源标题与描述匹配生成；“待分类”条目保留来源、尚未作为首批原文件下载。
本次未核实到可以直接推荐的奶蛙/奶蛋/奶鼠专用LoRA；模型平台搜索线索见 provenance/research_repos.json。

八、出处与许可
完整出处保存在 source_urls 与 sources.json。来源网站/仓库、上传者与原创作者分开理解；聚合站“原始来源”有时仍是另一层聚合站。
公开可下载、仓库代码开源与素材可商用/可训练是不同状态。多数媒体未核实明确素材许可，按 unknown 保留；不能把代码MIT延伸到图片和角色。
gyz6666模型与渲染图明确仅限学习、练习及非商业用途，具体条款与原件一同保留。
未删除水印、未重绘角色，原文件字节保持不变。缩略图仅用于本目录浏览并明确放在previews中。

九、主要来源

fisher-byte/NaiwaHub
https://github.com/fisher-byte/NaiwaHub
本次索引主入口；保存源文件哈希、媒体属性及逐项来源。来源记录不自动等同原创作者。
许可记录：无统一媒体许可，逐项保留许可状态

Nailong-Studio/NaiWa-Wallpaper
https://github.com/Nailong-Studio/NaiWa-Wallpaper
大规模结构化收集入口、姿势立绘、短视频与关键帧；可追溯上游。 已通过GitHub API树及下载assets.json核查387记录/15类别；样本与sidecar来源追踪。 它将旧名奶龙统一规范为奶蛙，需目视验型；该库自身的授权归纳有推断，仍要保留原始许可。
许可记录：代码MIT；素材逐项看同名TXT。manifest中124项标MIT，263项仅写见同名.txt；本次不将整个聚合库当作IP已清权。

lin-alg/NaiLoong（奶-hub）
https://github.com/lin-alg/NaiLoong
比名称暗示更接近奶蛙生态，其他奶科有大量搞怪变体；来源固定到贡献者commit。 已下载全部8份分类JSON，当前共271记录：奶蛙213、奶蛋7、奶校徽22、其他29。官网搜索缓存229是旧快照。 
许可记录：README：代码MIT；引用图片商业使用需征原作者同意；仓库自带图片可随意使用但须注明来源。两类不能混为一谈。

gyz6666/naiwa-static-model
https://github.com/gyz6666/naiwa-static-model
镜头、视角、体型、遮挡的可编辑参考模型。 已下载模型和四视图，哈希与仓库manifest相符；解析GLB：5 meshes、0 skins、0 animations；四视图900×900。目视是奶蛙同人重建。 无骨骼和动画，不能当成现成动作模型；非经典原图的唯一标准。
许可记录：LICENSE.md仅供学习、练习、非商业；不授予角色/IP权利；viewer MIT不覆盖模型。

LynnShaw/naiwa-pet
https://github.com/LynnShaw/naiwa-pet
经典动作时间线与关键帧参考。 API确认438帧；manifest 720×960/30fps。已下载14.6秒H264+AAC原片，首/中/末帧目视：静立、抱头大笑、笑倒。 虽有alpha，白底和边缘残留明显；不是完美抠图。
许可记录：检查README和根目录未见明确素材再利用许可；待核权。

ChanglinY/naiwa
https://github.com/ChanglinY/naiwa
更丰富的动作分解候选。 实查assets/共1679 PNG/71739175字节，crawl/蹲伏/大笑/拖动/转身/坐压/起身等；两个样本已目视确为奶蛙。 README中“素材为空”过时，与当前树不符；不要仅凭README排除。部分帧有背景，不全是透明。
许可记录：未见明确素材再利用许可。

sandytruant/codex-pet-naiwa
https://github.com/sandytruant/codex-pet-naiwa
像素化动画生态变体。 README明确1536×2288、8×11、每格192×208；捧腹、托腮、爬行等。 不宜作为经典3D奶蛙的形体标准。
许可记录：README明确代码和宠物素材以MIT发布；角色基础IP权利另查。

Maple498/nai-wa-codex-pet
https://github.com/Maple498/nai-wa-codex-pet
有单独美术许可的状态动画。 README明确9类动作与16注视方向、192×208单格、透明无背景。 
许可记录：代码MIT；spritesheet.webp及assets中本项目制作像素/预览CC BY 4.0。

TarelX/Milk-Frog
https://github.com/TarelX/Milk-Frog
已从修订 8aee23b074ca1ab203dc60b0ab1146f53289cf03 归档 8 组日常动作。64 张原 PNG 均为 512×512，经过解码、透明度和 Git 对象哈希核验。上游说明为生成图像，原时间线随附于 appendix/TarelX__Milk-Frog/。
Ti 在 NOTICE.md 中将其项目的动画连续帧按 MIT License 提供。许可和署名原文随附，角色相关权利按实际用途核对。

JoeyJia02/naishu-pet
https://github.com/JoeyJia02/naishu-pet
从修订 ca0781a62728e58d5ac12f077f50ec96d681293d 收录向左迈步、待机到起跳再落地、16 方向注视三份透明 APNG，并核对单帧像素与时序。
发布仓库未列明素材许可，权利状态记录为待核实。

liaosongjie/Codex-Voice-Input
https://github.com/liaosongjie/Codex-Voice-Input
待机/大笑/倾听/躺平循环的来源；Wallpaper已聚合部分，注意重复。 已直接下载assets/pet/ASSET-NOTICE.md；作者自述源视频/动作/笑声原创，PNG与sounds/laugh.wav按MIT。 
许可记录：明确资产级MIT声明，著作/来源是作者自述。

woainiunai/milk-frog-desktoppet
https://github.com/woainiunai/milk-frog-desktoppet
表情分层、键鼠手势、装扮的制作参考。 API确认frames_no_face、eyes、pupil、mouth、accessory分层文件。 
许可记录：根MIT，未见资产特别条款；不应把这一点等同原IP授权。

chromoany/naiwa-icons
https://github.com/chromoany/naiwa-icons
多道具/多品牌/统一粘土风的生态作品。 已直接下载README与LICENSE全文；final-icons-1024/，包括chatgpt.png、github.png等。 RGB圆角底，不是透明角色立绘。
许可记录：CC BY-NC-SA 4.0；包含品牌元素的图标还需分别处理品牌权利。

busgm666-cloud/naidan-slingshot
https://github.com/busgm666-cloud/naidan-slingshot
毛绒奶蛋、颜色/技能/道具的变体生态。 API和样本确认naidan_idle/back/blink/turn与8色技能变体；目视基础是毛绒睡帽抱枕蛋。 很多立绘来自Wallpaper上游，勿重复计数；不是经典无帽奶蛋。
许可记录：已读NOTICE：代码MIT，assets/*.png与第三方笑声音频明确排除MIT，作者仅非商业同人使用。

yugh6/Naiwa
https://github.com/yugh6/Naiwa
原梗形象与笑声来源线索。 README说明原视频79–500帧以30fps播放，非生成式重画；仓库含素材.nwp、预览PNG/MP4。 只作来源/待授权索引；本次未运行exe或取.nwp。
许可记录：版权声明要求分享署名；短视频公开发布须先联系作者，未经许可勿用于自媒体公域传播。

Marshall-Jimmy/naiwa-universe
https://github.com/Marshall-Jimmy/naiwa-universe
作品创意和场景类别参考。 README说明主图在public/images，svg仅回退；音频可能缺省，需要人确认直链。 不能把README的文化起源故事当作权威考据；有网络素材混合来源。
许可记录：README非商业学习娱乐，引用图/音频权利归各自权利人；未见标准开放素材许可。

NaiwaHub 奶蛙系列
https://naiwahub.com/zh/series/nai-wa
主形象、表情、动作、艺术二创；主agent负责完整建库；核对：opened_page
许可记录：单项权利多为尚未核实；保留详情页与GitHub记录

湖南奶蛙大学 奶家图鉴
https://xn--6kr28k0gz4eq33b1t7a.com/naijia/
奶蛙/奶蛋/奶鼠及10个生态角色透明参考；核对：opened_page_and_downloaded_13_originals
许可记录：未发现明确开放许可或原创作者；网页可公开访问

湖南奶蛙大学 表情包
https://xn--6kr28k0gz4eq33b1t7a.com/stickers/
日常动作、侧脸、肌肉变体、换装；标题和直链已提取；核对：opened_page_html_list_extracted;5_downloaded;3_visually_reviewed
许可记录：未找到明确开放许可

Milkyfrog.vip 奶蛙表情包
https://milkyfrog.vip/emoji-packs
动作和聊天反应补充；暂未批量下载；核对：opened_page;direct_http_403
许可记录：站内文章限个人聊天，公开发布/商业使用需确认授权

Milkyfrog.vip 奶蛙头像
https://milkyfrog.vip/avatars
表情、装扮、面部参考；核对：opened_page
许可记录：未发现开放许可；站内条款需核对

Milkyfrog.vip 奶蛙壁纸
https://milkyfrog.vip/wallpapers
场景构图/风格参考；核对：opened_page
许可记录：未发现开放许可；站内条款需核对

Milkyfrog.vip 三张GIF资料页
https://milkyfrog.vip/articles/milk-frog-images
捧手听讲882×1024、微笑300×376、跳起237×300；核对：opened_page;link_resolved;binary_not_downloaded
许可记录：文章称可个人聊天，公开发布/商业用途先确认授权

Milkyfrog.com 设计师与作品页
https://milkyfrog.com/author
视觉识别/3D建模过程/潜在授权联系；核对：opened_page
许可记录：页脚保留所有权利，并提供应用/游戏使用形象的授权合作入口

念因 奶娃街舞
https://nailong-dance.pages.dev/
动作、涂装、舞台参考；未来可向作者核对3D和动画来源；核对：opened_page;not_played
许可记录：页面欢迎制作二创视频，要求发布@念因；未发现3D模型/音乐单独许可

Neta/yizhizhi 奶蛙博物馆
https://neta.art/app/milk-frog-museum
名画构图、场景、风格分支；应与流行原始图分开记录；核对：opened_landing_page;museum_embed_403
许可记录：未找到单项开放素材许可

Neta 奶蛙头像与壁纸工作流
https://neta.art/explore/work/zh/milk-frog-avatar-wallpaper
成套变体、透明参考、可研究角色一致性流程；核对：opened_page_and_resolved_image_links
许可记录：允许页面预览/下载的描述不等于商业许可；需核对站点与单项权利

皮蛋表情包 奶蛙抽象动作GIF合集
https://pdan.com.cn/13500.html
动作节奏/失败喜剧参考；核对：opened_page
许可记录：本站部分来源网络，版权归原作者；原作者未核实

memecub 奶蛙公路奔跑GIF
https://memecub.com/zh/meme/0e7uuu3i1ply-ai-gif
元数据/动作标签/来源追溯；核对：opened_page_and_resolved_original_gif_link
许可记录：Web collected；版权归原作者

B站 AI影视奶蛙名画制作教程
https://www.bilibili.com/video/BV1pbME6yEtV
由教程索引派大星AI视觉、掂cc、泽央；参考图生视频流程；核对：search_result_excerpt;direct_open_412
许可记录：未核实；含AI生成内容

派大星Ai视觉 奶蛙名画视频
https://www.douyin.com/video/7659235265252273146
名画和奶蛙融合的视频/关键帧方向；核对：search_result_excerpt;direct_page_no_readable_content
许可记录：未发现开放许可

TRAE社区 奶小蛙四形态分身桌宠
https://forum.trae.cn/t/topic/326596
四形态角色、透明序列帧和manifest组织经验；核对：search_result_excerpt;direct_open_timeout
许可记录：未核实

Diyeego/naiwa-pet
https://github.com/Diyeego/naiwa-pet
安迪｜奶蛙桌宠语音候选；Diyeego 短音频版
许可记录：仓库 README 明确“仅用于学习交流，请勿用于商业用途”。未确认音频原始制作者或原始授权；公开仓库可下载不等于音频开放许可。

DevourerM/dsh-naiwa-theme
https://github.com/DevourerM/dsh-naiwa-theme
奶蛙完成提示大笑；DevourerM 插件 3.631 秒版
许可记录：ASSETS_NOTICE 明确：音效剪辑自网络视频；MIT 只适用于原创插件代码，不重新许可角色或第三方音视频。非商业同人项目。

奶蛋
https://makerworld.com/en/models/3427205-milk-egg
已读取所列页面元数据；本子任务未下载原文件、未逐帧视觉审查
许可记录：聚合页列Standard Digital File License，原站未成功访问，需核对

奶龙 奶鼠版
https://3dgo.app/models/makerworld/2821710
已读取所列页面元数据；本子任务未下载原文件、未逐帧视觉审查
许可记录：聚合页Standard Digital File License，非开放许可确认
