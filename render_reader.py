"""Regenerate the standalone reading page from the saved notebook. Requires Markdown."""
import html
import json
from pathlib import Path
import re
import sys

import markdown

ROOT = Path(__file__).resolve().parent
NOTEBOOK = ROOT / "md-prework.ipynb"


def text(value):
    return "".join(value) if isinstance(value, list) else value


def prose(cell):
    value = text(cell["source"])
    label = cell.get("metadata", {}).get("course", {}).get("label")
    if label and value.startswith("### " + label + "\n"):
        value = value.split("\n", 1)[1].lstrip()
    for name, data in cell.get("attachments", {}).items():
        mime, encoded = next(iter(data.items()))
        value = value.replace("attachment:" + name, f"data:{mime};base64,{text(encoded)}")
    return markdown.markdown(value, extensions=["fenced_code", "tables", "sane_lists"])


def render():
    book = json.loads(NOTEBOOK.read_text(encoding="utf-8"))
    template = (ROOT / "reader-template.html").read_text(encoding="utf-8")
    page = []
    navigation = []
    hero_plot = ""
    opening = ""
    brand_mark = ""
    title = book["metadata"]["course"]["title"]
    lead = book["metadata"]["course"]["lead"]
    active = None
    for cell in book["cells"]:
        meta = cell.get("metadata", {}).get("course", {})
        role = meta.get("role", "body")
        if role in {"setup", "notebook-guide", "title"}:
            continue
        if role == "brand":
            asset = cell["attachments"]["company-logo.png"]["image/png"]
            brand_mark = "data:image/png;base64," + text(asset)
            continue
        if role == "opening":
            opening = prose(cell)
            continue
        if role == "section":
            anchor = meta["anchor"]
            name = meta["title"]
            navigation.append(f'<a href="#{anchor}">{html.escape(name)}</a>')
            if anchor == "start":
                continue
            if active is not None:
                page.append("</section>")
            active = anchor
            page.append(f'<section class="chapter" id="{active}" aria-label="{html.escape(name)}">')
        if cell["cell_type"] == "markdown":
            body = prose(cell)
            if role == "section" and active.startswith("unit-"):
                body = re.sub(r"(<h2>)([1-6] ·)", r'\1<span class="chapter-number">\2</span>', body, count=1)
            if role in {"answer", "optional"}:
                label = html.escape(meta.get("label", "展开参考回答" if role == "answer" else "选读"))
                body = f'<details class="{role}"><summary>{label}</summary><div>{body}</div></details>'
            page.append(body)
        elif role == "demo":
            result = next((o["data"]["text/html"] for o in cell.get("outputs", [])
                           if "text/html" in o.get("data", {})), None)
            if not result:
                raise ValueError(f"Run and save the interactive cell in {active} before exporting.")
            frame = text(result)
            resize_script = """<script>addEventListener('message',e=>{if(e.source===parent&&e.data==='md-measure'){const b=document.body,c=getComputedStyle(b);parent.postMessage({type:'md-prework-size',height:Math.ceil(b.getBoundingClientRect().height+(parseFloat(c.marginTop)||0)+(parseFloat(c.marginBottom)||0))},'*')}})</script>"""
            frame = frame.replace("&lt;/body&gt;", html.escape(resize_script, quote=True) + "&lt;/body&gt;", 1)
            experiment = '<div class="experiment">'+frame+'</div>'
            if meta.get("placement") == "hero":
                hero_plot = experiment
            else:
                page.append(experiment)
        elif cell["cell_type"] == "code":
            source = html.escape(text(cell["source"]))
            out = "".join(text(o.get("text", o.get("data", {}).get("text/plain", ""))) for o in cell.get("outputs", []))
            page.append('<details class="python"><summary>查看 Python 小实验与运行结果</summary>'
                        f'<pre><code>{source}</code></pre><pre class="out">{html.escape(out.rstrip())}</pre></details>')
    if active is not None:
        page.append("</section>")
    if not all((brand_mark, hero_plot, opening)):
        raise ValueError("The course logo, opening prediction, and its introduction are required.")
    slots = {"TITLE": html.escape(title), "LEAD": html.escape(lead),
             "LOGO": brand_mark, "COMPANY": html.escape(book["metadata"]["course"]["company"], quote=True),
             "FIGURE": hero_plot, "OPENING": opening, "NAV": "".join(navigation), "ARTICLE": "\n".join(page)}
    output = re.sub(r"@@([A-Z]+)@@", lambda match: slots[match.group(1)], template)
    (ROOT / "index.html").write_text(output, encoding="utf-8")
    print(f"Rendered {len(navigation)} sections from {NOTEBOOK.name}.")


if __name__ == "__main__":
    render()
