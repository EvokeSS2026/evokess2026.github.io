ARTICLES_F = [
{
"slug": "ai-governance-midsize-organizations",
"title": "Big-company obligations, midsize teams: the AI governance challenge for midsize organizations",
"dek": "Midsize organizations face many of the same AI rules and risks as global enterprises, with a fraction of the staff. The answer is not a scaled-down copy of a big-bank program, but a minimum viable governance model built on what they already run.",
"date": "2026-09-29",
"topic": "Strategy",
"takeaways": [
  "Most AI obligations attach to the use, not to the size of the company. A 400-person lender using an automated underwriting tool faces much of the same exposure as a global bank.",
  "Midsize organizations typically lack a dedicated AI team, buy most of their AI inside software they already license, and have little leverage to negotiate vendor terms.",
  "The most common failure is not reckless AI use; it is invisible AI use, through new features switched on in existing platforms and staff using public tools.",
  "A workable model has six parts: a named owner, a short policy, an inventory that includes embedded AI features, simple risk tiering, a standard vendor questionnaire, and reuse of existing privacy, security and vendor-risk processes.",
  "Start with the handful of uses that touch consequential decisions about people. Everything else can follow a lighter path."
],
"body": """
<p>Much of the published guidance on AI governance assumes a certain kind of organization: one with a chief AI officer, a model risk management function, a data science team and a legal department that can track regulation in three jurisdictions. Most organizations look nothing like that. A regional health system, a 600-person manufacturer, a community bank or a growing software company may use AI just as widely, but they govern it with a part-time committee and a compliance lead who already has a full-time job.</p>
<p>That gap matters because the rules rarely scale down. This article looks at why midsize organizations find AI governance hard, and how to build a program that fits the team you actually have.</p>

<h2>The obligations do not shrink with the headcount</h2>
<p>AI obligations generally attach to how a system is used, not to who uses it. If a tool helps decide who gets a loan, an interview, an insurance policy or a lease, the organization using it is exposed to anti-discrimination law, consumer protection rules and, increasingly, AI-specific statutes such as Colorado's automated decision-making law. The EU AI Act's high-risk categories apply to deployers of every size, even though the Act offers small and medium-sized enterprises some accommodations, such as lower fine caps and priority access to regulatory sandboxes, and the 2026 Digital Omnibus extends some of these to small mid-cap companies.</p>
<p>Customers are adding pressure of their own. Larger clients increasingly send AI questionnaires as part of procurement and security reviews, and a midsize supplier that cannot answer them can lose the deal regardless of what the law requires.</p>

<h2>Six challenges that are specific to midsize organizations</h2>
<h3>1. No natural owner</h3>
<p>In large enterprises AI governance usually lands with a dedicated office. In midsize organizations it falls between IT, legal, compliance, security and the business, and often belongs to no one. Without a named owner, decisions default to whoever is buying the tool.</p>
<h3>2. AI arrives inside software you already own</h3>
<p>Midsize organizations rarely build models. Their AI exposure comes through features added to HR platforms, CRM systems, productivity suites and industry software, often switched on by default in a product update. These features never go through a procurement review, because nothing new was bought.</p>
<h3>3. Shadow AI</h3>
<p>Staff use public AI tools to draft, summarize and analyze, often with company or customer data. Blanket bans tend to drive this use out of sight rather than stop it.</p>
<h3>4. Little leverage over vendors</h3>
<p>A global bank can negotiate audit rights and model-change notices. A midsize buyer usually signs the standard terms. That makes vendor selection and due diligence, before signing, the main point of influence.</p>
<h3>5. Frameworks written for someone else</h3>
<p>The NIST AI Risk Management Framework, ISO/IEC 42001 and similar standards are designed to be scalable, but their full scope can overwhelm a small team. The risk is either paralysis or a binder of policies nobody follows.</p>
<h3>6. Thin specialist skills</h3>
<p>Few midsize organizations have staff who can evaluate model performance, test for bias or assess an AI vendor's security claims. They need governance that relies on clear questions and evidence requests rather than in-house technical review.</p>

<h2>A minimum viable governance model</h2>
<p>The goal is not to replicate an enterprise program at a smaller scale. It is to put a small number of controls in the places where risk actually concentrates, using processes the organization already runs.</p>
<table class="stack">
<thead><tr><th>Element</th><th>What it looks like at midsize scale</th><th>Builds on</th></tr></thead>
<tbody>
<tr><td>Owner</td><td>One named executive accountable for AI risk, with a small cross-functional group (IT, legal or compliance, security, HR, a business lead) meeting monthly</td><td>Existing risk or compliance committee</td></tr>
<tr><td>Policy</td><td>Two or three pages: approved tools, prohibited uses, data rules, when a review is required, and who to ask</td><td>Acceptable-use and data-handling policies</td></tr>
<tr><td>Inventory</td><td>A simple register of AI uses, including AI features inside existing platforms, with owner, purpose, data used and vendor</td><td>IT asset and application inventory</td></tr>
<tr><td>Risk tiering</td><td>Three tiers based on impact on people, autonomy and data sensitivity (see our <a href="ai-risk-scoring-framework-tenets.html">risk scoring tenets</a>)</td><td>Enterprise risk categories</td></tr>
<tr><td>Vendor review</td><td>A standard AI questionnaire and minimum contract terms for higher-tier uses</td><td>Third-party and security risk reviews</td></tr>
<tr><td>Oversight</td><td>Defined human review for any AI that influences decisions about employees, customers or patients</td><td>Existing approval and quality processes</td></tr>
</tbody></table>
<p>Two principles make this model work. First, <strong>proportionality</strong>: most AI use, such as drafting assistance, meeting summaries and internal search, needs only the policy and the inventory. Real scrutiny is reserved for the few uses that touch consequential decisions. Second, <strong>reuse</strong>: privacy impact assessments, vendor risk reviews and security assessments already exist. Adding a handful of AI-specific questions to each is far easier than standing up a parallel process.</p>

<h2>Where to start: the first 90 days</h2>
<ol>
<li><strong>Weeks 1 to 2:</strong> name the accountable executive and the working group. Publish a short interim policy that approves specific tools and prohibits entering sensitive data into unapproved ones.</li>
<li><strong>Weeks 3 to 6:</strong> build the inventory. Ask each department what AI it uses, and ask key vendors which AI features are active in your environment.</li>
<li><strong>Weeks 7 to 8:</strong> tier every use. Identify anything that influences hiring, lending, pricing, eligibility, clinical or safety decisions.</li>
<li><strong>Weeks 9 to 12:</strong> for those high-tier uses, complete a vendor questionnaire, document the human-review step and check notice obligations. Report results and gaps to leadership.</li>
</ol>

<h2>What good looks like a year in</h2>
<p>A midsize organization with mature AI governance does not have a large team. It has a current inventory, a clear answer to "who approved this?", vendor documentation on file for its highest-risk uses, staff who know which tools they can use, and a leadership team that sees AI risk on the same agenda as other operational risks. That is achievable with a few hours a week from the right people, and it is far more defensible than an ambitious framework that exists only on paper.</p>
""",
"refs": [
  ("NIST, Artificial Intelligence Risk Management Framework (AI RMF 1.0)", "https://www.nist.gov/itl/ai-risk-management-framework"),
  ("NIST, AI RMF Playbook", "https://airc.nist.gov/airmf-resources/playbook/"),
  ("ISO/IEC 42001:2023, AI management systems", "https://www.iso.org/standard/42001"),
  ("European Parliament Legislative Train, Digital Omnibus on AI", "https://www.europarl.europa.eu/legislative-train/package-digital-package/file-digital-omnibus-on-ai"),
  ("European Commission, AI Act overview and support for SMEs", "https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai"),
],
},
{
"slug": "ai-risk-scoring-framework-tenets",
"title": "Ten tenets of a defensible AI risk scoring framework",
"dek": "Every AI governance program eventually needs a way to decide which systems deserve scrutiny. A good risk score is simple enough to apply consistently and rigorous enough to defend to a regulator. Here are the principles that separate the two.",
"date": "2026-09-15",
"topic": "Strategy",
"takeaways": [
  "Risk scoring exists to allocate scarce governance attention. It should sort AI uses into a few tiers that each trigger a defined set of controls.",
  "Score the use case, not the model: the same model can be trivial in one setting and high-risk in another.",
  "Combine a small number of anchored dimensions, such as impact on people, autonomy, reversibility, scale, data sensitivity and opacity, with hard triggers that override the score for legally defined high-risk uses.",
  "Use the worst critical dimension, not an average, so a severe risk cannot be diluted by benign ones.",
  "Calibrate, document and reassess: test the framework on real cases, record the rationale for each score, and re-score when the system or its use changes."
],
"body": """
<p>Sooner or later, every organization that takes AI governance seriously runs into the same problem: there are more AI uses than there are people to review them. A risk scoring framework is how you decide where that attention goes. Done well, it lets a drafting assistant pass through in a day while a hiring tool gets a full review. Done badly, it becomes a spreadsheet of numbers nobody believes, or a box-ticking exercise that scores everything "medium."</p>
<p>Established references point the way. The NIST AI Risk Management Framework's Map function asks organizations to understand context, impacts and likelihood before deciding how to manage risk. The EU AI Act sorts uses into prohibited, high-risk, transparency-only and minimal tiers. Canada's Algorithmic Impact Assessment tool, used under the federal Directive on Automated Decision-Making, turns a questionnaire into impact levels that determine required safeguards. The OECD's framework for classifying AI systems describes the dimensions that matter. Drawing on these, we see ten tenets of a defensible framework.</p>

<h2>1. Score the use, not the model</h2>
<p>A large language model summarizing meeting notes and the same model screening job applicants carry completely different risks. Risk lives in the combination of system, purpose, context and the people affected. Register and score each use case separately.</p>

<h2>2. Keep the purpose explicit: tiers drive controls</h2>
<p>The output of a risk score is not a number; it is a decision about what happens next. Define three or four tiers, and for each one specify the required reviews, approvals, testing, documentation and monitoring. If a tier does not change what anyone does, it is not needed.</p>

<h2>3. Use a small number of meaningful dimensions</h2>
<p>Frameworks with thirty factors produce false precision and inconsistent answers. Six to eight dimensions usually capture what matters:</p>
<table class="stack">
<thead><tr><th>Dimension</th><th>Low</th><th>High</th></tr></thead>
<tbody>
<tr><td>Impact on people</td><td>Internal convenience; no individual affected</td><td>Influences access to jobs, credit, housing, insurance, health care, education or public benefits</td></tr>
<tr><td>Autonomy</td><td>Suggests; a person decides and acts</td><td>Acts or decides without human review</td></tr>
<tr><td>Reversibility</td><td>Errors easily caught and corrected</td><td>Errors hard to detect or impossible to undo</td></tr>
<tr><td>Scale</td><td>A few users or decisions</td><td>Thousands of people or decisions, or public-facing</td></tr>
<tr><td>Data sensitivity</td><td>Public or non-personal data</td><td>Special-category, health, financial or children's data</td></tr>
<tr><td>Opacity</td><td>Behavior well understood and explainable</td><td>Hard to explain, third-party black box, or frequently changing</td></tr>
<tr><td>Vulnerability of those affected</td><td>Professional users with recourse</td><td>Consumers, patients, children or people with limited alternatives</td></tr>
<tr><td>Security exposure</td><td>Closed internal inputs</td><td>Reads untrusted content or can take actions in other systems</td></tr>
</tbody></table>

<h2>4. Anchor every scale with concrete descriptions</h2>
<p>"Rate impact from 1 to 5" invites ten reviewers to give ten different answers. Write a short, specific description for each level of each dimension, as in the table above, so that two reviewers looking at the same system reach the same score.</p>

<h2>5. Use hard triggers that override the score</h2>
<p>Some uses are high-risk by definition, whatever the arithmetic says. Uses that fall into legally defined categories, such as EU AI Act high-risk areas, consequential decisions under U.S. state law, or regulated clinical or credit decisions, should be assigned to the top tier automatically. Prohibited practices should be screened out before scoring begins.</p>

<h2>6. Let the worst critical dimension dominate</h2>
<p>Averaging lets a severe risk be diluted by benign ones: a system with high impact on people but low data sensitivity and small scale can come out "medium." Use a rule such as "the tier equals the highest rating on any critical dimension," with critical dimensions including impact on people, autonomy and reversibility.</p>

<h2>7. Separate inherent and residual risk</h2>
<p>Score the use before controls to decide how much scrutiny it needs. Then record residual risk after controls to decide whether it can go ahead. Mixing the two lets teams talk their way into a lower tier by promising mitigations that have not been built.</p>

<h2>8. Avoid false precision</h2>
<p>A score of 3.47 implies a confidence nobody has. Report tiers, and the dimension ratings behind them, not decimals. Precision belongs in the evidence, not the arithmetic.</p>

<h2>9. Calibrate and document</h2>
<p>Before rolling the framework out, score ten to twenty real use cases with several reviewers and compare answers. Where they diverge, rewrite the anchors. For every scored system, record who scored it, the rating on each dimension and the reasoning. That record is what you will show an auditor, a regulator or a customer.</p>

<h2>10. Re-score on change, and on a schedule</h2>
<p>A risk score is a snapshot. A new data source, a new user group, a vendor model update, added autonomy or expansion to a new jurisdiction can all move a system up a tier. Build change triggers into intake and procurement, and review all high-tier systems at least annually.</p>

<h2>Putting it together</h2>
<div class="tiers">
<div><b>Tier 1: Low</b><span>Policy and inventory only. Self-service approval for listed tools.</span></div>
<div><b>Tier 2: Moderate</b><span>Owner sign-off, vendor questionnaire, documented human review and basic testing.</span></div>
<div><b>Tier 3: High</b><span>Full impact assessment, independent testing, executive approval, notices to affected people and ongoing monitoring.</span></div>
<div><b>Prohibited</b><span>Screened out at intake; not deployed.</span></div>
</div>
<p>A risk scoring framework is not a measuring instrument; it is a triage system. Its value lies in consistency, transparency and the controls it triggers. Organizations that keep it simple, anchor it to real cases and let the worst risk drive the outcome will spend their governance effort where it matters, and be able to explain why.</p>
""",
"refs": [
  ("NIST, Artificial Intelligence Risk Management Framework (AI RMF 1.0)", "https://www.nist.gov/itl/ai-risk-management-framework"),
  ("Government of Canada, Algorithmic Impact Assessment tool", "https://www.canada.ca/en/government/system/digital-government/digital-government-innovations/responsible-use-ai/algorithmic-impact-assessment.html"),
  ("OECD, Framework for the Classification of AI Systems", "https://www.oecd.org/en/publications/oecd-framework-for-the-classification-of-ai-systems_cb6d9eca-en.html"),
  ("ISO/IEC 23894:2023, AI guidance on risk management", "https://www.iso.org/standard/77304.html"),
  ("European Commission, AI Act regulatory framework", "https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai"),
],
},
]
