ARTICLES_D = [
{
"slug": "ai-governance-engineering-stage",
"title": "Governance at the engineering stage: building AI controls into the pipeline, not onto it",
"dek": "Most AI governance programs arrive at the end, as a review gate teams learn to route around. The organizations getting it right build governance into the places AI is actually made — design reviews, data pipelines, model registries, CI and release tooling — so that compliance evidence is a by-product of engineering, not a separate project.",
"date": "2026-12-17",
"topic": "Engineering",
"takeaways": [
  "The binding obligations now arriving — the EU AI Act's high-risk requirements, Colorado's ADMT Act, procurement demands built on NIST guidance — are mostly about evidence that only engineering teams can produce: data lineage, technical documentation, logs, test results and change records.",
  "Standards already describe the engineering stage in detail: NIST SP 800-218A for secure AI development, ISO/IEC 42001 and 5338 for lifecycle controls, the CISA/G7 minimum elements for an AI software bill of materials, and OWASP's agentic risk list for threat modeling.",
  "We set out six engineering stages, each with a control, an evidence artifact and a gate. Gates should scale with risk tier so low-risk work moves fast and high-risk work gets real scrutiny.",
  "Treat prompts, tool permissions, evaluation suites and model versions as code: versioned, reviewed and tested in CI. AI systems change without a build ever running, so change management must watch models, data and vendors, not just repositories.",
  "Governance-as-code — policy checks that block release when required evidence is missing — is how governance scales without becoming a bottleneck."
],
"body": """
<p>Ask an engineering team how AI governance works in their organization and you will often hear the same story. A team spends months building a system. Shortly before launch, it is sent to a review board, which asks for documentation that was never produced, tests that were never run and data lineage nobody recorded. The launch slips, the team reconstructs evidence after the fact, and everyone concludes that governance is a tax on delivery. Next time, the team finds a way to call its project something other than "AI".</p>
<p>The problem is not that governance is too demanding. It is that it arrives at the wrong stage. Almost everything a regulator, auditor or customer now asks for about an AI system is created — or lost — during engineering. This article sets out how to put governance where it belongs: inside the lifecycle, as part of how systems are designed, built, tested, released and run.</p>

<h2>Why the engineering stage is where governance is won or lost</h2>
<p>Look at what the most demanding regimes actually require, and most of it is engineering output. For high-risk systems, the EU AI Act expects data governance practices for training, validation and test data; technical documentation; automatic logging of events; instructions for use; human-oversight measures designed into the system; appropriate levels of accuracy, robustness and cybersecurity; and a quality management system that ties it together. Those obligations now apply from December 2, 2027 for stand-alone high-risk systems (see <a href="eu-ai-act-digital-omnibus.html">our analysis of the Digital Omnibus</a>). Colorado's ADMT Act requires deployers to name the tool, its version and the sources of personal data it used within days of a request (see <a href="colorado-admt-act-compliance.html">our compliance guide</a>). NIST's draft SI RMF 2.0 builds its new five-stage lifecycle around continuous testing rather than a single pre-launch check (see <a href="nist-si-rmf-2-draft.html">our analysis</a>).</p>
<p>None of this can be produced convincingly at the end. A data lineage record written from memory, or a test report assembled the week before launch, is weak evidence. A record generated automatically when the dataset was registered, or a test result stored by the pipeline that ran it, is strong evidence. The difference is whether governance lives in the engineering workflow.</p>

<h2>The standards already describe the engineering stage</h2>
<p>Organizations sometimes wait for "the AI standard" before designing engineering controls. In practice the building blocks are already published, and they fit together.</p>
<table class="stack">
<thead><tr><th>Reference</th><th>What it gives engineering teams</th><th>Status</th></tr></thead>
<tbody>
<tr><td>NIST SP 800-218A</td><td>Secure development practices specific to generative AI and foundation models, layered onto the Secure Software Development Framework (SSDF), for model producers, system builders and acquirers</td><td>Final, July 2024</td></tr>
<tr><td>ISO/IEC 42001</td><td>An AI management system with an Annex A control set — 38 controls across nine objectives — including AI lifecycle controls, documented in a Statement of Applicability</td><td>Final, certifiable</td></tr>
<tr><td>ISO/IEC 5338</td><td>AI system lifecycle processes, built on the established systems and software lifecycle standards (ISO/IEC/IEEE 15288 and 12207)</td><td>Final, December 2023</td></tr>
<tr><td>CISA and G7, <em>SBOM for AI – Minimum Elements</em></td><td>What an AI software bill of materials should record, in seven clusters: metadata, system-level properties, models, datasets, infrastructure, security properties and key performance indicators</td><td>Voluntary guidance, May 2026</td></tr>
<tr><td>OWASP Top 10 for Agentic Applications</td><td>A threat-modeling checklist for agents: goal hijack, tool misuse, identity and privilege abuse, agentic supply chain, unexpected code execution, memory and context poisoning, insecure inter-agent communication, cascading failures, human–agent trust exploitation and rogue agents</td><td>Published December 2025</td></tr>
<tr><td>NIST SI RMF 2.0 (draft)</td><td>A five-stage lifecycle with continuous test, evaluation, verification and validation (TEVV), and new expectations for agentic systems</td><td>Draft; comments to February 8, 2027</td></tr>
</tbody></table>
<p>The practical task is not to choose among these, but to turn them into a small number of controls that engineers meet as part of normal work, with evidence captured automatically.</p>

<h2>Six stages, six gates</h2>
<p>We use six stages, aligned with the lifecycle in the draft SI RMF 2.0 plus an explicit release step. For each, the question is the same: what must be true before work moves on, and what evidence proves it?</p>

<h3>1. Plan and design</h3>
<p><strong>Govern:</strong> whether the system should be built, what it is for, and how it could fail. Every AI initiative enters through a short intake that records its intended purpose, the decisions it will influence, the people affected, its autonomy tier and the regimes that apply — EU high-risk categories, Colorado consequential decisions, sector rules. That intake sets the risk tier, and the tier sets everything downstream.</p>
<p><strong>Control:</strong> a design review that includes a threat model. For any system that calls tools or acts on someone's behalf, walk through the OWASP agentic risks explicitly; the questions "what can this agent do if its goal is hijacked?" and "whose identity does it act under?" are far cheaper to answer on a whiteboard than in production (see <a href="governing-ai-agents.html">Governing agents</a>).</p>
<p><strong>Evidence:</strong> the intake record, the risk tier, the threat model and a first draft of the system card. <strong>Gate:</strong> product owner and risk partner agree the tier and the plan.</p>

<h3>2. Collect and process data</h3>
<p><strong>Govern:</strong> where data comes from, whether you are allowed to use it, and whether it is fit for the purpose. Provenance, licensing, lawful basis and consent, sensitive categories, representativeness and known gaps all belong here.</p>
<p><strong>Control:</strong> datasets are registered before use, with lineage captured by the pipeline rather than written up later. Bias and representativeness are measured against the use case and the legal exposure the intake identified. The EU's extended legal basis for processing personal data to detect and correct bias makes this easier for organizations operating there. Screen training and fine-tuning data for poisoning and for content you are not licensed to use.</p>
<p><strong>Evidence:</strong> a data card per dataset, lineage records and measurement results. <strong>Gate:</strong> data owner sign-off; privacy review for sensitive data.</p>

<h3>3. Build or buy</h3>
<p><strong>Govern:</strong> every component that ends up in the system — your own models, third-party models, datasets, libraries, APIs and agent tools. Most enterprise AI is assembled more than it is built, so this is a supply-chain problem.</p>
<p><strong>Control:</strong> maintain an AI bill of materials using the CISA/G7 minimum elements as a baseline: model identity and lineage, dataset provenance, infrastructure, security properties and performance indicators, plus the familiar software elements of identifiers, hashes, licenses and dependencies. Pin model versions by hash; scan model files before loading them, since serialized model formats can carry executable code; and run third-party diligence proportionate to the tier. Treat system prompts, retrieval configurations and tool permission manifests as code: versioned, peer-reviewed and tested like any other change. Apply SP 800-218A practices to the development environment itself, including protecting model weights and training pipelines.</p>
<p><strong>Evidence:</strong> the AIBOM, vendor documentation, review records for prompts and tool permissions. <strong>Gate:</strong> automated — the pipeline refuses to build a release candidate that has unregistered components.</p>

<h3>4. Evaluate</h3>
<p><strong>Govern:</strong> whether the system does what it should, fails safely and resists attack — measured honestly.</p>
<p><strong>Control:</strong> evaluation suites live in the repository and run in CI, so every change is tested against the same bar. Set pass thresholds <em>before</em> testing, by risk tier, covering task performance, accuracy and systematic error, fairness metrics relevant to the legal exposure, robustness and security. For agents, include adversarial tests for hijacking and tool misuse, measured over repeated attempts (see <a href="agent-hijacking-governance.html">Agent hijacking is a governance problem</a>). Protect the integrity of the evaluation itself: mirror production access, harden graders and review transcripts, not just scores (see <a href="evaluating-the-evaluators.html">Evaluating the evaluators</a>). For higher tiers, add independent validation by people who did not build the system.</p>
<p><strong>Evidence:</strong> versioned evaluation results tied to the exact model, prompt and data versions tested. <strong>Gate:</strong> automated thresholds, plus independent sign-off for high-risk tiers.</p>

<h3>5. Release</h3>
<p><strong>Govern:</strong> the decision to expose real people to the system, and the ability to reverse it.</p>
<p><strong>Control:</strong> promotion through a model or system registry that checks the evidence package is complete: intake and tier, AIBOM, data cards, evaluation results, system card and instructions for use, human-oversight design, logging configuration, and a tested rollback plan. High-risk releases go out in stages, with explicit success criteria for widening exposure. Any waiver of a requirement is recorded with an owner and an expiry date.</p>
<p><strong>Evidence:</strong> the release record and its approvals. <strong>Gate:</strong> sign-offs scaled by tier — engineering lead alone for low risk; product, risk and an accountable executive for high risk.</p>

<h3>6. Operate, monitor and change</h3>
<p><strong>Govern:</strong> how the system behaves in the real world, and every change after launch.</p>
<p><strong>Control:</strong> monitor performance, drift, fairness indicators, overrides and incidents against the thresholds set at evaluation. Log consequential actions with enough context to reconstruct them. Most importantly, define what counts as a change. AI systems change without a build ever running: a vendor updates a hosted model, a retrieval index is refreshed, a prompt is edited in a console. Each of these should trigger re-evaluation proportionate to the tier. Contract for advance notice of vendor model changes, and pin versions where you can. Plan decommissioning from the start, including what happens to data and logs.</p>
<p><strong>Evidence:</strong> monitoring dashboards, incident records, change logs and re-evaluation results. <strong>Gate:</strong> change control — no material change reaches production without passing the same suites that approved the original release.</p>

<h2>The lifecycle at a glance</h2>
<table class="stack">
<thead><tr><th>Stage</th><th>Core control</th><th>Evidence produced</th><th>Who decides</th></tr></thead>
<tbody>
<tr><td>Plan and design</td><td>Intake, risk tier, threat model</td><td>Intake record, threat model, draft system card</td><td>Product owner and risk partner</td></tr>
<tr><td>Data</td><td>Dataset registration and measurement</td><td>Data cards, lineage, bias and quality results</td><td>Data owner; privacy for sensitive data</td></tr>
<tr><td>Build or buy</td><td>AIBOM; prompts and tools as code</td><td>AIBOM, vendor diligence, code review records</td><td>Automated pipeline check</td></tr>
<tr><td>Evaluate</td><td>Evaluation-as-code with preset thresholds</td><td>Versioned results tied to exact versions</td><td>Automated; independent validator for high risk</td></tr>
<tr><td>Release</td><td>Registry promotion with complete evidence</td><td>Release record, approvals, rollback plan</td><td>Scaled by tier, up to an accountable executive</td></tr>
<tr><td>Operate and change</td><td>Monitoring, change triggers, re-evaluation</td><td>Monitoring data, incidents, change log</td><td>Change control</td></tr>
</tbody></table>

<h2>Governance-as-code</h2>
<p>The step that turns this from a policy document into an operating reality is encoding the gates as checks in the tools engineers already use. A release pipeline can refuse to promote a model that has no registered system card, no AIBOM, failing evaluations or an unapproved risk tier. A repository can require a second reviewer for changes to system prompts or tool permissions. A registry can record every approval and waiver automatically.</p>
<p>This does three things. It makes the compliant path the easy path: teams on the paved road meet requirements without filling in forms. It produces evidence continuously, so an audit or a regulator's request becomes a query, not a project. And it frees the governance function to focus its human judgment on the small number of high-risk decisions that deserve it, rather than reviewing every chatbot.</p>

<h2>Proportionality: tiers keep governance fast</h2>
<p>Engineering-stage governance fails if every project gets the full treatment. A low-risk internal drafting tool should pass through automated checks in hours. A system that scores job applicants or approves credit should face independent validation and executive sign-off. The risk tier set at intake is what makes this possible, which is why intake deserves more care than it usually gets.</p>

<h2>Who owns what</h2>
<ul>
<li><strong>Product owner:</strong> intended purpose, risk tier, release decision for their system.</li>
<li><strong>ML and software engineering:</strong> pipelines, AIBOM, evaluation suites, logging and rollback — the evidence engine.</li>
<li><strong>Security:</strong> threat models, supply-chain controls, adversarial testing, agent identity and permissions.</li>
<li><strong>Risk, legal and privacy:</strong> regulatory mapping, data rights, thresholds for fairness and accuracy, waiver approval.</li>
<li><strong>Independent validation:</strong> challenge for high-risk systems, modelled on the model risk management functions banks already run.</li>
<li><strong>Accountable executive:</strong> owns residual risk for high-tier systems and reports to the board.</li>
</ul>

<h2>Metrics that tell the board whether it works</h2>
<ul>
<li>Share of production AI systems with a current inventory entry, risk tier and AIBOM.</li>
<li>Share of releases that passed every gate without a waiver, and the number and age of open waivers.</li>
<li>Evaluation coverage: share of high-risk systems re-evaluated after their last material change.</li>
<li>Time to detect and roll back a misbehaving model.</li>
<li>Incidents, near misses and override rates, trended by system.</li>
</ul>

<h2>Five ways this goes wrong</h2>
<ol>
<li><strong>The late gate.</strong> Governance only at release guarantees rework and resentment. Move the intake and threat model to the start.</li>
<li><strong>Checklist theatre.</strong> Documents written to satisfy a reviewer rather than generated by the work. If evidence is not produced by the pipeline, assume it will drift from reality.</li>
<li><strong>Invisible code.</strong> Prompts, retrieval settings and tool permissions changed in consoles without review. They are code; treat them that way.</li>
<li><strong>Frozen evaluations.</strong> A test suite that never changes measures yesterday's risks — and may be contaminated.</li>
<li><strong>Vendor blind spots.</strong> Hosted models that change underneath you. Pin, monitor and contract for notice.</li>
</ol>

<h2>A 90-day start</h2>
<ol>
<li><strong>Days 1–30:</strong> launch the intake and risk-tiering process; inventory production systems; pick one high-risk system as a pilot.</li>
<li><strong>Days 31–60:</strong> for the pilot, build the AIBOM, register datasets, move evaluations into CI with preset thresholds and put prompts and tool permissions under version control.</li>
<li><strong>Days 61–90:</strong> encode the release gate in the pipeline, define change triggers including vendor model updates, report the first metrics to leadership, then roll the paved road out to the next set of systems.</li>
</ol>
<p>The aim is not more paperwork. It is a delivery process in which doing the work properly and proving it are the same activity. Organizations that get there will find that governance stops being the reason AI projects slow down — and becomes the reason they can be trusted to move faster.</p>
""",
"refs": [
  ("NIST SP 800-218A, Secure Software Development Practices for Generative AI and Dual-Use Foundation Models", "https://csrc.nist.gov/pubs/sp/800/218/a/final"),
  ("ISO/IEC 5338:2023, AI system life cycle processes", "https://www.iso.org/standard/81118.html"),
  ("Cloud Security Alliance, ISO 42001: knowing your role before building your AI system", "https://cloudsecurityalliance.org/blog/2026/07/21/iso-42001-the-importance-of-knowing-your-role-before-building-your-ai-system"),
  ("CISA and G7 partners, Software Bill of Materials for AI – Minimum Elements (via BSI)", "https://www.bsi.bund.de/SharedDocs/Downloads/EN/BSI/KI/SBOM-for-AI_minimum-elements.html"),
  ("Morgan Lewis, CISA and G7 partners release minimum elements for AI software bills of materials", "https://www.morganlewis.com/pubs/2026/06/us-cisa-g7-partners-in-europe-and-asia-release-minimum-elements-for-ai-software-bills-of-materials"),
  ("OWASP GenAI Security Project, Top 10 for Agentic Applications 2026", "https://genai.owasp.org/top-10-for-agentic-applications-2026/"),
  ("NIST, Super Intelligence Risk Management Framework 2.0, Initial Public Draft", "https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.2400-101.ipd.pdf"),
],
},
]
