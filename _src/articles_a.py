ARTICLES_A = [
{
"slug": "nist-si-rmf-2-draft",
"title": "From AI to SI: what NIST's draft Risk Management Framework 2.0 changes, and what it doesn't",
"dek": "The first revision of the AI RMF keeps its skeleton but rewrites its vocabulary, its definition of fairness and its posture toward adoption. Here is what governance teams should do before comments close on February 8, 2027.",
"date": "2026-12-10",
"topic": "NIST & standards",
"takeaways": [
  "The draft SI RMF 2.0 (NIST SP 2400-101 ipd), released December 9, 2026, keeps the four functions, 19 categories and 72 subcategories of AI RMF 1.0 and is designed to be backwards compatible with existing crosswalks and profiles.",
  "The substantive shifts are in emphasis: an explicit pro-adoption purpose, a five-stage lifecycle built around continuous testing, new guidance for agentic systems, named board accountability and heavier third-party expectations.",
  "Fairness is redefined around neutral, non-discriminatory outputs, and a new 'Accurate, with Systematic Error Managed' characteristic takes over much of the statistical bias material. Organizations subject to the EU AI Act, state law or sector regulators should not narrow their bias controls to match.",
  "Public comments are due February 8, 2027. Firms that rely on the framework for audit or procurement have a narrow window to shape it."
],
"body": """
<p>When NIST published the AI Risk Management Framework in January 2023, it became the default vocabulary for AI governance in the United States: regulators cited it, procurement teams demanded it and boards learned its four verbs: Govern, Map, Measure, Manage. On December 9, 2026 NIST released the first full revision as an initial public draft. The renaming is what drew the headlines: in line with Executive Order 14434 of September 29, 2026, which directs executive agencies to use "Super Intelligence" in place of "Artificial Intelligence" in non-statutory documents, the framework is now the <em>Super Intelligence</em> Risk Management Framework, or SI RMF 2.0.</p>
<p>For practitioners the name matters less than the content. The draft is deliberately conservative in structure and noticeably different in tone. Read closely, it tells you where federal expectations about AI risk are heading for the next several years.</p>

<h2>The skeleton survives intact</h2>
<p>The most important fact for anyone who has built a program on AI RMF 1.0 is that the architecture holds. The draft retains the same four functions, 19 categories and 72 subcategories, and NIST describes the update as backwards compatible with existing crosswalks and community profiles. Categories and subcategories now carry short titles, which will make control mapping and audit evidence easier to reference.</p>
<p>The scope is also unchanged in substance. The executive order defines "Super Intelligence" by reference to the existing statutory definition of artificial intelligence in 15 U.S.C. 9401(3), and it expressly leaves prior regulations, contracts and other issued documents untouched. An AI policy that cites "NIST AI RMF 1.0" is not suddenly obsolete. It will, however, need a terminology note once the final version lands.</p>

<h2>Five changes that matter</h2>
<h3>1. A pro-adoption purpose</h3>
<p>Version 1.0 was framed around trustworthiness. The draft adds an explicit aim of accelerating enterprise adoption, and it cautions that trying to eliminate risk entirely can be counterproductive. A new MAP 1.4 subcategory asks organizations to define the business value of a system, and MAP 3 benchmarks risks against benefits and costs. In practice, risk registers that list harms without quantifying the value at stake will look incomplete against the new text.</p>

<h3>2. A lifecycle built on continuous testing</h3>
<p>The draft introduces a five-stage lifecycle: plan and design; collect and process data; build or use; deploy; operate and monitor. Test, evaluation, verification and validation (TEVV) runs through every stage rather than sitting at a pre-deployment gate. That is a meaningful change for organizations that treat model validation as a one-time sign-off.</p>

<h3>3. Agentic systems get their own guidance</h3>
<p>For the first time the framework speaks directly to systems that take actions. It calls for clear scope constraints, traceable logging and permission controls such as identity management and least-privilege design, and it points to CSF 2.0 and NIST's guidance on adversarial machine learning and secure generative AI development. Appendix B flags agentic and generative systems as areas that may need further guidelines, so expect more here. (We examine agent governance in depth in <a href="governing-ai-agents.html">Governing agents</a>.)</p>

<h3>4. Accountability moves up to the board</h3>
<p>Executive accountability becomes explicit, and the board of directors is named as part of governance and oversight. Human oversight is also sharpened: MAP 2.2 addresses human-in-the-loop protocols, MEASURE 3.3 asks organizations to track overrides, and a new appendix covers teaming between people and SI systems.</p>

<h3>5. Third parties carry more of the weight</h3>
<p>GOVERN 6 now addresses closing transparency gaps with vendors and running TEVV on external products. MANAGE 3.2 covers monitoring changes to pre-trained models, and MAP 4.1 brings intellectual-property infringement risk into scope. For most enterprises, whose AI exposure is overwhelmingly bought rather than built, this may be the most operationally significant part of the revision.</p>

<h2>The rewritten trustworthiness characteristics</h2>
<p>The list grows from seven characteristics to eight, and one is redefined:</p>
<table class="stack">
<thead><tr><th>Characteristic</th><th>AI RMF 1.0</th><th>SI RMF 2.0 draft</th></tr></thead>
<tbody>
<tr><td>Valid and reliable; safe; secure and resilient; accountable and transparent; explainable and interpretable; privacy-enhanced</td><td>Present</td><td>Retained</td></tr>
<tr><td>Fairness</td><td>Fair, with harmful bias managed</td><td>Fair: consistent, neutral outputs free of favouritism or unlawful discrimination</td></tr>
<tr><td>Accuracy</td><td>Folded into validity</td><td>New: accurate, with systematic error managed</td></tr>
</tbody></table>
<p>Commentators have noted several removals alongside this change: the three categories of bias (systemic, computational and statistical, human-cognitive), language on workforce and team diversity, environmental impact as a sustainability concern (energy use remains, as a cost input under MEASURE 2.12), and the prompt in MANAGE 2.1 to consider non-AI alternatives. The new fairness text instead anchors to statutes such as the Americans with Disabilities Act and the Equal Credit Opportunity Act, and the accuracy characteristic separates random from systematic error, noting that systematic error is also known as bias.</p>
<p>Supporters see a cleaner, law-anchored and more measurable standard. Critics see a narrowing of what organizations are prompted to look for. Whatever one's view, the governance point is the same: the framework is voluntary, and it does not change what other regimes require. An employer using automated hiring tools in Colorado, a lender subject to fair-lending examination or a provider placing a high-risk system on the EU market still needs bias testing scoped to those obligations.</p>

<h2>What leaders should do now</h2>
<ol>
<li><strong>Run a delta mapping.</strong> Map existing policies, inventories and controls against the revised subcategories and record the gaps. Because the structure is stable, this is days of work, not months.</li>
<li><strong>Refresh the AI inventory.</strong> Owner, purpose, data access, third-party components and a decommissioning plan for each system, with agentic systems flagged separately.</li>
<li><strong>Put AI risk on the board calendar.</strong> Assign executive ownership and brief the board on the revision.</li>
<li><strong>Rewrite vendor terms.</strong> Ask for model documentation, testing results, incident notification and advance notice of changes to underlying models.</li>
<li><strong>Keep bias testing scoped to your legal exposure,</strong> not to the narrowest framework text, and document the reasoning.</li>
<li><strong>Comment.</strong> NIST is accepting comments until February 8, 2027. Organizations that rely on the framework for audit, insurance or procurement have a direct interest in how the final text treats agents, third parties and measurement.</li>
</ol>
<p>The draft also discloses that a generative AI model assisted in drafting it: a small detail, but a telling one. The standard-setters are now using the technology they standardize. Governance programs should assume the same of their vendors, and ask.</p>
""",
"refs": [
  ("NIST, Super Intelligence Risk Management Framework 2.0, Initial Public Draft (SP 2400-101 ipd)", "https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.2400-101.ipd.pdf"),
  ("NIST news release on the SI RMF 2.0 draft, December 9, 2026", "https://www.nist.gov/node/1914251"),
  ("Foley & Lardner, From AI to 'SI': what NIST's draft RMF 2.0 means for your AI governance program", "https://www.foley.com/insights/publications/2026/12/from-ai-to-si-what-nists-draft-risk-management-framework-2-0-means-for-your-ai-governance-program/"),
  ("PPC Land, analysis of changes between AI RMF 1.0 and the SI RMF 2.0 draft", "https://ppc.land/nist-drops-diversity-and-harmful-bias-clauses-from-renamed-ai-framework/"),
  ("Wiley, Executive Order rebrands AI as 'Super Intelligence'", "https://www.wiley.law/alert-Executive-Order-Rebrands-AI-as-Super-Intelligence-and-Signals-Potential-Federal-Legislative-Changes"),
],
},
{
"slug": "state-ai-laws-preemption-colorado",
"title": "Fifty regimes or one? Federal preemption, Colorado's rewrite and the state AI patchwork",
"dek": "Colorado's replacement AI law takes effect on January 1, 2027, while Washington pursues preemption through litigation, funding conditions and draft legislation. Compliance teams cannot wait for the courts to settle it.",
"date": "2026-12-01",
"topic": "Regulation",
"takeaways": [
  "Executive Order 14365 (December 11, 2025) created a Justice Department AI Litigation Task Force to challenge state AI laws, but it does not itself invalidate any statute. State laws remain enforceable until a court or Congress says otherwise.",
  "Colorado repealed and replaced its 2024 AI Act with SB 26-189, a narrower law on automated decision-making technology in consequential decisions. It takes effect on January 1, 2027, with Attorney General rules adopted on November 19, 2026.",
  "Federal preemption by statute remains a proposal. Litigation is expected to take years.",
  "The durable strategy is a single control baseline built to the strictest regime you are exposed to, with jurisdiction-specific notices and documentation layered on top."
],
"body": """
<p>For three years, the center of gravity in American AI regulation has been the states. For the past year, the federal government has been trying to move it back. Both forces are now converging on the same date: on January 1, 2027, Colorado's rewritten AI law takes effect, the first major test of whether a state can keep regulating AI decision-making while under direct federal pressure.</p>

<h2>The federal campaign</h2>
<p>The federal approach has several parts. Executive Order 14365, <em>Ensuring a National Policy Framework for Artificial Intelligence</em>, signed on December 11, 2025, directed the Attorney General to stand up an AI Litigation Task Force. The Attorney General's memorandum of January 9, 2026 gave the task force a single job: challenge state AI laws on the grounds that they unconstitutionally burden interstate commerce, are preempted by federal regulation or are otherwise unlawful. The order also tied access to some federal broadband funding to states avoiding what the administration regards as onerous AI laws, and asked the Commerce Department to evaluate which state laws fall into that category.</p>
<p>On March 20, 2026 the White House released a National Policy Framework for AI with legislative recommendations to Congress for a unified federal regime. In June 2026 Representatives Jay Obernolte and Lori Trahan circulated a bipartisan discussion draft, the Great American AI Act, as the latest attempt at a nationwide framework.</p>
<p>What none of this has done is preempt anything yet. An executive order cannot repeal a state statute. The litigation theories (dormant Commerce Clause, implied preemption and the First Amendment) are, in the view of many practitioners, plausible in the abstract but largely untested against AI laws specifically. Observers have projected that challenges will take two to three years to resolve.</p>

<h2>Colorado blinks, but does not fold</h2>
<p>Colorado's 2024 AI Act was the country's first comprehensive state AI statute, modelled loosely on the EU's risk-based approach. It drew immediate industry opposition, was delayed once to June 30, 2026, and was named in the December 2025 executive order. In April 2026 xAI sued to block its enforcement.</p>
<p>On May 14, 2026 Governor Jared Polis signed SB 26-189, which repeals and replaces the 2024 Act. The differences are substantial:</p>
<table class="stack">
<thead><tr><th>Feature</th><th>2024 AI Act (SB 24-205)</th><th>2026 ADMT law (SB 26-189)</th></tr></thead>
<tbody>
<tr><td>Scope</td><td>"High-risk" AI systems that are a substantial factor in consequential decisions</td><td>Automated decision-making technology used to materially influence a consequential decision</td></tr>
<tr><td>Core duty</td><td>Affirmative duty of care to avoid algorithmic discrimination</td><td>Removed; existing anti-discrimination law applies to ADMT</td></tr>
<tr><td>Emphasis</td><td>Risk management programs and impact assessments</td><td>Transparency, disclosure, consumer rights and vendor and deployer obligations</td></tr>
<tr><td>Carve-outs</td><td>Limited</td><td>Key exceptions for HIPAA-covered entities and FDA-regulated devices</td></tr>
<tr><td>Enforcement</td><td>Attorney General; deceptive trade practice</td><td>Attorney General; deceptive trade practice; no private right of action</td></tr>
<tr><td>Effective</td><td>June 30, 2026 (never took effect)</td><td>January 1, 2027</td></tr>
</tbody></table>
<p>The Attorney General proposed implementing rules on August 11, 2026 and adopted final rules on November 19, 2026. Law firms advising on the new regime consistently make one point: because obligations now flow through the relationship between technology providers and the organizations that use them, contracts and vendor management will carry much of the compliance load. Organizations that thought of state AI law as a problem for model developers will find that deployers are squarely in scope.</p>

<p class=\"upd\"><b>Update, December 17, 2026:</b> the final rules were filed on December 9 and take effect on January 14, 2027. For a full walkthrough of the obligations, see our <a href=\"colorado-admt-act-compliance.html\">Colorado ADMT Act compliance guide</a>.</p>
<h2>Why waiting is the riskiest option</h2>
<p>It is tempting to read the federal campaign as a reason to pause state compliance work. That reading is wrong for three reasons.</p>
<p><strong>The laws are in force now.</strong> State statutes in Colorado, California, New York and elsewhere remain valid and enforceable until a court rules otherwise or Congress acts. An enforcement action in 2027 will not be dismissed because a lawsuit was pending against a different statute.</p>
<p><strong>The fallback is not a vacuum.</strong> If specific AI statutes were struck down, liability would not disappear. It would revert to general state law on negligence, product liability, consumer protection and fraud, plus existing anti-discrimination statutes, which is exactly where Colorado's new law points. Those regimes arguably carry more uncertainty, not less.</p>
<p><strong>The controls are the same.</strong> Inventory, impact assessment, notice, human review and vendor documentation satisfy most state regimes, the EU AI Act and the NIST AI Risk Management Framework at once. Building them is not wasted effort under any plausible outcome.</p>

<h2>A practical operating model</h2>
<ol>
<li><strong>Build one baseline.</strong> Design controls to the strictest regime you are exposed to, then layer jurisdiction-specific notices, disclosures and record-keeping on top.</li>
<li><strong>Map consequential decisions, not models.</strong> Colorado's new law, like most state laws, turns on the use: employment, lending, housing, insurance, education, healthcare. Inventory decisions that automated tools materially influence.</li>
<li><strong>Re-paper vendors before January 1.</strong> Deployer obligations depend on information only developers have. Contract for it.</li>
<li><strong>Track the litigation as a scenario, not a plan.</strong> Maintain a short memo on each active challenge and what changes if it succeeds.</li>
<li><strong>Brief the board on regulatory volatility</strong> as a risk in its own right, distinct from AI risk itself.</li>
</ol>
<p>The question of whether America ends up with fifty AI regimes or one will be answered slowly, in courtrooms and committee rooms. In the meantime, the organizations best placed are the ones whose governance does not depend on the answer.</p>
""",
"refs": [
  ("U.S. Department of Justice, Attorney General memorandum establishing the AI Litigation Task Force, January 9, 2026", "https://www.justice.gov/ag/media/1422986/dl"),
  ("DLA Piper, Colorado pulls back on AI regulation", "https://www.dlapiper.com/en-us/insights/publications/2026/05/colorado-pulls-back-on-ai-regulation"),
  ("Ropes & Gray, Colorado scales back AI law with targeted implications for health care", "https://www.ropesgray.com/en/insights/alerts/2026/05/colorado-scales-back-ai-law-with-targeted-implications-for-health-care"),
  ("Proskauer, Colorado's revamped AI law reaches developers and deployers alike", "https://www.proskauer.com/blog/colorados-revamped-ai-law-charts-a-new-course-reaching-both-developers-and-deployers-alike"),
  ("Skadden, Colorado repeals and replaces its AI Act", "https://www.skadden.com/insights/publications/2026/06/colorado-repeals-and-replaces-its-ai-act"),
  ("The Next Web, The administration's campaign to preempt state AI regulation", "https://thenextweb.com/news/trump-ai-national-standard-preempt-state-regulation"),
  ("Washington Legal Foundation, on the Great American AI Act discussion draft", "https://www.wlf.org/wp-content/uploads/2026/06/062226Jung_LP.pdf"),
],
},
{
"slug": "governing-ai-agents",
"title": "Governing agents: identity, delegation and accountability when software acts",
"dek": "AI agents turn model risk into operational risk. NIST's agent standards work points toward a governance model built on identity, scoped authority and evidence, not on trusting the model to behave.",
"date": "2026-10-06",
"topic": "Agentic AI",
"takeaways": [
  "NIST's Center for AI Standards and Innovation launched the AI Agent Standards Initiative on February 17, 2026, organized around industry-led standards, open interoperability protocols and research on agent security and identity.",
  "The NCCoE's agent identity work starts from a clear premise: extend existing identity and authorization standards to agents rather than inventing a parallel stack. Shared human credentials are the anti-pattern to eliminate first.",
  "Governance should scale with autonomy. We propose a four-tier autonomy model and five controls that apply across tiers: inventory, distinct identity, scoped delegation, action-level evidence and human checkpoints.",
  "OWASP's Top 10 for Agentic Applications lists identity and privilege abuse among the leading agent risks; least privilege and per-agent identity are the first line of defense."
],
"body": """
<p>A chatbot that gives a wrong answer creates a content problem. An agent that sends the email, moves the money or merges the code creates an operational one. As organizations move from AI that drafts to AI that acts, the governance question changes from "is the output acceptable?" to "who authorized this action, under what limits, and can we prove it?"</p>
<p>Those are not new questions. They are the questions identity and access management, segregation of duties and audit have answered for human employees and service accounts for decades. The emerging consensus in the standards community is that agent governance should reuse those answers wherever possible.</p>

<h2>What NIST is building</h2>
<p>On February 17, 2026 NIST's Center for AI Standards and Innovation (CAISI) announced the AI Agent Standards Initiative. Its stated premise is that agents can now work autonomously for hours (writing code, managing calendars, making purchases) but that adoption is held back by a lack of confidence in their reliability and by poor interoperability with the systems they must touch. The initiative has three pillars: facilitating industry-led technical standards and U.S. participation in international standards bodies; fostering community-led open protocols for agents; and research into agent security, authentication and identity infrastructure.</p>
<p>In parallel, the National Cybersecurity Center of Excellence (NCCoE) published a concept paper on February 5, 2026, <em>Accelerating the Adoption of Software and AI Agent Identity and Authorization</em>, and has since released a summary of public comments and a rolling online resource hub. Stakeholders broadly supported the paper's central idea: apply existing identity standards to agentic systems rather than build a separate identity stack. A follow-on NIST blog identified credential sharing (agents operating with a human's password or token) as one of the practices that creates the most serious problems, and noted emerging work such as Workload Identity in Multi-System Environments (WIMSE) and the Identity Assertion JWT Authorization Grant that extend today's delegation protocols.</p>
<p>All of this remains voluntary guidance. But it is the clearest signal available of what "reasonable" agent governance will look like to auditors, insurers and regulators.</p>

<h2>Govern by autonomy, not by model</h2>
<p>Most AI inventories classify systems by model or vendor. For agents, the more useful axis is how much the system can do without a person in the loop. We use four tiers:</p>
<div class="tiers">
<div><b>Tier 1: Assist</b><span>Drafts and recommends. A human takes every action.</span></div>
<div><b>Tier 2: Act with approval</b><span>Prepares actions; a human approves each one before execution.</span></div>
<div><b>Tier 3: Act within bounds</b><span>Executes autonomously inside a defined scope, budget and toolset; humans review exceptions and samples.</span></div>
<div><b>Tier 4: Orchestrate</b><span>Plans, delegates to other agents and acquires tools at run time. Highest assurance required.</span></div>
</div>
<p>Controls should step up with each tier. A Tier 1 drafting assistant needs acceptable-use rules and data controls. A Tier 4 orchestrator needs the full apparatus below, plus pre-deployment adversarial testing.</p>

<h2>Five controls for any agent that acts</h2>
<h3>1. A living agent inventory</h3>
<p>Every agent should have a named business owner, a technical owner, a stated purpose, its autonomy tier, the tools and data it can reach, the identities it uses and a decommissioning plan. Agents created by other agents must be discoverable too, which in practice means the platform, not a spreadsheet, is the system of record.</p>

<h3>2. A distinct identity for every agent</h3>
<p>An agent should never authenticate as the person who launched it. It needs its own identity, distinguishable in logs from humans and from other agents, so that its actions can be attributed, its access reviewed and its credentials revoked without locking out a colleague.</p>

<h3>3. Delegated, scoped and expiring authority</h3>
<p>When an agent acts on someone's behalf, the delegation should be explicit: which actions, on which resources, for how long, up to what value. Least privilege matters more for agents than for people, because an agent that is manipulated through a poisoned document or web page will use every permission it holds.</p>

<h3>4. Action-level evidence</h3>
<p>Logs must answer, for any consequential action: which agent, acting for whom, under which delegation, using which tool, based on which inputs. Traceable logging is the only way to reconstruct an incident or demonstrate compliance after the fact.</p>

<h3>5. Human checkpoints where it counts</h3>
<p>Not every action needs approval; that defeats the purpose. But actions that are irreversible, high-value, externally visible or legally significant (payments, deletions, external communications, contract acceptance, changes to permissions) should require a human decision regardless of tier. Overrides and approvals should be tracked, so you can show that oversight is real and not a rubber stamp.</p>

<h2>Questions for the executive committee</h2>
<ul>
<li>Do we know how many agents are acting in our environment today, and who owns each one?</li>
<li>Can any agent act using a human employee's credentials?</li>
<li>Which actions have we declared off-limits to autonomous execution?</li>
<li>If an agent made a costly mistake tomorrow, could we reconstruct why within a day?</li>
<li>Do our vendor contracts tell us when an agent's underlying model or toolset changes?</li>
</ul>
<p>Agents will not be governed by better prompts. They will be governed the way every other actor in an enterprise is governed: by identity, authority, evidence and accountability. The organizations that build that scaffolding now will be able to grant their agents more autonomy, safely, sooner.</p>
""",
"refs": [
  ("NIST, Announcing the AI Agent Standards Initiative, February 2026", "https://nist.gov/news-events/news/2026/02/announcing-ai-agent-standards-initiative-interoperable-and-secure"),
  ("NIST CAISI, AI Agent Standards Initiative", "https://www.nist.gov/caisi/ai-agent-standards-initiative"),
  ("NIST NCCoE, Accelerating the Adoption of Software and AI Agent Identity and Authorization (concept paper)", "https://csrc.nist.gov/pubs/other/2026/02/05/accelerating-the-adoption-of-software-and-ai-agent/ipd"),
  ("NIST NCCoE, Agent identity resource hub and summary of comments", "https://pages.nist.gov/nccoe-ai-identity/summary-of-comments.html"),
  ("NIST blog, Identity and authorization practices that challenge agentic AI security", "https://www.nist.gov/node/1918956"),
  ("OWASP GenAI Security Project, Top 10 for Agentic Applications 2026", "https://genai.owasp.org/top-10-for-agentic-applications-2026/"),
],
},
{
"slug": "nist-ai-security-stack",
"title": "One stack, three layers: CSF 2.0, the Cyber AI Profile and the SP 800-53 overlays",
"dek": "NIST is building AI security guidance on top of frameworks most organizations already run. Understanding how the pieces fit lets security and governance teams extend existing programs instead of starting new ones.",
"date": "2026-11-19",
"topic": "Security",
"takeaways": [
  "NIST's AI security guidance is layered: CSF 2.0 for outcomes, the Cyber AI Profile (NIST IR 8596) for AI-specific priorities, and SP 800-53 control overlays for implementation.",
  "The Cyber AI Profile covers three focus areas: securing AI systems, using AI for cyber defense and thwarting AI-enabled attacks. Community sessions in 2026 pushed for stronger supply-chain content.",
  "The overlays project, renamed in October 2026 from COSAiS to COSIS under the executive order on terminology, is producing use-case overlays for generative, predictive and agentic systems.",
  "Organizations with mature SP 800-53 or CSF programs should treat AI as a scope extension of those programs, not a separate compliance track."
],
"body": """
<p>Ask a chief information security officer how to secure AI and you will often hear that there is no standard yet. That was true in 2023. It is much less true now. Over the past eighteen months NIST has been assembling a coherent, if still partly draft, stack of AI security guidance, and its defining feature is that it is built on frameworks most large organizations already use.</p>

<h2>Layer 1: CSF 2.0 sets the outcomes</h2>
<p>The Cybersecurity Framework 2.0 describes what good security looks like in six functions (Govern, Identify, Protect, Detect, Respond and Recover) without prescribing how to achieve it. It is the common language between security teams, executives and boards. NIST's AI security work deliberately plugs into it rather than replacing it.</p>

<h2>Layer 2: the Cyber AI Profile sets the priorities</h2>
<p>On December 16, 2025 the NCCoE released the preliminary draft of NIST IR 8596, the <em>Cybersecurity Framework Profile for Artificial Intelligence</em>. A community profile tailors CSF outcomes to a sector or technology; NIST has published them for manufacturing, financial services and telecommunications, among others. This one emerged from a year of work with a community of interest that NIST says grew to more than 6,500 participants.</p>
<p>The profile is organized around three overlapping focus areas:</p>
<div class="tiers three">
<div><b>Secure</b><span>Protecting AI systems themselves: models, data, pipelines and the infrastructure they run on.</span></div>
<div><b>Defend</b><span>Using AI to strengthen cyber defense, and managing the risks of doing so.</span></div>
<div><b>Thwart</b><span>Preparing for adversaries who use AI to scale and sharpen their attacks.</span></div>
</div>
<p>The draft proposed a three-level prioritization of CSF outcomes for each focus area. Comments closed on January 30, 2026, after a workshop on January 14, and NIST ran a series of community working sessions through spring 2026. Discussion papers from those sessions show the direction of travel: stronger treatment of the AI supply chain as foundational, and more role-specific guidance tied to the different actors in the AI lifecycle. NIST envisions CSF 2.0, the AI risk management framework and the Cyber AI Profile being used together.</p>

<h2>Layer 3: SP 800-53 overlays set the controls</h2>
<p>Outcomes and priorities still need controls. That is the job of the SP 800-53 control overlays project. An overlay takes the familiar SP 800-53 control catalog and tailors it (selecting, modifying and supplementing controls and setting parameter values) for a specific technology or use case. The project draws on SP 800-218A (secure development for generative AI), draft NIST AI 800-1 and NIST AI 100-2e2025, the adversarial machine learning taxonomy.</p>
<p>The concept paper, issued in August 2025, proposed overlays for several use cases, including generative AI, predictive AI and single- and multi-agent systems. In January 2026 NIST released an annotated outline for the first overlay, on using and fine-tuning predictive AI, with feedback requested by February 13, 2026. On October 20, 2026 the project was renamed from Control Overlays for Securing AI Systems (COSAiS) to Control Overlays for Super Intelligence Systems (COSIS), following the executive order on terminology; previously issued documents were not altered. As with the rest of the stack, use of the overlays is voluntary.</p>

<h2>How the layers fit together</h2>
<table class="stack">
<thead><tr><th>Layer</th><th>Question it answers</th><th>Primary audience</th><th>Status</th></tr></thead>
<tbody>
<tr><td>CSF 2.0</td><td>What security outcomes do we need?</td><td>Boards, executives, CISOs</td><td>Final</td></tr>
<tr><td>Cyber AI Profile (IR 8596)</td><td>Which outcomes matter most for AI?</td><td>Security and risk leaders</td><td>Draft, revision in progress</td></tr>
<tr><td>SP 800-53 overlays (COSIS)</td><td>Which controls, configured how?</td><td>Security architects, assessors</td><td>Early drafts by use case</td></tr>
<tr><td>AI RMF</td><td>How do we govern AI risk overall?</td><td>Governance, legal, product</td><td>1.0 final; revision in progress</td></tr>
</tbody></table>

<h2>What this means in practice</h2>
<p><strong>Extend, don't duplicate.</strong> If you already assess systems against SP 800-53, as federal agencies and many contractors do, AI systems should enter that process as a new class of system with additional controls, not as a parallel AI compliance program. The same applies to CSF-based programs.</p>
<p><strong>Start with the supply chain.</strong> Most enterprise AI risk sits in models, datasets and services bought from others. The community's push to strengthen supply-chain content in the Cyber AI Profile mirrors the growing weight NIST's AI guidance places on third-party risk.</p>
<p><strong>Plan for agents now.</strong> The agent use cases in the overlay concept paper, the NCCoE identity project and CAISI's AI Agent Standards Initiative all point the same way: agents are treated as privileged software identities, subject to least privilege and full audit. Build that assumption into architecture reviews today.</p>
<p><strong>Watch the drafts, but act on the direction.</strong> Specific control language will change before final publication. The architecture will not. Teams that align now will absorb the final documents as minor updates.</p>
""",
"refs": [
  ("NIST CSRC, Cyber AI Profile preliminary draft (NIST IR 8596 iprd)", "https://csrc.nist.gov/pubs/ir/8596/iprd"),
  ("NIST, Cyber AI Profile announcement", "https://www.nist.gov/node/1901136"),
  ("NIST NCCoE, Cyber AI Profile working session discussion essay #3", "https://www.nccoe.nist.gov/sites/default/files/2026-05/discussion-essay-working-session-3-cyber-ai-profile.pdf"),
  ("NIST CSRC, SP 800-53 Control Overlays (COSIS, formerly COSAiS)", "https://csrc.nist.gov/Projects/cosis"),
  ("NIST CSRC, COSAiS FAQs", "https://csrc.nist.gov/projects/cosais/faqs"),
  ("KPMG, Regulatory alert on the NIST draft Cyber AI Profile", "https://kpmg.com/us/en/articles/2026/cybersecurity-nist-draft-cybersecurity-framework-for-ai-reg-alert.html"),
],
},
]
