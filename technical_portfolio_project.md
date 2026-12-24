# Laurent Hasson — Personal Technical Portfolio

**Project brief, implementation roadmap and seed asset inventory**  
**Version:** 0.2 · 2026-12-11  
**Status:** Planning; defer implementation until the master résumé is finalized.  
**Owner:** Laurent Hasson  
**Working title:** Laurent Hasson — Technical Portfolio

**Revision 0.2:** Adopted offline Python rendering to fully static HTML as the implementation architecture. JavaScript is optional progressive enhancement only. GitHub Pages or self-hosted static hosting remain deployment options; a custom domain is preferred for portability. The seed asset inventory is unchanged.

> This is a private working document, not the text of the public website. It consolidates the résumé-development conversation and the public material located during that work. Public evidence, author-reported accomplishments, and research leads are distinguished throughout. Review claims, intellectual property, confidentiality, and permissions before publication.

## 1. Purpose and positioning

Build an independent, durable, searchable index of a career spanning enterprise software, emerging web technologies, distributed systems, information retrieval, large-scale data infrastructure, predictive AI, and agentic systems. The portfolio should outlive individual employers, social networks, and product generations.

The résumé is the executive summary; the portfolio is the supporting knowledge base. It is not simply an extended résumé or a corporate product brochure.

### Objectives

1. Establish an industry-independent professional identity: CTO, Chief Architect, Technology Entrepreneur, and hands-on software engineer.
2. Catalog original work: patents, research papers, conference talks, articles, technical demonstrations, repositories, and substantial product and architectural contributions.
3. Make evidence easy to find by technical topic, project, organization, date, and type of contribution, without requiring a reader to understand the entire career chronology.
4. Give prospective employers, collaborators, developers, and researchers access to primary sources and concrete examples of engineering judgment.
5. Make the material discoverable by traditional search engines and AI retrieval systems, with stable URLs, semantic HTML, structured metadata, consistent attribution, and crawlable text.
6. Maintain a reusable, structured career knowledge base for targeted résumés, biographies, consulting profiles, talks, and future research.

### Editorial principles established during the résumé project

- Engineer by vocation, Chief Architect by expertise, CTO by responsibility. Technical leadership is not synonymous with the size of a reporting organization.
- Healthcare is domain expertise, not the professional identity. The portfolio should show genuine depth in several domains rather than look like a healthcare-only site or a generic AI profile.
- Emphasize emerging problem spaces, intellectual curiosity, systems scale, engineering craft, product judgment, and collaborative work.
- Be direct, positive, specific, and concise. Prefer numerals over spelled-out numbers. Avoid generic executive language and inflated claims.
- Attribute contributions accurately: distinguish personal architecture and code, team achievements, co-authored research, leadership of contributors, and corporate activity.
- Principles may be durable; architectures should be situational. Do not force all work into one architectural philosophy or imply that later third-party technologies descended from earlier patents.
- Separate experimental results from production metrics, proposed capabilities from implemented ones, and regulatory experience from formal attestations.

### Approved résumé profile (source text, not necessarily final website copy)

At heart, I am a software engineer who architects and builds complex, large-scale systems. Throughout my career, this has led me to Chief Architect and CTO roles in large enterprises as well as startups, combining technology and product strategy with hands-on engineering. I continue to design and write software every day with my teams.

My technical foundations are in operating systems, compilers, programming languages, and databases. I am particularly drawn to emerging technologies and problems for which established approaches are still taking shape. This has often meant immersing myself in new domains, developing deep expertise and contributing to their evolution, from early e-commerce, enterprise search and web technologies to clinical intelligence, large-scale data systems and AI.

I enjoy working alongside talented engineers in highly collaborative environments, questioning assumptions and exploring better ways to build products. Having worked with applied AI since 2010, my current focus includes agentic architectures, AI reliability, governance and economics, and rethinking how we create software. As AI expands what we can build and how quickly we can build it, deciding what to build in the first place becomes an increasingly strategic responsibility.

Co-founded 3 technology companies, named inventor on 20+ patents, published research papers and created 5 open-source projects. Extensive international engineering and business experience across North America, Europe and Asia.

**Verification note:** The above is the approved résumé wording from the conversation. The 20+ patent count should be reconciled against granted patents, published applications, and patent families before the public site adopts it. The 5 open-source projects should also be mapped to actual repositories and roles.

## 2. Proposed public site architecture

Use a personal domain (the existing `laurent-hasson.com` domain is a candidate, subject to confirming ownership, DNS and existing site constraints). The exact URL structure, hosting provider and visual design are decisions for the implementation phase. The offline Python-to-static-HTML publishing architecture is agreed; see §4.1.

| Page | Purpose |
|---|---|
| `/` | Short profile, current interests, selected work, links to evidence |
| `/about/` | Professional narrative, education, international experience, engineering approach |
| `/work/` | Career timeline and substantial projects, including the 2 related current ventures |
| `/topics/` | Technical-domain index with curated introductions and cross-linked evidence |
| `/projects/` | Architectural case studies and products, including TILDA and agentic infrastructure |
| `/publications/` | Research papers, conference proceedings, abstracts and presentations |
| `/patents/` | Searchable invention catalog, grouped by family and technical area |
| `/talks/` | Keynotes, technical talks, demos, recordings and slides |
| `/writing/` | Technical articles and selected posts, with original publication links |
| `/open-source/` | Repositories, contributions, licenses, documentation and project history |
| `/timeline/` | Optional chronological view across all asset types |
| `/resume/` | Downloadable current résumé and short public profile; use a privacy-reviewed version |
| `/contact/` | Professional contact channels, without unnecessary personal details |

### Technical topic taxonomy

Use a small set of durable, cross-cutting topics rather than creating a silo for each employer:

- Agentic AI architecture and orchestration
- AI evaluation, reliability, observability and economics
- Enterprise security, privacy, compliance and regulated environments
- Data modeling, code generation and schema evolution
- Large-scale analytical systems and semantic interoperability
- Enterprise search, information retrieval and RAG
- Real-time computing, event processing and predictive intelligence
- Web application architecture, synchronization and mobile web
- E-commerce, marketplaces and business process management
- Open-source strategy, developer ecosystems and standards adoption
- AI-assisted software engineering and product development
- Applied healthcare and life sciences research

Assets can have multiple tags. Distinguish topics that explain technical expertise from industry tags such as healthcare, finance, commerce and enterprise software.

### Navigation and content model

- Each substantial asset gets a stable detail page, not merely an outbound link. Include a short original description, technical context, contribution/role, results with qualifications, and primary source links.
- Every asset is reachable through the relevant topic page, asset-type listing and chronological view where appropriate.
- Offer filters for topic, era, company, asset type and verification status. Render the underlying lists in HTML even without JavaScript.
- A technical case study is a curated narrative linking several assets; it is not a replacement for their individual records.
- Avoid duplicating entire third-party articles or publishing copied figures without permission. Link to originals or reproduce only material rights permit.

## 3. Step-by-step implementation roadmap

| Step | Work | Deliverable / acceptance criterion |
|---|---|---|
| 1 | Finish the master résumé; collect approved section text and current role dates. Decide public/private boundaries. | Approved résumé and publication policy |
| 2 | Set up a Git repository and content inventory. Import all seed assets in §5–§10 with IDs, titles, source links and status. | Version-controlled asset registry; no invented metadata |
| 3 | Reconcile identity and chronology. Search name variants, verify official role names, publication authorship, affiliations and overlapping roles. | Canonical identity record and evidence-backed timeline |
| 4 | Audit patent families. Retrieve each publication/grant, original priority and filing dates, inventors, assignee, status, continuation relationships. Search early commerce and BlackBerry leads. | Deduplicated patent catalog; independently counted grants, applications and invention families |
| 5 | Complete research bibliography. Collect DOIs, PMID/PMCID, venues, exact dates, author order, proceedings status, abstracts, author contributions, and legally shareable materials. | Verified publication records; separate accepted/presented/in-press/published states |
| 6 | Recover presentations, demonstrations and technical writing. Search conference archives, news, old company blogs and video platforms. Ask for personal archives if links disappeared. | Source-linked talk/article catalog; transcripts or original summaries where permitted |
| 7 | Audit open-source projects. Identify canonical repos, release dates, licenses, commit evidence, authors and maintainers; distinguish creator vs contributor vs technical lead. | 5-project list reconciled with actual repositories; historical contributions indexed |
| 8 | Build architectural case studies. Start with TILDA, capabilities-first agentic systems, real-time clinical AI, IBM commerce, and enterprise search. Obtain clearance for metrics and examples. | 5 initial case studies with original text, diagrams and linked evidence |
| 9 | Implement the agreed offline Python renderer using JSON/Markdown sources and HTML templates. Build all pages, indexes and links into static files; deploy a preview on the chosen static host. | Accessible preview with stable routes and complete HTML content when JavaScript is disabled |
| 10 | Generate SEO and machine-readable metadata (§4) in the same offline build: sitemap, embedded JSON-LD, canonical URLs, feeds and public JSON index. | Crawlable site with validated metadata and no JS dependency for primary text or discovery |
| 11 | Review security, privacy, copyright and publication clearance. Validate links, authorship, claims, accessibility, mobile layout and metadata. | Reviewed launch candidate; private records excluded from public build |
| 12 | Publish and connect identity profiles. Submit sitemap, update LinkedIn/GitHub links, create résumé link to the portfolio, monitor indexing. | Public portfolio with discoverable entry points |
| 13 | Maintain incrementally. Add papers and talks as published, check links and metadata, preserve redirects, review claims and evidence. | Repeatable maintenance workflow and periodically updated archive |

**MVP scope:** a homepage, about page, topic index, evidence catalog with 20–30 curated assets, 3–5 architectural case studies, and a current résumé link. Do not delay launch until every historical record has been found.

## 4. Implementation and discoverability guidance

### 4.1 Content-first technical architecture — agreed decision

**Use a simple offline Python renderer to generate fully rendered static HTML.** Keep JSON and Markdown as the canonical authoring formats, not as a client-side data API required to render pages. This avoids the crawler limitations encountered with JavaScript-generated sites. No SPA, runtime template renderer, database, CMS, Node.js build stack or application server is required for the core site.

The core website must remain complete and navigable with JavaScript disabled. Every substantive asset, topic page, timeline and index is generated at build time; ordinary `<a href="...">` links connect them. CSS and optional modest ES6 modules may enhance filtering, sorting, search and theme selection, but must not be required to retrieve or display primary content. A public JSON catalog is an additional representation, not the mechanism for rendering the website.

#### Build pipeline

```text
Version-controlled JSON asset registry + Markdown narratives
                           |
                           v
               Offline Python build.py
     Validate schemas, references, visibility and metadata
     Render Markdown and HTML templates; resolve cross-links
                           |
                           v
               Fully static publication tree
     HTML pages + CSS + optional progressive-enhancement JS
     Embedded JSON-LD + sitemap.xml + RSS/Atom + robots.txt
     Public asset index (JSON) + approved media
                           |
                           v
          GitHub Pages OR self-hosted static site
                    Optional custom domain
```

#### Proposed repository layout

```text
portfolio/
  data/
    profile.json
    organizations.json
    career.json
    patents.json
    publications.json
    presentations.json
    articles.json
    projects.json
    taxonomy.json
  schemas/
    portfolio.schema.json
  content/
    biography.md
    case-studies/
  templates/
    base.html
    index.html
    category.html
    asset.html
  static/
    css/
    js/                   # optional enhancements only
    images/
  build.py
  requirements.txt
  README.md
  docs/                   # generated public site; alternatively dist/
    index.html
    topics/
    patents/
    publications/
    projects/
    sitemap.xml
    robots.txt
    feed.xml
    assets.json
```

Private working material, unpublished metrics and confidential source records belong in a separate access-controlled repository or local workspace, outside any public GitHub repository and outside the public build input. Merely excluding files from the website output does not protect them if the source repository is public.

#### Python implementation steps

1. Load JSON records and Markdown narratives using UTF-8; validate the registry against JSON Schema (e.g., `jsonschema`). Check unique IDs/slugs, controlled taxonomy values, cross-references and public approval status.
2. Select only explicitly approved public records and fields. Fail the build on unresolved references, duplicate public routes or missing required metadata; do not export internal notes or private source URLs.
3. Convert Markdown to HTML with an appropriate Markdown library; render Jinja2 templates with HTML autoescaping and carefully controlled Markdown HTML handling. Generate individual asset pages and type/topic/organization/chronology indexes directly into HTML.
4. Generate canonical URLs, titles, descriptions, author attribution, internal links and embedded JSON-LD from the same validated records. Use a configurable public base URL and base path so the same generator supports an account site, a GitHub project site or a custom domain.
5. Copy approved CSS, optional JS and media. Generate `sitemap.xml`, `robots.txt`, RSS/Atom and a public `assets.json` catalog. All discoverable links must work from the rendered HTML without executing scripts or fetching JSON.
6. Build to a clean output directory; check internal links, duplicate canonical URLs, structured metadata, sitemap coverage and private-data leakage. Inspect representative raw HTML with JavaScript disabled or an HTTP/text-only client. Document a single repeatable build command such as `python build.py`.
7. Deploy only the generated public tree. Run the same build locally or in CI; keep dependencies small and version-pinned. Preserve stable slugs and maintain redirects when public URLs change.

The first iteration should deliberately remain small: a Python script, a few templates, JSON Schema validation and CSS. Add features only when they solve an actual publishing or navigation need.

#### Hosting decision — deferred until deployment

| Consideration | GitHub Pages | Self-hosted static site |
|---|---|---|
| Setup | Account site (e.g., `<username>.github.io`) or project site; publish generated files via a configured branch or Pages workflow | Serve generated files from an existing web server, static hosting service or cloud storage/CDN |
| Build | Local Python build or GitHub Actions running the same script; publish only build output | Same Python build; deploy via file upload, sync or existing release tooling |
| Domain | Default GitHub Pages URL or custom personal domain | Personal domain with DNS and HTTPS configured for the chosen host |
| Operations | Minimal hosting administration | Full control over server configuration, headers, logs and deployment |
| Portability | High; output is ordinary static HTML and assets | High; identical output can be hosted elsewhere |

**Preferred starting option:** GitHub Pages, optionally attached to a personal domain. Self-hosting is equally compatible with the architecture. Laurent will decide whether to use an account site, an existing personal domain or a newly registered domain. Confirm existing site/DNS constraints before changing any domain configuration. Do not make the project dependent on a particular host's URL structure or runtime features. For GitHub Pages, bypass any unintended Jekyll processing if applicable (e.g., `.nojekyll` for branch-based publishing).

### 4.2 Suggested asset record schema

| Field | Meaning |
|---|---|
| `id`, `slug`, `type` | Stable identifier, URL slug, asset type |
| `title`, `summary`, `description` | Exact source title and original human-readable commentary |
| `date`, `datePrecision`, `dateKind` | Date with precision; filing, publication, presentation, release, etc. |
| `authors`, `contributors`, `role` | Exact credited names and Laurent's contribution |
| `organizations`, `affiliations` | Corporate or research affiliations at the time |
| `topics`, `industries`, `technologies` | Controlled tags |
| `sourceUrls`, `canonicalSourceUrl`, `identifiers` | Primary evidence, DOI, patent ID, PMID, repository, video |
| `relatedIds` | Explicit relationships to case studies and other assets |
| `results` | Metric, value, unit, scope, baseline, source, limitations |
| `publicationStatus`, `evidenceStatus` | Publication/grant status and independent verification state |
| `rights`, `visibility`, `approvalStatus` | License, publication clearance, public/private restriction |
| `lastChecked`, `notes` | Source freshness, internal follow-up items |

Example of a research record (illustrative; metadata should be normalized in implementation):

```json
{
  "id": "paper-2026-full-text-screening",
  "type": "publication",
  "slug": "automated-full-text-screening-2026",
  "title": "Automated full-text screening and accelerated reviews using large language models with context-aware agents: an exploratory analysis in biomarker research",
  "date": "2026-05-05",
  "dateKind": "online-publication",
  "role": "co-author",
  "identifiers": {"doi": "10.1093/ehjdh/ztag070", "pmid": "42182048", "pmcid": "PMC13193579"},
  "canonicalSourceUrl": "https://doi.org/10.1093/ehjdh/ztag070",
  "topics": ["agentic-ai", "ai-evaluation", "information-retrieval", "clinical-research"],
  "publicationStatus": "published",
  "evidenceStatus": "public-record-checked",
  "visibility": "candidate-public"
}
```

### 4.3 Search engine indexing

- Serve unique HTML titles, meta descriptions, meaningful headings and clear internal links for each substantive page.
- Use canonical URLs, permanent redirects after slug changes, a generated XML sitemap, appropriate `robots.txt`, and a separate noindex policy for staging or non-public material. Never rely on `robots.txt` to protect sensitive data.
- Use descriptive anchor text and image alt text. Provide transcripts or textual descriptions for important demonstrations when rights permit.
- Add Open Graph metadata for link previews and a feed (RSS/Atom) for new publications and writing.
- Register the domain with Google Search Console and Bing Webmaster Tools; submit the sitemap and inspect representative URLs after launch.
- Validate accessibility, mobile rendering and fast load times. Keep main content visible in source HTML, not only in interactive widgets.

### 4.4 AI discoverability and entity resolution

- Use one canonical author page and a stable `@id` for Laurent. Record name variants `Laurent Hasson`, `Laurent D. Hasson`, `Laurent David Hasson` and username `ldhasson` where supported by public records.
- Provide JSON-LD using appropriate Schema.org types such as `Person`, `WebSite`, `ProfilePage`, `ScholarlyArticle`, `Article`, `SoftwareSourceCode`, and `VideoObject` where the data and asset support them. Use `CreativeWork` or ordinary identifiers for patents if no suitable specific type is established. Link each asset back to the appropriate author(s), organization(s) and source.
- Use `sameAs` only for verified identity/profile links; use citation/source relationships for individual articles, papers and patents. Do not mark unrelated corporate assets as identical to a person.
- Publish clear, self-contained summaries containing the problem, implementation, date, contribution, result, and limitations. Prefer specific facts and primary evidence over marketing language.
- Expose an optional public JSON asset index alongside the human-readable pages. Generate it from the same approved registry so facts do not diverge. An `llms.txt` file may be an optional experiment, not a universal standard or guarantee of indexing.
- At implementation time, check current crawler policies and deliberately decide which search, retrieval and model-training crawlers may access public material; these purposes and controls may differ. Do not promise inclusion in any AI answer or search result.

### 4.5 Maintenance, privacy and acceptance checks

- Build and optional CI checks: schema validity, duplicate IDs, broken internal links, canonical conflicts, missing title/description/source, invalid JSON-LD, sitemap coverage, accidental private content and missing metric qualifications.
- Verify the generated website with JavaScript disabled and via raw HTTP/HTML inspection: asset titles, summaries, attribution, sources and internal links must all be present without runtime rendering. Test both root and non-root deployment paths as applicable.
- For public links, record last successful check and distinguish unavailable, paywalled, moved and archived sources. Keep stable identifiers such as DOIs and patent numbers.
- No patient-level records, private customer material, proprietary source code, contracts, audit reports, or identifying clinical screenshots. Redact demonstrations and obtain approval for commercial metrics where needed.
- Check rights before downloading, embedding or republishing figures, conference slides, videos and historical corporate materials. Preserve co-author and team attribution.
- Use a public résumé distinct from the private application version if contact details or other material warrant it.

## 5. Seed inventory — identity, company and publication indexes

**Evidence legend:** **Checked** = public page or search result located again during preparation of this brief on 2026-12-11; **Recorded** = link or fact collected during the résumé conversation but not individually rechecked for this brief; **Lead** = incomplete item requiring research; **Private** = author-reported or sensitive, not approved for public disclosure. Checked does not mean independently audited or that every statement on the source is true.

| ID | Source | Status | Value |
|---|---|---|---|
| IDX-01 | [Laurent Hasson — LinkedIn](https://www.linkedin.com/in/laurenthasson) | Checked | Canonical public professional profile candidate; project listing and historical career leads |
| IDX-02 | [CapsicoHealth newsroom](https://www.capsicohealth.com/news.html) | Checked | Corporate articles, conference announcements and research leads; inspect each item for personal attribution |
| IDX-03 | [CapsicoHealth product overview](https://capsicohealth.com/products.html) | Checked | Corporate context for product architecture and AI workbench |
| IDX-04 | [CapsicoHealth life sciences](https://capsicohealth.com/life-sciences.html) | Checked | Context for RWE, medical affairs and longitudinal data products |
| IDX-05 | [TILDA GitHub repository](https://github.com/CapsicoHealth/Tilda) | Checked | Primary code and documentation source |
| IDX-06 | [Justia — Laurent Hasson](https://patents.justia.com/inventor/laurent-hasson) | Checked | Patent/application index |
| IDX-07 | [Justia — Laurent D. Hasson](https://patents.justia.com/inventor/laurent-d-hasson) | Checked | Alternative inventor index |
| IDX-08 | [Justia — Laurent David Hasson](https://patents.justia.com/inventor/laurent-david-hasson) | Checked | Alternative inventor index |
| IDX-09 | [Google Patents inventor query](https://patents.google.com/?inventor=Laurent+Hasson) | Recorded | Initial broad search; repeat with name variants and IBM/RIM assignees |
| IDX-10 | CapSensa corporate site and product pages | Lead | Confirm canonical domain, release history and authorized public claims |

## 6. Research papers, conferences and scientific assets

| ID | Asset and links | Status / notes |
|---|---|---|
| PUB-01 | **Automated full-text screening and accelerated reviews using large language models with context-aware agents: an exploratory analysis in biomarker research** — [DOI](https://doi.org/10.1093/ehjdh/ztag070), [journal](https://academic.oup.com/ehjdh/article/7/5/ztag070/8670091), [PubMed](https://pubmed.ncbi.nlm.nih.gov/42182048/), [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13193579/) | Checked. European Heart Journal – Digital Health, 2026, 7(5), ztag070; online May 5, 2026. Co-author Laurent Hasson, CapsicoHealth; iCARE4CVD consortium. |
| PUB-02 | **Cost-Sensitive Multi-Agent Workflow for Oncology Data Extraction and AI-Driven Validation** — [IEEE BIBM 2026 UGHS schedule](https://bibm2026-hs.github.io/BIBM2026_UGHS_schedule.html), [companion technical article](https://www.linkedin.com/pulse/building-controlled-agentic-workflow-public-oncology-data-agimc/) | Checked. Dec 3, 2026, Dallas; paper ID S59226; authors Gayathri Vunnava, Laurent Hasson, Shloke Meresh, Jakka Sairamesh. Author reports presentation took place; program confirms listing. Proceedings/DOI not yet verified. Credit team and lead researcher. |
| PUB-03 | **A platform for business-to-business sell-side, private exchanges and marketplaces** — [IBM Research](https://research.ibm.com/publications/a-platform-for-business-to-business-sell-side-private-exchanges-and-marketplaces), [accessible paper copy](https://www.academia.edu/104744133/A_platform_for_business_to_business_sell_side_private_exchanges_and_marketplaces), [DBLP index](https://dblp1.uni-trier.de/db/journals/ibmsj/ibmsj41.html) | Checked. IBM Systems Journal, vol. 41, no. 2, 2002. Authors Jakka Sairamesh, Rakesh Mohan, Manoj Kumar, Laurent D. Hasson, Craig Bender (DBLP). Recover DOI, page range and career biography. Covers configurable trading, catalogs, process orchestration and marketplaces. |
| PUB-04 | **Combining Weather and Pollution Indicators with Insurance Claims for Identifying and Predicting Asthma Prevalence and Hospitalizations** — [ResearchGate record](https://www.researchgate.net/publication/350919437_Combining_Weather_and_Pollution_Indicators_with_Insurance_Claims_for_Identifying_and_Predicting_Asthma_Prevalence_and_Hospitalizations) | Checked secondary bibliographic lead; verify publisher, exact year, venue, authors, DOI and status. Original résumé referred to 2021 and uncertain venue; do not reproduce that uncertainty as a definitive citation. |
| PUB-05 | AI-driven sepsis risk / real-time EMR research (360Fresh and Advisory Board) | Lead. Locate published evaluations, posters, abstracts and contemporary hospital case studies. |
| PUB-06 | Social determinants of health and value-based care | Lead. Original résumé mentions this work; recover exact publications and roles. |
| PUB-07 | Additional IBM Systems Journal and developerWorks work on web and commerce platforms | Lead. Search author variants, IBM archive and historic article references in patents. |
| PUB-08 | iCARE4CVD additional research, talks and project material | Lead. The consortium is documented in PUB-01; recover additional personal contributions separately. |

### 6.1 Evidence notes for the 2 modern research case studies

**Full-text literature screening (PUB-01):** The published abstract describes a corpus of 5,405 selected publications, model comparison, RAG and agents, and evaluation against human reference standards. In its validation, sensitivity was 91.4% and specificity 53.2%; repeated runs on a batch of 1,000 documents were consistent. The study reports better F1/inter-rater performance than human reviewers. LLaMA 3.3 70B was selected in the model comparison. The consistency result must not be represented as perfect accuracy. Local execution and inference economics are important author-reported design considerations, not the central published outcome.

**Oncology extraction (PUB-02):** The corporate technical article documents a specific 4-record public oncology data request: 287,143 tokens initially vs 25,071 after redesign (91.3% reduction), with all 4 requested records validated. The approach includes structured cache reuse and deterministic record/time validation and formatting. This is a scoped team experiment, not a production-wide benchmark or evidence that token cost always falls by the same percentage. The final proceedings publication remains to be verified.

## 7. Recent technical articles and demonstrations

All 7 LinkedIn URLs below were accessible as public text during preparation. The 2 demonstration posts expose accompanying text/transcript material; running software and video contents were not independently tested. Preserve exact author and publication dates when creating public detail records; some articles are corporate-authored rather than individually bylined.

| ID | Asset | Themes / use |
|---|---|---|
| WR-01 | [Are we tracking the right metrics for consuming AI coding agents?](https://www.linkedin.com/pulse/we-tracking-right-metrics-consuming-ai-coding-agents-laurent-hasson-u6ymc/) | AI engineering productivity, model mix, cost, time, coordination overhead and product selection. |
| WR-02 | [Data Quality & Compliance In The Age Of AI](https://www.linkedin.com/pulse/data-quality-compliance-age-ai-capsicohealth-u88ne/) | Deterministic checks, intelligent orchestration, ongoing data quality and governed analytics. |
| WR-03 | [Legal and Technical Barriers for Setting up Compliant IT Sandboxes for Medical Research](https://www.linkedin.com/pulse/legal-technical-barriers-setting-up-compliant-sandboxes-of7ic/) | Secure research environments, regulatory constraints, data access and system-level governance. |
| WR-04 | [Agents Need Help From Formal Foundations](https://www.linkedin.com/pulse/agents-need-help-from-formal-foundations-capsicohealth-x08ic/) | Ontologies, codebooks, formal semantics and deterministic tools in agentic workflows. |
| WR-05 | [Capabilities-first approach — demonstration, part 1](https://www.linkedin.com/posts/laurenthasson_ai-capabilitiesfirst-agents-ugcPost-7506115972085202944-mlh5/) | Capability discovery, composition and building agents from the knowledge systems upward. |
| WR-06 | [Agentic testing and benchmarking — demonstration, part 2](https://www.linkedin.com/posts/laurenthasson_so-here-is-my-part-2-of-3-showing-you-what-ugcPost-7507837616533274624-QfXb/) | Reusable testing, cross-model comparison and operational monitoring. Locate part 3 if published. |
| WR-07 | [Building a Controlled Agentic Workflow for Public Oncology Data](https://www.linkedin.com/pulse/building-controlled-agentic-workflow-public-oncology-data-agimc/) | Team research, architectural simplification, structured caching and token efficiency; companion to PUB-02. |

**WR-01 quantitative notes:** Laurent's article estimates 4 person-weeks of effort for one AI-assisted development period vs an estimated 36 person-weeks under a previous team-based approach. It is a self-reported retrospective comparison, not a controlled productivity study. The conversation also recorded approximately $10/hour vs $2/hour for alternative model consumption patterns; verify exact units, context and quoted values from the article before publishing. Avoid extrapolation to all engineers or projects.

### Historical web writing

| ID | Asset | Status / use |
|---|---|---|
| WR-08 | [3D Cubes for AliceJS, Part 2](https://openbbnews.wordpress.com/2012/10/10/alice-3dcube-2/) | Checked. Historical technical post attributed to `ldhasson`, Oct 10, 2012. CSS transforms, DOM abstractions and animation; recover other posts in series. |
| WR-09 | FaceClient Components articles about rich clients and portlet programming | Lead from IBM patent references. Recover exact titles, dates, author lists and original developerWorks/archived links. |

## 8. Historical presentations and independent industry references

| ID | Asset and link | Status / significance |
|---|---|---|
| TALK-01 | [The Guardian — RIM to app developers: Say no to Native Is Better Syndrome](https://www.theguardian.com/technology/appsblog/2012/mar/19/blackberry-web-apps) | Checked. March 19, 2012; independent coverage of Laurent's London Web Summit keynote on mobile web application strategy. |
| TALK-02 | [Mobilism 2012 — Tricks and hacks for a more native feel in a mobile browser](https://confpad.io/conferences/mobilism-2012/tricks-and-hacks-for-a-more-native-feel-in-a-mobile-browser) | Checked. May 10–11, 2012; technical talk record, video link. Capture actual original video URL and rights. |
| TALK-03 | [Async — AliceJS: CSS animations for apps & games](https://asyncjs.com/alice/index.html) | Checked. March 15, 2012, Brighton; event page documents animation library and Laurent's RIM responsibilities. |
| TALK-04 | [IEEE BIBM 2026 UGHS symposium](https://bibm2026-hs.github.io/BIBM2026_UGHS_schedule.html) | Checked. Dec 3, 2026; see PUB-02. Verify who actually delivered presentation; do not imply Laurent was the speaker merely because he is co-author. |
| REF-01 | [RIM BlackBerry WebWorks platform announcement — SEC archive](https://www.sec.gov/Archives/edgar/data/1070235/000107023510000036/pr102710.htm) | Checked. 2010 corporate announcement documenting web-platform release and collaboration with Dojo, jQuery, Nitobi, Sencha and GitHub. Corporate evidence, not proof of every individual contribution. |
| REF-02 | [Announcing jQuery Mobile 1.0](https://blog.jquerymobile.com/2011/11/16/announcing-jquery-mobile-1-0/) | Checked. Nov 16, 2011; names Laurent among contributors/supporters. Confirm code vs other contribution from project history if desired. |
| REF-03 | jQuery Mobile 1.1.0 acknowledgment | Recorded lead from prior research; recover canonical announcement URL and confirm name. |
| TALK-05 | BlackBerry DevCon talks, hackathons and industry meetings | Lead. Search event programs and recordings, including North America and Europe. |
| TALK-06 | Additional CapsicoHealth conferences and scientific workshops | Lead. Use newsroom index, conference proceedings and author variants. |

## 9. Open-source projects and contributions

| ID | Project | Source and status |
|---|---|---|
| OSS-01 | **TILDA** — model-driven data architecture, generated code, schema migrations, analytical structures, formal model definitions | [GitHub](https://github.com/CapsicoHealth/Tilda) (Checked); [documentation mirror](https://github-wiki-see.page/m/CapsicoHealth/Tilda/wiki/Introduction) (Checked); [official wiki candidate](https://github.com/CapsicoHealth/Tilda/wiki/Introduction) (verify exact page). Lead case study. The `r2.7` branch and `TildaJsonSchema.json` are historical working leads; verify paths and current release. |
| OSS-02 | **Wanda** — framework; clarify scope, architecture and original release | [Wanda documentation mirror](https://github-wiki-see.page/m/CapsicoHealth/Wanda/wiki/Login-Workflow) (Checked); [GitHub repository candidate](https://github.com/CapsicoHealth/Wanda) (verify canonical repository and contribution record). |
| OSS-03 | **AliceJS** — advanced CSS3 animations / mobile web demonstration | TALK-03 and WR-08 corroborate project activity. Canonical original repository, licenses, release history and maintainers still to recover. |
| OSS-04 | **ZoeJS** — mobile web visual capabilities demonstration | Author-reported and listed in original résumé. Recover canonical repository, exact description, dates and co-creators. |
| OSS-05 | **FloriaJS** — JavaScript framework for data/UI component management | Listed on public LinkedIn profile and original résumé. Recover canonical repository, license, releases and attribution. |
| OSS-06 | **Apache Lucene** | Author reports contributions/technical leadership around attribute/field-based search in v2/v3 era. Recover issues, mailing lists, commits and feature attribution; do not claim invention of Lucene's general fielded-search functionality. |
| OSS-07 | **Apache Solr** | Author reports leading the contributing team rather than direct contribution. Locate supporting records and credit the team. |
| OSS-08 | **Apache Hadoop** | Original résumé names contributions. Recover specific work and role before public claims. |
| OSS-09 | **Dojo** | IBM rich-web framework work and BlackBerry community collaboration; recover direct contribution evidence. |
| OSS-10 | **jQuery Mobile** | REF-02 explicitly credits Laurent among contributors/supporters. |
| OSS-11 | **PhoneGap / Apache Cordova** | Author reports strategic/technical collaboration; recover records, differentiate community participation from code contributions. |
| OSS-12 | **PostgreSQL** | Original résumé names contributions; identify commits, issues, documentation or other work. |
| OSS-13 | **JJROM** (additional historical lead) | LinkedIn profile lists an earlier full-stack relational mapping framework; determine whether it was open source and relationship to TILDA before adding to project count. |

## 10. IBM patent seed catalog

The résumé conversation identified 20 technical topics represented by 22 US patent/publication identifiers below. These are a starting index, not a verified count of independent inventions or granted patents. Descriptions are paraphrased topic labels, not exact legal titles. Individual records and inventor matches have not all been reopened for this brief. Use the linked records, name-variant indexes in §5, and official USPTO records to normalize data. A1 denotes a published application; B2 generally denotes a grant. Neither by itself establishes current enforceability or distinct patent-family membership.

### 10.1 E-commerce and business process management

| ID | Reported filing era | Topic | Publication/grant links |
|---|---|---|---|
| PAT-01 | 2001 | Composition of business processes across trading mechanisms | [US7689435B2](https://patents.google.com/patent/US7689435B2/en) |
| PAT-02 | 2001 | Automatic state transitions in business-process state machines | [US20030050813A1](https://patents.google.com/patent/US20030050813A1/en) |
| PAT-03 | 2001 | Monitoring, tracing and auditing state-machine execution | [US20030050789A1](https://patents.google.com/patent/US20030050789A1/en) |
| PAT-04 | 2001 | Dynamic user groups and approvers in business processes | [US20030050820A1](https://patents.google.com/patent/US20030050820A1/en) |

**Personal connection:** Laurent recognizes this cluster as early work on the types of formal composition, transitions and monitoring he later implemented in agentic flow architectures. The FlexFlow business-process system discussed in PUB-03 is a contextual source to examine. Do not claim direct technological descent or ownership transfer without evidence.

### 10.2 Enterprise search and information retrieval

| ID | Reported filing era | Topic | Publication/grant links |
|---|---|---|---|
| PAT-05 | 2005 | Dynamic resource allocation for enterprise search | [US7680763B2](https://patents.google.com/patent/US7680763B2/en) |
| PAT-06 | 2006 | Security-aware search across independent applications | [US8938474B2](https://patents.google.com/patent/US8938474B2/en), [US9230083B2](https://patents.google.com/patent/US9230083B2/en) |
| PAT-07 | 2007 | Hierarchical seedlists for controlled crawling | [US10176258B2](https://patents.google.com/patent/US10176258B2/en) |
| PAT-08 | 2007 | Metadata mapping across heterogeneous searchable content | [US20090006364A1](https://patents.google.com/patent/US20090006364A1/en) |
| PAT-09 | 2007 | Search across applications and associated annotations | [US8140507B2](https://patents.google.com/patent/US8140507B2/en) |
| PAT-10 | 2007 | Unified search interfaces across application fields | [US20080177718A1](https://patents.google.com/patent/US20080177718A1/en) |
| PAT-11 | 2010 | Differentiated index-update frequencies | [US8838571B2](https://patents.google.com/patent/US8838571B2/en) |

**Personal connection:** Foundation for later database full-text search and RAG work. Enterprise documents lack the same public-web hyperlink signals, motivating alternative relevance features. Query-time authorization across heterogeneous sources is especially relevant to modern enterprise knowledge retrieval.

### 10.3 Web application architecture and formal data modeling

| ID | Reported filing era | Topic | Publication/grant links |
|---|---|---|---|
| PAT-12 | 2004 | Preservation of formal models between server and browser-side JavaScript objects | [US7480894B2](https://patents.google.com/patent/US7480894B2/en) |
| PAT-13 | 2004 | Distributed session timeout management | [US9654544B2](https://patents.google.com/patent/US9654544B2/en) |
| PAT-14 | 2004 | JavaScript resource management and internationalization | [US20060117257A1](https://patents.google.com/patent/US20060117257A1/en) |
| PAT-15 | 2005 | Interoperability between Eclipse Modeling Framework and non-EMF objects | [US7506303B2](https://patents.google.com/patent/US7506303B2/en) |
| PAT-16 | 2005 | Separating markup and data in browser applications | [US8001456B2](https://patents.google.com/patent/US8001456B2/en) |
| PAT-17 | 2006 | Selective updates of browser page elements | [US20080162488A1](https://patents.google.com/patent/US20080162488A1/en) |

**Personal connection:** Laurent identifies PAT-12, PAT-15 and PAT-16 as early expressions of the model-driven ideas that later informed TILDA. PAT-16 and PAT-17 reflect work on event-driven partial browser updates and separation of state/data from presentation. These address problems familiar in modern reactive web frameworks, including React; do not imply React adopted or descended from these patents.

### 10.4 Accessibility and visualization

| ID | Reported filing era | Topic | Publication/grant links |
|---|---|---|---|
| PAT-18 | 2005 | Accessible role/state information in HTML | [US7895570B2](https://patents.google.com/patent/US7895570B2/en) |
| PAT-19 | 2006 | Visualizing and detecting patterns in change-tracking information | [US8024214B2](https://patents.google.com/patent/US8024214B2/en), [US8160910B2](https://patents.google.com/patent/US8160910B2/en) |
| PAT-20 | 2007 | Keyboard navigation of hierarchical UI components | [US7844637B2](https://patents.google.com/patent/US7844637B2/en) |

### 10.5 Patent research backlog

- Search IBM early e-commerce work (session management, shopping carts, web accessibility and other 1996–2001 filings); the initial catalog is concentrated in 2001–2010.
- Investigate possible RIM/BlackBerry filings. Laurent recalls perhaps 1–2, but these are not verified.
- Check all name variants and assignees; follow continuations, related applications, foreign equivalents and patent families. Confirm inventorship for each entry.
- Record exact legal titles, dates, grant numbers, published applications, assignees and status. Count unique granted US patents and unique families separately.
- Link patents to technical context and the actual product/project, with original short descriptions. Preserve co-inventor attribution and avoid claims of priority or foundational influence unsupported by historical evidence.

## 11. Career timeline and candidate case studies

The following is an internal memory aid from the résumé conversation. It is not an independently verified employment record or publication-ready copy. Use it to recover supporting evidence, not as a substitute for evidence.

| Era | Organization / roles | Candidate material |
|---|---|---|
| Pre-1996 | NYU; French military service; Brown University; early contract and internship work | Academic foundation in OS, compilers, programming languages and databases; international journey. Verify education dates and whether military assignment should appear publicly. Omit sensitive personal/immigration details. |
| 1996–2010 | IBM; progressed from lead developer to Chief Architect / Senior Technical Staff Member | Toronto Net.Commerce V1/V3; US move in 1998; Watson Research Center; B2B/B2C commerce; enterprise search; collaboration and rich web frameworks; patents. |
| 2010–2012 | RIM/BlackBerry, Director of Web Standards and Developer Ecosystem | WebKit, WebWorks, Ripple; Apache 2.0 licensing and legal clearance; open-source collaboration; mobile HTML5/CSS3; AliceJS, ZoeJS; conferences and hackathons. No direct formal standards committee contribution claimed. |
| Late 2009–late 2012 | 360Fresh, CTO and Co-Founder | Real-time predictive AI on EMR events; message compaction; hybrid NLP/regex parsing; acquisition by Advisory Board. Explain concurrent dates with BlackBerry accurately. |
| 2012–2015 | The Advisory Board Company, Managing Director, Real-Time Clinical Systems | Post-acquisition enterprise footprint and new models, sepsis identification, oncology/hospice workflow support. Clarify exact Optum relationship if mentioned. |
| 2016–present | CapsicoHealth, Co-Founder and CTO | Large-scale data and analytics, healthcare product portfolio, TILDA, FHIR-based cloud EDW, governance, scientific research, AI-assisted engineering. |
| 2025–present | CapSensa, CTO and Co-Founder | Productization/generalization of agentic infrastructure from CapsicoHealth; cross-industry architecture and advisory; secure AI and compliance. Avoid inferring legal IP transfer or hard product ownership boundaries. |

### Case study A — Capabilities-first agentic software engineering

- Problem: how to build reliable, governed software systems with probabilistic components.
- Architecture: discover and expose reusable deterministic capabilities of data, knowledge and operational systems; compose multi-agent workflows on top; design patterns and development-time structural/control-flow checks; repeatable test suites and runtime instrumentation; system-level security and governance; consolidate agents when model capability justifies it.
- Evidence: WR-04/05/06/07, PUB-01/02; relate to PAT-01–04 as prior personal work on workflow problems, not proof of a direct lineage.
- Candidate diagram: capability catalog → agent/workflow definitions → static checks → execution with deterministic tools → monitoring/evaluation. Use no proprietary details without approval.
- Guardrail: checking explicit exit conditions is not solving the general halting problem; avoid literal claims of escaping Gödel's incompleteness theorems. Reliability, consistency and correctness are distinct.

### Case study B — TILDA and evolving large data models

- Problem: maintaining coherence in a complex heterogeneous analytical environment while requirements and schemas change over many years.
- Architecture: formal JSON definitions, generated SQL/Java artifacts, automated migrations across PostgreSQL, SQL Server and BigQuery, reusable analytical measures, validation and explicit models.
- Outcomes to document: nearly a decade of substantial schema evolution without breaking dependent applications; customer cloud enterprise data warehouse retaining FHIR structure and semantics; AI coding agents able to reason directly about formal definitions.
- Evidence: OSS-01, public repository/docs, PAT-12/15/16 as related earlier work. Find concrete public migration examples and a synthetic demonstration.
- Potential diagram: model → validation and generation → schemas/migrations, Java APIs, analytical views, exports; review and AI coding workflow.

### Case study C — Large-scale data intelligence and regulated operation

- Candidate author-reported scale: 200M+ patients, 20B longitudinal records, trillions of field values/data points, dozens of public/private datasets. Confirm definitions, distinct patient counts, actual populated values vs schema capacity, and date of measurement.
- Data integration: claims, EMRs, prescriptions, ontologies, provider registries, clinical trials and literature; de-identification and cleaning; dozens of complex analytical measures; build cohorts in minutes, sub-second interactive exploration for supported operations.
- Product applications: longitudinal journeys, RWE, outcomes, provider intelligence, medical affairs and operations.
- Governance: annual SOC 2 Type II attestations since 2018 (author-reported; validate public statement); stringent controls for government and private health data. GDPR/India DPDP applicability vs actual implemented compliance must be distinguished.
- Evidence: IDX-02/03/04, public research; private performance measurements and customer outcomes need publication approval.

### Case study D — 360Fresh low-latency clinical intelligence

- Problem: execute real-time risk profiling on incoming clinical event streams with low operational overhead for large health systems.
- Implementation: HL7 message compaction to optimize when analytics and NLP run; combine NLP with dictionary-assisted regex parsing; clinical note processing in milliseconds; full risk pipeline in low hundreds of milliseconds including logging/auditing (author-reported).
- Business outcome: founding in late 2009; acquisition late 2012 at 12× revenue (author-reported, confirm disclosure permission and transaction evidence).
- Post-acquisition: expansion of enterprise deployments and new predictive models, including sepsis and support for oncology end-of-life/hospice workflows.
- Find independent evaluation, acquisition announcement and deployment evidence. Use synthetic patient data only in diagrams or demos.

### Case study E — IBM early web and enterprise commerce infrastructure

- Early C/C++ web server-side request handling, pooling of threads/sockets, stateless handlers and resource-oriented URLs; transition to Java in the late 1990s. Describe historically without asserting precedence over Servlets/REST.
- Net.Commerce architecture progression within 1 year of joining IBM; subsequent Watson Research Center work spanning product, sales and customer engagement.
- Configurable B2B/B2C trading mechanisms, state-machine business process composition and marketplaces.
- Candidate business result: V1 delivered in under 9 months across 9 languages; $12M in initial 3 months against $3M expectation (author-reported; verify disclosure, definition and product attribution).
- Evidence: PUB-03 and PAT-01–04; recover product announcements, original architecture diagrams and patent references.

### Case study F — Enterprise search and security-aware retrieval

- Full-text plus field/attribute-based search, metadata normalization, alternative enterprise relevance signals, query-time security across sources, index and crawler orchestration.
- IBM open-source engineering efforts around Lucene and Solr; distinguish code contributions from team leadership.
- Evidence: PAT-05–11, OSS-06/07. Recover mailing-list, issue and commit history and related research. Relate to modern RAG as a comparison, not as a historical claim that the inventions created RAG.

### Case study G — Rich web architectures and the mobile web ecosystem

- IBM Portal/Connections/Quickr: Eclipse-inspired synchronization and modeling principles, Dojo/AJAX, dynamic portlets and partial DOM updates.
- BlackBerry: practical adoption of HTML5/CSS3, performance and browser capabilities, WebWorks/Ripple, Apache 2.0 licensing and open-source release processes, industry/community collaboration with Google, Mozilla, IBM, Dojo, jQuery and PhoneGap/Cordova.
- Experimental engineering: AliceJS/ZoeJS visuals and mobile capability demonstrations. Public talks and industry coverage establish public-facing activity.
- Evidence: PAT-12–20, TALK-01–03, REF-01/02, WR-08 and OSS-03/04/09/10/11.

### Case study H — AI-assisted engineering and product judgment

- Author reports a current team of 3 delivering more and better work than the prior team of 8 in 2024; no precise measured multiplier established.
- Formal models, reusable infrastructure and automation predate coding agents and assist their use. Focus on engineering capacity, quality and decision-making rather than celebrating headcount reduction.
- WR-01 offers a scoped personal example. Document cost/quality/time tradeoffs, review practices, architecture and task selection. Distinguish estimates from controlled productivity measurements.

## 12. Internal achievement register — verification before publication

| Claim from résumé discussions | Evidence status / action |
|---|---|
| 200M+ patients; 20B records; trillions of data points | Author-reported. Document measurement date, source scope, actual field population and approved public wording. |
| Cohorts in minutes; sub-second exploration | Author-reported. Capture benchmark workload, dataset size, percentile, caching and environment. |
| Tens of millions of dollars in additional customer revenue through referral/patient-journey optimization | Author-reported. Confirm realized vs estimated revenue, attribution, aggregation, period, and disclosure permission. |
| COVID care-transition automation and denial/preauthorization workflow improvements | Author-reported. Recover authorized case studies and measured outcomes if available. |
| SOC 2 Type II annual attestations since 2018 | Author-reported. Confirm public attestation wording and scope; never expose audit reports or controls that should remain private. |
| GDPR/DPDP | Distinguish transferable design principles from documented operations and jurisdiction-specific compliance. |
| 3 engineers delivering more than previous team of 8 | Qualitative author assessment; no precise productivity or quality multiplier implied. |
| 12× revenue acquisition of 360Fresh within 3 years | Author-reported. Verify transaction date, multiple basis and permission to disclose. |
| 360Fresh low-hundreds-of-ms end-to-end risk profiling | Author-reported. Recover benchmark methodology/records and avoid unsupported vendor ranking. |
| 360Fresh among earliest predictive AI companies using real-time EMR | Historical claim; use qualified wording and seek contemporary evidence. |
| IBM Marketplace Edition: $12M in 3 months against $3M target, V1 in under 9 months, 9 languages | Author-reported; confirm product, dates, revenue definition and permission to publish. |
| Chief Architect within 1 year of joining IBM | Author-reported and supported by the prior reading of PUB-03 author biography; verify exact title/year when building career timeline. |
| 100% repeat consistency on 1,000 documents; 91.4% sensitivity, 53.2% specificity | Published study, PUB-01; retain scope and distinctions. |
| 91.3% token reduction, 4 requested records validated | Corporate article, WR-07; conference listing PUB-02; confirm final paper and team attribution. |
| 20+ patents; 5 open-source projects | Resume wording; reconcile against patent families/grants and actual project records. |

## 13. Immediate future research queue

- [ ] Finish remaining résumé credentials and 3-page consolidation before beginning implementation.
- [ ] Confirm personal domain, preferred public contact, canonical LinkedIn/GitHub identities, and choose GitHub Pages (account/project site) or self-hosted static deployment.
- [ ] Implement the agreed offline Python renderer (§4.1); verify fully rendered HTML and ordinary navigable links without JavaScript.
- [ ] Build the first structured registry from the seed inventory, recording source metadata rather than copying full articles.
- [ ] Resolve patent name variants, early e-commerce records, possible BlackBerry filings and exact patent counts.
- [ ] Recover full IBM bibliography, FaceClient/portlet articles and historical project documentation.
- [ ] Find AliceJS, ZoeJS, Wanda and FloriaJS canonical repositories and verify JJROM status; review Apache contribution evidence.
- [ ] Retrieve BlackBerry talks, hackathon programs, videos and slides; verify which presentations Laurent personally delivered.
- [ ] Find 360Fresh acquisition announcement, scientific studies and approved clinical/operational outcomes; reconcile concurrent role dates.
- [ ] Inventory CapsicoHealth newsroom entries, identify individual authors/roles, deduplicate repeated announcements and locate original scientific sources.
- [ ] Find IEEE BIBM proceedings/DOI once actually published; recover presentation slides and credit lead researcher.
- [ ] Locate part 3 of the agentic AI demonstration series if published.
- [ ] Verify asthma bibliography and additional iCARE4CVD / sepsis / social determinants publications.
- [ ] Ask for permission and evidence for private commercial, scale, compliance and productivity metrics; redact all customer/patient information.
- [ ] Produce 3–5 launch case studies and original diagrams, then generate the static site and indexing infrastructure with the offline Python renderer.

## 14. Source coverage and limitations

The inventory includes the original résumé's named projects, themes and publications; all 7 recent LinkedIn links supplied during the conversation; the IEEE symposium listing; the journal paper; the corporate news index; historical BlackBerry sources identified during résumé work; the IBM paper; all 22 patent identifiers collected in the session; and additional source leads found while preparing this file. The detailed architecture and commercial history come from Laurent's own descriptions and should not be mistaken for independently verified public claims.

During preparation, the current public LinkedIn articles/posts, IEEE program, corporate news page, PubMed/journal record, IBM paper indexes, historical BlackBerry pages, TILDA repository and 3 patent inventor indexes were located again. The individual patent pages, every corporate news item, all historical videos, repository histories, all project ownership details and private business metrics were not exhaustively audited. Some older links may disappear or be incomplete; record their identifiers and recover archival alternatives as needed. This is intentionally a seed inventory for the later portfolio project, not a completed public bibliography or website.

---

**Next use:** Save this Markdown file alongside the master résumé and revisit it as the project brief when résumé work is complete. The inventory can then become a structured public asset registry after verification and publication clearance.
