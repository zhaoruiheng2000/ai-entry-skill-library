# -*- coding: utf-8 -*-
"""
项目4 - 可点 Demo 生成器（零第三方依赖，自包含单页 HTML，无外部 CDN）
生成 06_原型与Demo/skill_library_demo.html
从 templates.json 读取真实模板数据，前端内嵌 JSON 做搜索/分类筛选/详情/复制。
运行：python -X utf8 gen_demo.py
"""
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
SRC = BASE / "02_模板与Skill库" / "templates.json"
OUT = BASE / "06_原型与Demo"
OUT.mkdir(parents=True, exist_ok=True)

templates = json.loads(SRC.read_text(encoding="utf-8"))
data_json = json.dumps(templates, ensure_ascii=False)

html = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>企业 AI 入口 · Skill/模板库 Demo</title>
<style>
  :root{--bg:#f5f7fa;--card:#fff;--ink:#1f2937;--sub:#6b7280;--accent:#2563eb;--line:#e5e7eb;--tag:#eff6ff;--ok:#059669;--warn:#d97706}
  *{box-sizing:border-box;margin:0;padding:0}
  body{font-family:-apple-system,"Segoe UI","Microsoft YaHei",sans-serif;background:var(--bg);color:var(--ink);line-height:1.6}
  .wrap{max-width:1080px;margin:0 auto;padding:24px}
  header{background:linear-gradient(135deg,#1e3a8a,#2563eb);color:#fff;border-radius:14px;padding:28px 32px;margin-bottom:20px}
  header h1{font-size:24px;margin-bottom:6px}
  header p{opacity:.9;font-size:14px}
  .badge{display:inline-block;background:rgba(255,255,255,.18);border-radius:20px;padding:3px 12px;font-size:12px;margin-top:10px}
  .toolbar{display:flex;gap:12px;flex-wrap:wrap;margin-bottom:16px}
  .toolbar input{flex:1;min-width:220px;padding:11px 14px;border:1px solid var(--line);border-radius:8px;font-size:14px}
  .cats{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:16px}
  .cat{padding:6px 14px;border:1px solid var(--line);border-radius:20px;background:var(--card);cursor:pointer;font-size:13px;color:var(--sub)}
  .cat.active{background:var(--accent);color:#fff;border-color:var(--accent)}
  .grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:14px}
  .card{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:18px;cursor:pointer;transition:.15s}
  .card:hover{border-color:var(--accent);box-shadow:0 4px 16px rgba(37,99,235,.1)}
  .card .id{font-size:12px;color:var(--accent);font-weight:700}
  .card h3{font-size:16px;margin:4px 0 8px}
  .card .cat-tag{display:inline-block;background:var(--tag);color:var(--accent);font-size:11px;padding:2px 8px;border-radius:6px}
  .card p{font-size:13px;color:var(--sub);margin-top:8px;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
  .stats{display:flex;gap:14px;font-size:12px;color:var(--sub);margin-top:12px;border-top:1px dashed var(--line);padding-top:10px}
  .mask{display:none;position:fixed;inset:0;background:rgba(0,0,0,.45);align-items:center;justify-content:center;padding:20px;z-index:10}
  .mask.show{display:flex}
  .modal{background:var(--card);border-radius:14px;max-width:760px;width:100%;max-height:86vh;overflow-y:auto;padding:26px}
  .modal h2{font-size:20px;margin-bottom:4px}
  .modal .meta{font-size:12px;color:var(--sub);margin-bottom:16px}
  .sec{margin-bottom:16px}
  .sec h4{font-size:13px;color:var(--accent);border-left:3px solid var(--accent);padding-left:8px;margin-bottom:6px}
  .sec ul,.sec ol{padding-left:20px;font-size:13px;color:#374151}
  .sec li{margin:3px 0}
  .sec .box{background:#f9fafb;border:1px solid var(--line);border-radius:8px;padding:10px 12px;font-size:13px;white-space:pre-wrap}
  .exc{font-size:13px}
  .exc div{padding:4px 0;border-bottom:1px dashed var(--line)}
  .accept li{list-style:none}
  .accept li:before{content:"☑ ";color:var(--ok)}
  .close{float:right;cursor:pointer;font-size:22px;color:var(--sub);line-height:1}
  .btn{background:var(--accent);color:#fff;border:none;border-radius:8px;padding:9px 16px;font-size:13px;cursor:pointer;margin-top:6px}
  .btn:hover{background:#1d4ed8}
  .btn.ghost{background:#fff;color:var(--accent);border:1px solid var(--accent)}
  .foot{text-align:center;color:var(--sub);font-size:12px;margin-top:24px}
  .empty{text-align:center;color:var(--sub);padding:40px;grid-column:1/-1}
</style>
</head>
<body>
<div class="wrap">
  <header>
    <h1>企业 AI 入口 · Skill/模板库</h1>
    <p>场景化模板，开箱即用 —— 每个模板含任务定义 / 输入 / 步骤 / 输出 / 异常处理 / 验收 / 示例</p>
    <span class="badge" id="badge">Demo 演示 · 数据来自模板库</span>
  </header>
  <div class="toolbar">
    <input id="q" placeholder="搜索模板名称、场景、类别…">
  </div>
  <div class="cats" id="cats"></div>
  <div class="grid" id="grid"></div>
  <div class="foot">共 <b id="total">0</b> 个模板 ｜ 点击卡片查看详情 ｜ 本页为静态 Demo，反馈按钮为演示占位</div>
</div>

<div class="mask" id="mask">
  <div class="modal" id="modal"></div>
</div>

<script>
const DATA = __DATA__;
let curCat = "全部";
const cats = ["全部", ...new Set(DATA.map(t=>t.category))];
const catsEl = document.getElementById("cats");
cats.forEach(c=>{
  const el = document.createElement("div");
  el.className = "cat" + (c===curCat?" active":"");
  el.textContent = c;
  el.onclick = ()=>{curCat=c; [...catsEl.children].forEach(x=>x.classList.toggle("active",x.textContent===c)); render();};
  catsEl.appendChild(el);
});
document.getElementById("q").addEventListener("input", render);
document.getElementById("badge").textContent = "Demo 演示 · " + DATA.length + " 个模板";

function render(){
  const q = document.getElementById("q").value.trim().toLowerCase();
  const list = DATA.filter(t=>{
    const catOk = curCat==="全部" || t.category===curCat;
    const qOk = !q || (t.name+t.category+t.task).toLowerCase().includes(q);
    return catOk && qOk;
  });
  document.getElementById("total").textContent = list.length;
  const grid = document.getElementById("grid");
  grid.innerHTML = "";
  if(list.length===0){grid.innerHTML='<div class="empty">没有匹配的模板，换个关键词试试</div>';return;}
  list.forEach(t=>{
    const c = document.createElement("div");
    c.className="card";
    c.innerHTML = '<span class="id">'+t.id+'</span> <span class="cat-tag">'+t.category+'</span>'+
      '<h3>'+t.name+'</h3><p>'+t.task+'</p>'+
      '<div class="stats"><span>输入 '+t.inputs.length+' 项</span><span>步骤 '+t.steps.length+'</span><span>异常 '+t.exceptions.length+'</span><span>验收 '+t.acceptance.length+'</span></div>';
    c.onclick = ()=>openModal(t);
    grid.appendChild(c);
  });
}
function openModal(t){
  const ex = t.exceptions.map(e=>'<div><b>'+e[0]+'</b> → '+e[1]+'</div>').join('');
  const ac = t.acceptance.map(a=>'<li>'+a+'</li>').join('');
  const st = t.steps.map((s,i)=>'<li>'+s+'</li>').join('');
  const ins = t.inputs.map(i=>'<li>'+i+'</li>').join('');
  const html =
    '<span class="close" onclick="closeModal()">×</span>'+
    '<h2>'+t.id+' '+t.name+'</h2>'+
    '<div class="meta">类别：'+t.category+' ｜ 可复用度：直接套用</div>'+
    '<div class="sec"><h4>1. 任务定义</h4><div class="box">'+t.task+'</div></div>'+
    '<div class="sec"><h4>2. 输入要求</h4><ul>'+ins+'</ul></div>'+
    '<div class="sec"><h4>3. 执行步骤</h4><ol>'+st+'</ol></div>'+
    '<div class="sec"><h4>4. 输出规范</h4><div class="box">'+t.output+'</div></div>'+
    '<div class="sec"><h4>5. 异常处理</h4><div class="exc">'+ex+'</div></div>'+
    '<div class="sec"><h4>6. 验收标准</h4><ul class="accept">'+ac+'</ul></div>'+
    '<div class="sec"><h4>7. 示例输入输出</h4><div class="box"><b>输入：</b>'+t.example.input+'</div><br><div class="box"><b>输出：</b>'+t.example.output+'</div></div>'+
    '<button class="btn" onclick="copyTpl()">复制模板全文</button> '+
    '<button class="btn ghost" onclick="alert(\\'Demo占位：反馈已记录（模拟）\\')">提卡点/提场景</button>';
  document.getElementById("modal").innerHTML = html;
  window._cur = t;
  document.getElementById("mask").classList.add("show");
}
function closeModal(){document.getElementById("mask").classList.remove("show");}
function copyTpl(){
  const t = window._cur;
  const txt = '# '+t.name+'\\n\\n任务定义：'+t.task+'\\n\\n输入要求：\\n'+t.inputs.map(x=>'- '+x).join('\\n')+
    '\\n\\n执行步骤：\\n'+t.steps.map((s,i)=>(i+1)+'. '+s).join('\\n')+
    '\\n\\n输出规范：'+t.output+'\\n\\n异常处理：\\n'+t.exceptions.map(e=>'- '+e[0]+' → '+e[1]).join('\\n')+
    '\\n\\n验收标准：\\n'+t.acceptance.map(a=>'- [ ] '+a).join('\\n')+
    '\\n\\n示例输入：'+t.example.input+'\\n\\n示例输出：'+t.example.output;
  if(navigator.clipboard){navigator.clipboard.writeText(txt).then(()=>alert('已复制模板全文'));}
  else{alert('当前环境不支持自动复制，请手动选择文本');}
}
document.getElementById("mask").onclick = e=>{if(e.target.id==="mask")closeModal();};
render();
</script>
</body>
</html>
""".replace("__DATA__", data_json)

(OUT / "skill_library_demo.html").write_text(html, encoding="utf-8")
print(f"OK: Demo 生成 {len(html)} 字节, 内嵌 {len(templates)} 个模板")
