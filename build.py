# Run: python build.py  (needs pandoc). Regenerates index.html and posts/*.html
import subprocess, re, html, pathlib
C = [  # (slug, title, code, kind, file, blurb)
 ("artificial-intelligence","Artificial Intelligence","CSAL3242","Theory","Artificial_Intelligence","Search strategies, knowledge representation, first order logic, neural networks and genetic algorithms."),
 ("artificial-intelligence-lab","Artificial Intelligence Lab","CSAL3241","Lab","Artificial_Intelligence_Lab","Hands-on practice applying AI techniques to real problems."),
 ("information-security","Information Security","CSIS2022","Theory","Information_Security","Security threats, defences, cryptography and incident response."),
 ("information-security-lab","Information Security Lab","NS 312","Lab","Information_Security_Lab_Outline","Practical security work with Wireshark and Linux."),
 ("operating-systems","Operating Systems","CACS-3553","Theory","Operating_Systems","Processes, memory, scheduling and file systems with UNIX/Linux."),
 ("operating-systems-lab","Operating Systems Lab","CSCS3551","Lab","Operating_Systems__Lab_","C programming exercises on UNIX/Linux."),
 ("programming-for-ai","Programming for Artificial Intelligence","—","Theory","Programming_For_Artificial_Intelligence","Python, NumPy, Pandas and Scikit-Learn for AI."),
 ("technical-and-report-writing","Technical and Report Writing","—","Theory","Technical_and_Report_Writing","Technical communication, reports, proposals and presentations."),
 ("web-technology","Web Technology","CSSE4163","Theory","Web_Technology","HTML, CSS, Bootstrap, modern JavaScript and React.js."),
]
SITE = "Semester Outlines"
def page(title, body, root=""):
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} · {SITE}</title><link rel="stylesheet" href="{root}style.css"></head><body>
<header><a class="brand" href="{root}index.html">📚 {SITE}</a></header><main>{body}</main>
<footer>Course outlines · download links are on every page</footer></body></html>'''
cards = ""
for slug, title, code, kind, f, blurb in C:
    txt = pathlib.Path(f"src/{f}.md").read_text(encoding="utf-8")
    txt = re.sub(r"\A\s*\|.*?\n\n", "", txt, count=1, flags=re.S)  # drop title table
    body = subprocess.run(["pandoc","-f","markdown","-t","html"], input=txt, capture_output=True, text=True).stdout
    body = body.replace("<table>", '<div class="tw"><table>').replace("</table>", "</table></div>")
    ext = "docx"
    dl = f'<a class="btn" href="../files/{f}.{ext}" download>⬇ Download outline (.docx)</a>'
    if f == "Information_Security_Lab_Outline":
        dl += ' <a class="btn alt" href="../files/Information_Security_Lab_Outline.doc" download>⬇ Original (.doc)</a>'
    post = f'<a href="../index.html">← All courses</a><article><span class="tag {kind.lower()}">{kind}</span><h1>{html.escape(title)}</h1><p class="meta">Course code: {code}</p><div class="dl">{dl}</div>{body}<div class="dl">{dl}</div></article>'
    pathlib.Path(f"posts/{slug}.html").write_text(page(title, post, "../"), encoding="utf-8")
    cards += f'<a class="card" href="posts/{slug}.html"><span class="tag {kind.lower()}">{kind}</span><h2>{html.escape(title)}</h2><p>{blurb}</p><span class="more">Read outline →</span></a>'
idx = f'<section class="hero"><h1>Semester Course Outlines</h1><p>Read each outline online or download it as a file.</p></section><div class="grid">{cards}</div>'
pathlib.Path("index.html").write_text(page("Home", idx), encoding="utf-8")
print("built", len(C), "posts")
