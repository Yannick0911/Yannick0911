#!/usr/bin/env python3
"""Generate role-focused CV variants (FR/EN) as ATS-friendly one-page PDFs."""
import subprocess, pathlib, html
HERE = pathlib.Path(__file__).parent
OUT = HERE / "out"; OUT.mkdir(exist_ok=True)

T = {
 "fr": {
  "title_gap": "Reconversion et autoformation (2022 - 2026)",
  "edu_h": "FORMATION", "exp_h": "EXPÉRIENCE", "proj_h": "PROJETS CLÉS", "skills_h": "COMPÉTENCES",
  "lang_h": "LANGUES", "other_h": "AUTRES",
  "langs": "Français : natif · Anglais : B2, lu et écrit en contexte technique · Espagnol : notions",
  "edu": [
   ("2020 - 2022", "Cycle ingénieur Informatique (1re année), Polytech Grenoble, Université Grenoble Alpes", "33 ECTS validés : algorithmique, programmation web et orientée objet, mathématiques pour l'informatique, gestion de projet logiciel."),
   ("2018 - 2020", "Classes préparatoires scientifiques « La Prépa des INP », Lycée Blaise Pascal, Abidjan", "Mathématiques, physique, informatique (Python, SQL). Admission sur dossier à Polytech Grenoble."),
   ("2018", "Baccalauréat série C, Lycée Scientifique de Yamoussoukro", "Vice-président de la 41e promotion."),
  ],
  "gap": ("2022 - 2026", "Transition de parcours et autoformation intensive", "Fin du cursus ingénieur après la 1re année, puis reconstruction par la pratique : maîtrise de Python, SQL, TypeScript, DevOps et des workflows d'ingénierie assistée par IA. Résultat vérifiable et public : 24 projets documentés sur GitHub depuis 2026."),
  "intern": ("Juil. - août 2021", "Stagiaire Architecture SI & Big Data, CIE/SODECI (GS2E, Groupe Eranove), Abidjan", "Ingestion, traitement et stockage de flux IoT et réseaux sociaux (Apache NiFi, MongoDB)."),
  "other": "Vice-président de promotion (2018) · Cours particuliers de mathématiques, Grenoble (2022) · Contact client et encaissement, City Sport Cap Sud (2022)",
  "avail": "Disponible : freelance, remote, alternance ou Licence en développement d'applications",
 },
 "en": {
  "title_gap": "Career transition and self-directed learning (2022 - 2026)",
  "edu_h": "EDUCATION", "exp_h": "EXPERIENCE", "proj_h": "SELECTED PROJECTS", "skills_h": "SKILLS",
  "lang_h": "LANGUAGES", "other_h": "OTHER",
  "langs": "French: native · English: B2, working proficiency in technical contexts · Spanish: basic",
  "edu": [
   ("2020 - 2022", "Engineering degree, Computer Science (Year 1), Polytech Grenoble, Université Grenoble Alpes", "33 ECTS earned: algorithms, web and object-oriented programming, discrete maths, software project management."),
   ("2018 - 2020", "Scientific preparatory classes \"La Prépa des INP\", Lycée Blaise Pascal, Abidjan", "Mathematics, physics, computer science (Python, SQL). Admitted to Polytech Grenoble on application."),
   ("2018", "Baccalauréat (Mathematics track C), Lycée Scientifique de Yamoussoukro", "Vice-president of the 41st class."),
  ],
  "gap": ("2022 - 2026", "Career transition and intensive self-directed learning", "Engineering programme ended after year 1, then rebuilt through hands-on practice: Python, SQL, TypeScript, DevOps and AI-assisted engineering workflows. Verifiable public output: 24 documented projects on GitHub since 2026."),
  "intern": ("Jul. - Aug. 2021", "Intern, IS Architecture & Big Data, CIE/SODECI (GS2E, Eranove Group), Abidjan", "Ingestion, processing and storage of IoT and social-media data streams (Apache NiFi, MongoDB)."),
  "other": "Class vice-president (2018) · Private maths tutoring, Grenoble (2022) · Customer service and cashier, City Sport Cap Sud (2022)",
  "avail": "Available: freelance, remote, apprenticeship or Bachelor in application development",
 },
}

PROJ = {
 "avanza": {"fr": ("Avanza, SaaS d'intelligence financière BRVM / UEMOA", "Moteur quantitatif déterministe (sans LLM) + RAG documentaire ancré sur PDF (pgvector, PyMuPDF). FastAPI, PostgreSQL, Next.js. 127 commits."),
            "en": ("Avanza, financial intelligence SaaS for BRVM / UEMOA", "Deterministic zero-LLM quant engine + document-grounded RAG over PDFs (pgvector, PyMuPDF). FastAPI, PostgreSQL, Next.js. 127 commits.")},
 "soutra": {"fr": ("SoutraFood, marketplace anti-gaspillage B2B / B2C", "FastAPI, SQLAlchemy 2.0, JWT, React. 111 tests pytest et suite de charge Locust."),
            "en": ("SoutraFood, anti-food-waste marketplace (B2B / B2C)", "FastAPI, SQLAlchemy 2.0, JWT, React. 111 pytest tests and a Locust load suite.")},
 "smart": {"fr": ("SmartStream API, analyse vidéo asynchrone", "Détection de marqueurs intro/outro : FastAPI, Redis, ARQ, FFmpeg, OpenCV, Chromaprint, webhooks, quotas, audit de sécurité."),
           "en": ("SmartStream API, async video analysis", "Intro/outro marker detection: FastAPI, Redis, ARQ, FFmpeg, OpenCV, Chromaprint, webhooks, quotas, security audit.")},
 "kit": {"fr": ("SaaS Starter Kit v2 et harnais d'ingénierie IA", "Fondation Next.js 16 durcie (OWASP Top 10:2025, ARTCI/RGPD, Gitleaks, Playwright) réutilisée par tous mes nouveaux projets. 83 commits."),
         "en": ("SaaS Starter Kit v2 and AI engineering harness", "Hardened Next.js 16 foundation (OWASP Top 10:2025, GDPR, Gitleaks, Playwright) reused across all new builds. 83 commits.")},
 "live": {"fr": ("LiveFlow AI, agent de commerce WhatsApp multimodal", "n8n, Gemini Vision, WhatsApp Cloud API, Supabase (RLS) : photos et messages clients transformés en commandes structurées."),
          "en": ("LiveFlow AI, multimodal WhatsApp commerce agent", "n8n, Gemini Vision, WhatsApp Cloud API, Supabase (RLS): customer photos and messages turned into structured orders.")},
 "koffi": {"fr": ("Koffi & Diabaté, expérience 3D WebGL (démo personnelle / POC)", "Next.js 16, React Three Fiber, GSAP, 90 tests Vitest. Live : koffi-diabate-poc.vercel.app"),
           "en": ("Koffi & Diabaté, 3D WebGL experience (personal demo / POC)", "Next.js 16, React Three Fiber, GSAP, 90 Vitest tests. Live: koffi-diabate-poc.vercel.app")},
 "texas": {"fr": ("Texas Grillz, flagship 3D GLB (démo personnelle / POC)", "Next.js 16, R3F, shaders, 82 tests. Live : texas-grillz-abj-poc.vercel.app"),
           "en": ("Texas Grillz, 3D GLB flagship (personal demo / POC)", "Next.js 16, R3F, shaders, 82 tests. Live: texas-grillz-abj-poc.vercel.app")},
 "chap": {"fr": ("ChapEvent, billetterie flash et PWA de collecte", "Next.js, GSAP, QR instantané et check-in caméra sans matériel dédié. 125 commits."),
          "en": ("ChapEvent, flash ticketing and crowdfunding PWA", "Next.js, GSAP, instant QR and camera check-in with no dedicated hardware. 125 commits.")},
 "motion": {"fr": ("Motion Studio, studio vidéo 9:16 60 FPS piloté par code", "Remotion, React, TypeScript : rendus MP4 déterministes."),
            "en": ("Motion Studio, code-driven 9:16 60 FPS video studio", "Remotion, React, TypeScript: deterministic MP4 renders.")},
 "villa": {"fr": ("La Villa Alfira, shader WebGL de distorsion liquide (démo / POC)", "Next.js, R3F, GLSL, Zustand."),
           "en": ("La Villa Alfira, liquid-distortion WebGL shader (demo / POC)", "Next.js, R3F, GLSL, Zustand.")},
}

VARIANTS = {
 "ai-engineering": {
  "label": {"fr": "Ingénieur IA (Prompt, Context, Harness, Orchestration)", "en": "AI Engineer (Prompt, Context, Harness, Orchestration)"},
  "headline": {"fr": "Architecte full-stack AI-native · Context & Prompt Engineering · Orchestration multi-agents", "en": "AI-native full-stack architect · Context & Prompt Engineering · Multi-agent orchestration"},
  "summary": {"fr": "Je conçois des systèmes où les agents IA sont encadrés par du code déterministe : contextes structurés, harnais de vérification (TDD, OWASP, Gitleaks), pipelines multi-agents (Claude Code, Gemini, n8n) et RAG ancré. Formation scientifique solide (CPGE, cycle ingénieur), 24 projets livrés et documentés en 2026.",
              "en": "I build systems where AI agents are bounded by deterministic code: structured context, verification harnesses (TDD, OWASP, Gitleaks), multi-agent pipelines (Claude Code, Gemini, n8n) and grounded RAG. Strong scientific training (CPGE, engineering cycle), 24 projects shipped and documented in 2026."},
  "proj": ["kit", "avanza", "live", "soutra"],
  "bullets": {"fr": ["Conception d'un harnais d'ingénierie IA réutilisable : specs, garde-fous sécurité, portes de tests, revues automatisées avant déploiement.",
                     "Orchestration d'agents de code (Claude Code, Gemini) pilotés par SSH en environnement isolé, avec n8n auto-hébergé (Docker) et Notion comme CRM.",
                     "Ingénierie de contexte et de prompts pour RAG ancré (pgvector) et vision multimodale (Gemini Vision) sur des cas d'usage ouest-africains."],
              "en": ["Designed a reusable AI engineering harness: specs, security guardrails, test gates and automated reviews before deploy.",
                     "Orchestrated coding agents (Claude Code, Gemini) over SSH in sandboxed environments, with self-hosted n8n (Docker) and Notion as CRM.",
                     "Context and prompt engineering for grounded RAG (pgvector) and multimodal vision (Gemini Vision) on West-African use cases."]},
  "skills": [("AI", "Prompt engineering, context engineering, harnesses, multi-agent orchestration, RAG, Claude Code, Gemini, n8n"), ("Back-end", "Python, FastAPI, SQLAlchemy, PostgreSQL, pgvector, Redis"), ("Quality & security", "TDD, pytest, Playwright, Vitest, OWASP Top 10, Gitleaks"), ("Ops", "Linux, Docker, Git/GitHub, SSH, Vercel")]},
 "backend": {
  "label": {"fr": "Ingénieur Backend & Données (FastAPI)", "en": "Backend & Data Engineer (FastAPI)"},
  "headline": {"fr": "Ingénieur backend Python · FastAPI, PostgreSQL, Redis · APIs asynchrones et sécurisées", "en": "Python backend engineer · FastAPI, PostgreSQL, Redis · Secure async APIs"},
  "summary": {"fr": "Ingénieur backend orienté fiabilité : APIs FastAPI asynchrones, modélisation PostgreSQL, files de tâches Redis/ARQ, authentification JWT, tests systématiques (111 tests sur SoutraFood) et sécurité OWASP. Base mathématique et algorithmique solide (CPGE, Polytech Grenoble).",
              "en": "Reliability-minded backend engineer: async FastAPI APIs, PostgreSQL modelling, Redis/ARQ task queues, JWT auth, systematic testing (111 tests on SoutraFood) and OWASP security. Solid maths and algorithmic base (CPGE, Polytech Grenoble)."},
  "proj": ["avanza", "soutra", "smart", "kit"],
  "bullets": {"fr": ["Avanza : moteur quantitatif déterministe sur données BRVM, ingestion PDF, recherche vectorielle pgvector, 127 commits.",
                     "SmartStream : pipeline asynchrone (workers ARQ, FFmpeg, OpenCV), webhooks signés, quotas de facturation.",
                     "SoutraFood : API REST, JWT, SQLAlchemy 2.0, migrations, tests de charge Locust."],
              "en": ["Avanza: deterministic quant engine on BRVM data, PDF ingestion, pgvector search, 127 commits.",
                     "SmartStream: async pipeline (ARQ workers, FFmpeg, OpenCV), signed webhooks, billing quotas.",
                     "SoutraFood: REST API, JWT, SQLAlchemy 2.0, migrations, Locust load tests."]},
  "skills": [("Back-end", "Python, FastAPI, SQLAlchemy 2.0, async, JWT, REST"), ("Data", "PostgreSQL, pgvector, MongoDB, Apache NiFi, Redis, ARQ"), ("Quality & security", "pytest, TDD, Locust, OWASP, Gitleaks"), ("Ops", "Linux, Docker, Git, SSH, CI")]},
 "frontend-3d": {
  "label": {"fr": "Développeur Front-end & 3D Créatif", "en": "Front-end & Creative 3D Developer"},
  "headline": {"fr": "Développeur front-end créatif · Next.js 16, React Three Fiber, GSAP, WebGL", "en": "Creative front-end developer · Next.js 16, React Three Fiber, GSAP, WebGL"},
  "summary": {"fr": "Développeur front-end spécialisé dans les expériences web haute exécution : 3D temps réel (Three.js, R3F, GLSL), motion (GSAP, Lenis), performance (LCP 0,65 s) et tests (Vitest, Playwright). Plus de 10 démos déployées sur Vercel.",
              "en": "Front-end developer specialised in high-craft web experiences: real-time 3D (Three.js, R3F, GLSL), motion (GSAP, Lenis), performance (LCP 0.65 s) and testing (Vitest, Playwright). 10+ demos deployed on Vercel."},
  "proj": ["koffi", "texas", "villa", "motion"],
  "bullets": {"fr": ["Parcours 3D interactif en 6 chapitres (WebGL), 90 tests Vitest ; flagship GLB avec scénographie de braises, 82 tests.",
                     "Shader GLSL de distorsion liquide, scroll inertiel (Lenis), animations GSAP, LCP 0,65 s sur La Maison d'Akoula.",
                     "Studio vidéo Remotion 9:16 60 FPS piloté par code pour showcases produit."],
              "en": ["Interactive 6-chapter WebGL traversal, 90 Vitest tests; GLB flagship with ember scenography, 82 tests.",
                     "GLSL liquid-distortion shader, inertial scroll (Lenis), GSAP animation, 0.65 s LCP on La Maison d'Akoula.",
                     "Code-driven Remotion 9:16 60 FPS video studio for product showcases."]},
  "skills": [("Front-end", "Next.js 16, React, TypeScript, Tailwind v4, Astro"), ("3D & motion", "Three.js, React Three Fiber, GLSL, GSAP, Lenis, Remotion"), ("Quality", "Vitest, Playwright, Lighthouse, accessibilité"), ("Ops", "Vercel, Git/GitHub, Linux")]},
 "automation": {
  "label": {"fr": "Automatisation & Freelance (n8n, produits livrés vite)", "en": "Automation & Freelance (n8n, fast delivery)"},
  "headline": {"fr": "Développeur freelance & automatisation IA · n8n, WhatsApp, livraison rapide de sites et SaaS", "en": "Freelance developer & AI automation · n8n, WhatsApp, rapid delivery of sites and SaaS"},
  "summary": {"fr": "Développeur indépendant à Abidjan : j'automatise la production et l'opération de produits web avec n8n, WhatsApp Cloud API et agents IA, pour livrer vite sans sacrifier la qualité. Connaissance des paiements Mobile Money et des usages WhatsApp locaux.",
              "en": "Independent developer in Abidjan: I automate the production and operation of web products with n8n, WhatsApp Cloud API and AI agents, shipping fast without sacrificing quality. Working knowledge of West-African Mobile Money and WhatsApp usage."},
  "proj": ["live", "chap", "soutra", "kit"],
  "bullets": {"fr": ["Pipeline d'automatisation de production de sites : n8n auto-hébergé, Notion CRM, agent de code IA en environnement isolé.",
                     "Agent WhatsApp multimodal qui convertit photos et messages en commandes structurées (Gemini Vision, Supabase).",
                     "Billetterie flash et collecte en PWA : QR instantané, check-in caméra, zéro matériel."],
              "en": ["Site-production automation pipeline: self-hosted n8n, Notion CRM, sandboxed AI coding agent.",
                     "Multimodal WhatsApp agent turning photos and messages into structured orders (Gemini Vision, Supabase).",
                     "Flash ticketing and crowdfunding PWA: instant QR, camera check-in, zero hardware."]},
  "skills": [("Automation", "n8n (Docker), WhatsApp Cloud API, Notion, webhooks, Playwright"), ("AI", "Claude Code, Gemini Vision, prompt engineering"), ("Web", "Next.js, React, TypeScript, FastAPI"), ("Ops", "Docker, Linux, Vercel, Git")]},
}

CSS = """
@font-face{font-family:GS;src:url('GeneralSans-Variable.woff2');font-weight:100 900}
@font-face{font-family:GM;src:url('geistmono.woff2');font-weight:100 900}
@page{size:A4;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Liberation Sans',Arial,Helvetica,sans-serif;font-size:9.1pt;line-height:1.38;color:#161B22;padding:11mm 13mm}
h1{font-size:21pt;letter-spacing:-.02em;font-weight:700}
.hl{font-family:GM,monospace;font-size:8.6pt;color:#0B6E4F;margin-top:2px;font-weight:600}
.ct{font-family:GM,monospace;font-size:7.8pt;color:#57606A;margin-top:4px}
h2{font-family:GM,monospace;font-size:8pt;letter-spacing:.14em;color:#0B6E4F;border-bottom:1px solid #D0D7DE;padding-bottom:2px;margin:9px 0 5px}
p.s{margin-top:5px}
.row{display:grid;grid-template-columns:24mm 1fr;gap:4mm;margin-bottom:4px}
.d{font-family:GM,monospace;font-size:7.6pt;color:#57606A;padding-top:1px}
.t{font-weight:600}.m{color:#3B434C}
ul{padding-left:4mm}li{margin-bottom:1.5px}
.sk{display:grid;grid-template-columns:30mm 1fr;gap:1.5mm 4mm}.sk b{font-weight:600}
.av{margin-top:7px;font-family:GM,monospace;font-size:7.8pt;color:#0B6E4F}
"""

def e(x): return html.escape(x)

def render(vk, lang):
    v, t = VARIANTS[vk], T[lang]
    edu = "".join(f'<div class="row"><div class="d">{e(d)}</div><div><div class="t">{e(a)}</div><div class="m">{e(b)}</div></div></div>' for d,a,b in t["edu"])
    g = t["gap"]; i = t["intern"]
    exp = (f'<div class="row"><div class="d">2026 - {"présent" if lang=="fr" else "present"}</div><div><div class="t">{"Développeur full-stack indépendant et architecte IA, Abidjan" if lang=="fr" else "Independent full-stack developer and AI architect, Abidjan"}</div><ul>'
           + "".join(f"<li>{e(b)}</li>" for b in v["bullets"][lang]) + "</ul></div></div>"
           + f'<div class="row"><div class="d">{e(g[0])}</div><div><div class="t">{e(g[1])}</div><div class="m">{e(g[2])}</div></div></div>'
           + f'<div class="row"><div class="d">{e(i[0])}</div><div><div class="t">{e(i[1])}</div><div class="m">{e(i[2])}</div></div></div>')
    proj = "".join(f'<li><b>{e(PROJ[p][lang][0])}.</b> {e(PROJ[p][lang][1])}</li>' for p in v["proj"])
    sk = "".join(f"<b>{e(a)}</b><span>{e(b)}</span>" for a,b in v["skills"])
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><title>Yannick Sica | CV</title><style>{CSS}</style></head><body>
<h1>Yannick Sica</h1><div class="hl">{e(v["headline"][lang])}</div>
<div class="ct">Abidjan, Côte d'Ivoire · sicayannick@gmail.com · github.com/Yannick0911 · linkedin.com/in/sicayannick</div>
<p class="s">{e(v["summary"][lang])}</p>
<h2>{t["exp_h"]}</h2>{exp}
<h2>{t["proj_h"]}</h2><ul>{proj}</ul>
<h2>{t["skills_h"]}</h2><div class="sk">{sk}</div>
<h2>{t["edu_h"]}</h2>{edu}
<h2>{t["lang_h"]}</h2><div>{e(t["langs"])}</div>
<h2>{t["other_h"]}</h2><div>{e(t["other"])}</div>
<div class="av">&gt; {e(t["avail"])}</div></body></html>"""

for vk in VARIANTS:
    for lang in ("fr","en"):
        h = HERE / f"_{vk}_{lang}.html"; h.write_text(render(vk, lang), encoding="utf-8")
        pdf = OUT / f"CV_Yannick_Sica_{vk}_{lang.upper()}.pdf"
        subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--no-pdf-header-footer",f"--print-to-pdf={pdf}",f"file://{h}"],check=True,capture_output=True)
        h.unlink()
        print(pdf.name)
