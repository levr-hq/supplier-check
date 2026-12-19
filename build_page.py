import json, sys, html
src = sys.argv[1]
data = json.load(open(f"{src}/registries.json"))
payload = json.dumps(data["registries"], ensure_ascii=False).replace("</", "<\\/")
page = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Supplier Check: is your supplier real?</title>
<meta name="description" content="Check any supplier on its country's official company register in 10 minutes. Free, no signup. Built by LEVR.">
<style>
:root{--bg:#0B0B0C;--panel:#151517;--line:#2A2A2E;--text:#F2F2F0;--muted:#A3A3A8;--lime:#C6FF00}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--text);font:16px/1.55 Inter,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
main{max-width:760px;margin:0 auto;padding:40px 20px 60px}
.eyebrow{color:var(--lime);font-size:13px;letter-spacing:.12em;text-transform:uppercase;font-weight:600}
h1{font-size:clamp(30px,6vw,46px);line-height:1.08;margin:10px 0 12px;font-weight:800;letter-spacing:-.02em}
h2{font-size:20px;margin:40px 0 12px}
p.lead{color:var(--muted);font-size:18px;margin:0 0 28px}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chips button{background:var(--panel);color:var(--text);border:1px solid var(--line);border-radius:999px;padding:9px 15px;font:inherit;font-size:15px;cursor:pointer}
.chips button[aria-pressed="true"]{background:var(--lime);color:#0B0B0C;border-color:var(--lime);font-weight:600}
.chips button:focus-visible,a:focus-visible,summary:focus-visible,input:focus-visible{outline:2px solid var(--lime);outline-offset:2px}
.card{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:22px;margin-top:16px}
.card h3{margin:0 0 4px;font-size:19px}
.meta{color:var(--muted);font-size:14px}
.card ul{margin:10px 0 0;padding-left:20px}
.tip{border-left:3px solid var(--lime);padding:8px 12px;margin-top:14px;background:#1C1C1F;font-size:15px}
.btn{display:inline-block;margin-top:16px;background:var(--lime);color:#0B0B0C;text-decoration:none;font-weight:700;padding:11px 18px;border-radius:10px}
.note{color:var(--muted);font-size:14px;margin-top:14px}
ol.steps{list-style:none;padding:0;margin:0;counter-reset:s}
ol.steps li{display:flex;gap:12px;align-items:flex-start;padding:12px 0;border-bottom:1px solid var(--line)}
ol.steps input{width:20px;height:20px;margin-top:3px;accent-color:var(--lime);flex:none}
ol.steps label{cursor:pointer}
#done{color:var(--lime);font-weight:600;margin-top:12px;min-height:1.5em}
details{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:14px 18px;margin-top:10px}
summary{cursor:pointer;font-weight:600}
details p{color:var(--muted);margin:8px 0 0}
footer{margin-top:48px;padding-top:20px;border-top:1px solid var(--line);color:var(--muted);font-size:14px}
footer strong{color:var(--text)}
footer a{color:var(--text)}
</style>
</head>
<body>
<main>
<div class="eyebrow">Supplier Check</div>
<h1>Is your supplier real?</h1>
<p class="lead">Check them on their country's official company register in 10 minutes. Free, no signup.</p>

<h2>1. Pick the supplier's country</h2>
<div class="chips" role="group" aria-label="Country" id="chips"></div>
<div id="result" aria-live="polite"></div>

<h2>2. Run the 10-minute check</h2>
<ol class="steps" id="steps"></ol>
<div id="done" aria-live="polite"></div>

<h2>3. Know the warning signs</h2>
<div id="flags"></div>

<footer>
<p>Built by <strong>LEVR</strong>, a company-intelligence platform that only keeps what survives verification. Research by <strong>Sorsly</strong> (@sorsly.hq), which finds and checks suppliers for small brands.</p>
<p>Registers last checked __CHECKED__. This is general information, not legal or financial advice. Data CC BY 4.0, code MIT. <a href="https://github.com/levr-hq/supplier-check">Source and corrections on GitHub</a>.</p>
</footer>
</main>
<script>
const R = __DATA__;
const STEPS = [
 "Ask for the exact legal name and registration number.",
 "Search that number on the official register for its country.",
 "Match the name, address and age on the register with what they told you.",
 "Look up the address on a map. Does it look like what they claim?",
 "Ask for a short video call or a live video of the factory floor.",
 "Pay only to a bank account in the company's own legal name."
];
const FLAGS = [
 ["Dates don't match","The founding year on the form differs from the About text, or the register shows a younger company than it claims."],
 ["\"Audited\" with no report number","A real audit names who did it and gives a number you can look up."],
 ["Sizes change between pages","Factory area or staff count is different in different places."],
 ["Office room, big factory claim","Could be a sales office. Ask where the factory is."],
 ["Bank account in another name","Stop and ask why before you pay anything."],
 ["Payment details changed by email","Call them on a number you found yourself first."]
];
const el = (t,a={},c=[]) => {const e=document.createElement(t);for(const k in a){k==="text"?e.textContent=a[k]:e.setAttribute(k,a[k])}c.forEach(x=>e.append(x));return e};
const chips=document.getElementById("chips"), out=document.getElementById("result");
function show(i){
 [...chips.children].forEach((b,j)=>b.setAttribute("aria-pressed",String(i===j)));
 const r=R[i]; out.innerHTML="";
 const card=el("div",{class:"card"});
 card.append(el("h3",{text:r.name}));
 card.append(el("div",{class:"meta",text:r.language+(r.free===true?" · free":"")}));
 card.append(el("p",{text:"Search by: "+r.search_by}));
 card.append(el("div",{class:"meta",text:"What you can see:"}));
 card.append(el("ul",{},r.you_can_see.map(s=>el("li",{text:s}))));
 if(r.tip) card.append(el("div",{class:"tip",text:r.tip}));
 if(r.url) card.append(el("a",{class:"btn",href:r.url,target:"_blank",rel:"noopener",text:"Open the register"}));
 card.append(el("p",{class:"note",text:"A register shows a company exists. It doesn't show that the person writing to you works there."}));
 out.append(card);
}
R.forEach((r,i)=>{const b=el("button",{type:"button","aria-pressed":"false",text:r.country});b.onclick=()=>show(i);chips.append(b)});
const steps=document.getElementById("steps"), done=document.getElementById("done");
STEPS.forEach((s,i)=>{const id="s"+i;const cb=el("input",{type:"checkbox",id});cb.onchange=()=>{const n=steps.querySelectorAll("input:checked").length;done.textContent=n===STEPS.length?"All six done. You've checked more than most buyers ever do.":""};steps.append(el("li",{},[cb,el("label",{for:id,text:s})]))});
const flags=document.getElementById("flags");
FLAGS.forEach(([t,d])=>flags.append(el("details",{},[el("summary",{text:t}),el("p",{text:d})])));
show(0);
</script>
</body>
</html>"""
page = page.replace("__DATA__", payload).replace("__CHECKED__", "14 Dec 2026")
open(f"{src}/index.html","w").write(page)
print("ok", len(page))
