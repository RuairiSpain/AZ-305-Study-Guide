import re, sys, html, json, pathlib, zipfile, urllib.parse, runpy
import markdown
from pygments import highlight
from pygments.lexers import get_lexer_by_name, TextLexer
from pygments.formatters import HtmlFormatter
ROOT = pathlib.Path(__file__).parent; EXAM = "az305"; R = ROOT; L = R/"labs"; OUT = R/"docs"
REPO = "https://github.com/RuairiSpain/AZ-305-Study-Guide"
CFG = runpy.run_path(str(R/"meta.py")); SITE = json.loads((R/"site.json").read_text()); LABS = CFG["LABS"]
FMT = HtmlFormatter(nowrap=True)
LEX = {"python":"python","sql":"sql","tsql":"tsql","bash":"bash","kusto":"kql","kql":"kql","yaml":"yaml","yml":"yaml",
       "powerquery":"text","dax":"text","json":"json","sh":"bash","py":"python","text":"text"}
def lex(lang):
    try: return get_lexer_by_name(LEX.get(lang, "text"))
    except Exception: return TextLexer()
def code(src, lang, label=None):
    return (f'<div class="code"><div class="bar"><span>{html.escape(label or lang)}</span>'
            f'<button class="copy">Copy</button></div><pre class="hl"><code>{highlight(src, lex(lang), FMT)}</code></pre></div>')


EXT = {".py":"python",".sh":"bash",".yml":"yaml",".bicep":"text",".json":"json",".jsonl":"json",".csv":"text",".md":"text",".txt":"text"}
for k,(t,d) in LABS.items():
    files = sorted(str(p.relative_to(L/k)) for p in (L/k).rglob("*") if p.is_file() and p.name!="README.md" and "__pycache__" not in p.parts)
    (L/k/"README.md").write_text(f"# {t}\n\n{d}\n\nFiles:\n\n" + "".join(f"- `{f}`\n" for f in files) + "\nSynthetic data.\n")
def lab_block(k):
    t,d = LABS[k]; out=[]
    for p in sorted((L/k).rglob("*")):
        if not p.is_file() or p.name=="README.md" or "__pycache__" in p.parts or ".pytest_cache" in p.parts: continue
        rel=str(p.relative_to(L/k))
        out.append(f'<details class="file"><summary>{html.escape(rel)}</summary>{code(p.read_text(),EXT.get(p.suffix,"text"),rel)}</details>')
    return (f'<section class="lab"><div class="labhead"><div><strong>Lab: {html.escape(t)}</strong><p>{html.escape(d)}</p>'
            f'<a href="{REPO}/tree/main/labs/{k}">labs/{k} on GitHub</a></div><label class="done"><input type="checkbox" data-key="{k}"> Lab done</label></div>{"".join(out)}</section>')
def quiz(src):
    out=[]; q=None
    for line in src.strip().splitlines():
        if line.startswith("Q: "): q={"q":line[3:],"o":[]}; out.append(q)
        elif line[:2] in ("- ","* "): q["o"].append((line[2:], line[0]=="*"))
        elif line.startswith("E: "): q["e"]=line[3:]
    h='<div class="quiz"><h4>Check yourself</h4>'
    for q in out:
        # rotate options so the right answer is not always in the same place
        n=len(q["q"])%len(q["o"]); opts=q["o"][n:]+q["o"][:n]
        h+=f'<fieldset><legend>{html.escape(q["q"])}</legend>'
        h+="".join(f'<button class="opt" data-ok="{int(ok)}">{html.escape(o)}</button>' for o,ok in opts)
        h+=f'<p class="why" hidden>{html.escape(q["e"])}</p></fieldset>'
    return h+"</div>"


def link(m):
    kind,path=m.group(1),m.group(2)
    if kind=="learn": return f"](https://learn.microsoft.com/en-us/{path})"
    if kind=="gd": return f"](https://docs.github.com/en/copilot/{path})"
    owner,repo,*rest=path.split("/")
    mode="blob" if re.search(r"\.\w+$",path) else "tree"
    return f"](https://github.com/{owner}/{repo}/{mode}/main/{urllib.parse.quote('/'.join(rest))})"
def render(body):
    stash=[]
    def keep(h): stash.append(h); return f"\n\nSTASH{len(stash)-1}X\n\n"
    def fence(m):
        lang, attrs, src = m.group(1), m.group(2), m.group(3)
        title = re.search(r"title=(.+)", attrs); title = title.group(1).strip() if title else None
        if lang=="mermaid": return keep(f'<div class="diagram"><pre class="mermaid">{html.escape(src)}</pre></div>')
        if lang=="quiz": return keep(quiz(src))
        if lang=="expected": return keep(f'<details class="expected"><summary>Expected output</summary><pre>{html.escape(src)}</pre></details>')
        return keep(code(src, lang or "text", title))
    FENCE=re.compile(r"^```(\w*)([^\n]*)\n(.*?)^```\s*$", re.M|re.S)
    def tabs(m):
        panes=[]
        for f in FENCE.finditer(m.group(1)):
            title=re.search(r"title=(.+)",f.group(2)).group(1).strip()
            panes.append((title, code(f.group(3), f.group(1), title)))
        h='<div class="tabs"><div class="tabbar">'+"".join(f'<button data-tab="{html.escape(t)}">{html.escape(t)}</button>' for t,_ in panes)+"</div>"
        h+="".join(f'<div class="pane" data-tab="{html.escape(t)}">{c}</div>' for t,c in panes)+"</div>"
        return keep(h)
    body=re.sub(r"^:::tabs\n(.*?)^:::\s*$", tabs, body, flags=re.M|re.S)
    body=FENCE.sub(fence, body)
    body=re.sub(r"^@lab (\w+)\s*$", lambda m: keep(lab_block(m.group(1))), body, flags=re.M)
    body=re.sub(r"\]\((learn|gd|gh):([^)]+)\)", link, body)
    body=re.sub(r"^Read: (.*)$", lambda m: keep('<p class="read"><b>Read:</b> '+markdown.markdown(m.group(1))[3:-4]+"</p>"), body, flags=re.M)
    out=markdown.markdown(body, extensions=["tables"])
    out=re.sub(r"<p>STASH(\d+)X</p>", lambda m: stash[int(m.group(1))], out)
    return out.replace("<table>",'<div class="tw"><table>').replace("</table>","</table></div>")


def parse_quiz(src):
    out=[]
    for line in src.strip().splitlines():
        if line.startswith("Q: "): out.append({"q":line[3:],"o":[]})
        elif line[:2] in ("- ","* "): out[-1]["o"].append([line[2:], line[0]=="*"])
        elif line.startswith("E: "): out[-1]["e"]=line[3:]
    for q in out: assert sum(o[1] for o in q["o"])==1, q
    return out
parts=[]
for f in sorted((R/"content").glob("p*.md")):
    chunks=re.split(r"(?m)^=== ", f.read_text())
    num,title,weight=chunks[0].strip().lstrip("# ").split("|")
    topics=[]; qs=[]
    for c in chunks[1:]:
        head,_,body=c.partition("\n"); tid,tt=head.split("|")
        m=re.search(r"^```objectives\n(.*?)^```\n",body,re.M|re.S)
        objs=m.group(1).strip().splitlines(); body=body[:m.start()]+body[m.end():]
        for q in re.findall(r"^```quiz\n(.*?)^```",body,re.M|re.S): qs+=parse_quiz(q)
        topics.append((tid,tt,objs,render(body)))
    parts.append((num,title,weight,topics,qs))
def objbox(tid,objs):
    return "".join(f'<label><input type="checkbox" data-key="obj-{tid}-{i}"> {html.escape(o)}</label>' for i,o in enumerate(objs))
nav="";arts="";check=""
for num,title,weight,topics,_ in parts:
    nav+=f'<div class="part"><h3>{num}. {title}<span class="weight">{weight} of the exam</span></h3>'
    check+=f"<h2>{num}. {title} ({weight})</h2>"
    for tid,tt,objs,body in topics:
        sid="t-"+tid.replace(".","-")
        nav+=f'<a href="#{sid}" data-id="{sid}"><span class="tick"></span>{tid} {html.escape(tt)}</a>'
        check+=f'<p><a href="#{sid}">{tid} {html.escape(tt)}</a></p><div class="objs">{objbox(tid,objs)}</div>'
        arts+=(f'<article id="{sid}" hidden><p class="crumb">Domain {num}: {title} ({weight})</p><h1>{tid} {html.escape(tt)}</h1>'
               f'<div class="objs"><b>Exam objectives, tick when you can do them</b>{objbox(tid,objs)}</div>{body}'
               f'<div class="foot"><label class="done"><input type="checkbox" data-key="{sid}"> Topic done</label><span class="pn"></span></div></article>')
    nav+="</div>"
BANK=[{"name":p[1],"take":min(take,len(p[4])),"qs":p[4]} for p,take in zip(parts,SITE["take"])]
total=sum(d["take"] for d in BANK)
rows="".join(f"<tr><td>{n}. {t}</td><td>{w}</td><td>{len(tp)}</td></tr>" for n,t,w,tp,_ in parts)
home=f"""<article id="home" hidden><h1>{SITE["heading"]}</h1>{SITE["intro"]}
<div class="tw"><table><tr><th>Domain</th><th>Weight</th><th>Topics</th></tr>{rows}</table></div>
<div class="diagram"><pre class="mermaid">flowchart LR
  A[Read a topic] --> B[Do the lab] --> C[Answer the questions] --> D[Tick objectives] --> E[Practice exam]</pre></div>
{SITE["notes"]}<p><a href="#t-1-1">Start with 1.1</a></p></article>
<article id="objectives" hidden><h1>Objective checklist</h1><p>Every objective in the official study guide, grouped and shortened. Ticks stay in this browser.</p>{check}</article>
<article id="decide" hidden><h1>Decision helper</h1><p>For the "which one should you use" questions.</p><p>"""+"".join(f'<button data-tree="{k}">{v}</button> ' for k,v in SITE["trees"].items())+f"""</p><div class="tree" id="tree" aria-live="polite"></div></article>
<article id="mock" hidden><h1>Practice exam</h1><p>{total} questions drawn from the topic quizzes, weighted by domain. These are original practice questions, not real exam questions, and you will have seen them in the topics.</p><p><button id="newmock">New paper</button></p><div class="quiz" id="paper"></div><p><button id="markmock">Mark my answers</button></p><div id="score"></div></article>
"""
css_hl = HtmlFormatter(style="friendly").get_style_defs(".hl")
css_dk = HtmlFormatter(style="github-dark").get_style_defs(".hl")
css_dk = "\n".join(l for l in css_dk.splitlines() if l.startswith(".hl"))
out=(ROOT/"template.html").read_text()
for a,b_ in [("{{TITLE}}",SITE["title"]),("{{DESC}}",SITE["desc"]),("{{PREFIX}}",EXAM),("{{NLABS}}",str(len(LABS))),
             ("{{TREES}}",(R/"trees.js").read_text()),("{{BANK}}",json.dumps(BANK).replace("</","<\\/")),
             ("/*HL_LIGHT*/",css_hl),("/*HL_DARK*/","@media (prefers-color-scheme:dark){"+css_dk+"}"),
             ("<!--HOME-->",home),("<!--NAV-->",nav),("<!--ARTICLES-->",arts)]:
    out=out.replace(a,b_)
OUT.mkdir(exist_ok=True); (OUT/".nojekyll").write_text(""); (OUT/"index.html").write_text(out)
with zipfile.ZipFile(OUT/f"{EXAM}-labs.zip","w",zipfile.ZIP_DEFLATED) as z:
    for p in sorted(L.rglob("*")):
        if p.is_file() and "__pycache__" not in p.parts and ".pytest_cache" not in p.parts:
            z.write(p, pathlib.Path(f"{EXAM}-labs")/p.relative_to(L))
    z.writestr(f"{EXAM}-labs/requirements.txt", CFG["REQUIREMENTS"])
print(EXAM, sum(len(p[3]) for p in parts),"topics", total,"mock qs", sum(len(p[4]) for p in parts),"bank", len(out)//1024,"KB",
      "prose words", sum(len(re.sub(r"```.*?```","",f.read_text(),flags=re.S).split()) for f in (R/"content").glob("p*.md")))
