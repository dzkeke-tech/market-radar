import json, hashlib

def make_id(url, title=''):
    s = (url or title or '').strip()
    return hashlib.sha1(s.encode()).hexdigest()[:16]

items = [
    {
        "id": make_id("https://www.21jingji.com/article/20261206/herald/eb5d1f84c96aa62106208f7fcbc43748.html"),
        "tier": 1,
        "lang": "zh",
        "markets": ["US"],
        "time": "00:00",
        "group": "大盘头条",
        "title": "美联储12月8-9日议息在即：市场定价加息25bp概率超96%，届时公布点阵图指引2027年路径",
        "summary": "美联储12月8-9日议息会议结果将于北京时间12月10日凌晨公布，市场定价加息25个基点至4.00%-4.25%。11月非农意外下滑未改变加息共识；会后同步公布经济预测摘要与点阵图，市场聚焦2027年加息路径与终端利率。",
        "why": "加息落地将进一步压缩高PE科技/消费标的估值；点阵图对2027年路径的指引将影响 sell put 底价设定依据及持仓的 delta 敞口管理，本周最关键宏观变量。",
        "source": "21世纪经济报道",
        "verified": True,
        "keywords": ["美联储", "加息", "FOMC", "利率", "点阵图"],
        "translated": False,
        "url": "https://www.21jingji.com/article/20261206/herald/eb5d1f84c96aa62106208f7fcbc43748.html",
        "published_date": "2026-12-06",
        "still_developing": False,
        "cross_ref": ""
    },
    {
        "id": make_id("https://finance.yahoo.com/technology/ai/articles/know-openai-falls-short-revenue-223226556.html"),
        "tier": 1,
        "lang": "en",
        "markets": ["US"],
        "time": "00:00",
        "group": "大盘头条",
        "title": "OpenAI Q4 annualized revenue ~$50B, reportedly ~20% below internal target, sparks broad AI stock selloff",
        "summary": "WSJ reported OpenAI ended November at ~$50B in annualized revenue, roughly 20% below its internal Q4 target, citing slower-than-expected demand for GPT-6.2. The report triggered a broad selloff in AI and chip stocks globally. SK Hynix, Nvidia, and Oracle dropped sharply. OpenAI president Greg Brockman issued a memo prioritizing revenue growth; the company's planned 2027 IPO faces heightened uncertainty.",
        "why": "AI需求增速预期下调直接压制AI芯片链持仓（英伟达、SK海力士）；事件驱动波动率急升短期利好 sell put 收取权利金，但行权价安全边际需重新评估；延续报道：市场重新定价仍在进行，建议关注后续OpenAI官方声明。",
        "source": "Yahoo Finance (original: WSJ)",
        "verified": False,
        "keywords": ["OpenAI", "AI", "Nasdaq", "科技股", "隐含波动率"],
        "translated": False,
        "url": "https://finance.yahoo.com/technology/ai/articles/know-openai-falls-short-revenue-223226556.html",
        "published_date": "2026-12-05",
        "still_developing": True,
        "cross_ref": ""
    },
    {
        "id": make_id("https://finance.yahoo.com/markets/stocks/articles/nvidia-delays-10-q-says-122219396.html"),
        "tier": 1,
        "lang": "en",
        "markets": ["US"],
        "time": "00:00",
        "group": "大盘头条",
        "title": "Nvidia delays 10-Q filing, discloses material weaknesses in internal controls; board probing Jensen Huang relationships and export compliance",
        "summary": "Nvidia filed an NT 10-Q with the SEC for Q3 (ended Oct 25), citing material weaknesses: senior leadership failed to model appropriate conduct standards, did not disclose required relationships, and lacked controls to surface such information to its Disclosure Committee. The board opened an independent investigation on Nov 8 covering Jensen Huang's relationships with Megaspeed International and whether Taiwan shipments complied with US export control rules. Past internal-control sign-offs including from its auditor were retracted. Nvidia's Q3 results (reported Nov 17) are not being restated.",
        "why": "治理危机压制 NVDA 短期估值修复；出口违规调查若升级将影响对华AI芯片销售，并波及SK海力士HBM需求链；不确定性高企时不宜新开 NVDA sell put。延续报道：调查进展及补充SEC披露待定。",
        "source": "Yahoo Finance / The National News",
        "verified": False,
        "keywords": ["Nvidia", "NVDA", "SEC", "内控", "出口合规", "黄仁勋"],
        "translated": False,
        "url": "https://finance.yahoo.com/markets/stocks/articles/nvidia-delays-10-q-says-122219396.html",
        "published_date": "2026-12-04",
        "still_developing": True,
        "cross_ref": ""
    },
    {
        "id": make_id("https://m.huxiu.com/article/4911303.html"),
        "tier": 1,
        "lang": "zh",
        "markets": ["US"],
        "time": "00:00",
        "group": "大盘头条",
        "title": "美国11月非农就业意外萎缩9千人，大幅低于市场预期，前两月合计下修7.8万",
        "summary": "美国劳工部12月4日公布，11月非农就业人数萎缩约9千人，大幅低于市场此前预期的正增长，前两月合计下修约7.8万人。失业率降至4.0%，时薪环比温和增长。就业数据意外转负引发美元走弱与美债收益率下行，但市场对12月美联储加息的定价几乎未变。",
        "why": "就业市场走软加大对2027年美联储加息节奏的分歧预期；若12月加息后1月暂停，短端利率见顶预期将提前，有利于持仓的 sell put 时间价值消耗预测。延续报道：与12月8-9日美联储会议前景密切关联。",
        "source": "虎嗅财经（数据来源：美国劳工统计局）",
        "verified": False,
        "keywords": ["非农", "就业", "美联储", "宏观经济", "BLS"],
        "translated": False,
        "url": "https://m.huxiu.com/article/4911303.html",
        "published_date": "2026-12-04",
        "still_developing": True,
        "cross_ref": ""
    },
    {
        "id": make_id("https://www.brecorder.com/news/40452388/ftse-100-scales-all-time-high-as-defensive-stocks-cushion-ai-led-global-tech-rout"),
        "tier": 2,
        "lang": "en",
        "markets": ["US"],
        "time": "00:00",
        "group": "大盘头条",
        "title": "FTSE 100 scales all-time high above 11,000; defensive sectors cushion global AI-led tech rout",
        "summary": "Britain's FTSE 100 broke 11,000 points for the first time as defensive sectors held up while AI and tech stocks sold off globally. The divergence — record defensive indices alongside sharp Nasdaq declines — signals a risk-off rotation among institutional investors ahead of the Fed's December rate decision.",
        "why": "防御股创新高与科技股重挫并存，提示市场风险偏好阶段性走低；对以科技/消费为主的港股/美股持仓而言，短期需防范进一步回调，建议评估现有 sell put 安全边际是否充足。",
        "source": "Business Recorder",
        "verified": False,
        "keywords": ["FTSE 100", "global markets", "防御股", "tech selloff", "风险偏好"],
        "translated": False,
        "url": "https://www.brecorder.com/news/40452388/ftse-100-scales-all-time-high-as-defensive-stocks-cushion-ai-led-global-tech-rout",
        "published_date": "2026-12-05",
        "still_developing": False,
        "cross_ref": ""
    },
    {
        "id": make_id("https://finance.sina.com.cn/wm/2026-12-05/doc-inkcaaky4948677.shtml"),
        "tier": 2,
        "lang": "zh",
        "markets": ["HK"],
        "time": "00:00",
        "group": "个股",
        "title": "腾讯宣布12月7日起取消外部AI模型额度比例限制，向员工致歉承认调研不充分",
        "summary": "腾讯12月4-5日在内部平台宣布，从12月7日（今日）起取消对外部AI模型额度比例的限制，并就此前调研不足向员工致歉。原定2027年1月1日起让员工默认使用混元HY4的强制方案被叫停；2027年1月起各部门可在Token总预算内按需分配，员工自主选择模型。",
        "why": "政策逆转表明腾讯混元内部推广遭到明显阻力，混元商业化速度预期需降温；外部大模型刚性需求旺盛间接验证AI Agent赛道活跃。股价短期影响有限，但混元技术竞争力的市场感知或小幅承压；0700.HK 期权持仓暂无需调整。",
        "source": "新浪财经",
        "verified": True,
        "keywords": ["腾讯", "混元", "AI", "大模型", "0700.HK"],
        "translated": False,
        "url": "https://finance.sina.com.cn/wm/2026-12-05/doc-inkcaaky4948677.shtml",
        "published_date": "2026-12-05",
        "still_developing": False,
        "cross_ref": ""
    }
]

print("IDs computed:")
for item in items:
    print(f"  {item['id']} | {item['title'][:55]}")

with open("new_items.json", "w", encoding="utf-8") as f:
    json.dump(items, f, ensure_ascii=False, indent=2)

print(f"\nWrote {len(items)} items to new_items.json")
