ARTICLES_20261222 = [
{
"slug": "engineering-governance-foundations",
"title": "Engineering governance from zero: six foundations any AI team can put in place this quarter",
"dek": "Most AI teams do not need a governance platform to get started. They need six habits that cost little, use tools they already have, and produce the evidence regulators, auditors and customers will eventually ask for.",
"date": "2026-12-22",
"topic": "Engineering",
"takeaways": [
  "Governance at the engineering stage does not have to start big. An inventory, named owners, versioned prompts and configurations, a basic pre-release test, logging and short change notes cover most of what frameworks ask for first.",
  "These foundations map directly to established guidance: NIST's AI RMF calls for an AI inventory, and the joint NCSC and CISA secure development guidelines cover documentation, asset management, logging and monitoring.",
  "Logging is worth doing early. The EU AI Act requires high-risk systems to record events automatically over their lifetime, and adding logs after launch is far harder than building them in.",
  "Good enough to start means every AI system is listed, owned, reproducible, tested against a small fixed set of cases, logged and explained when it changes. Sophistication can come later."
],
"body": """
<p>In our earlier piece on <a href="ai-governance-engineering-stage.html">governance at the engineering stage</a>, we argued that compliance evidence should be a by-product of how AI is built, not a separate project bolted on at the end. A fair response from smaller teams is: where do we start if we have nothing? This article answers that question. The six foundations below need no new budget, no dedicated tooling and no governance committee. They do need discipline.</p>

<h2>Why start at the engineering level</h2>
<p>Policies set intent, but evidence is created where systems are built. When an auditor, a customer or a regulator asks how an AI system works, what changed and how it was tested, the answer lives in repositories, configuration files and logs. Teams that capture this as they go can answer in an afternoon. Teams that do not end up reconstructing history, usually under deadline pressure.</p>
<p>The foundations also line up with guidance most organizations already recognize. NIST's AI Risk Management Framework includes a subcategory, GOVERN 1.6, on having mechanisms to inventory AI systems, resourced according to risk. The secure AI development guidelines published by the UK NCSC with CISA and other partners in November 2023 cover documentation, asset and technical debt management, and logging and monitoring across the lifecycle.</p>

<h2>The six foundations</h2>
<div class="tiers three">
<div><b>1. Inventory</b><p>A single list of every AI system and feature in use or in development, including vendor tools and internal prototypes. Name, purpose, model or vendor, data used and status are enough to begin.</p></div>
<div><b>2. Ownership</b><p>One named person accountable for each entry: someone who can explain what the system does and approve changes. A system without an owner should not ship.</p></div>
<div><b>3. Version control for prompts and configs</b><p>Prompts, system instructions, model versions, temperature settings and tool permissions belong in the repository, reviewed like code. If you cannot reproduce last month's behavior, you cannot explain it.</p></div>
<div><b>4. Basic evaluation before release</b><p>A small, fixed set of test cases (typical requests, edge cases and things the system must refuse) run before every release, with results saved. Twenty good cases beat none.</p></div>
<div><b>5. Logging</b><p>Record inputs, outputs, model version, user or calling service, and errors, with retention and access rules agreed with privacy and security teams.</p></div>
<div><b>6. Change notes</b><p>A few lines for every material change: what changed, why, who approved it and what was tested. This is the start of the audit trail.</p></div>
</div>

<h2>Logging deserves early attention</h2>
<p>Of the six, logging is the hardest to add later and the most likely to be required. Article 12 of the EU AI Act requires high-risk AI systems to allow automatic recording of events over the system's lifetime, and Article 19 requires providers to keep those logs for at least six months unless other law says otherwise. As we noted in our <a href="eu-ai-act-digital-omnibus.html">analysis of the Digital Omnibus</a>, the high-risk dates have moved, but the substance of the obligation has not. Even for systems that will never be high-risk, logs are what turn an incident from a mystery into a fixable bug.</p>

<h2>What "good enough to start" looks like</h2>
<p>A team is off the starting line when it can answer five questions for any AI system within an hour: What is it and who owns it? Which model, prompt and configuration is running today? How was this version tested? What has it done recently? What changed since the last release, and why? None of this requires an AI governance platform. A spreadsheet, a repository and the logging stack you already run will do.</p>
<p>From there, sophistication can grow in proportion to risk. Higher-risk systems earn more rigorous evaluation, formal review gates and the scoring approach we described in our <a href="ai-risk-scoring-framework-tenets.html">tenets for AI risk scoring</a>. Low-risk systems keep the light version. The point is that every system starts with the same floor.</p>

<h2>Practical steps for leaders</h2>
<ol>
<li>Ask each team to submit its AI systems to a shared inventory within 30 days, including vendor tools and pilots, with a named owner for each.</li>
<li>Set a rule that prompts, model versions and AI configuration live in version control and go through the same review as code.</li>
<li>Require a saved, repeatable test set and results for every AI release, sized to the system's risk.</li>
<li>Agree a minimum logging standard with security and privacy, including what is recorded, who can see it and how long it is kept.</li>
<li>Add a short change note template to the release process and check that it is used.</li>
<li>Review the inventory quarterly to retire unused systems and flag those that need deeper governance.</li>
</ol>
""",
"refs": [
  ("NIST, Artificial Intelligence Risk Management Framework (AI RMF 1.0), NIST AI 100-1", "https://nvlpubs.nist.gov/nistpubs/ai/nist.ai.100-1.pdf"),
  ("NIST and ISO, NIST AI RMF to ISO/IEC 42001 crosswalk", "https://airc.nist.gov/docs/NIST_AI_RMF_to_ISO_IEC_42001_Crosswalk.pdf"),
  ("UK NCSC, CISA and partners, Guidelines for secure AI system development", "https://www.ncsc.gov.uk/collection/guidelines-secure-ai-system-development"),
  ("European Commission AI Act Service Desk, Article 12: Record-keeping", "https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-12"),
  ("European Commission AI Act Service Desk, Article 19: Automatically generated logs", "https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-19"),
  ("NSA, CISA and partners, Deploying AI Systems Securely (April 2024)", "https://cisa.gov/news-events/alerts/2024/04/15/joint-guidance-deploying-ai-systems-securely"),
],
},
]
