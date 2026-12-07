import json, hashlib

def make_id(url, title=""):
    s = (url or title or "").strip()
    return hashlib.sha1(s.encode()).hexdigest()[:16]

items = [
    {
        "id": make_id("https://www.cnbc.com/2026/12/06/stock-market-today-live-updates.html"),
        "tier": 1,
        "lang": "en",
        "markets": ["US"],
        "time": "06:00",
        "group": "大盘头条",
        "title": "Fed Set to Raise Rates to 4.00-4.25% Wednesday; Chair Warsh Press Conference in Focus",
        "summary": "Markets are pricing in near-certain odds of a 25-basis-point rate hike at the conclusion of the two-day FOMC meeting on December 9, which would lift the benchmark rate to 4.00%-4.25%. Chair Kevin Warsh's press conference and the Fed's new economic projections are the key focus. This follows a November nonfarm payrolls report showing employment fell by 6,000 while unemployment held at 4%.",
        "why": "美联储本周三加息预期几乎确定，是本周最大宏观催化剂；加息后优惠利率升至7.25%，对高估值成长股及期权隐含波动率均有潜在影响；Warsh措辞将决定后续利率路径预期，建议关注加息相关期权策略风险。",
        "source": "CNBC",
        "verified": False,
        "keywords": ["美联储", "加息", "FOMC", "Kevin Warsh"],
        "translated": False,
        "url": "https://www.cnbc.com/2026/12/06/stock-market-today-live-updates.html",
        "published_date": "2026-12-06",
        "still_developing": False,
        "cross_ref": ""
    },
    {
        "id": make_id("https://www.21jingji.com/article/20261207/herald/5891b6b106aa2e8a54cc8619573dd86b.html"),
        "tier": 1,
        "lang": "zh",
        "markets": ["US", "A", "HK"],
        "time": "10:00",
        "group": "大盘头条",
        "title": "美股重磅！今日10点，纳斯达克等开启23小时交易，影响几何？",
        "summary": "纳斯达克、纽交所Arca等五大美股交易所于北京时间12月7日上午10点正式启动23/5制度，每日增加约7小时隔夜交易时段。冬令时下，新增时段与A股交易时间重合约3.5小时。纳斯达克方面表示，大部分流动性预计仍集中于传统美国交易时段。",
        "why": "交易时间结构性变化，A股投资者可在国内交易时段内直接追踪美股动向；对港美双重上市标的（如腾讯、小米）的日内联动性和隐含波动率有潜在影响，券商落地能力参差不齐需关注。",
        "source": "21世纪经济报道",
        "verified": True,
        "keywords": ["纳斯达克", "23小时交易", "美股", "A股"],
        "translated": False,
        "url": "https://www.21jingji.com/article/20261207/herald/5891b6b106aa2e8a54cc8619573dd86b.html",
        "published_date": "2026-12-07",
        "still_developing": False,
        "cross_ref": ""
    },
    {
        "id": make_id("https://www.cnbc.com/2026/12/04/nvidia-says-quarterly-earnings-filing-will-be-delayed.html"),
        "tier": 1,
        "lang": "en",
        "markets": ["US"],
        "time": "00:00",
        "group": "大盘头条",
        "title": "Nvidia Delays 10-Q, Withdraws Past Internal-Control Sign-Offs; AG Finds No Criminal Evidence",
        "summary": "Nvidia filed a late-filing notice for its October quarter on December 4, withdrew three past internal-control attestations including PwC's audit opinion, and disclosed a board probe of Taiwan shipments for possible export violations—the company's first missed quarterly filing since 2006. Shares fell nearly 8% that day. On December 6, US Attorney General Todd Blanche said the DOJ found no evidence Nvidia or CEO Jensen Huang committed a crime, though multiple export investigations remain open.",
        "why": "延续报道：12月4日首次披露内控问题，12月6日司法部长表态降低最极端法律风险，但出口调查仍在进行；英伟达股价累计重挫逾8%并持续拖累纳斯达克，对持有NVDA或科技ETF相关期权策略影响重大；12月9日财报补交截止日值得关注。",
        "source": "CNBC",
        "verified": True,
        "keywords": ["英伟达", "Nvidia", "NVDA", "10-Q", "出口管制"],
        "translated": False,
        "url": "https://www.cnbc.com/2026/12/04/nvidia-says-quarterly-earnings-filing-will-be-delayed.html",
        "published_date": "2026-12-04",
        "still_developing": True,
        "cross_ref": ""
    },
    {
        "id": make_id("https://m.21jingji.com/article/20261206/herald/a7b294b8530fab93682a30c16df8ecdb.html"),
        "tier": 2,
        "lang": "zh",
        "markets": ["A"],
        "time": "00:00",
        "group": "大盘头条",
        "title": "两大巨头大手笔分红超500亿元：中行、交行半年度A股分红派息实施公告发布",
        "summary": "中国银行和交通银行12月6日相继发布2026年半年度A股分红派息实施公告，合计派现逾500亿元，A股股权登记日为12月10日，除权息及派现日为12月11日。",
        "why": "大行分红窗口来临，12月10日登记日前股价具有一定打底支撑，对配置金融板块的投资者及sell put策略有参考意义；分红规模逾500亿显示国有大行资本回报稳健。",
        "source": "21世纪经济报道",
        "verified": False,
        "keywords": ["中国银行", "交通银行", "分红", "A股"],
        "translated": False,
        "url": "https://m.21jingji.com/article/20261206/herald/a7b294b8530fab93682a30c16df8ecdb.html",
        "published_date": "2026-12-06",
        "still_developing": False,
        "cross_ref": ""
    },
    {
        "id": make_id("https://finance.sina.com.cn/stock/cpbd/2026-12-07/doc-inkchcyv3517497.shtml"),
        "tier": 2,
        "lang": "zh",
        "markets": ["A"],
        "time": "08:00",
        "group": "大盘头条",
        "title": "操盘必读：12月7日A股约12家公司限售股解禁合计市值约596亿元，摩尔线程居首",
        "summary": "Wind数据显示，12月7日共有约12家公司限售股解禁，合计解禁量约5.65亿股，按最新收盘价计算合计解禁市值约596亿元，其中摩尔线程（国内GPU自主研发）解禁市值最高。同日证监会将督促长期未更换会计师事务所的上市公司开展审计轮换纳入专项行动。",
        "why": "解禁量较大对短期市场情绪有压制，摩尔线程作为国内GPU企业值得留意供给压力；证监会审计专项行动是监管趋严信号，可能影响部分长期聘用同一审计师的上市公司估值。",
        "source": "新浪财经",
        "verified": False,
        "keywords": ["A股", "限售解禁", "摩尔线程", "证监会"],
        "translated": False,
        "url": "https://finance.sina.com.cn/stock/cpbd/2026-12-07/doc-inkchcyv3517497.shtml",
        "published_date": "2026-12-07",
        "still_developing": False,
        "cross_ref": ""
    },
    {
        "id": make_id("https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/"),
        "tier": 2,
        "lang": "en",
        "markets": ["US"],
        "time": "00:00",
        "group": "个股",
        "title": "Introducing Gemini 4 Neon",
        "summary": "Google launched Gemini 4 Neon on December 3 via Google AI Studio and to paid AI Pro and AI Ultra subscribers. Neon sits between Carbon (most capable) and Hydrogen (fastest) in the Gemini 4 family, targeting long-running agentic workflows. By December 4, Neon was made available in Google Search's AI Mode, expanding reach to general users.",
        "why": "延续报道：12月3日正式发布，12月4日扩展至Google搜索AI Mode；Gemini 4系列持续丰富，增强谷歌在AI代理领域的竞争力，对GOOGL未来广告及云收入预期有正面支撑。",
        "source": "Google Official Blog",
        "verified": True,
        "keywords": ["谷歌", "Google", "GOOGL", "Gemini", "AI"],
        "translated": False,
        "url": "https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/",
        "published_date": "2026-12-03",
        "still_developing": True,
        "cross_ref": ""
    },
    {
        "id": make_id("https://www.cnbc.com/2026/12/03/tesla-spacex-merger-talk.html"),
        "tier": 2,
        "lang": "en",
        "markets": ["US"],
        "time": "00:00",
        "group": "个股",
        "title": "Tesla and SpaceX aiming to announce merger by Christmas, sources tell CNBC",
        "summary": "CNBC sources say Tesla and SpaceX are in heated negotiations aiming for an all-stock combination worth roughly $3-3.5 trillion combined, with an announcement targeted before Christmas. Tesla board chair Robyn Denholm confirmed talks are progressing but said no deal has been reached and none can be guaranteed. Major regulatory approvals from the EU, China and others would still be required.",
        "why": "延续报道：合并传闻自1月首次曝光，12月7日谈判仍在进行中；若成功，马斯克帝国整合将显著改变TSLA估值逻辑及FSD/Optimus应用规模，期权隐含波动率因高度不确定性维持高位，sell put需注意尾部风险。",
        "source": "CNBC",
        "verified": False,
        "keywords": ["特斯拉", "Tesla", "TSLA", "SpaceX", "马斯克", "Musk"],
        "translated": False,
        "url": "https://www.cnbc.com/2026/12/03/tesla-spacex-merger-talk.html",
        "published_date": "2026-12-03",
        "still_developing": True,
        "cross_ref": ""
    },
    {
        "id": make_id("https://www.moomoo.com/hans/news/post/1006393509"),
        "tier": 3,
        "lang": "zh",
        "markets": ["HK"],
        "time": "00:00",
        "group": "个股",
        "title": "花旗：老铺黄金(06181.HK)12月加大折扣促销 评级买入目标价310港元",
        "summary": "花旗维持老铺黄金买入评级，目标价310港元，认为公司近期折扣力度较此前提高5个百分点，促销将延续至12月，预计12月毛利率将降至约38%。该行在中国黄金珠宝板块更看好周大福(01929.HK)。",
        "why": "延续报道：花旗买入评级支撑下，12月7日老铺黄金盘中明显走强；但促销加码意味着毛利率承压，对持仓或sell put策略需同时关注毛利率走势及金价变化方向。",
        "source": "富途牛牛",
        "verified": False,
        "keywords": ["老铺黄金", "6181.HK", "黄金", "花旗"],
        "translated": False,
        "url": "https://www.moomoo.com/hans/news/post/1006393509",
        "published_date": "2026-12-03",
        "still_developing": True,
        "cross_ref": ""
    }
]

# Print summary
for item in items:
    print(f"{item['id']} | tier={item['tier']} | {item['group']} | {item['published_date']} | {item['title'][:55]}")

with open("new_items.json", "w", encoding="utf-8") as f:
    json.dump(items, f, ensure_ascii=False, indent=2)

print(f"\nTotal: {len(items)} items written to new_items.json")
