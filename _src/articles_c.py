ARTICLES_C = [
{
"slug": "colorado-admt-act-compliance",
"title": "Colorado's ADMT Act goes live: a two-week compliance guide for developers and deployers",
"dek": "SB 26-189 applies to consequential decisions made from January 1, 2027, and the Attorney General's final rules follow on January 14. Here is what the law and rules require, where the hard edges are, and what to finish before the clock starts.",
"date": "2026-12-15",
"topic": "Regulation",
"takeaways": [
  "The ADMT Act covers automated decision-making technology used to materially influence consequential decisions in education, employment, housing, financial and lending services, insurance, health care and essential government services. It applies to decisions made on or after January 1, 2027.",
  "The Attorney General adopted final rules (4 CCR 904-6) on November 19, 2026; they take effect on January 14, 2027. They create a rebuttable presumption of 'material influence' that is broader than many organizations assume: a human making the final call does not by itself rebut it.",
  "Deployers owe a pre-use notice, a written adverse-outcome disclosure within 30 days, information responses within 15 days, data correction and, where commercially reasonable, meaningful human review completed within 45 days.",
  "Developers owe deployers documentation. Liability is allocated by relative fault, and indemnities for a party's own violations are void, so contracts must be renegotiated, not just reused.",
  "Enforcement is by the Attorney General only, with a 60-day cure period for non-knowing, non-repeated violations until 2030. Pending litigation may affect timing, but it is not a reason to delay."
],
"body": """
<p>Two weeks from now, Colorado becomes the first state to apply a general-purpose law to automated decision-making across employment, lending, housing, insurance, education, health care and public benefits. The law is not the one Colorado passed in 2024. As we described in <a href="state-ai-laws-preemption-colorado.html">our earlier analysis</a>, SB 26-189 replaced the original Colorado AI Act in May 2026 with a narrower regime built on transparency and consumer rights instead of a general duty of care. But narrower is not the same as light. The Attorney General's final rules, adopted on November 19, 2026, turn the statute's rights into detailed, deadline-driven processes — and their definition of when a tool "materially influences" a decision will pull in more systems than many organizations expect.</p>

<h2>The timeline</h2>
<div class="tiers four">
<div><b>May 14, 2026</b><span>SB 26-189 signed, repealing and replacing the 2024 Colorado AI Act.</span></div>
<div><b>19 Nov 2026</b><span>Attorney General adopts final rules, 4 CCR 904-6, covering the ADMT Act and the separate Chatbot Safety Act.</span></div>
<div><b>1 Jan 2027</b><span>Statute applies to consequential decisions made on or after this date.</span></div>
<div><b>14 Jan 2027</b><span>Final rules take effect, following the Attorney General's formal opinion and filing on December 9.</span></div>
</div>

<h2>What is in scope</h2>
<p>The Act applies to automated decision-making technology (ADMT) used to <em>materially influence</em> a <em>consequential decision</em>. Consequential decisions are defined much as they were in the 2024 law: decisions about education, employment, housing and real estate, financial and lending services, insurance, health care, and essential government services and benefits.</p>
<p>The statute also carves out a long list of uses: low-stakes decisions, advertising and marketing, spreadsheets that require human analysis, summarization, narrow procedural tasks, and technology used for cybersecurity, system reliability, anti-money-laundering, sanctions compliance and fraud prevention, including identity verification. Practitioner guidance reads the exclusions to cover tools used solely to summarize, organize, translate, draft, route or present information for a human to review.</p>

<h3>The material-influence presumption</h3>
<p>This is where the final rules matter most. An ADMT output is presumed to materially influence a decision when two things are true:</p>
<ol>
<li>the output <strong>ranks, scores, classifies, recommends or draws an inference</strong> about the individual; and</li>
<li>the decision-maker <strong>reviews it, uses it to screen data, or relies on it without human involvement</strong>.</li>
</ol>
<p>The presumption can be rebutted, but the routes are narrow. The organization can show the output was a de minimis factor. A hard cut-off rebuttal must be documented before the decision and cannot itself be derived from the tool's output. An independent-review rebuttal requires that the human decision-maker had the time reasonably needed to review all relevant evidence. And — the point most likely to surprise compliance teams — the fact that a human makes the final decision, or reviews the tool's inputs, does not on its own defeat the presumption. Deciding against the tool's recommendation remains evidence that it did not materially influence the outcome.</p>
<p>In practice, any vendor tool that scores job applicants, ranks loan files, flags insurance claims or prioritizes benefit applications should be treated as in scope unless you can document why it is not.</p>

<h2>What developers must do</h2>
<p>Developers of covered ADMT — where the tool was marketed or licensed for consequential decisions — must give deployers documentation covering intended uses, known harmful or inappropriate uses, limitations and risks, categories of training data, instructions for use and monitoring, and information that supports human review. They must notify deployers of material updates within a reasonable time. The final rules add a useful clarification: handing over this documentation does not by itself establish that the tool materially influences decisions or that a decision is consequential.</p>

<h2>What deployers must do</h2>
<table class="stack">
<thead><tr><th>Obligation</th><th>Trigger</th><th>Deadline</th><th>What it must contain</th></tr></thead>
<tbody>
<tr><td>Pre-use notice</td><td>Before using covered ADMT</td><td>Before use</td><td>Clear and conspicuous disclosure that ADMT is used</td></tr>
<tr><td>Adverse-outcome disclosure</td><td>An adverse consequential decision</td><td>30 days, in writing</td><td>Plain-language description of the decision; the ADMT's name; types and sources of personal data used; how to request more information; consumer rights</td></tr>
<tr><td>Information response</td><td>Consumer request</td><td>15 days</td><td>ADMT name, version and inputs; types, categories and named sources of personal data, including vendor and third-party sources</td></tr>
<tr><td>Human review acknowledgment</td><td>Request for review</td><td>10 days</td><td>The review process, and whether the deployer considers review commercially reasonable</td></tr>
<tr><td>Meaningful human review</td><td>Where commercially reasonable</td><td>45 days; one extension of up to 45 days in limited cases</td><td>Review of the individual's circumstances by someone with authority to change the outcome; the reviewer's reasons</td></tr>
<tr><td>Correction and reconsideration</td><td>Inaccurate personal data</td><td>With the review process</td><td>Correction route; reconsideration with corrected data, presumed reasonable where it means re-running the same tool</td></tr>
<tr><td>Records</td><td>Ongoing</td><td>Three years</td><td>Human-review records and developer disclosures</td></tr>
</tbody></table>
<p>Three details deserve attention. First, the final rules dropped the draft requirement to state principal reasons and individual scores in the adverse-outcome notice, but a consumer can still obtain a score through a personal-data request, and anyone who asks for human review receives the reviewer's reasons. Second, employers are presumed to know their vendors' data sources; "the vendor didn't tell us" is not an answer. Third, the 45-day extension for human review is available only when the outcome is on hold, and never for decisions involving food, shelter or required medical care.</p>

<h3>Who can be a reviewer</h3>
<p>The rules set a real bar for "meaningful" review. The reviewer may be internal or external but must have actual authority to approve, modify or override the decision, sufficient training, freedom from steering by senior management and protection from retaliation. Whether review is commercially reasonable turns on factors such as the magnitude and reversibility of harm, the organization's size, request volume and reviewer availability, and sampling is allowed where many people challenge the same tool. The deployer carries the burden of proof.</p>

<h2>Liability and enforcement</h2>
<p>Liability is allocated between developers and deployers by relative fault. Contractual indemnities for a party's own violations of anti-discrimination law are void. Developers are not liable for off-label uses they did not intend or document; deployers remain liable for their own independent acts. The Attorney General has exclusive enforcement authority and treats violations as unfair or deceptive trade practices; there is no private right of action. Until January 1, 2030, the Attorney General must offer notice and a 60-day opportunity to cure violations that are neither knowing nor repeated, where cure is possible.</p>

<h2>The litigation wildcard</h2>
<p>xAI's constitutional challenge to the 2024 law, joined by the U.S. Department of Justice, remains open. Under a stipulated order, the Attorney General agreed not to begin enforcement until 14 days after the court rules on xAI's preliminary-injunction motion, which was to be filed within 28 days of final rules being adopted. How that arrangement applies to the replacement law and its rules is a question for counsel. Our view is that it changes the risk of near-term enforcement, not the substance of what good practice requires: the notice, explanation, correction and review processes the Act demands take months to build and will be expected by regulators and courts elsewhere regardless of how this case ends.</p>

<h2>The two-week list</h2>
<ol>
<li><strong>Inventory tools that score, rank, classify, recommend or infer</strong> in the seven decision domains — including vendor tools embedded in HR, lending, claims and benefits platforms.</li>
<li><strong>Apply the presumption honestly.</strong> For each tool you treat as out of scope, write down why, before January 1. A pre-documented hard cut-off or a genuinely independent review process is evidence; a human signature on the final decision is not.</li>
<li><strong>Publish pre-use notices</strong> in application flows, portals and job postings.</li>
<li><strong>Build the adverse-outcome template</strong> and the 15-day information-request workflow, including named data sources from every vendor.</li>
<li><strong>Stand up human review:</strong> designate trained reviewers with real authority, write the commercial-reasonableness assessment, and set up 10-day acknowledgments and 45-day completion tracking.</li>
<li><strong>Re-paper vendors.</strong> Request developer documentation now, add update-notification duties, and remove indemnities that the Act makes void.</li>
<li><strong>Set three-year retention</strong> for review records and developer disclosures.</li>
<li><strong>Brief leadership</strong> on residual risk, the cure period and the litigation, so decisions about borderline tools are made at the right level.</li>
</ol>
<p>Colorado's rewrite was widely described as a retreat. For organizations that make high-volume decisions about people, it may prove the opposite: the first law in the country that requires them to explain, on a deadline, how their tools shaped a decision — and to put a human with real authority in a position to change it.</p>
""",
"refs": [
  ("Colorado Department of Law, cover letter on filing of final ADMT and Chatbot Safety Act rules, December 11, 2026", "https://coag.gov/app/uploads/2026/12/2026.12.11-ADMT-Chatbot-Cover-Letter_.pdf"),
  ("Ogletree, Colorado adopts new automated decisionmaking technology rules", "https://ogletree.com/insights-resources/blog-posts/colorado-adopts-new-automated-decisionmaking-technology-rules/"),
  ("Hoog Law, Colorado's final AI rules (4 CCR 904-6): what changed", "https://hooglaw.com/ai-compliance/colorado-final-ai-rules-adopted.html"),
  ("DLA Piper, Colorado pulls back on AI regulation", "https://www.dlapiper.com/en-us/insights/publications/2026/05/colorado-pulls-back-on-ai-regulation"),
  ("Proskauer, Colorado's revamped AI law reaches developers and deployers alike", "https://www.proskauer.com/blog/colorados-revamped-ai-law-charts-a-new-course-reaching-both-developers-and-deployers-alike"),
  ("Colorado Politics, court order delays enforcement of the 2024 AI law", "https://www.coloradopolitics.com/2026/04/28/court-order-delays-enforcement-of-states-first-in-the-nation-ai-law/"),
  ("Docket, X.AI LLC v. Weiser, No. 1:26-cv-01515 (D. Colo.)", "https://dockets.justia.com/docket/colorado/codce/1:2026cv01515/253513"),
],
},
]
