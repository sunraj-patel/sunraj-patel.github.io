import json, math, html, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from content import *

OUT = '/home/user/v3'
esc = lambda s: html.escape(s, quote=True)
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wdth,wght@12..96,75..100,400..800&family=Source+Serif+4:ital,opsz,wght@0,8..60,400..700;1,8..60,400&display=swap" rel="stylesheet">')
THEME_INIT = "<script>(function(){var t=localStorage.getItem('theme');if(!t)t=matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';document.documentElement.dataset.theme=t;})();</script>"
FAV = "<link rel=\"icon\" href=\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%2315212b'/%3E%3Cpath d='M12 46 C 24 44, 30 20, 52 16' fill='none' stroke='%238ea3ff' stroke-width='5' stroke-linecap='round'/%3E%3Ccircle cx='18' cy='42' r='4' fill='%23f5f6f3'/%3E%3Ccircle cx='28' cy='32' r='4' fill='%23f5f6f3'/%3E%3C/svg%3E\">"

RESUMES = [
    ('research', 'Research CV', 'Computational materials and scientific ML, for research groups and graduate programs.', 'resumes/sunraj-patel-research.pdf'),
    ('ml', 'ML / AI / DS resume', 'Modelling, evaluation and LLM systems, for ML, applied-AI and data science roles.', 'resumes/sunraj-patel-ml-ai-ds.pdf'),
    ('systems', 'SDE resume', 'PyTorch internals, C++ systems and production ML services, for software and ML-infrastructure roles.', 'resumes/sunraj-patel-sde.pdf'),
    ('product', 'Product resume', 'End-to-end delivery and evaluation judgement, for product, program and analyst roles.', 'resumes/sunraj-patel-product.pdf'),
]

def head(title, desc, depth=0, og=True):
    p = '../' * depth
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="theme-color" content="#f5f6f3" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0f161d" media="(prefers-color-scheme: dark)">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="website">
<meta property="og:image" content="https://sunraj-patel.github.io/img/og.png">
<meta name="twitter:card" content="summary_large_image">
{THEME_INIT}
{FONTS}
<link rel="stylesheet" href="{p}site.css">
{FAV}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="bar">
  <div class="wrap">
    <a class="mark" href="{p}index.html">Sunraj Patel</a>
    <nav class="links" aria-label="Sections">
      <a href="{p}index.html#work">Projects</a>
      <a href="{p}index.html#thread">Research</a>
      <a href="{p}index.html#papers">Publications</a>
      <a href="{p}index.html#about">Background</a>
      <a href="{p}index.html#resumes">Resumes</a>
    </nav>
    <div class="tools">
      <button class="kbtn" data-palette aria-label="Search the site"><svg aria-hidden="true" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="6.5"/><path d="m16 16 4.5 4.5"/></svg><span class="kl">Search</span><kbd>⌘K</kbd></button>
      <button class="kbtn theme" aria-label="Switch light or dark mode"><svg class="sun" aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="12" r="4.2"/><path d="M12 2.5v2.2M12 19.3v2.2M2.5 12h2.2M19.3 12h2.2M5.3 5.3l1.6 1.6M17.1 17.1l1.6 1.6M5.3 18.7l1.6-1.6M17.1 6.9l1.6-1.6"/></svg><svg class="moon" aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/></svg></button>
    </div>
  </div>
</header>
<main id="main">
'''

def foot(depth=0):
    p = '../' * depth
    items = [{'t': 'Home', 's': 'Page', 'h': p + 'index.html'},
             {'t': 'Selected work', 's': 'Section', 'h': p + 'index.html#work'},
             {'t': 'Research thread', 's': 'Section', 'h': p + 'index.html#thread'},
             {'t': 'Papers', 's': 'Section', 'h': p + 'index.html#papers'},
             {'t': 'Experience and education', 's': 'Section', 'h': p + 'index.html#about'},
             {'t': 'Contact', 's': 'Section', 'h': p + 'index.html#contact'}]
    items += [{'t': v['title'], 's': 'Project', 'h': f'{p}work/{k}.html'} for k, v in PROJECTS.items()]
    items += [{'t': r[1], 's': 'PDF', 'h': p + r[3]} for r in RESUMES]
    items += [{'t': 'GitHub', 's': 'Link', 'h': 'https://github.com/sunraj-patel'}, {'t': 'LinkedIn', 's': 'Link', 'h': 'https://www.linkedin.com/in/sunraj-patel-b55a80196/'}, {'t': 'Email', 's': 'Link', 'h': 'mailto:sunrajp23@iitk.ac.in'}]
    return f'''</main>
<footer><div class="wrap"><span>© 2026 Sunraj Patel. Last updated December 2026.</span><span><a href="https://github.com/sunraj-patel">GitHub</a> · <a href="https://www.linkedin.com/in/sunraj-patel-b55a80196/">LinkedIn</a> · <a href="mailto:sunrajp23@iitk.ac.in">Email</a></span></div></footer>
<dialog class="palette" id="palette" aria-label="Search the site"><input type="search" placeholder="Jump to a project, section or resume" aria-label="Search"><ul></ul></dialog>
<dialog class="zoom" id="zoom" aria-label="Figure"><img alt=""><p></p></dialog>
<script>window.PALETTE={json.dumps(items)};</script>
<script src="{p}site.js" defer></script>
</body>
</html>'''

# ---------------- hero figure ----------------
def hero_svg():
    W, H = 600, 360; x0, x1, yt, yb = 34, 586, 26, 300
    f = lambda x: math.sin(2 * math.pi * 1.15 * x) * math.exp(-0.7 * x)
    df = lambda x: (f(x + 1e-4) - f(x - 1e-4)) / 2e-4
    cut = 0.46
    plain = lambda x: f(x) if x <= cut else f(x) - 4.2 * (x - cut) ** 2
    phys = lambda x: f(x) + 0.035 * math.sin(11 * x)
    X = lambda x: x0 + (x1 - x0) * x
    Y = lambda y: yb - (max(min(y, 1.5), -1.5) + 1.5) / 3 * (yb - yt)
    def path(fn, a=0.0, b=1.0, n=160):
        pts = [(X(a + (b - a) * i / n), Y(fn(a + (b - a) * i / n))) for i in range(n + 1)]
        L = sum(math.dist(pts[i], pts[i + 1]) for i in range(n))
        return 'M' + ' L'.join(f'{px:.1f} {py:.1f}' for px, py in pts), L
    tp, _ = path(f); pp, pl = path(plain); hp, hl = path(phys)
    noise = [0.06, -0.05, 0.08, -0.03, 0.04, -0.07, 0.05, -0.04, 0.03, -0.06]
    dots = ''.join(f'<circle class="hx-dot" cx="{X(x):.1f}" cy="{Y(f(x) + n):.1f}" r="4.2"/>' for x, n in zip([0.03 + 0.045 * i for i in range(10)], noise))
    cx = X(cut)
    return f'''<svg viewBox="0 0 {W} {H}" role="img" aria-labelledby="hx-t hx-d">
  <title id="hx-t">Schematic: two models fitted to the same data</title>
  <desc id="hx-d">Both models match the training points on the left. Beyond them, the plain fit curves away from the true function while the physics-informed model stays on it.</desc>
  <rect class="hx-train" x="{x0}" y="{yt}" width="{cx - x0:.1f}" height="{yb - yt}" rx="6"/>
  <rect class="hx-ood" x="{cx:.1f}" y="{yt}" width="{x1 - cx:.1f}" height="{yb - yt}" rx="6"/>
  <text class="hx-zone" x="{x0 + 10}" y="{yt + 20}">Seen in training</text>
  <text class="hx-zone" x="{cx + 10:.1f}" y="{yt + 20}">Outside the data</text>
  <line class="hx-axis" x1="{x0}" y1="{yb}" x2="{x1}" y2="{yb}"/>
  <path class="hx-truth" d="{tp}"/>
  <path class="hx-plain draw" style="--len:{pl:.0f}" d="{pp}"/>
  <path class="hx-phys draw" style="--len:{hl:.0f}" d="{hp}"/>
  {dots}
  <text class="hx-lab plain" x="{X(0.97):.1f}" y="{Y(plain(0.97)) + 22:.1f}" text-anchor="end">Plain fit</text>
  <text class="hx-lab phys" x="{X(0.97):.1f}" y="{Y(phys(0.97)) - 16:.1f}" text-anchor="end">With physics built in</text>
  <text class="hx-zone" x="{x0}" y="{H - 30}">Input</text>
</svg>'''

# ---------------- charts ----------------
def chart(kind):
    if kind == 'engine':
        return '''<figure class="chart" data-chart="engine">
  <div class="ch-top"><h4>4-bit decode throughput, tokens/s</h4>
    <div class="seg" role="group" aria-label="Requests"><button aria-pressed="true" data-k="1">1 request</button><button aria-pressed="false" data-k="8">8 requests</button></div></div>
  <div class="hbar"><span>mlx_lm</span><span class="tr"><span class="fl" data-1="326" data-8="1494"></span></span><span class="v">326</span></div>
  <div class="hbar me"><span>This engine</span><span class="tr"><span class="fl" data-1="220" data-8="823"></span></span><span class="v">220</span></div>
  <div class="hbar"><span>llama.cpp q4_k_m</span><span class="tr"><span class="fl" data-1="196" data-8="485"></span></span><span class="v">196</span></div>
  <figcaption>M3 Pro, 18 GB, Qwen2.5-0.5B, prompt 256 and 128 generated tokens, decode phase only. Eight requests shows total throughput. MLX and GGUF 4-bit formats differ.</figcaption>
</figure>'''
    if kind == 'split':
        return '''<figure class="chart" data-chart="split">
  <div class="ch-top"><h4>Test R² for power conversion efficiency</h4>
    <div class="seg" role="group" aria-label="Split"><button aria-pressed="true" data-k="r">Random split</button><button aria-pressed="false" data-k="g">Hold out papers</button></div></div>
  <div class="vbars">
    <div class="vb"><span class="val">0.632</span><span class="col" data-r="0.632" data-g="0.416"></span></div>
    <div class="vb"><span class="val">0.603</span><span class="col" data-r="0.603" data-g="0.300"></span></div>
    <div class="vb"><span class="val">0.659</span><span class="col" data-r="0.659" data-g="0.413"></span></div>
  </div>
  <div class="vlabels"><span>All devices</span><span>p-i-n</span><span>n-i-p</span></div>
  <figcaption>CatBoost–XGBoost ensemble, mean of 5 repeats. "Hold out papers" groups the split by DOI, so no publication appears in both training and test.</figcaption>
</figure>'''
    if kind == 'funnel':
        steps = [(4976, 'configurations screened', ''), (245, 'passed the MACE stability gate', ''), (15, 'checked with DFT', ''), (14, 'bulk modulus within 10% of DFT', ''), (0, 'of the top ten on the DFT hull', 'bad')]
        rows = ''.join(f'<div class="fstep {c}"><div class="fb" data-w="{(math.log10(n + 1) / math.log10(4977) * 100) if n else 0:.1f}"><b>{n:,}</b><span>{t}</span></div></div>' for n, t, c in steps)
        return f'<figure class="chart" data-chart="funnel"><div class="ch-top"><h4>From 4,976 candidates to a DFT check</h4></div><div class="funnel">{rows}</div><figcaption>Bar lengths on a log scale.</figcaption></figure>'
    if kind == 'pinn':
        return '''<figure class="chart"><div class="ch-top"><h4>Near-tip stress reconstruction, R²</h4></div>
  <div class="hbar me"><span>PINN + Williams</span><span class="tr"><span class="fl" style="width:90%"></span></span><span class="v">0.90</span></div>
  <div class="hbar"><span>Plain network</span><span class="tr"><span class="fl" style="width:19%"></span></span><span class="v">0.19</span></div>
  <figcaption>Both trained on the same sparse far-field data.</figcaption></figure>'''
    if kind == 'itch':
        return '''<figure class="chart"><div class="ch-top"><h4>Full-day replay time, seconds (lower is better)</h4></div>
  <div class="hbar"><span>First book</span><span class="tr"><span class="fl" style="width:100%"></span></span><span class="v">98.3</span></div>
  <div class="hbar me"><span>Optimised book</span><span class="tr"><span class="fl" style="width:38.5%"></span></span><span class="v">37.8</span></div>
  <figcaption>268.7M messages, one trading day, Apple Silicon.</figcaption></figure>'''
    return ''

def status_html(st):
    return f'<span class="status {st[0]}">{st[1]}</span>' if st else ''

# ---------------- home ----------------
def home():
    h1, pitch = HERO['research']
    ev = ''.join(f'''<a class="ev" href="{e['href']}" data-key="{e['href'].split('/')[1].split('.')[0]}">
        <span class="big num">{e['big']}{(' <span class="to">→</span> ' + e['to']) if e.get('to') else ''} <small>{e['small']}</small></span>
        <p>{e['text']}</p><span class="src">{e['src']}</span></a>''' for e in EVIDENCE)
    thread = ''.join(f'<li><h3><a href="{h}">{t}</a></h3><p>{d}</p></li>' for t, h, d in THREAD)
    work = ''
    for k in ORDER['research']:
        p = PROJECTS[k]
        th = f'<span class="thumb"><img src="{p["thumb"]}" alt="" loading="lazy" width="800" height="500"></span>' if p.get('thumb') else f'<span class="thumb type"><span><b>{p["stat"][0]}</b><span>{p["stat"][1]}</span></span></span>'
        nf = f'<span>{len(p["figs"])} figures</span>' if p['figs'] else ''
        work += f'''<li data-k="{k}"><a class="w" href="work/{k}.html">
          <span><span class="w-meta"><span>{p['when']}</span>{status_html(p['status'])}{nf}</span>
          <h3>{p['title']}</h3><p>{p['blurb']}</p><span class="kpi">{p['kpi']}</span></span>{th}</a></li>'''
    cvs = ''.join(f'<a class="cv{" pick" if k == "research" else ""}" data-k="{k}" href="{h}" target="_blank" rel="noopener"><h3>{t}</h3><p>{d}</p><span class="dl">Download PDF</span></a>' for k, t, d, h in RESUMES)
    lens_js = json.dumps({'order': ORDER, 'hero': HERO, 'ev': {'research': ['pinn', 'perovskite', 'gnn', 'engine'], 'ml': ['perovskite', 'pinn', 'engine', 'pytorch'], 'systems': ['engine', 'itch', 'pytorch', 'perovskite']}})
    body = f'''
<section class="hero">
  <div class="wrap">
    <div>
      <h1 class="name">Sunraj Patel</h1>
      <p class="who">B.Tech, Materials Science and Engineering, IIT Kanpur. Minor in Machine Learning.</p>
      <p class="thesis" id="hero-h">{h1}</p>
      <p class="pitch" id="hero-p">{pitch}</p>
      <div class="cta"><a class="btn" href="#work">View projects</a><a class="btn line" id="hero-cv" href="resumes/sunraj-patel-research.pdf" target="_blank" rel="noopener">Research CV (PDF)</a><a class="btn line" href="mailto:sunrajp23@iitk.ac.in">Email</a></div>
      <div class="lens-row"><span id="lens-l">View as</span>
        <div class="lens" role="tablist" aria-labelledby="lens-l"><button aria-pressed="true" data-lens="research">Research</button><button aria-pressed="false" data-lens="ml">ML engineering</button><button aria-pressed="false" data-lens="systems">Software and systems</button></div></div>
    </div>
    <figure class="fig-hero"><div class="plate">{hero_svg()}</div>
      <figcaption><b>Research question.</b> Schematic, not data. Both models fit the training points; the dotted line is the true function. Beyond the data, only the model with physical structure built in stays on it.</figcaption></figure>
  </div>
</section>

<section class="sec" id="evidence" aria-labelledby="ev-h"><div class="wrap">
  <div class="sec-label"><div><b>Selected results</b></div></div>
  <div><h2 id="ev-h" class="sr">Selected results</h2><div class="evidence">{ev}</div></div>
</div></section>

<section class="sec" id="work" aria-labelledby="work-h"><div class="wrap">
  <div class="sec-label"><div><b>Projects</b></div></div>
  <div><h2 id="work-h">Selected projects</h2>
  <p class="lede">Each project links to a page with methods, results, figures and limitations.</p>
  <ul class="work">{work}</ul></div>
</div></section>

<section class="sec" id="thread" aria-labelledby="th-h"><div class="wrap">
  <div class="sec-label"><div><b>Research</b></div></div>
  <div><h2 id="th-h">Research overview</h2><p class="lede">Five projects that approach one question from different directions.</p>
  <div class="thread"><ol>{thread}</ol>
  <p class="q">How can computational models carry enough scientific structure to stay reliable when they move beyond the data they were trained on?</p></div></div>
</div></section>

<section class="sec" id="papers" aria-labelledby="pa-h"><div class="wrap">
  <div class="sec-label"><div><b>Publications</b></div></div>
  <div><h2 id="pa-h">Publications</h2><p class="lede">Status as of December 2026.</p>
  <ul class="papers">
    <li><span class="st"><span class="status pub">Published</span></span><span><span class="t"><a href="https://doi.org/10.1088/1402-4896/aeb580" target="_blank" rel="noopener">Physics-informed neural networks for stress analysis in in-plane crack problems</a></span><span class="a"><u>S. Patel</u>, M. Yadav, K. Biswas. <i>Physica Scripta</i> 101, 436001 (2026).</span><button class="cite" data-cite="S. Patel, M. Yadav and K. Biswas, &quot;Physics-informed neural networks for stress analysis in in-plane crack problems,&quot; Physica Scripta 101, 436001 (2026). https://doi.org/10.1088/1402-4896/aeb580">Copy citation</button></span></li>
    <li><span class="st"><span class="status pre">Preprint</span></span><span><span class="t"><a href="https://arxiv.org/abs/2611.00766" target="_blank" rel="noopener">Diffusion-based generative screening of ABX<sub>3</sub> perovskite compositions for bandgap-targeted materials discovery</a></span><span class="a"><u>S. Patel</u>, K. Biswas. arXiv:2611.00766 (2026).</span><button class="cite" data-cite="S. Patel and K. Biswas, &quot;Diffusion-based generative screening of ABX3 perovskite compositions for bandgap-targeted materials discovery,&quot; arXiv:2611.00766 (2026).">Copy citation</button></span></li>
    <li><span class="st"><span class="status sub">Submitted</span></span><span><span class="t">Publication-aware prediction of battery material properties from literature-extracted data</span><span class="a"><u>S. Patel</u> (sole author). Submitted to <i>Journal of Energy Storage</i>, 2026.</span></span></li>
    <li><span class="st"><span class="status prep">In preparation</span></span><span><span class="t"><a href="work/gnn.html">GNN-guided high-throughput screening of cubic binary compounds for high bulk modulus</a></span><span class="a"><u>S. Patel</u>, P. Priya.</span></span></li>
    <li><span class="st"><span class="status prep">In preparation</span></span><span><span class="t"><a href="work/dft.html">Physics-informed design maps for nitride and carbide precipitates selection in tool and Hadfield steels: a first-principles approach</a></span><span class="a"><u>S. Patel</u>, P. Priya.</span></span></li>
  </ul>
  <div class="talks"><h3>Talks and posters</h3><ul>
    <li>Invited talk, AI/ML for Advanced Materials Engineering. ARCI Hyderabad, Feb 2026.</li>
    <li>Poster, Enriched physics-informed neural networks for stress analysis in in-plane crack problems. IIM ATM 2025, IIT Hyderabad, Dec 2025.</li>
    <li>Poster accepted, Conditional generative design of ABX<sub>3</sub> perovskites under chemical distribution shift. MRS Fall Meeting 2026, Boston.</li></ul></div></div>
</div></section>

<section class="sec" id="about" aria-labelledby="ab-h"><div class="wrap">
  <div class="sec-label"><div><b>Background</b></div></div>
  <div><h2 id="ab-h">Experience and education</h2>
  <div class="two">
    <div><p class="sub-h">Experience</p>
      <div class="entry"><h3>Indian Institute of Science, Bangalore</h3><div class="m">Summer research intern with Prof. Pikee Priya, May–Jul 2026</div><p>First-principles study of carbide and nitride precipitates for tool and Hadfield steels.</p></div>
      <div class="entry"><h3>Tawgl</h3><div class="m">Machine learning engineer intern, May–Aug 2025</div><p>Interview transcription, speaker diarization and candidate-evaluation pipelines as Flask microservices (WhisperX, TorchAudio, GPT-4o) on AWS, plus an ATS integration that returns structured candidate summaries.</p></div>
    </div>
    <div><p class="sub-h">Education</p>
      <div class="entry"><h3>Indian Institute of Technology Kanpur</h3><div class="m">B.Tech, Materials Science and Engineering, minor in Machine Learning, 2023–2027</div>
      <ul class="courses" style="margin-top:12px">
        <li>Computational Methods in MSE</li><li>Thermodynamics and Phase Equilibria</li><li>Physics of Materials</li><li>Phase Transformations</li><li>Mechanical Behaviour of Materials</li><li>Electronic and Magnetic Properties</li><li>Fracture, Fatigue and Creep</li><li>AI, ML and Deep Learning</li><li>Deep Reinforcement Learning</li><li>Large Language Models</li><li>Linear Algebra</li><li>Fundamentals of Computing I and II</li><li>Data Structures and Algorithms (Spring 2027)</li></ul></div>
    </div>
  </div>
  <p class="sub-h" style="margin-top:40px">Skills</p>
  <dl class="skills">
    <dt>Languages</dt><dd>Python, C/C++, Metal (MSL), SQL, MATLAB</dd>
    <dt>ML and data</dt><dd>PyTorch (MPS, Inductor), MLX, scikit-learn, XGBoost, CatBoost, SHAP; PINNs, graph neural networks, diffusion models; grouped cross-validation</dd>
    <dt>LLMs and agents</dt><dd>LangGraph, LangChain, MCP, GraphRAG, Pinecone, Neo4j; structured extraction from papers</dd>
    <dt>Systems</dt><dd>Git, CMake, GoogleTest, pybind11, FastAPI, Docker, AWS (EC2, S3), Flask, Linux, HPC clusters (Slurm, PBS)</dd>
    <dt>Materials</dt><dd>Quantum ESPRESSO, ALIGNN, MACE, Abaqus</dd>
  </dl></div>
</div></section>

<section class="sec" id="resumes" aria-labelledby="cv-h"><div class="wrap">
  <div class="sec-label"><div><b>Resumes</b></div></div>
  <div><h2 id="cv-h">Resumes</h2><p class="lede">The same record, arranged for different roles.</p><div class="cvs">{cvs}</div></div>
</div></section>

<section class="sec" id="contact" aria-labelledby="co-h"><div class="wrap">
  <div class="sec-label"><div><b>Contact</b></div></div>
  <div><h2 id="co-h" class="sr">Contact</h2>
  <p class="contact-big">I am open to research positions and roles in machine learning and software engineering. Email <a href="mailto:sunrajp23@iitk.ac.in">sunrajp23@iitk.ac.in</a>.</p>
  <div class="cta"><a class="btn line" href="https://github.com/sunraj-patel" target="_blank" rel="noopener">GitHub</a><a class="btn line" href="https://www.linkedin.com/in/sunraj-patel-b55a80196/" target="_blank" rel="noopener">LinkedIn</a></div></div>
</div></section>
<script>window.LENS={lens_js};</script>
'''
    desc = 'Sunraj Patel, IIT Kanpur: scientific machine learning, computational materials science and ML systems. Projects, papers and resumes.'
    open(f'{OUT}/index.html', 'w').write(head('Sunraj Patel: scientific ML, computational materials and ML systems', desc) + body + foot())

# ---------------- case pages ----------------
def case(k, prev_k, next_k):
    p = PROJECTS[k]
    facts = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in [('When', p['when']), ('With', p['where']), ('My role', p['role']), ('Tools', p['stack'])])
    kp = ''.join(f'<div><b class="num">{a}</b><span>{b}</span></div>' for a, b in p['kpis'])
    secs = ''.join(f'<h2>{t}</h2>{h}' for t, h in p['sections'])
    links = ''.join(f'<a class="btn line" href="{u}" target="_blank" rel="noopener">{t}</a>' for t, u in p['links'])
    plates = ''
    if p.get('chart'):
        plates += chart(p['chart'])
    for i, (d, f, c) in enumerate(p['figs'], 1):
        plates += f'<figure class="plate-fig"><button class="pf" data-zoom="../img/p/{d}/{f}" aria-label="Enlarge figure {i}"><img src="../img/p/{d}/{f}" alt="{esc(c)}" loading="{"eager" if i == 1 else "lazy"}"></button><figcaption><b>Fig. {i}.</b> {esc(c)}</figcaption></figure>'
    pv, nx = PROJECTS[prev_k], PROJECTS[next_k]
    body = f'''
<article>
<header class="case-head"><div class="wrap">
  <p class="crumbs"><a href="../index.html#work">Projects</a> <span aria-hidden="true">/</span> {p["short"]}</p>
  <div class="w-meta">{status_html(p['status'])}</div>
  <h1>{p['title']}</h1>
  <p class="dek">{p['dek']}</p>
  <dl class="facts">{facts}</dl>
  <div class="kpis">{kp}</div>
</div></header>
<div class="wrap">
  <div class="story">
    <div class="prose">{secs}<div class="case-links">{links}</div></div>
    <div class="pin"><div class="plates">{plates}</div></div>
  </div>
  <nav class="next" aria-label="More projects"><a href="{prev_k}.html"><small>Previous</small><span>{pv['short']}</span></a><a href="{next_k}.html"><small>Next</small><span>{nx['short']}</span></a></nav>
</div>
</article>'''
    import re
    plain = re.sub('<.*?>', '', p['dek'])
    open(f'{OUT}/work/{k}.html', 'w').write(head(re.sub('<.*?>', '', p['title']) + ' · Sunraj Patel', plain, 1) + body + foot(1))

home()
keys = ORDER['research']
for i, k in enumerate(keys):
    case(k, keys[i - 1], keys[(i + 1) % len(keys)])
print('built', len(keys) + 1, 'pages')
