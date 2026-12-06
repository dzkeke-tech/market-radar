import json, hashlib

def make_id(url, title=''):
    s = (url or title or '').strip()
    return hashlib.sha1(s.encode()).hexdigest()[:16]

items = [
    {
        "id": make_id("https://www.cnbc.com/2026/12/04/nvidia-says-quarterly-earnings-filing-will-be-delayed.html"),
        "tier": 1,
        "lang": "en",
        "markets": ["US", "HK"],
        "time": "00:00",
        "group": "大盘头条",
        "title": "Nvidia delays 10-Q filing, discloses material weakness in internal controls; shares fall 7.81%",
        "summary": "Nvidia filed an NT 10-Q on December 4 disclosing it cannot timely submit its quarterly report due to material weaknesses in internal financial controls. The board opened an independent investigation in November into CEO Jensen Huang's relationship with a former Megaspeed executive. Nvidia's audit committee said prior management conclusions and PwC's audit opinion on internal controls 'should no longer be relied upon.' Shares fell 7.81% to $138.81; the company said the 10-Q should be submitted by December 9.",
        "why": "英伟达内控重大缺陷叠加CEO调查，核心AI算力标的信用受损；纳指当日跌2.37%，SK海力士、美光、闪迪等关联标的普跌4-6%。12月9日10-Q补交日与美联储会议同日，属双重催化，持有AI算力链标的的 sell put 策略需关注隐含波动率急升风险。",
        "source": "CNBC",
        "verified": True,
        "keywords": ["英伟达", "Nvidia", "NVDA", "10-Q", "内控"],
        "translated": False,
        "url": "https://www.cnbc.com/2026/12/04/nvidia-says-quarterly-earnings-filing-will-be-delayed.html",
        "published_date": "2026-12-04",
        "still_developing": True,
        "cross_ref": ""
    },
    {
        "id": make_id("https://www.cnbc.com/2026/12/05/nvidia-10-q-delay-investors.html"),
        "tier": 1,
        "lang": "en",
        "markets": ["US"],
        "time": "00:00",
        "group": "大盘头条",
        "title": "Nvidia CEO Jensen Huang set to testify before closed-door House Intelligence hearing on December 10",
        "summary": "CNBC reported December 5 that Nvidia CEO Jensen Huang is confirmed to testify at a closed-door House Intelligence Committee hearing on December 10. Investors are watching whether his testimony will align with the company's pending 10-Q filing and the board's independent investigation disclosure. The 10-Q itself is due by December 9.",
        "why": "相对于12月4日的初始披露，本条新增实质性信息：12月10日国会听证将是继12月9日10-Q补交和美联储会议之后的第三个风险节点，三者集中在同一周，对英伟达仓位管理（包括covered call策略）构成重要时间节点压力。",
        "source": "CNBC",
        "verified": True,
        "keywords": ["英伟达", "Nvidia", "NVDA", "国会听证", "黄仁勋"],
        "translated": False,
        "url": "https://www.cnbc.com/2026/12/05/nvidia-10-q-delay-investors.html",
        "published_date": "2026-12-05",
        "still_developing": True,
        "cross_ref": ""
    },
    {
        "id": make_id("https://m.21jingji.com/article/20261206/herald/ad0d7e2beeffd182037f44297f58733b.html"),
        "tier": 1,
        "lang": "zh",
        "markets": ["US", "HK", "A"],
        "time": "00:00",
        "group": "大盘头条",
        "title": "负非农难逆加息剧本！美联储12月9日议息市场定价97%概率加息25BP至4.00-4.25%",
        "summary": "美国11月非农就业人数减少6000人，远低于预期，30年来罕见负值，但分析师认为数据不足以阻止美联储本轮加息。利率期货市场（Kalshi）定价12月9日加息25基点的概率约97%，届时联邦基金目标利率区间将升至4.00%-4.25%。会议将于美东时间12月9日下午2点公布决议及最新经济预测。",
        "why": "加息至4.00-4.25%区间为近年高位，美元资产吸引力进一步提升；期权市场对本周隐含波动率定价较高，sell put策略持仓需关注美联储新闻发布会措辞，以及次日英伟达国会听证的叠加冲击。",
        "source": "21世纪经济报道",
        "verified": True,
        "keywords": ["美联储", "加息", "FOMC", "非农就业", "利率"],
        "translated": False,
        "url": "https://m.21jingji.com/article/20261206/herald/ad0d7e2beeffd182037f44297f58733b.html",
        "published_date": "2026-12-06",
        "still_developing": False,
        "cross_ref": ""
    },
    {
        "id": make_id("https://coindesk.com/business/2026/12/04/bitcoin-falls-below-usd42-000-leaving-leveraged-traders-and-bitcoin-backed-borrowers-exposed"),
        "tier": 1,
        "lang": "en",
        "markets": ["US"],
        "time": "00:00",
        "group": "大盘头条",
        "title": "Bitcoin plunges to ~$42,000 as quantum-computing fears trigger $3.79B in crypto liquidations",
        "summary": "Bitcoin fell to approximately $41,700-$43,000 on December 4-5, losing roughly 17% from recent levels. Market participants cited fears that advances in quantum computing or AI could threaten Bitcoin's cryptographic security. US spot bitcoin ETFs saw $715.6M in net outflows on Thursday alone, and total crypto liquidations reached $3.79 billion. The Fear and Greed index fell to 8 (extreme fear). Analysts are watching the $40,000 support level.",
        "why": "比特币暴跌17%直接冲击Circle(CRCL)/USDC相关持仓；整体加密市场极度悲观可能波及高beta成长股和相关衍生品；比特币ETF持续净流出是重要市场结构信号。",
        "source": "CoinDesk",
        "verified": True,
        "keywords": ["比特币", "bitcoin", "Circle", "USDC", "CRCL", "加密货币", "量子计算"],
        "translated": False,
        "url": "https://coindesk.com/business/2026/12/04/bitcoin-falls-below-usd42-000-leaving-leveraged-traders-and-bitcoin-backed-borrowers-exposed",
        "published_date": "2026-12-04",
        "still_developing": True,
        "cross_ref": ""
    },
    {
        "id": make_id("https://www.nasdaq.com/23-5-trading"),
        "tier": 2,
        "lang": "en",
        "markets": ["US"],
        "time": "21:00",
        "group": "大盘头条",
        "title": "Nasdaq and NYSE Arca launch 23/5 extended trading starting December 6; Night Session opens 9 p.m. ET",
        "summary": "Nasdaq and NYSE Arca officially launch 23-hour, five-day trading (23/5) on Sunday December 6, 2026 at 9 p.m. ET, following SEC approval in April 2026. Nasdaq adds a new Night Session (9 p.m.-4 a.m. ET) alongside its existing Day Session (4 a.m.-8 p.m. ET). Cboe EDGX, MEMX and 24X are also participating. NYSE itself is not extending hours in the initial launch.",
        "why": "美股交易时长扩展至每周近乎连续23小时，直接影响港股/A股与美股的竞争格局；夜盘流动性分布变化对期权定价（尤其隔夜implied vol）有结构性影响，对sell put策略的流动性管理提出新要求。",
        "source": "Nasdaq",
        "verified": True,
        "keywords": ["美股", "纳斯达克", "Nasdaq", "交易时间", "23/5", "夜盘"],
        "translated": False,
        "url": "https://www.nasdaq.com/23-5-trading",
        "published_date": "2026-12-06",
        "still_developing": False,
        "cross_ref": ""
    },
    {
        "id": make_id("https://finance.sina.com.cn/tech/roll/2026-12-05/doc-inkcanyp4662992.shtml"),
        "tier": 3,
        "lang": "zh",
        "markets": ["HK"],
        "time": "00:00",
        "group": "个股",
        "title": "小米汽车官方圈速排行榜上线App，SU7 Ultra与YU7 GT首批支持",
        "summary": "小米汽车于12月5日宣布官方圈速排行榜功能正式上线App，SU7 Ultra和YU7 GT车主可在App内记录并对比赛道圈速数据，进一步强化高性能用户黏性与社区互动。",
        "why": "圈速排行榜是SU7 Ultra/YU7 GT高端用户黏性工具，有助维持高端车型口碑热度；属于软性催化，对1810.HK短期影响有限，但持续出圈有助于品牌溢价与高端定价能力。",
        "source": "新浪财经",
        "verified": False,
        "keywords": ["小米", "Xiaomi", "1810.HK", "YU7", "SU7", "小米汽车"],
        "translated": False,
        "url": "https://finance.sina.com.cn/tech/roll/2026-12-05/doc-inkcanyp4662992.shtml",
        "published_date": "2026-12-05",
        "still_developing": False,
        "cross_ref": ""
    },
    {
        "id": make_id("https://k.sina.cn/article_5952915720_162d249080670585zh.html"),
        "tier": 2,
        "lang": "zh",
        "markets": ["HK"],
        "time": "00:00",
        "group": "个股",
        "title": "花旗：老铺黄金12月加大折扣促销，金价疲弱下推广将持续，维持买入评级目标价310港元",
        "summary": "花旗发布研报指出，老铺黄金近期加大折扣力度，预计在金价承压背景下12月促销活动将持续；维持买入评级，目标价310港元。12月4日老铺黄金（06181.HK）收盘跌3.12%至254.8港元，年内股价已累计大幅回落，股息率升至约13.4%。",
        "why": "金价下行周期中老铺黄金主动让利，折扣策略短期对毛利率构成压力，但花旗认为系以价换量的战略取舍，目标价310港元对应约22%潜在涨幅；高股息率赋予防御属性。延续报道：12月折扣促销持续进行中。",
        "source": "新浪财经（格隆汇）",
        "verified": False,
        "keywords": ["老铺黄金", "Laopu Gold", "6181.HK", "花旗", "黄金", "金价"],
        "translated": False,
        "url": "https://k.sina.cn/article_5952915720_162d249080670585zh.html",
        "published_date": "2026-12-03",
        "still_developing": True,
        "cross_ref": ""
    }
]

with open("new_items.json", "w", encoding="utf-8") as f:
    json.dump(items, f, ensure_ascii=False, indent=2)

print(f"Written {len(items)} items to new_items.json")
for item in items:
    print(f"  [{item['tier']}] {item['group']:6s} {item['published_date']} {item['id']} | {item['title'][:55]}")
