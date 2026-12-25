ARTICLES_20261225 = [
{
"slug": "ai-vendor-due-diligence",
"title": "What to ask AI vendors, and what to demand: a due-diligence guide for buyers",
"dek": "Most organizations will meet most of their AI risk through products they buy, not models they build. The questions asked before signing, and the terms written into the contract, decide how much of that risk can actually be governed.",
"date": "2026-12-25",
"topic": "Strategy",
"takeaways": [
  "Third-party AI is a governance obligation, not just a procurement task: NIST's AI RMF expects policies for third-party AI risk, contingency plans for high-risk vendor failures and ongoing monitoring of third-party resources.",
  "Good due diligence covers eleven areas, from data use and training on customer data to model change notice, evaluation evidence, incident notification and exit.",
  "A few terms are must-haves for almost any AI contract: no training on your data without consent, notice before material model changes, incident notification, sub-processor transparency, audit rights and data return or deletion at exit.",
  "Public templates already exist. The EU's model contractual clauses for AI procurement and OMB's federal acquisition memo give private buyers a tested starting point for their own terms."
],
"body": """
<p>For most organizations, AI arrives through a vendor: a feature in a familiar platform, a model behind an API, or a specialist tool bought by one team. The risk is still yours. If a purchased system makes an unfair decision, leaks data or changes overnight, regulators and customers will ask what you checked and what the contract lets you do. This guide sets out the questions to ask and the terms worth insisting on.</p>

<h2>Why vendor diligence is part of governance</h2>
<p>NIST's AI Risk Management Framework treats third parties as a core governance concern. GOVERN 6.1 calls for policies that address AI risks from third-party entities, GOVERN 6.2 for contingency processes when high-risk third-party data or AI systems fail, and MANAGE 3.1 for regular monitoring of third-party AI risks with documented controls. In Europe, Article 25(4) of the EU AI Act requires providers of high-risk systems to agree in writing with their suppliers on the information, technical access and assistance needed to comply. Diligence is how you get the evidence those expectations assume.</p>

<h2>The questions, by area</h2>
<table class="stack">
<tr><th>Area</th><th>What to ask</th></tr>
<tr><td>Data use and retention</td><td>What data do you collect, where is it stored, for how long, and who can access it?</td></tr>
<tr><td>Training on customer data</td><td>Is our data, including prompts and outputs, used to train or improve any model? Is that off by default?</td></tr>
<tr><td>Security</td><td>How do you protect against prompt injection, data leakage and model abuse? What certifications and test results can you share?</td></tr>
<tr><td>Model changes</td><td>Which underlying models do you use? How much notice do we get before a model or behavior changes?</td></tr>
<tr><td>Evaluation evidence</td><td>What accuracy and robustness testing was done, on what data, and with what known limits?</td></tr>
<tr><td>Bias testing</td><td>How have you tested for disparate outcomes in uses like ours, and can we see the results?</td></tr>
<tr><td>Human oversight</td><td>What controls let our staff review, override or stop outputs?</td></tr>
<tr><td>Incident notification</td><td>How quickly will you tell us about a security incident, harmful output or serious malfunction?</td></tr>
<tr><td>Sub-processors</td><td>Which third parties, including model providers, touch our data, and will you tell us before adding one?</td></tr>
<tr><td>Explainability</td><td>Can the system show why it produced an output, in a form we can give an affected person?</td></tr>
<tr><td>Exit and portability</td><td>Can we export our data, configurations and logs in a usable format, and will you certify deletion?</td></tr>
</table>
<p>Ask for documents, not reassurance. The EU AI Act's Article 13 gives a useful benchmark: instructions for a high-risk system must cover tested accuracy levels and metrics, foreseeable risks, human oversight measures and how deployers can collect and read logs. A vendor that cannot produce similar information is telling you something. Our piece on <a href="evaluating-the-evaluators.html">evaluating the evaluators</a> explains why headline benchmark scores alone are weak evidence.</p>

<h2>Must-haves versus nice-to-haves</h2>
<div class="tiers">
<div><b>Must-have terms</b><p>No use of your data to train or improve models without explicit consent. Advance notice of material model or functionality changes. Defined incident notification. A current sub-processor list with notice of changes. Audit or assessment rights, or independent reports in their place. Return or deletion of data at exit, with confirmation.</p></div>
<div><b>Nice-to-have terms</b><p>Access to bias and evaluation results for your specific use. Ability to pin a model version for a period. Explanation features suited to affected individuals. Performance commitments tied to accuracy, not just uptime. Cooperation with your regulator or auditor.</p></div>
</div>
<p>Several must-haves echo existing law. GDPR Article 28 already requires processor contracts to cover sub-processor authorization with a chance to object, support for audits, and deletion or return of personal data when the service ends. Where a vendor processes personal data, they are not optional.</p>

<h2>Borrow from public templates</h2>
<p>Two public sources are worth reading. The European Commission's Public Buyers Community published updated model contractual clauses for AI procurement in March 2025, with a full version for high-risk systems, a light version for other systems and a commentary on how to adapt them. In the United States, OMB memo M-25-22 on federal AI acquisition tells agencies that contracts should bar training commercial models on nonpublic agency data without consent, address vendor lock-in, set out data and intellectual property rights, and require notice before new AI features are added. Neither binds private buyers, but both show where buyers tend to lose leverage.</p>
<p>Scale diligence to risk: a drafting assistant needs less scrutiny than a hiring tool. The tiering approach in our <a href="ai-risk-scoring-framework-tenets.html">tenets for AI risk scoring</a> and the inventory described in <a href="engineering-governance-foundations.html">engineering governance from zero</a> help decide which purchases get the full question set.</p>

<h2>Practical steps for leaders</h2>
<ol>
<li>Add an AI questionnaire to procurement, triggered for any product with AI features, including AI switched on in existing tools.</li>
<li>Agree a standard set of must-have contract terms with legal, privacy and security, and require sign-off to waive any of them.</li>
<li>Tier vendors by the risk of the use case and apply the full question set to high-risk purchases.</li>
<li>Record each vendor system in the AI inventory with an internal owner and the evidence collected.</li>
<li>Review high-risk vendors at renewal and after any notified model change or incident.</li>
<li>Write a contingency plan for each high-risk vendor covering failure, sudden change or exit.</li>
</ol>
""",
"refs": [
  ("NIST, AI Risk Management Framework Core (GOVERN 6, MANAGE 3)", "https://airc.nist.gov/airmf-resources/airmf/5-sec-core/"),
  ("European Commission AI Act Service Desk, Article 13: Transparency and provision of information to deployers", "https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-13"),
  ("European Commission AI Act Service Desk, Article 25: Responsibilities along the AI value chain", "https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-25"),
  ("General Data Protection Regulation, Article 28: Processor", "https://gdpr-info.eu/art-28-gdpr/"),
  ("European Commission Public Buyers Community, Updated EU AI model contractual clauses now available (March 2025)", "https://public-buyers-community.ec.europa.eu/communities/procurement-ai/news/updated-eu-ai-model-contractual-clauses-now-available"),
  ("Ropes & Gray, White House issues guidance on use and procurement of artificial intelligence technology (April 2025)", "https://www.ropesgray.com/en/insights/alerts/2025/04/white-house-issues-guidance-on-use-and-procurement-of-artificial-intelligence-technology"),
],
},
]
