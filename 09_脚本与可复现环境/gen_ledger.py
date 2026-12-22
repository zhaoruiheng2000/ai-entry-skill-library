# -*- coding: utf-8 -*-
"""
项目4 - AI 应用效能台账生成器（零第三方依赖）
生成 05_推广与运营台账/AI效能台账.csv 与 .json，全部数据标注"模拟/自测"。
运行：python -X utf8 gen_ledger.py
"""
import json, csv
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "05_推广与运营台账"
OUT.mkdir(parents=True, exist_ok=True)

# 15 个模板的模拟效能记录（自测数据，非真实企业数据）
# 字段：模板ID/名称/模拟使用次数/模拟单次节省分钟/模拟返工次数/模拟验收通过率/数据来源/验证方式
ROWS = [
    ("T01","周报汇总生成器",48,25,3,"91.7%","模拟","重跑本脚本复现；口径见运营方案第八节"),
    ("T02","会议纪要与行动项跟进",36,20,2,"94.4%","模拟","同上"),
    ("T03","竞品拆解分析",22,45,4,"81.8%","模拟","同上"),
    ("T04","测试用例生成器",41,30,3,"92.7%","模拟","同上"),
    ("T05","PRD需求文档起草器",28,40,5,"82.1%","模拟","同上"),
    ("T06","数据异常归因解读器",19,35,3,"84.2%","模拟","同上"),
    ("T07","用户反馈分类聚类器",25,28,2,"92.0%","模拟","同上"),
    ("T08","商务邮件/通知撰写器",58,15,2,"96.6%","模拟","同上"),
    ("T09","方案对比决策矩阵",14,50,3,"78.6%","模拟","同上"),
    ("T10","SOP操作步骤生成器",20,38,3,"85.0%","模拟","同上"),
    ("T11","复盘报告生成器",17,42,4,"76.5%","模拟","同上"),
    ("T12","招聘JD撰写器",23,30,2,"91.3%","模拟","同上"),
    ("T13","客服话术/FAQ生成器",33,22,3,"90.9%","模拟","同上"),
    ("T14","代码Review清单生成器",30,18,1,"96.7%","模拟","同上"),
    ("T15","培训材料大纲生成器",16,35,2,"87.5%","模拟","同上"),
]

HEADER = ["模板ID","模板名称","模拟月使用次数","模拟单次节省(分钟)","模拟返工次数","模拟验收通过率","数据来源","验证方式"]
with open(OUT / "AI效能台账.csv","w",newline="",encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(HEADER); w.writerows(ROWS)

# 汇总指标
total_use = sum(r[2] for r in ROWS)
total_min = sum(r[2]*r[3] for r in ROWS)
total_rework = sum(r[4] for r in ROWS)
avg_pass = round(sum(float(r[5].rstrip('%')) for r in ROWS)/len(ROWS),1)
summary = {
    "统计口径": "15个模板的模拟月度效能汇总",
    "模拟月使用总次数": total_use,
    "模拟累计节省分钟": total_min,
    "模拟累计节省小时": round(total_min/60,1),
    "模拟返工总次数": total_rework,
    "模拟平均验收通过率": f"{avg_pass}%",
    "模拟返工率": f"{round(total_rework/total_use*100,1)}%",
    "数据来源": "模拟/自测数据，非真实企业使用数据",
    "验证方式": "重跑 gen_ledger.py；口径见运营方案与PRD第八节"
}
(OUT/"AI效能台账汇总.json").write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding="utf-8")

readme = ["# AI 应用效能台账（模拟数据）","",
          "## 真实性声明","本台账全部为**模拟/自测数据**，用于演示指标口径与台账结构，",
          "**不代表任何真实企业或真实用户的使用效果**。","",
          "## 文件","- AI效能台账.csv：15 个模板的模拟月度效能明细",
          "- AI效能台账汇总.json：汇总指标", "",
          "## 汇总（模拟）", f"- 月使用总次数：{total_use}",
          f"- 累计节省：{total_min} 分钟（约 {round(total_min/60,1)} 小时）",
          f"- 返工总次数：{total_rework}（模拟返工率 {round(total_rework/total_use*100,1)}%）",
          f"- 平均验收通过率：{avg_pass}%", "",
          "## 验证方式","重跑 `python -X utf8 gen_ledger.py`，数值应一致。",""]
(OUT/"README.md").write_text("\n".join(readme),encoding="utf-8")
print(f"OK: 台账 {len(ROWS)} 条, 月使用 {total_use}, 节省 {total_min}min, 返工率 {round(total_rework/total_use*100,1)}%")
