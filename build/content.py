# All site copy lives here. Facts come from the live site, the CV facts sheet and the papers.
import json

FIG = '/mnt/project-files/website/figs/'
def man(p):
    return {f['file']: f['caption'] for f in json.load(open(FIG + p + '/manifest.json'))['figures']}
DFT, GNN, PSC, PA = man('dft'), man('gnn'), man('psc-ml'), man('perovagents')
PA['03-benchmark-by-category.jpg'] = ('Pilot run of the rules-based planner on 105 questions: 76% of answers verified '
                                      'sufficient, 54% with the exact tool choice.')

ENGINE_CAPS = [
    ('07-kv-cache.jpg', 'Paged KV cache serving concurrent requests. Three blocks of a shared prompt are reused by all of them.'),
    ('09-scheduler-vs-static.jpg', 'Continuous batching on a live run, beside a simulated static scheduler for the same arrivals.'),
    ('04-attention.jpg', 'A head in layer 9 completing a repeated phrase, with all 336 heads alongside.'),
    ('05-logit-lens.jpg', 'Logit lens: the answer "Paris" emerges only in the last layers.'),
    ('11-benchmarks.jpg', 'Benchmarks against mlx_lm and llama.cpp on the same machine, decode phase only.'),
    ('02-chat.jpg', 'Streaming chat with per-token uncertainty and alternatives.'),
]

# order per lens
ORDER = {
    'research': ['pinn', 'gnn', 'dft', 'perovskite', 'engine', 'pytorch', 'itch', 'legal'],
    'ml':       ['perovskite', 'engine', 'pytorch', 'gnn', 'pinn', 'legal', 'itch', 'dft'],
    'systems':  ['engine', 'pytorch', 'itch', 'perovskite', 'legal', 'gnn', 'pinn', 'dft'],
}

HERO = {
    'research': ('Models that hold up outside their training data.',
                 'My research asks how much scientific structure a model needs to stay reliable where it has no data: physics built into neural networks, ML screening checked against first-principles calculations, and evaluation that doesn\'t leak.'),
    'ml': ('Machine learning evaluated on data it hasn\'t seen.',
           'I build ML systems end to end and evaluate them the way they will be used: grouped splits, held-out publications and strong baselines.'),
    'systems': ('Performance engineering for ML and market data.',
                'I work close to the hardware: three PyTorch PRs across AOTAutograd, MPS and Inductor (one merged), an LLM inference engine for Apple Silicon, and a C++20 order book for Nasdaq ITCH data.'),
}

EVIDENCE = [
    dict(lens='research ml', href='work/pinn.html', big='0.90', small='vs 0.19 R²',
         text='Near-tip crack stress recovered from sparse far-field data by a PINN with the Williams expansion built in. A plain network reaches 0.19.',
         src='Physics-informed neural networks'),
    dict(lens='research ml', href='work/perovskite.html', big='0.632', to='0.416', small='R²',
         text='What happens to a perovskite efficiency model when whole publications are held out. Random splits were leaking the paper.',
         src='Leakage-aware ML for perovskite solar cells'),
    dict(lens='research', href='work/gnn.html', big='14 of 15', small='within 10% of DFT',
         text='GNN-predicted bulk moduli held up against DFT, yet the ten top-ranked compounds all sit above the DFT convex hull.',
         src='GNN-guided screening'),
    dict(lens='systems ml', href='work/engine.html', big='220', small='tok/s at 4-bit',
         text='Single-request decode on an M3 Pro, ahead of llama.cpp q4_k_m (196) and behind mlx_lm (326).',
         src='LLM inference engine'),
    dict(lens='systems', href='work/itch.html', big='165M', small='messages/s',
         text='Zero-copy Nasdaq ITCH 5.0 parsing over mmap, with the file cached. The full-day book replays 2.6× faster than the first version.',
         src='ITCH feed handler and order book'),
    dict(lens='systems ml', href='work/pytorch.html', big='Merged', small='into PyTorch',
         text='An AOTAutograd fix for silently wrong gradients landed in PyTorch. Two more PRs, for MPS and Inductor, are in review.',
         src='PyTorch contributions'),
]

THREAD = [
    ('Physics in the model', 'work/pinn.html', 'Crack-tip asymptotics written into a PINN, so the singularity is not something it has to learn.'),
    ('First-principles data', 'work/dft.html', 'DFT descriptors for carbide and nitride precipitates, turned into design maps.'),
    ('ML screening, checked', 'work/gnn.html', 'GNN rankings over 4,976 configurations, then the top candidates re-checked with DFT.'),
    ('Evaluation that doesn\'t leak', 'work/perovskite.html', 'Holding out whole publications shows how much random splits overstate accuracy.'),
    ('Generating under shift', 'https://arxiv.org/abs/2611.00766', 'Diffusion models for ABX₃ compositions, tested when the chemistry moves.'),
]

PROJECTS = {
 'engine': dict(
    title='LLM inference engine on Apple Silicon', short='LLM inference engine',
    when='Dec 2026', status=None, where='Personal project',
    role='Design, specification, profiling and benchmarks. Code written with Claude Code under my direction.',
    stack='MLX, C++ (NEON), pybind11, FastAPI',
    dek='A from-scratch serving engine for Qwen2.5-0.5B with a paged KV cache, continuous batching and int4/int8 weights, benchmarked against llama.cpp and mlx_lm on the same laptop.',
    blurb='Paged KV cache, continuous batching and int4/int8 quantization, served through an OpenAI-compatible API.',
    kpi='<b>220 tok/s</b> at 4-bit, one request',
    thumb='img/p/engine/cover.jpg',
    kpis=[('220', 'tok/s decode at 4-bit for one request; llama.cpp q4_k_m does 196'),
          ('823', 'tok/s in total across eight requests; llama.cpp does 485'),
          ('44 → 98', 'tok/s for bf16 single-request decode after profiling')],
    chart='engine',
    sections=[
      ('What it does', '<p>The engine serves a 0.5B-parameter model the way production servers do, scaled down to one laptop. Requests stream through an OpenAI-compatible API, and a ten-page web UI shows what is happening inside: attention heads, the logit lens, block allocation and scheduling.</p>'),
      ('How it works', '<ul><li><b>Paged KV cache.</b> Keys and values live in 16-token blocks. Shared prompt prefixes are found with chained block hashes and reused through reference counts, with copy-on-write and an LRU cache of finished prefixes.</li>'
                       '<li><b>Scheduler.</b> Continuous batching with chunked prefill, so new requests join the running batch at the next step. A static gang-scheduling mode is kept for comparison.</li>'
                       '<li><b>Quantization.</b> int8 and int4 group-quantized weights, including the tied 152K-wide output head (988 → 525 → 278 MB), plus an int8 KV cache. A separate C++ NEON path runs int8 decode on the CPU alone, at about 66 tok/s in one short run.</li>'
                       '<li><b>Tests.</b> 38 tests, including paged-versus-contiguous logits within bf16 tolerance.</li></ul>'),
      ('Limitations', '<div class="caveat"><b>mlx_lm is faster at every batch size.</b> Each layer gathers the paged cache into a dense tensor before attention, and the step loop runs in Python. Closing the gap needs a fused paged-attention Metal kernel.</div>'
                               '<p>At 8-bit with one request, llama.cpp is ahead (179 vs 145 tok/s). The quantization formats also differ (MLX affine group-64 against GGUF q4_k_m), so the llama.cpp comparison is close but not identical. Continuous batching gave no throughput gain on equal-length requests (static 559, continuous 540 tok/s); its benefit is latency when requests arrive over time.</p>'),
    ],
    figs=[('engine', f, c) for f, c in ENGINE_CAPS],
    links=[]),
 'pytorch': dict(
    title='PyTorch contributions: AOTAutograd, MPS and Inductor', short='PyTorch contributions',
    when='Dec 2026', status=('pub', '1 merged, 2 open'), where='Open source',
    role='Root cause, fix and tests for each issue', stack='Python, C++, Metal (MSL), torch.compile',
    dek='Three fixes for bugs that produce wrong answers without an error: gradients that come out silently wrong, and generated code that fails valid bounds checks. The AOTAutograd fix is merged.',
    blurb='Three fixes for silently wrong gradients and codegen bugs, each with regression tests. One is merged.',
    kpi='<b>1 merged</b> and 2 open PRs across AOTAutograd, MPS and Inductor',
    stat=('3', 'PRs in pytorch/pytorch, 1 merged'),
    kpis=[('Merged', 'the AOTAutograd fix, now in PyTorch (#209217)'),
          ('2 vs 1', 'eager and compiled gradient per element in the issue\'s repro, before the fix'),
          ('112', 'Inductor-MPS tests passing after the precedence fix')],
    sections=[
      ('AOTAutograd: custom backward for views of the output (merged)', '<p>Fixes #200572. When a compiled graph returned a view of a custom <code>autograd.Function</code>\'s output that aliased an input, AOTAutograd treated it as a plain alias and regenerated it without the custom backward, so the gradient was wrong: 1 per element instead of eager\'s 2 in the issue\'s repro. The fix classifies these outputs correctly for Python and C++ Functions, and new tests match eager mode under aot_eager and inductor. It was merged into PyTorch in December 2026.</p>'),
      ('MPS embedding_bag: honour scale_grad_by_freq (open)', '<p>Fixes #190061. I wrote Metal kernels for per-row frequency counting and the sum and mean backward passes, checked them against hand-computed references, then used CPU as the test oracle across three float and two index dtypes, both modes and <code>padding_idx</code>.</p>'),
      ('Inductor: MetalExprPrinter precedence (open)', '<p>Fixes #201441. I traced why valid bounds checks failed under dynamic shapes to operator precedence in the printer\'s <code>_print_Where</code>, then added the fix and a regression test. The Inductor-MPS suite passes.</p>'),
    ],
    figs=[],
    links=[('PR #209217 (merged)', 'https://github.com/pytorch/pytorch/pull/209217'), ('Merged commit', 'https://github.com/pytorch/pytorch/commit/4663760e67e6edf7317eaae0a6dbd10bb68f2e0f'), ('PR #209214', 'https://github.com/pytorch/pytorch/pull/209214'), ('PR #209189', 'https://github.com/pytorch/pytorch/pull/209189')]),
 'itch': dict(
    title='Low-latency Nasdaq ITCH feed handler and order book', short='ITCH feed handler',
    when='2025–2026', status=None, where='Personal project', role='Sole developer', stack='C++20, CMake, GoogleTest, ASan/UBSan',
    dek='A market-data pipeline from raw exchange messages to a full order book and a deterministic backtester, built to be fast and to stay correct.',
    blurb='Zero-copy parsing at about 165M messages/s and a full-day book with zero invariant violations.',
    kpi='<b>268.7M</b> messages replayed with zero invariant violations',
    stat=('165M', 'messages per second'),
    kpis=[('165–170M', 'ITCH 5.0 messages per second, zero-copy over mmap with the file cached'),
          ('268.7M', 'messages in a full trading day, rebuilt with zero invariant violations'),
          ('2.6×', 'faster full-day replay than the first book: 98.3 s down to 37.8 s')],
    chart='itch',
    sections=[
      ('Pipeline', '<ul><li>Zero-copy ITCH 5.0 parser over <code>mmap</code>, measured on Apple Silicon.</li>'
                   '<li>An order book for 8,906 symbols that matches an independent Python reference. Six book variants give identical output.</li>'
                   '<li>A lock-free SPSC queue tested on 2 billion items with zero errors. The full pipeline runs in 31.0 s against 42.4 s without it.</li>'
                   '<li>A deterministic backtester with queue-position fills and latency, running an Avellaneda–Stoikov strategy. 81 tests, clean under ASan and UBSan.</li></ul>'),
      ('Memory ordering', '<p>I showed that with every atomic set to relaxed memory ordering, the queue corrupts payloads on arm64, a weakly ordered architecture, and used explicit ordering between the producer\'s write and its publish.</p>'),
    ],
    figs=[], links=[]),
 'legal': dict(
    title='Legal language models: pretraining to retrieval', short='Legal language models',
    when='Sep–Nov 2026', status=None, where='CS781 capstone, IIT Kanpur', role='Course capstone', stack='PyTorch, Hugging Face, XGBoost',
    dek='Four legal-domain language models pretrained from scratch, then compared across fine-tuning methods, decoding strategies and a learning-to-rank retriever.',
    blurb='Pretrained four legal LMs and found a 68.6M-parameter student that matched its 184M teacher.',
    kpi='<b>68.6M</b> student matched a <b>184M</b> teacher',
    stat=('68.6M', 'parameter student matched its 184M teacher'),
    kpis=[('3B', 'tokens of pretraining for four models of 110–184M parameters'),
          ('0.829', 'BERTScore with MBR decoding (rank 13)'),
          ('0.483', 'micro-F1@7 for prior-case retrieval with a 57-feature XGBoost ranker (rank 13)')],
    sections=[('What we compared', '<p>Full fine-tuning, LoRA, BitFit, adapters and distillation were compared across five tasks. Distillation produced a 68.6M-parameter student that matched its 184M-parameter teacher.</p>')],
    figs=[], links=[]),
 'pinn': dict(
    title='Physics-informed neural networks for crack-tip stresses', short='PINNs for crack-tip stresses',
    when='Aug–Nov 2025', status=('pub', 'Published'), where='IIT Kanpur, with Prof. Krishanu Biswas',
    role='First author', stack='PyTorch, Abaqus',
    dek='Near a crack tip, stress grows without bound and plain networks fail. Writing the known asymptotic solution into the network fixes that.',
    blurb='Near-tip stress R² of 0.90 from sparse far-field data alone, against 0.19 for a plain network.',
    kpi='<b>0.90</b> near-tip R², against 0.19',
    stat=('0.90', 'near-tip stress R², against 0.19'),
    kpis=[('0.90–0.91', 'near-tip stress R² from sparse far-field data'),
          ('0.19', 'R² for a plain network trained on the same data'),
          ('1–2%', 'error in K<sub>I</sub> against Abaqus finite-element results')],
    chart='pinn',
    sections=[
      ('Approach', '<p>The Williams Mode-I asymptotic solution goes into the PINN\'s displacement field, with the stress intensity factor K<sub>I</sub> as a trainable parameter. The 1/√r singularity is then part of the model rather than something it has to learn, and no mesh is needed.</p>'),
      ('Result', '<p>K<sub>I</sub> came within 1–2% of Abaqus ground truth on AA2050 and an Fe-Mn-Co-Cr high-entropy alloy. The same framework covers both alloys without retraining.</p>'),
    ],
    figs=[], links=[('Paper in Physica Scripta', 'https://doi.org/10.1088/1402-4896/aeb580'), ('Code', 'https://github.com/sunraj-patel/PINN-for-Stress-Analysis-in-In-Plane-Crack-Problems')]),
 'dft': dict(
    title='First-principles design maps for steel precipitates', short='DFT design maps for steel precipitates',
    when='May–Jul 2026', status=('prep', 'In preparation'), where='IISc Bangalore, with Prof. Pikee Priya',
    role='First author', stack='Quantum ESPRESSO, PBEsol/PAW, pymatgen, TOPSIS',
    dek='Which carbide or nitride precipitate should strengthen a given steel? Spin-polarised DFT on more than 20 phases, combined into design maps and a ranking.',
    blurb='DFT on 20+ carbides and nitrides to rank strengthening precipitates for ferritic and austenitic steels.',
    kpi='<b>20+</b> carbide and nitride phases',
    thumb='img/p/dft/cover.jpg',
    kpis=[('20+', 'Mn-, Fe-, Cr-, Mo- and V-based carbide and nitride phases'),
          ('4', 'DFT descriptors combined in an equal-weight TOPSIS ranking'),
          ('MoN', 'and Cr<sub>3</sub>C<sub>2</sub> ranked first for ferritic steel')],
    sections=[
      ('Approach', '<p>For each phase: lattice parameters, elastic constants, formation and cohesive energies, and lattice and shear-modulus mismatch with bcc and fcc iron. Interface matching uses the ZSL algorithm in pymatgen.</p>'),
      ('Result', '<p>An equal-weight TOPSIS ranking puts MoN and Cr<sub>3</sub>C<sub>2</sub> first for ferritic steel and Mn<sub>5</sub>C<sub>2</sub> for austenitic Hadfield steel.</p><div class="caveat"><b>Sensitivity.</b> The top ranks hold when the weights change, but the Mn<sub>5</sub>C<sub>2</sub> result depends on the lattice-mismatch criterion.</div>'),
      ('Manuscript', '<p><i>Physics-Informed Design Maps for Nitride and Carbide Precipitates Selection in Tool and Hadfield Steels: A First-Principles Approach</i>, in preparation.</p>'),
    ],
    figs=[('dft', f, c) for f, c in DFT.items()],
    links=[('Code', 'https://github.com/sunraj-patel/iisc-dft-intern')]),
 'gnn': dict(
    title='GNN-guided screening of cubic binaries for high bulk modulus', short='GNN-guided screening',
    when='Aug–Dec 2026', status=('prep', 'In preparation'), where='With Prof. Pikee Priya',
    role='First author', stack='ALIGNN, MACE, Quantum ESPRESSO',
    dek='A machine-learning screen found stiff candidates. DFT then showed that the top of the ranking is thermodynamically unstable, which is the point of checking.',
    blurb='ML ranking found stiff candidates, but DFT showed the top ten are unstable, so ML ranking can\'t replace DFT stability checks.',
    kpi='<b>14 of 15</b> within 10% of DFT, top ten above the hull',
    thumb='img/p/gnn/thumb.jpg',
    kpis=[('4,976', 'binary configurations screened across four cubic prototypes'),
          ('14 of 15', 'predicted bulk moduli within 10% of DFT'),
          ('0.06–0.60', 'eV/atom above the DFT hull for the ten highest-ranked compounds')],
    chart='funnel',
    sections=[
      ('Approach', '<p>An ALIGNN model corrects a lattice-parameter guess, a second ALIGNN model predicts bulk modulus, and MACE estimates hull energy as a stability gate. The highest-ranked compositions then go to spin-polarised DFT for elastic constants and convex hulls.</p>'),
      ('Result', '<p>Bulk modulus held up: 14 of 15 DFT-checked candidates fall within 10%. Stability did not. The ten highest-ranked compounds lie 0.06–0.60 eV/atom above the DFT hull, and several violate the Born elastic-stability criteria.</p>'
                 '<div class="caveat"><b>Implication.</b> ML ranking narrows the search well, but it cannot replace DFT stability checks at the top of the list.</div>'),
      ('Manuscript', '<p><i>GNN-Guided High-Throughput Screening of Cubic Binary Compounds for High Bulk Modulus</i>, in preparation.</p>'),
    ],
    figs=[('gnn', f, c) for f, c in GNN.items()],
    links=[('Code', 'https://github.com/sunraj-patel/GNN-Guided-High-Throughput-Screening')]),
 'perovskite': dict(
    title='Leakage-aware ML for perovskite solar cells', short='Leakage-aware perovskite ML',
    when='Jan–Apr 2026', status=None, where='Undergraduate project, IIT Kanpur, with Prof. Shikhar Misra',
    role='Modelling, LLM extraction and PerovAgents', stack='CatBoost, XGBoost, SHAP, local LLMs, SCAPS-1D',
    dek='Predicting solar-cell efficiency from 41,107 device records looks accurate until you hold out whole publications. Then a third of the apparent skill disappears.',
    blurb='Random splits leak publication identity: grouping by paper drops test R² from 0.63 to 0.42.',
    kpi='<b>0.632 → 0.416</b> R² when papers are held out',
    thumb='img/p/psc-ml/cover.jpg',
    kpis=[('41,107', 'device records from 7,326 publications'),
          ('2,835', 'papers read by a local LLM to extract extra features'),
          ('69%', 'of the variance in efficiency lies between papers')],
    chart='split',
    sections=[
      ('Approach', '<p>A CatBoost–XGBoost ensemble predicts power conversion efficiency from 179 descriptors, plus features that a local LLM extracted from the full texts of 2,835 papers. Every result is reported twice: on a random record split and on a split that holds out whole publications (grouped by DOI).</p>'),
      ('Result', '<p>Most of the variance sits between papers, so a random split lets the model recognise the paper rather than the physics. Under the grouped split, test R² falls from 0.632 to 0.416, and the LLM-extracted features give no reproducible gain.</p>'),
      ('PerovAgents', '<p>A multi-agent system that links database queries, literature retrieval, the predictor and SCAPS-1D device simulation across 13 tools, with a verification gate and a trace of every tool call.</p><div class="caveat"><b>Note.</b> The 105-question benchmark below used the rules-based planner, not the LLM planner.</div>'),
    ],
    figs=[('psc-ml', f, c) for f, c in PSC.items()] + [('perovagents', f, PA[f]) for f in ['01-agent-pipeline.jpg', '02-gated-cells.jpg', '03-benchmark-by-category.jpg']],
    links=[('Code', 'https://github.com/sunraj-patel/ugp-psc')]),
}
