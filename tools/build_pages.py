import sys, html
root = sys.argv[1]

ARROW = '<svg viewBox="0 0 14 14" aria-hidden="true"><path d="M1 7h11M8 3l4 4-4 4" fill="none" stroke="currentColor" stroke-width="1.4"/></svg>'
TARGET = '''<svg class="target" viewBox="0 0 64 64" aria-hidden="true"><g fill="none" stroke="#51BAC1" stroke-width="1"><rect x="8" y="8" width="48" height="48"/><rect x="20" y="20" width="24" height="24"/><path d="M32 2v14M32 48v14M2 32h14M48 32h14"/></g><rect x="28" y="28" width="8" height="8" fill="#F6CDB4"/></svg>'''

T = {
'en': dict(
  lang='en', p='', other='zh/', otherlabel='中文', otherhreflang='zh-Hans',
  title='Jade Aerospace | Satellites, ground stations and AI for Earth observation',
  desc='Jade Aerospace (Hong Kong) has delivered 10 satellite analysis pilots on partner constellations and is building that work into AgriEasy, a GeoAI platform. Sister company Alya Space holds six licensed ground station sites in Brazil and a 216-satellite ITU filing.',
  ogdesc='10 satellite analysis pilots delivered from Hong Kong on partner constellations, now being automated into AgriEasy. Sister company Alya Space holds 6 licensed Brazilian ground station sites and a 216-satellite ITU filing.',
  ogtitle='Jade Aerospace · From orbit to the field.', ogurl='https://jadeaerospace.com/',
  skip='Skip to content', themeLabel='Switch light / dark', menuLabel='Toggle navigation menu',
  nav=[('#overview','Overview'),('#orbit','Constellation'),('#ground','Ground stations'),('#field','AgriEasy'),('demo/','Demo'),('#proof','Work'),('#team','Team')],
  contact='Contact',
  rail=[('overview','Overview'),('orbit','Orbit'),('ground','Ground'),('calibration','Calibration'),('field','Field'),('proof','Proof'),('timeline','Timeline'),('team','Team'),('contact','Contact')],
  railLabel='Sections',
  sceneL='Jade Aerospace · Hong Kong', sceneR='Optical scene · irrigated farmland',
  h1='From orbit<br>to the field.',
  lede='Jade Aerospace (Hong Kong) has delivered 10 satellite analysis pilots for farms, forests and mines on partner constellations, and is now automating that work into AgriEasy. Sister company Alya Space holds the 216-satellite ITU filing and six licensed S/X-band ground station sites in Brazil. First launch is targeted for 2028.',
  cta_demo='Explore AgriEasy demo', cta_video='Watch 1-min intro', cta_contact='Contact us',
  vid_h='One minute with the founders',
  vid_p='Co-founders Aila Raquel and Rhea Lau walk through how AgriEasy pairs partner satellite imagery with GeoAI for financial institutions and smallholders, backed by 10 delivered pilots and Alya Space’s Brazilian ground station licences.',
  vid_aria='Jade Aerospace 1-minute founder overview video with Aila Raquel and Rhea Lau',
  vid_play='Play · 01:02',
  vid_cap=('Founder overview · 01:02','Aila Raquel &amp; Rhea Lau · Hong Kong &amp; Brazil'),
  vid_chapters=[('00:00',0,'Founders','Aila Raquel (CEO) and Rhea Lau (CTO, GeoAI)'),
                ('00:15',15.4,'AgriEasy','Optical and SAR radar GeoAI, bank reports and free farmer voice alerts'),
                ('00:28',28.4,'Pilots','Brazilian Air Force Amazonia 4.0 winner and 10 pilots in coffee, carbon and mining'),
                ('00:40',39.6,'Infrastructure','6 licensed Brazilian ground sites and 216-satellite constellation filing (Alya Space)')],
  vid_note='Subtitled in English · 1 min 02 s',
  collar=[('10','pilots delivered on partner constellations',''),('6','licensed Brazilian S/X ground sites (Alya Space)',''),('216','satellites in ITU-filed design (Alya Space)',''),('2028','first satellite launch target','plan')],
  orbit_h='A constellation of optical and radar satellites',
  orbit_p='Optical satellites show field detail and crop health. Radar satellites image at night and through cloud, so the rainy season stops being a blind spot. Sister entities Alya Space (Brazil) and Alya Nanosatellites (Paris) hold the 216-satellite design and ITU filing. Until launch, Jade Aerospace works with data from partner constellations.',
  orbit_cap=('Illustration','Constellation concept'),
  spec=[('Constellation','<span class="num">216</span> satellites in <span class="num">24</span> orbital planes',''),
        ('Each plane','<span class="num">7</span> optical + <span class="num">2</span> SAR radar satellites',''),
        ('Optical','<span class="num">0.5 m</span> panchromatic + near-infrared',''),
        ('Radar','Through cloud, day and night',''),
        ('Deployment','Two phases, Alya-1 and Alya-2, <span class="num">108</span> satellites each',''),
        ('ITU filing','Network ALYASPC, filed by Alya Space via ANATEL','Filed'),
        ('Frequency licence','ANATEL (held by Alya Space Brasil)','Granted'),
        ('First launch','<span class="num">2028</span>','Target')],
  ground_h='A landing point in South America',
  ground_p='Sister entity Alya Space holds six licensed S/X-band ground station sites across Brazil. The first, in Tucano, Bahia, has its master plan and building design done, and the Bahia state government supports a control centre in the state technology park.',
  ground_cap=('Design render','Tucano ground station, Bahia'),
  bands=[('S band','Telemetry, tracking and command'),('X band','Image and payload downlink'),('6 sites','Licensed to Alya Space across Brazil'),('Tucano, Bahia','Master plan and building design complete')],
  strip=[('gs-front.jpg','Design render','Station building'),('gs-control.jpg','Design render','Control room'),('orbit-salvador.jpg','From orbit','Coastal city')],
  calib_h='A calibration field under clear skies',
  calib_p=['The calibration field sits at the Tucano site in Brazil’s semi-arid northeast, where there are few clouds all year and many usable satellite passes.',
           'Reflectance targets on the ground calibrate optical sensors; corner reflectors calibrate radar. The field serves our own satellites and can offer calibration to other operators.'],
  field_h='From image to answer',
  field_p='Jade Aerospace is building AgriEasy in Hong Kong on data from partner optical and radar constellations, so it does not have to wait for our own launch. GeoAI models turn satellite imagery and weather data into audit-ready compliance reports for banks, insurers and exporters (priced per hectare) and free voice or text alerts for smallholders.',
  channels=[('WeChat','China'),('WhatsApp','Brazil'),('SMS','anywhere')],
  # AgriEasy architecture schematic (left of the field section)
  arch_head=('AgriEasy GeoAI','Hong Kong · Partner feeds'),
  arch_steps=[('01','Partner satellite &amp; weather feeds','Wide-area optical, cloud-penetrating SAR radar and 0.5 m tasking on flagged events.','Used in pilots',''),
              ('02','Jade Aerospace GeoAI engine','Deterministic L1/L2 calibration paired with segmentation, NDVI, water-stress, deforestation and tree-count models.','In build','plan')],
  arch_out=[('Institutions · Per hectare','Compliance &amp; risk reports','EUDR deforestation checks, crop claim verification and carbon MRV for banks, insurers and exporters.'),
            ('Farmers · Free','Field alerts straight to the phone','Voice and text crop alerts sent over WhatsApp (Brazil), WeChat (China) and SMS.')],
  arch_foot='<b class="num">10</b> pilots delivered', arch_link='Open interactive sample',
  arch_cap=('Architecture','AgriEasy GeoAI · satellite to field'),
  index=[('Agriculture','Emergence, field boundaries, crop health (NDVI), soil moisture, yield and harvest timing'),
         ('Forests and carbon','Tree counts, forest cover and health, EUDR deforestation checks, carbon monitoring'),
         ('Mining and geology','Ongoing mine monitoring, ground subsidence, geohazards before and after'),
         ('Disasters','Wildfire detection and source analysis, loss checks for insurance'),
         ('Oceans','Ship detection, coastline change, aquaculture rafts, red and green tides'),
         ('Cities and assets','Construction progress, oil storage estimates, airport activity, 3D city models')],
  proof_h='10 pilot projects delivered',
  proof_p='Each pilot ran the full workflow on partner optical and radar constellations: tasking, analysis, report writing and delivery. Jade Aerospace in Hong Kong is now automating that workflow into AgriEasy v1.',
  cases=[('orbit-pivots.jpg','Satellite optical scene of irrigated agricultural parcels','Coffee plantation','Compared images from four years ago with today to show no forest was cleared. The report meets the EU Deforestation Regulation and can go to lenders.'),
         ('farmland.jpg','Satellite optical scene of native forest canopy and rural farmland','Carbon credits','Counted and tracked native trees replanted by a low-income farming community. The report became the verification document carbon credit buyers accept.'),
         ('mine.jpg','Aerial monitoring scene of a mining site','Mine monitoring','Monthly monitoring of a large mining site in Brazil, with data from several satellite operators, delivered on schedule.')],
  cases_note='Client names stay private under NDA. Images are representative.',
  pilot_k=('Sector','Data','Deliverable'),
  pilot_v=[('Export compliance','Optical, four years apart','EUDR deforestation report'),('Carbon markets','Optical, tree-by-tree counts','Verification report for credit buyers'),('Mining, Brazil','Optical from several operators','Monthly monitoring reports')],
  calib_svg=('Optical reflectance targets','SAR corner reflectors','Satellite pass','Schematic · not to scale'),
  stages=('Orbit → ground','Ground → calibration','Calibration → field'),
  sheet=[('orbit-pivots.jpg','Scene A','Centre pivots'),('orbit-dam.jpg','Scene B','Dam and reservoir'),('orbit-dunes.jpg','Scene C','Dunes and lagoon'),('orbit-fields.jpg','Scene D','Field mosaic')],
  tl_h='Seven years of groundwork',
  tl=[('2019','Alya Space founded in Brazil','Wins the Brazilian Air Force Amazonia 4.0 challenge','Done',''),
      ('2020','Two years with the Brazilian Air Force','Residency at IEAv / DCTA to validate the satellite architecture','Done',''),
      ('2022','Paper at IAC Paris','International Astronautical Congress','Done',''),
      ('2023–24','Constellation designed and filed','Jianguo Chai and Ruoyu Li join; Alya Nanosatellites opens in Paris; 216-satellite ITU filing and 6 Brazilian RF grants via ANATEL; G20 Space speaker','Done',''),
      ('2025','Jade Aerospace founded in Hong Kong','Incorporated in August 2025; selected for the Microsoft × HKSTP Co-Ideation programme','Done',''),
      ('2026','10 pilot projects delivered','Coffee EUDR, native-tree carbon, land and mining pilots in Brazil and Africa; Rhea Lau joins Jade Aerospace in Hong Kong; live demos at InnoCarnival 2026 and AI Congress HK','Done','now'),
      ('2027','AgriEasy v1 &amp; first paying institutional customer','Automated optical and radar GeoAI platform with WhatsApp and WeChat alerts; first bank, insurer or exporter paying per hectare','Planned','plan'),
      ('2027','Partners for satellites, ground stations and calibration','Build the first satellites and the Tucano ground station with partners','Planned','plan'),
      ('2028','First satellite launch','Target for the first satellites of the Alya Space constellation','Target','plan')],
  team_h='The team',
  team_p='Aila Raquel and Rhea Lau lead Jade Aerospace in Hong Kong, automating the AgriEasy GeoAI platform. Together with Jianguo Chai and Ruoyu Li, the group has delivered 10 satellite pilots across Brazil and Africa since 2023.',
  team=[('aila','Aila Raquel','Founder &amp; CEO','Founder of Jade Aerospace (Hong Kong), Alya Space (Brazil) and Alya Nanosatellites (Paris). Designed the 216-satellite constellation, led the ITU filing and six Brazilian RF grants, and won the Brazilian Air Force Amazonia 4.0 challenge.'),
        ('rhea','Rhea Lau','Co-Founder &amp; CTO, GeoAI','Leads the AgriEasy GeoAI platform in Hong Kong. Granted US machine learning patent from SLB; former APAC GeoAI lead at Fugro and engineer at Arup. MSc from ETH Zurich (joint programme) and BSc from Imperial College London.'),
        ('chai','Jianguo Chai','Head of Satellite &amp; Ground Systems','Led ground station construction and testing for more than 20 satellite projects, including Nigeria, Venezuela, Pakistan and Algeria. MSc in Space Science from the International Space University.'),
        ('li','Ruoyu Li','COO, Remote Sensing &amp; Data Ops','Remote sensing engineer leading multi-source optical, SAR and UAV data processing across all 10 delivered pilots since 2023. MSc in Applied GIS from the National University of Singapore.')],
  hk_alt='Jade at the HKSTP space exhibit, InnoCarnival 2026, Hong Kong', hk_cap=('Hong Kong','InnoCarnival 2026 space zone'),
  crew=[('event-1.jpg','Team at a space industry event'),('event-2.jpg','Team at the Alya Space stand'),('event-3.jpg','Group photo with partners')],
  marks=['Microsoft × HKSTP Co-Ideation','Brazilian Air Force IEAv / DCTA','Amazonia 4.0 challenge winner','Bahia state government','IAC Paris 2022','G20 Space 2024'],
  c_h='Build the chain with us',
  c_p='We are talking to satellite makers and launch providers, ground station and calibration partners, satellite data suppliers, and banks, insurers and agribusiness who want answers from orbit.',
  copy='Copy email', f_name='Name', f_email='Email', f_org='Organisation', f_msg='Message', f_send='Send message',
  foot='© 2026 Jade Aerospace Limited 玉航天有限公司 · Hong Kong',
  fonts='family=Geist+Mono:wght@400;500&family=Manrope:wght@400;500;600&family=Space+Grotesk:wght@400;500&display=swap',
),
'zh': dict(
  lang='zh-Hans', p='../', other='../', otherlabel='EN', otherhreflang='en',
  title='玉航天 Jade Aerospace | 卫星星座、地面站与 AI 遥感分析',
  desc='玉航天（香港）已依托合作卫星星座交付 10 个卫星分析试点，正把这套流程做成农易（AgriEasy）GeoAI 平台。姊妹公司 Alya Space 在巴西持有 6 个已获许可的地面站站址和 216 颗卫星的 ITU 申报。',
  ogdesc='立足香港，已依托合作卫星星座交付 10 个卫星分析试点，正自动化为农易平台；姊妹公司 Alya Space 持有巴西 6 个地面站站址与 216 颗卫星 ITU 申报。',
  ogtitle='玉航天 Jade Aerospace · 从轨道到田间。', ogurl='https://jadeaerospace.com/zh/',
  skip='跳到正文', themeLabel='切换浅色 / 深色', menuLabel='打开或关闭导航菜单',
  nav=[('#overview','简介'),('#orbit','卫星星座'),('#ground','地面站'),('#field','农易'),('../demo/','演示'),('#proof','项目'),('#team','团队')],
  contact='联系我们',
  rail=[('overview','简介'),('orbit','轨道'),('ground','地面站'),('calibration','定标场'),('field','田间'),('proof','项目'),('timeline','历程'),('team','团队'),('contact','联系')],
  railLabel='页面导航',
  sceneL='玉航天 · 香港', sceneR='光学影像 · 灌溉农田',
  h1='从轨道<br>到田间。',
  lede='玉航天（香港）已依托合作卫星星座，为农业、林业和矿业交付 10 个卫星分析试点，目前正把这套流程自动化为农易（AgriEasy）GeoAI 平台。姊妹公司 Alya Space 持有 216 颗卫星的 ITU 申报，以及巴西 6 个已获许可的 S/X 频段地面站站址。首批卫星计划于 2028 年发射。',
  cta_demo='查看农易交互演示', cta_video='观看 1 分钟简介', cta_contact='联系我们',
  vid_h='一分钟了解玉航天',
  vid_p='联合创始人 Aila Raquel 与 Rhea Lau 介绍农易（AgriEasy）如何把合作卫星影像与 GeoAI 结合，服务银行、保险机构与中小农户，以及团队已交付的 10 个试点与姊妹公司在巴西的地面站许可。',
  vid_aria='玉航天创始人一分钟介绍视频（Aila Raquel 与 Rhea Lau）',
  vid_play='播放 · 01:02',
  vid_cap=('创始人简介 · 01:02','Aila Raquel &amp; Rhea Lau · 香港与巴西'),
  vid_chapters=[('00:00',0,'创始人','Aila Raquel（CEO）与 Rhea Lau（联合创始人兼 GeoAI CTO）'),
                ('00:15',15.4,'农易平台','光学与雷达 GeoAI、银行合规报告与农户免费语音提醒'),
                ('00:28',28.4,'项目进展','巴西空军 Amazonia 4.0 冠军，已交付 10 个咖啡、碳汇与矿业试点'),
                ('00:40',39.6,'基础设施','Alya Space 巴西 6 个地面站许可与 216 颗卫星星座规划')],
  vid_note='配英文字幕 · 1 分 02 秒',
  collar=[('10','个试点已交付（合作卫星星座）',''),('6','个巴西已获许可 S/X 频段站址（Alya Space）',''),('216','颗卫星完成 ITU 申报设计（Alya Space）',''),('2028','首次卫星发射目标','plan')],
  orbit_h='光学与雷达卫星组成的星座',
  orbit_p='光学卫星看清地块细节和作物长势；雷达卫星昼夜成像、穿透云层，雨季也不再是盲区。216 颗卫星设计与 ITU 申报由姊妹公司 Alya Space（巴西）与 Alya Nanosatellites（巴黎）持有。自有卫星发射之前，玉航天使用合作星座的数据开展工作。',
  orbit_cap=('示意图','星座概念'),
  spec=[('星座','<span class="num">216</span> 颗卫星，<span class="num">24</span> 个轨道面',''),
        ('每个轨道面','<span class="num">7</span> 颗光学 + <span class="num">2</span> 颗 SAR 雷达卫星',''),
        ('光学','<span class="num">0.5 米</span>全色 + 近红外',''),
        ('雷达','穿透云层，昼夜成像',''),
        ('部署','分两期：Alya-1 与 Alya-2，各 <span class="num">108</span> 颗',''),
        ('ITU 申报','网络代号 ALYASPC，由 Alya Space 经巴西 ANATEL 提交','已提交'),
        ('频率许可','ANATEL（由 Alya Space Brasil 持有）','已获批'),
        ('首次发射','<span class="num">2028</span> 年','目标')],
  ground_h='南美的数据落脚点',
  ground_p='姊妹公司 Alya Space 在巴西持有 6 个已获许可的 S/X 频段地面站站址。首站位于巴伊亚州图卡诺，已完成总体规划和建筑方案；巴伊亚州政府支持在州科技园设立控制中心。',
  ground_cap=('设计效果图','图卡诺地面站，巴伊亚州'),
  bands=[('S 频段','测控（TT&amp;C）'),('X 频段','影像与载荷数据下传'),('6 个站址','Alya Space 在巴西已获许可'),('图卡诺','总体规划与建筑方案已完成')],
  strip=[('gs-front.jpg','设计效果图','站房'),('gs-control.jpg','设计效果图','控制室'),('orbit-salvador.jpg','卫星视角','沿海城市')],
  calib_h='晴空下的定标场',
  calib_p=['定标场位于巴西东北部半干旱区的图卡诺站址，全年云量少，可安排的过境观测次数多。',
           '光学传感器用地面反射靶标定标，SAR 雷达用角反射器定标。定标场服务我们自己的卫星，也可以为其他运营商提供定标服务。'],
  field_h='从影像到结论',
  field_p='玉航天正在香港研发农易（AgriEasy），使用合作光学与雷达卫星星座的数据，不必等自有卫星发射。GeoAI 模型把卫星影像和气象数据变成可审计的合规报告，按面积提供给银行、保险公司和出口商，同时向中小农户免费推送语音和文字作物提示。',
  channels=[('微信','中国'),('WhatsApp','巴西'),('短信','通用')],
  # 农易系统流程示意（田间部分左侧）
  arch_head=('农易 GeoAI · 系统流程','香港 · 合作卫星星座'),
  arch_steps=[('01','合作卫星与气象数据源','大范围光学筛查、穿云 SAR 雷达监测，并在异常地块按需调用 0.5 米商业光学影像。','试点在用',''),
              ('02','玉航天 GeoAI 引擎','确定性 L1/L2 辐射与雷达定标，结合地块分割、NDVI、水分胁迫、毁林核查与树木计数模型。','研发中','plan')],
  arch_out=[('机构客户 · 按面积付费','合规与风控报告','面向银行、保险公司与出口商的 EUDR 毁林核查、农险理赔核验与碳汇 MRV 报告。'),
            ('中小农户 · 免费使用','手机直达的田间提醒','通过微信（中国）、WhatsApp（巴西）与短信直达农户的语音与文字提示。')],
  arch_foot='已交付 <b class="num">10</b> 个试点', arch_link='打开交互演示',
  arch_cap=('系统架构','农易 GeoAI · 从卫星到田间'),
  index=[('农业','出苗率、种植边界、长势（NDVI）、土壤湿度、产量与成熟期'),
         ('林业与碳汇','树木计数、森林覆盖与健康、EUDR 毁林核查、碳汇监测'),
         ('矿业与地质','矿区持续监测、地面沉降、地质灾害前后对比'),
         ('灾害','山火识别与火源分析、保险灾后损失核查'),
         ('海洋','船只检测、海岸线变化、养殖浮筏、赤潮绿潮'),
         ('城市与资产','施工进度、原油储量估算、机场动态、城市三维重建')],
  proof_h='10 个试点项目已交付',
  proof_p='每个试点都在合作光学与雷达卫星星座上走完了完整流程：数据采集、分析、编写报告与交付。香港玉航天目前正把这套流程自动化为农易 v1 平台。',
  cases=[('orbit-pivots.jpg','灌溉农田卫星光学影像','咖啡种植园','对比 4 年前与当前影像，证明没有毁林。报告符合欧盟毁林法规（EUDR），也可提交给贷款方。'),
         ('farmland.jpg','原生林冠与乡村农地卫星光学影像','碳信用','对低收入农业社区补种的原生树进行卫星计数与监测，报告成为碳信用买家认可的核查文件。'),
         ('mine.jpg','矿区航拍监测影像','矿区监测','为巴西一个大型矿区按月持续监测，协调多家卫星运营商的数据，按时交付。')],
  cases_note='客户名称受保密协议约束，不予公开。图片仅作示意。',
  pilot_k=('行业','数据','交付'),
  pilot_v=[('出口合规','光学影像，相隔四年','EUDR 毁林核查报告'),('碳市场','光学影像，逐棵计数','供碳信用买家使用的核查报告'),('矿业，巴西','多家运营商的光学数据','每月监测报告')],
  calib_svg=('光学反射靶标','SAR 角反射器','卫星过境','示意图 · 非按比例'),
  stages=('轨道 → 地面站','地面站 → 定标场','定标场 → 田间'),
  sheet=[('orbit-pivots.jpg','影像 A','中心支轴喷灌'),('orbit-dam.jpg','影像 B','水坝与水库'),('orbit-dunes.jpg','影像 C','沙丘与潟湖'),('orbit-fields.jpg','影像 D','农田拼块')],
  tl_h='七年的前期积累',
  tl=[('2019','Alya Space 在巴西成立','获巴西空军 Amazonia 4.0 挑战赛冠军','已完成',''),
      ('2020','与巴西空军合作两年','在 IEAv / DCTA 驻所验证卫星方案','已完成',''),
      ('2022','巴黎国际宇航大会发表论文','International Astronautical Congress (IAC)','已完成',''),
      ('2023–24','星座完成设计并申报','Jianguo Chai、Ruoyu Li 加入；Alya Nanosatellites 在巴黎成立；经 ANATEL 完成 216 颗卫星 ITU 申报与 6 项巴西频谱许可；G20 航天会议演讲','已完成',''),
      ('2025','玉航天在香港成立','2025 年 8 月在香港注册；入选 Microsoft × HKSTP 共创计划','已完成',''),
      ('2026','10 个试点项目交付','巴西与非洲的咖啡 EUDR、原生树碳汇、土地与矿业试点；Rhea Lau 加入香港玉航天；在 InnoCarnival 2026 与 AI Congress HK 进行现场演示','已完成','now'),
      ('2027','农易 v1 与首个机构付费客户','上线光学与雷达自动化 GeoAI 平台及微信、WhatsApp 提醒；签约首个按面积付费的银行、保险或出口机构客户','计划中','plan'),
      ('2027','卫星、地面站与定标场合作','与合作伙伴推进首批卫星研制和图卡诺地面站建设','计划中','plan'),
      ('2028','首次卫星发射','Alya Space 星座首批卫星发射目标','目标','plan')],
  team_h='团队',
  team_p='Aila Raquel 与 Rhea Lau 在香港共同领导玉航天，推进农易 GeoAI 平台自动化研发；连同 Jianguo Chai 与 Ruoyu Li，团队自 2023 年起已在巴西和非洲交付 10 个卫星项目。',
  team=[('aila','Aila Raquel','创始人兼 CEO','玉航天（香港）、Alya Space（巴西）与 Alya Nanosatellites（巴黎）创始人。主导 216 颗卫星星座设计、ITU 申报及巴西 6 项地面站频谱许可，曾获巴西空军 Amazonia 4.0 挑战赛冠军。'),
        ('rhea','Rhea Lau','联合创始人兼 CTO · GeoAI','在香港主导农易 GeoAI 平台研发。拥有斯伦贝谢（SLB）美国授权机器学习专利，曾任辉固（Fugro）亚太区 GeoAI 负责人，也曾在奥雅纳（Arup）担任工程师；苏黎世联邦理工学院（ETH Zurich）联合硕士、帝国理工学院学士。'),
        ('chai','Jianguo Chai','卫星与地面系统负责人','曾主持尼日利亚、委内瑞拉、巴基斯坦、阿尔及利亚等 20 多个卫星项目的地面站建设与测试，国际空间大学（ISU）空间科学硕士。'),
        ('li','Ruoyu Li','COO · 遥感与数据运营','遥感工程师，新加坡国立大学应用地理信息系统硕士；自 2023 年起负责全部 10 个已交付试点项目的多源光学、雷达与无人机数据处理。')],
  hk_alt='玉航天在 InnoCarnival 2026 香港太空展区', hk_cap=('香港','InnoCarnival 2026 太空展区'),
  crew=[('event-1.jpg','团队参加航天行业活动'),('event-2.jpg','团队在 Alya Space 展位'),('event-3.jpg','与合作伙伴合影')],
  marks=['Microsoft × HKSTP 共创计划','巴西空军 IEAv / DCTA','Amazonia 4.0 挑战赛冠军','巴伊亚州政府','2022 巴黎国际宇航大会','2024 G20 航天会议'],
  c_h='一起把这条链建起来',
  c_p='我们正在与卫星制造商和发射服务商、地面站与定标场伙伴、卫星数据供应商，以及希望从卫星数据中获得答案的银行、保险公司和农业企业洽谈合作。',
  copy='复制邮箱', f_name='姓名', f_email='邮箱', f_org='机构', f_msg='留言', f_send='发送',
  foot='© 2026 玉航天有限公司 Jade Aerospace Limited · 香港',
  fonts='family=Geist+Mono:wght@400;500&family=Manrope:wght@400;500;600&family=Noto+Sans+SC:wght@400;500&family=Space+Grotesk:wght@400;500&display=swap',
),
'zh-hant': dict(
  lang='zh-Hant', p='../', other='../', otherlabel='EN', otherhreflang='en',
  title='玉航天 Jade Aerospace | 衛星星座、地面站與 AI 遙感分析',
  desc='玉航天（香港）已依託合作衛星星座交付 10 個衛星分析試點，正將這套流程自動化為農易（AgriEasy）GeoAI 平台。姊妹公司 Alya Space 在巴西持有 6 個已獲許可的地面站站址及 216 顆衛星的 ITU 申報。',
  ogdesc='立足香港，已依託合作衛星星座交付 10 個衛星分析試點，正自動化為農易平台；姊妹公司 Alya Space 持有巴西 6 個地面站站址與 216 顆衛星 ITU 申報。',
  ogtitle='玉航天 Jade Aerospace · 從軌道到田間。', ogurl='https://jadeaerospace.com/zh-hant/',
  skip='跳至正文', themeLabel='切換淺色 / 深色', menuLabel='開啟或關閉導覽選單',
  nav=[('#overview','簡介'),('#orbit','衛星星座'),('#ground','地面站'),('#field','農易'),('../demo/','演示'),('#proof','項目'),('#team','團隊')],
  contact='聯絡我們',
  rail=[('overview','簡介'),('orbit','軌道'),('ground','地面站'),('calibration','定標場'),('field','田間'),('proof','項目'),('timeline','歷程'),('team','團隊'),('contact','聯絡')],
  railLabel='頁面導覽',
  sceneL='玉航天 · 香港', sceneR='光學影像 · 灌溉農田',
  h1='從軌道<br>到田間。',
  lede='玉航天（香港）已依託合作衛星星座，為農業、林業和礦業交付 10 個衛星分析試點，目前正把這套流程自動化為農易（AgriEasy）GeoAI 平台。姊妹公司 Alya Space 持有 216 顆衛星的 ITU 申報，以及巴西 6 個已獲許可的 S/X 頻段地面站站址。首批衛星計劃於 2028 年發射。',
  cta_demo='查看農易互動演示', cta_video='觀看 1 分鐘簡介', cta_contact='聯絡我們',
  vid_h='一分鐘了解玉航天',
  vid_p='聯合創辦人 Aila Raquel 與 Rhea Lau 介紹農易（AgriEasy）如何把合作衛星影像與 GeoAI 結合，服務銀行、保險機構與中小農戶，以及團隊已交付的 10 個試點與姊妹公司在巴西的地面站許可。',
  vid_aria='玉航天創辦人一分鐘介紹影片（Aila Raquel 與 Rhea Lau）',
  vid_play='播放 · 01:02',
  vid_cap=('創辦人簡介 · 01:02','Aila Raquel &amp; Rhea Lau · 香港與巴西'),
  vid_chapters=[('00:00',0,'創辦人','Aila Raquel（CEO）與 Rhea Lau（聯合創辦人兼 GeoAI CTO）'),
                ('00:15',15.4,'農易平台','光學與雷達 GeoAI、銀行合規報告與農戶免費語音提醒'),
                ('00:28',28.4,'項目進展','巴西空軍 Amazonia 4.0 冠軍，已交付 10 個咖啡、碳匯與礦業試點'),
                ('00:40',39.6,'基礎設施','Alya Space 巴西 6 個地面站許可與 216 顆衛星星座規劃')],
  vid_note='配英文字幕 · 1 分 02 秒',
  collar=[('10','個試點已交付（合作衛星星座）',''),('6','個巴西已獲許可 S/X 頻段站址（Alya Space）',''),('216','顆衛星完成 ITU 申報設計（Alya Space）',''),('2028','首次衛星發射目標','plan')],
  orbit_h='光學與雷達衛星組成的星座',
  orbit_p='光學衛星看清地塊細節和作物長勢；雷達衛星晝夜成像、穿透雲層，雨季也不再是盲區。216 顆衛星設計與 ITU 申報由姊妹公司 Alya Space（巴西）與 Alya Nanosatellites（巴黎）持有。自有衛星發射之前，玉航天使用合作星座的數據開展工作。',
  orbit_cap=('示意圖','星座概念'),
  spec=[('星座','<span class="num">216</span> 顆衛星，<span class="num">24</span> 個軌道面',''),
        ('每個軌道面','<span class="num">7</span> 顆光學 + <span class="num">2</span> 顆 SAR 雷達衛星',''),
        ('光學','<span class="num">0.5 米</span>全色 + 近紅外',''),
        ('雷達','穿透雲層，晝夜成像',''),
        ('部署','分兩期：Alya-1 與 Alya-2，各 <span class="num">108</span> 顆',''),
        ('ITU 申報','網絡代號 ALYASPC，由 Alya Space 經巴西 ANATEL 提交','已提交'),
        ('頻率許可','ANATEL（由 Alya Space Brasil 持有）','已獲批'),
        ('首次發射','<span class="num">2028</span> 年','目標')],
  ground_h='南美的數據落腳點',
  ground_p='姊妹公司 Alya Space 在巴西持有 6 個已獲許可的 S/X 頻段地面站站址。首站位於巴伊亞州圖卡諾，已完成總體規劃和建築方案；巴伊亞州政府支持在州科技園設立控制中心。',
  ground_cap=('設計效果圖','圖卡諾地面站，巴伊亞州'),
  bands=[('S 頻段','測控（TT&amp;C）'),('X 頻段','影像與載荷數據下傳'),('6 個站址','Alya Space 在巴西已獲許可'),('圖卡諾','總體規劃與建築方案已完成')],
  strip=[('gs-front.jpg','設計效果圖','站房'),('gs-control.jpg','設計效果圖','控制室'),('orbit-salvador.jpg','衛星視角','沿海城市')],
  calib_h='晴空下的定標場',
  calib_p=['定標場位於巴西東北部半乾旱區的圖卡諾站址，全年雲量少，可安排的過境觀測次數多。',
           '光學傳感器用地面反射靶標定標，SAR 雷達用角反射器定標。定標場服務我們自己的衛星，也可以為其他營運商提供定標服務。'],
  field_h='從影像到結論',
  field_p='玉航天正在香港研發農易（AgriEasy），使用合作光學與雷達衛星星座的數據，不必等自有衛星發射。GeoAI 模型把衛星影像和氣象數據變成可審計的合規報告，按面積提供給銀行、保險公司和出口商，同時向中小農戶免費推送語音和文字作物提示。',
  channels=[('微信','中國內地'),('WhatsApp','巴西'),('短訊','通用')],
  arch_head=('農易 GeoAI · 系統流程','香港 · 合作衛星星座'),
  arch_steps=[('01','合作衛星與氣象數據源','大範圍光學篩查、穿雲 SAR 雷達監測，並在異常地塊按需調用 0.5 米商業光學影像。','試點在用',''),
              ('02','玉航天 GeoAI 引擎','確定性 L1/L2 輻射與雷達定標，結合地塊分割、NDVI、水分脅迫、毀林核查與樹木計數模型。','研發中','plan')],
  arch_out=[('機構客戶 · 按面積付費','合規與風控報告','面向銀行、保險公司與出口商的 EUDR 毀林核查、農險理賠核驗與碳匯 MRV 報告。'),
            ('中小農戶 · 免費使用','手機直達的田間提醒','透過微信（中國內地）、WhatsApp（巴西）與短訊直達農戶的語音與文字提示。')],
  arch_foot='已交付 <b class="num">10</b> 個試點', arch_link='打開互動演示',
  arch_cap=('系統架構','農易 GeoAI · 從衛星到田間'),
  index=[('農業','出苗率、種植邊界、長勢（NDVI）、土壤濕度、產量與成熟期'),
         ('林業與碳匯','樹木計數、森林覆蓋與健康、EUDR 毀林核查、碳匯監測'),
         ('礦業與地質','礦區持續監測、地面沉降、地質災害前後對比'),
         ('災害','山火識別與火源分析、保險災後損失核查'),
         ('海洋','船隻檢測、海岸線變化、養殖浮筏、赤潮綠潮'),
         ('城市與資產','施工進度、原油儲量估算、機場動態、城市三維重建')],
  proof_h='10 個試點項目已交付',
  proof_p='每個試點都在合作光學與雷達衛星星座上走完了完整流程：數據採集、分析、編寫報告與交付。香港玉航天目前正把這套流程自動化為農易 v1 平台。',
  cases=[('orbit-pivots.jpg','灌溉農田衛星光學影像','咖啡種植園','對比 4 年前與當前影像，證明沒有毀林。報告符合歐盟毀林法規（EUDR），也可提交給貸款方。'),
         ('farmland.jpg','原生林冠與鄉村農地衛星光學影像','碳信用','對低收入農業社區補種的原生樹進行衛星計數與監測，報告成為碳信用買家認可的核查文件。'),
         ('mine.jpg','礦區航拍監測影像','礦區監測','為巴西一個大型礦區按月持續監測，協調多家衛星營運商的數據，按時交付。')],
  cases_note='客戶名稱受保密協議約束，不予公開。圖片僅作示意。',
  pilot_k=('行業','數據','交付'),
  pilot_v=[('出口合規','光學影像，相隔四年','EUDR 毀林核查報告'),('碳市場','光學影像，逐棵計數','供碳信用買家使用的核查報告'),('礦業，巴西','多家營運商的光學數據','每月監測報告')],
  calib_svg=('光學反射靶標','SAR 角反射器','衛星過境','示意圖 · 非按比例'),
  stages=('軌道 → 地面站','地面站 → 定標場','定標場 → 田間'),
  sheet=[('orbit-pivots.jpg','影像 A','中心支軸噴灌'),('orbit-dam.jpg','影像 B','水壩與水庫'),('orbit-dunes.jpg','影像 C','沙丘與潟湖'),('orbit-fields.jpg','影像 D','農田拼塊')],
  tl_h='七年的前期積累',
  tl=[('2019','Alya Space 在巴西成立','獲巴西空軍 Amazonia 4.0 挑戰賽冠軍','已完成',''),
      ('2020','與巴西空軍合作兩年','在 IEAv / DCTA 駐所驗證衛星方案','已完成',''),
      ('2022','巴黎國際宇航大會發表論文','International Astronautical Congress (IAC)','已完成',''),
      ('2023–24','星座完成設計並申報','Jianguo Chai、Ruoyu Li 加入；Alya Nanosatellites 在巴黎成立；經 ANATEL 完成 216 顆衛星 ITU 申報與 6 項巴西頻譜許可；G20 航天會議演講','已完成',''),
      ('2025','玉航天在香港成立','2025 年 8 月在香港註冊；入選 Microsoft × HKSTP 共創計劃','已完成',''),
      ('2026','10 個試點項目交付','巴西與非洲的咖啡 EUDR、原生樹碳匯、土地與礦業試點；Rhea Lau 加入香港玉航天；在 InnoCarnival 2026 與 AI Congress HK 進行現場演示','已完成','now'),
      ('2027','農易 v1 與首個機構付費客戶','上線光學與雷達自動化 GeoAI 平台及微信、WhatsApp 提醒；簽約首個按面積付費的銀行、保險或出口機構客戶','計劃中','plan'),
      ('2027','衛星、地面站與定標場合作','與合作夥伴推進首批衛星研製和圖卡諾地面站建設','計劃中','plan'),
      ('2028','首次衛星發射','Alya Space 星座首批衛星發射目標','目標','plan')],
  team_h='團隊',
  team_p='Aila Raquel 與 Rhea Lau 在香港共同領導玉航天，推進農易 GeoAI 平台自動化研發；連同 Jianguo Chai 與 Ruoyu Li，團隊自 2023 年起已在巴西和非洲交付 10 個衛星項目。',
  team=[('aila','Aila Raquel','創辦人兼 CEO','玉航天（香港）、Alya Space（巴西）與 Alya Nanosatellites（巴黎）創辦人。主導 216 顆衛星星座設計、ITU 申報及巴西 6 項地面站頻譜許可，曾獲巴西空軍 Amazonia 4.0 挑戰賽冠軍。'),
        ('rhea','Rhea Lau','聯合創辦人兼 CTO · GeoAI','在香港主導農易 GeoAI 平台研發。擁有斯倫貝謝（SLB）美國授權機器學習專利，曾任輝固（Fugro）亞太區 GeoAI 負責人，亦曾在奧雅納（Arup）擔任工程師；蘇黎世聯邦理工學院（ETH Zurich）聯合碩士、帝國理工學院學士。'),
        ('chai','Jianguo Chai','衛星與地面系統負責人','曾主持尼日利亞、委內瑞拉、巴基斯坦、阿爾及利亞等 20 多個衛星項目的地面站建設與測試，國際空間大學（ISU）空間科學碩士。'),
        ('li','Ruoyu Li','COO · 遙感與數據營運','遙感工程師，新加坡國立大學應用地理資訊系統碩士；自 2023 年起負責全部 10 個已交付試點項目的多源光學、雷達與無人機數據處理。')],
  hk_alt='玉航天在 InnoCarnival 2026 香港太空展區', hk_cap=('香港','InnoCarnival 2026 太空展區'),
  crew=[('event-1.jpg','團隊參加航天行業活動'),('event-2.jpg','團隊在 Alya Space 展位'),('event-3.jpg','與合作夥伴合影')],
  marks=['Microsoft × HKSTP 共創計劃','巴西空軍 IEAv / DCTA','Amazonia 4.0 挑戰賽冠軍','巴伊亞州政府','2022 巴黎國際宇航大會','2024 G20 航天會議'],
  c_h='一起把這條鏈建起來',
  c_p='我們正在與衛星製造商和發射服務商、地面站與定標場夥伴、衛星數據供應商，以及希望從衛星數據中獲得答案的銀行、保險公司和農業企業洽談合作。',
  copy='複製電郵', f_name='姓名', f_email='電郵', f_org='機構', f_msg='留言', f_send='傳送',
  foot='© 2026 玉航天有限公司 Jade Aerospace Limited · 香港',
  fonts='family=Geist+Mono:wght@400;500&family=Manrope:wght@400;500;600&family=Noto+Sans+TC:wght@400;500&family=Space+Grotesk:wght@400;500&display=swap',
)}

def page(L):
    d=T[L]; p=d['p']; A=p+'assets/'
    nav=''.join(f'<a href="{h}">{t}</a>' for h,t in d['nav'])
    tl_lab={'en':'Timeline','zh':'历程','zh-hant':'歷程'}[L]
    mob_nav=''.join(f'<a href="{h}" data-drawer-link>{t}</a>' for h,t in d['nav']+[( '#timeline', tl_lab )])
    rail=''.join(f'<li><a href="#{i}">{t}</a></li>' for i,t in d['rail'])
    collar=''.join(f'<div class="{c}"><b>{n}</b><span>{t}</span></div>' for n,t,c in d['collar'])
    def tag(s):
        if not s: return ''
        cls=' plan' if s in ('Target','目标','目標') else ''
        return f'<span class="tag{cls}">{s}</span>'
    lang_items=[('en', p or './', 'EN', 'en'), ('zh', p+'zh/', '简', 'zh-Hans'), ('zh-hant', p+'zh-hant/', '繁', 'zh-Hant')]
    lang_sw=''.join(
        f'<span class="lang cur" aria-current="page">{lab}</span>' if code==L
        else f'<a class="lang" href="{href}" hreflang="{hl}">{lab}</a>'
        for code,href,lab,hl in lang_items
    )
    vid_rows=''.join(f'<tr class="vid-row" data-seek="{sec}"><th scope="row"><button type="button" class="vid-seek num" data-seek="{sec}">{ts}</button></th><td><b>{k}</b><span>{v}</span></td></tr>' for ts,sec,k,v in d['vid_chapters'])
    spec=''.join(f'<tr><th scope="row">{k}</th><td>{v}{tag(s)}</td></tr>' for k,v,s in d['spec'])
    bands=''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a,b in d['bands'])
    strip=''.join(f'<figure><div class="frame"><img src="{A}{f}" alt="{c2}" loading="lazy"></div><figcaption class="cap"><span>{c1}</span><b>{c2}</b></figcaption></figure>' for f,c1,c2 in d['strip'])
    calib=''.join(f'<p>{x}</p>' for x in d['calib_p'])
    ch=''.join(f'<span><b>{a}</b> · {b}</span>' for a,b in d['channels'])
    idx=''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a,b in d['index'])
    K=d['pilot_k']
    cases=''.join(f'<article class="pilot"><div class="frame"><img src="{A}{f}" alt="{alt}" loading="lazy"></div><div class="txt"><h3>{h}</h3><p>{t}</p><table class="spec"><tbody><tr><th scope="row">{K[0]}</th><td>{v[0]}</td></tr><tr><th scope="row">{K[1]}</th><td>{v[1]}</td></tr><tr><th scope="row">{K[2]}</th><td>{v[2]}</td></tr></tbody></table></div></article>' for (f,alt,h,t),v in zip(d['cases'],d['pilot_v']))
    # AgriEasy architecture schematic: two steps joined by link lines, then the two outputs
    LINK='\n          <div class="arch-link" aria-hidden="true"></div>\n          '
    steps=LINK.join(f'<div class="arch-step"><span class="num">{n}</span><div><b>{h}</b><p>{t}</p></div><span class="tag{" "+c if c else ""}">{s}</span></div>' for n,h,t,s,c in d['arch_steps'])
    outs='\n            '.join(f'<div><span class="lbl">{l}</span><b>{h}</b><p>{t}</p></div>' for l,h,t in d['arch_out'])
    sb=lambda lab: '<div class="scalebar" aria-hidden="true"><i></i><i></i><i></i><i></i></div>'
    c=d['calib_svg']
    calsvg=f'''<figure class="calib-plate frame"><svg viewBox="0 0 1200 420" role="img" aria-label="{c[3]}">
<defs><pattern id="g" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="#1E3A40" stroke-width="1"/></pattern></defs>
<rect width="1200" height="420" fill="url(#g)"/>
<path d="M60 196 L1140 36" stroke="#51BAC1" stroke-width="1.5" stroke-dasharray="6 8" fill="none"/>
<text class="lbl" x="980" y="96" fill="#51BAC1" font-family="Space Grotesk, Noto Sans TC, Noto Sans SC, sans-serif" font-size="15" letter-spacing="1">{c[2]}</text>
<g transform="translate(160 220)">
<rect x="0" y="0" width="70" height="70" fill="#F2F5F4"/><rect x="80" y="0" width="70" height="70" fill="#B9CBC9"/><rect x="160" y="0" width="70" height="70" fill="#7F9A98"/><rect x="240" y="0" width="70" height="70" fill="#2C5158"/>
<path d="M0 100 H310" stroke="#51BAC1" stroke-width="1"/><path d="M0 95 v10 M310 95 v10" stroke="#51BAC1" stroke-width="1"/>
<text class="lbl" x="0" y="132" fill="#B9CBC9" font-family="Space Grotesk, Noto Sans TC, Noto Sans SC, sans-serif" font-size="16">{c[0]}</text></g>
<g transform="translate(700 230)" fill="none" stroke="#F2F5F4" stroke-width="1.5">
<path d="M0 60 L30 0 L60 60 Z"/><path d="M110 60 L140 0 L170 60 Z"/><path d="M220 60 L250 0 L280 60 Z"/>
<path d="M30 0 V60 M140 0 V60 M250 0 V60" stroke="#51BAC1" stroke-width="1"/>
<path d="M0 90 H280" stroke="#51BAC1" stroke-width="1"/><path d="M0 85 v10 M280 85 v10" stroke="#51BAC1" stroke-width="1"/>
<text class="lbl" x="0" y="122" fill="#B9CBC9" stroke="none" font-family="Space Grotesk, Noto Sans TC, Noto Sans SC, sans-serif" font-size="16">{c[1]}</text></g>
<text class="lbl" x="28" y="44" fill="#7F9A98" font-family="Space Grotesk, Noto Sans TC, Noto Sans SC, sans-serif" font-size="13" letter-spacing="1.5">{c[3].upper()}</text>
</svg><figcaption class="calib-legend"><span><i class="sw t"></i>{c[0]}</span><span><i class="sw r"></i>{c[1]}</span><span><i class="sw p"></i>{c[2]}</span><span>{c[3]}</span></figcaption></figure>'''
    sheet=''.join(f'<figure class="frame"><img src="{A}{f}" alt="{b}" loading="lazy"><figcaption><span>{a}</span><span>{b}</span></figcaption></figure>' for f,a,b in d['sheet'])
    tl=''.join(f'<li class="{c}"><span class="yr">{y}</span><b>{h}</b><span>{t}</span><span class="st">{s}</span></li>' for y,h,t,s,c in d['tl'])
    team=''.join(f'<article class="person"><img src="{A}team-{k}.jpg" alt="{n}" loading="lazy"><h3>{n}</h3><p class="role">{r}</p><p>{b}</p></article>' for k,n,r,b in d['team'])
    crew=''.join(f'<figure><div class="frame"><img src="{A}{f}" alt="{a}" loading="lazy"></div></figure>' for f,a in d['crew'])
    marks=''.join(f'<span>{m}</span>' for m in d['marks'])
    return f'''<!doctype html>
<html lang="{d['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{d['title']}</title>
<meta name="description" content="{d['desc']}">
<meta name="theme-color" content="#061418" media="(prefers-color-scheme: dark)">
<meta name="theme-color" content="#F4F7F6" media="(prefers-color-scheme: light)">
<script>try{{var t=localStorage.getItem("theme");if(t==="light"||t==="dark")document.documentElement.dataset.theme=t}}catch(e){{}}</script>
<meta property="og:type" content="website">
<meta property="og:site_name" content="Jade Aerospace 玉航天">
<meta property="og:url" content="{d['ogurl']}">
<meta property="og:title" content="{d['ogtitle']}">
<meta property="og:description" content="{d['ogdesc']}">
<meta property="og:image" content="https://jadeaerospace.com/assets/og-{L}.jpg?v=2">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{d['ogtitle']}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{d['ogtitle']}">
<meta name="twitter:description" content="{d['ogdesc']}">
<meta name="twitter:image" content="https://jadeaerospace.com/assets/og-{L}.jpg?v=2">
<link rel="alternate" hreflang="en" href="https://jadeaerospace.com/">
<link rel="alternate" hreflang="zh-Hans" href="https://jadeaerospace.com/zh/">
<link rel="alternate" hreflang="zh-Hant" href="https://jadeaerospace.com/zh-hant/">
<link rel="icon" href="{A}logo-jade.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?{d['fonts']}" rel="stylesheet">
<link rel="stylesheet" href="{A}style.css">
<script src="{A}site.js" defer></script>
</head>
<body>
<a class="skip" href="#overview">{d['skip']}</a>

<!-- ============ TOP BAR ============ -->
<header class="top">
  <div class="wrap">
    <a class="logo" href="./"><img class="on-dark" src="{A}logo-white.png" alt="Jade Aerospace"><img class="on-light" src="{A}logo-jade.png" alt="Jade Aerospace"></a>
    <nav>
      {nav}
      <button type="button" class="theme" data-theme-toggle aria-label="{d['themeLabel']}" title="{d['themeLabel']}"><svg class="moon" viewBox="0 0 16 16" aria-hidden="true"><path d="M13.5 10.2A6 6 0 0 1 5.8 2.5a6 6 0 1 0 7.7 7.7Z" fill="none" stroke="currentColor" stroke-width="1.3"/></svg><svg class="sun" viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="3" fill="none" stroke="currentColor" stroke-width="1.3"/><path d="M8 1v2M8 13v2M1 8h2M13 8h2M3 3l1.4 1.4M11.6 11.6 13 13M3 13l1.4-1.4M11.6 4.4 13 3" stroke="currentColor" stroke-width="1.3"/></svg></button>
      <span class="lang-sw" role="group" aria-label="Language">{lang_sw}</span>
      <a class="cta-top" href="#contact">{d['contact']}</a>
      <button type="button" class="menu-btn" data-menu-toggle aria-expanded="false" aria-controls="mob-drawer" aria-label="{d['menuLabel']}" title="{d['menuLabel']}"><svg class="ic-open" viewBox="0 0 18 18" aria-hidden="true"><path d="M2 4.5h14M2 9h14M2 13.5h14" stroke="currentColor" stroke-width="1.5" fill="none"/></svg><svg class="ic-close" viewBox="0 0 18 18" aria-hidden="true"><path d="M3.5 3.5l11 11M14.5 3.5l-11 11" stroke="currentColor" stroke-width="1.5" fill="none"/></svg></button>
    </nav>
  </div>
  <div class="mob-drawer" id="mob-drawer" hidden>
    <div class="mob-drawer-in">
      <div class="mob-links">{mob_nav}</div>
      <a class="btn mob-cta" href="#contact" data-drawer-link>{d['contact']} {ARROW}</a>
    </div>
  </div>
</header>

<!-- Stage rail: one link per section below. Keep ids in step. -->
<nav class="rail" aria-label="{d['railLabel']}"><ol>{rail}</ol></nav>

<main class="main">

<!-- ============ HERO ============ -->
<section class="hero">
  <div class="frame">
    <div class="bg"><img src="{A}hero-fields.jpg" alt="" fetchpriority="high"></div>
    <div class="scene-id"><span>{d['sceneL']}</span><span>{d['sceneR']}</span></div>
    <div class="copy">
      <h1>{d['h1']}</h1>
      <p class="lede">{d['lede']}</p>
      <div class="actions">
        <a class="btn" href="{p}demo/">{d['cta_demo']} {ARROW}</a>
        <a class="btn ghost" href="#overview">{d['cta_video']} {ARROW}</a>
        <a class="btn ghost" href="#contact">{d['cta_contact']} {ARROW}</a>
      </div>
    </div>
    <div class="collar">{collar}</div>
  </div>
</section>

<!-- ============ OVERVIEW: 1-min founder video ============ -->
<section class="sec intro" id="overview">
  <div class="wrap">
    <div class="sec-head"><h2>{d['vid_h']}</h2><p>{d['vid_p']}</p></div>
    <div class="grid12">
      <figure class="intro-media" style="margin:0">
        <div class="frame video-frame" data-video-box>
          <video class="intro-video" controls playsinline preload="metadata" poster="{A}intro-poster.jpg" aria-label="{d['vid_aria']}">
            <source src="{A}jade-intro.mp4" type="video/mp4">
          </video>
          <button type="button" class="play-cover" data-video-play aria-label="{d['vid_play']}">
            <span class="play-badge">
              <svg viewBox="0 0 18 18" aria-hidden="true"><polygon points="4,2 16,9 4,16" fill="currentColor"/></svg>
              <span class="mono">{d['vid_play']}</span>
            </span>
          </button>
        </div>
        <figcaption class="cap"><span>{d['vid_cap'][0]}</span><b>{d['vid_cap'][1]}</b></figcaption>
      </figure>
      <div class="intro-side">
        <table class="spec vid-chapters"><tbody>{vid_rows}</tbody></table>
        <p class="note">{d['vid_note']}</p>
      </div>
    </div>
  </div>
</section>

<!-- ============ ORBIT: constellation ============ -->
<section class="sec orbit" id="orbit">
  <div class="wrap">
    <div class="sec-head"><h2>{d['orbit_h']}</h2><p>{d['orbit_p']}</p></div>
    <div class="grid12">
      <figure class="media" style="margin:0">
        <div class="frame"><img src="{A}constellation.jpg" alt="" loading="lazy"></div>
        <figcaption class="cap"><span>{d['orbit_cap'][0]}</span><b>{d['orbit_cap'][1]}</b></figcaption>
      </figure>
      <div class="side"><table class="spec"><tbody>{spec}</tbody></table></div>
    </div>
  </div>
</section>

<!-- ============ GROUND: stations ============ -->
<section class="sec" id="ground">
  <div class="wrap">{sb(d['stages'][0])}</div>
  <figure class="bleed" style="margin-top:0;margin-bottom:0">
    <div class="frame"><img src="{A}gs-tucano.jpg" alt="{d['ground_cap'][1]}" loading="lazy"></div>
    <div class="over"><h2>{d['ground_h']}</h2><p>{d['ground_p']}</p></div>
  </figure>
  <div class="wrap">
    <p class="cap"><span>{d['ground_cap'][0]}</span><b>{d['ground_cap'][1]}</b></p>
    <div class="bands">{bands}</div>
    <div class="strip">{strip}</div>
  </div>
</section>

<!-- ============ CALIBRATION ============ -->
<section class="sec" id="calibration">
  <div class="wrap">
    {sb(d['stages'][1])}
    <div class="calib">
      <h2>{d['calib_h']}</h2>
      <div class="body">{calib}</div>
      {calsvg}
    </div>
  </div>
</section>

<!-- ============ FIELD: AgriEasy ============ -->
<section class="sec field" id="field">
  <div class="wrap">{sb(d['stages'][2])}</div>
  <div class="wrap grid12">
    <figure class="arch-wrap">
      <div class="arch frame">
        <div class="arch-head"><span>{d['arch_head'][0]}</span><span>{d['arch_head'][1]}</span></div>
        <div class="arch-body">
          {steps}{LINK}<div class="arch-out">
            {outs}
          </div>
        </div>
        <div class="arch-foot"><span>{d['arch_foot']}</span><a href="{p}demo/">{d['arch_link']} {ARROW}</a></div>
      </div>
      <figcaption class="cap"><span>{d['arch_cap'][0]}</span><b>{d['arch_cap'][1]}</b></figcaption>
    </figure>
    <div class="side">
      <h2>{d['field_h']}</h2>
      <p style="color:var(--ink-2);margin-top:22px">{d['field_p']}</p>
      <div class="channels">{ch}</div>
      <div class="actions"><a class="btn" href="{p}demo/">{d['cta_demo']} {ARROW}</a></div>
      <ul class="index">{idx}</ul>
    </div>
  </div>
</section>

<!-- ============ PROOF: pilots ============ -->
<section class="sec" id="proof">
  <div class="wrap">
    <div class="sec-head"><h2>{d['proof_h']}</h2><p>{d['proof_p']}</p></div>
    <div class="pilots">{cases}</div>
    <p class="note">{d['cases_note']}</p>
    <div class="contact-sheet">{sheet}</div>
  </div>
</section>

<!-- ============ TIMELINE ============ -->
<section class="sec" id="timeline">
  <div class="wrap">
    <div class="sec-head"><h2>{d['tl_h']}</h2></div>
    <ol class="ledger">{tl}</ol>
  </div>
</section>

<!-- ============ TEAM ============ -->
<section class="sec" id="team">
  <div class="wrap">
    <div class="sec-head"><h2>{d['team_h']}</h2><p>{d['team_p']}</p></div>
    <div class="team">{team}</div>
    <figure class="wide-photo" style="margin:0">
      <div class="frame"><img src="{A}event-hk.jpg" alt="{d['hk_alt']}" loading="lazy"></div>
      <figcaption class="cap"><span>{d['hk_cap'][0]}</span><b>{d['hk_cap'][1]}</b></figcaption>
    </figure>
    <div class="crew">{crew}</div>
    <div class="marks">{marks}</div>
  </div>
</section>

<!-- ============ CONTACT ============ -->
<section class="contact" id="contact">
  <div class="wrap grid12">
    <div class="left">
      <h2>{d['c_h']}</h2>
      <p>{d['c_p']}</p>
      <div class="mailrow"><code>aila@alyaspace.com</code><button type="button" data-copy>{d['copy']}</button></div>
    </div>
    <form id="contact-form" class="cform">
      <div class="row">
        <label>{d['f_name']}<input name="name" required autocomplete="name"></label>
        <label>{d['f_email']}<input name="email" type="email" required autocomplete="email"></label>
      </div>
      <label>{d['f_org']}<input name="org" autocomplete="organization"></label>
      <label>{d['f_msg']}<textarea name="message" required></textarea></label>
      <input class="hp" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true">
      <button type="submit" class="btn">{d['f_send']} {ARROW}</button>
      <p class="form-msg" role="status"></p>
    </form>
  </div>
</section>

</main>

<footer>
  <div class="wrap">
    <span>{d['foot']}</span>
    <a href="mailto:aila@alyaspace.com">aila@alyaspace.com</a>
  </div>
</footer>

<script src="{A}contact.js" defer></script>
</body>
</html>
'''
import os
os.makedirs(root+'/zh', exist_ok=True)
os.makedirs(root+'/zh-hant', exist_ok=True)
open(root+'/index.html','w').write(page('en'))
open(root+'/zh/index.html','w').write(page('zh'))
open(root+'/zh-hant/index.html','w').write(page('zh-hant'))
print('built en, zh, zh-hant')
