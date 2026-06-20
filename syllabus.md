# AI and Automation in Historical Perspective
### A Survey and Syllabus, with Emphasis on Material Analysis and Geopolitical Second-Order Effects

---

## How to use this document

The organizing question is the one you named: **how does a relatively narrow technical innovation produce wide-ranging, often political, second-order effects?** The steam engine was, mechanically, a pump; its consequences were a reorganization of labor, cities, empire, and time-discipline. The shipping container was a steel box; it helped rewire the geography of global production. The dynamo did not pay off for forty years — not because the device was weak, but because the *complementary reorganization* of the factory took that long. This is the analytic problem at the center of the AI debate, and the historical literature on it is far richer than the current discourse usually acknowledges.

The document is built as a hybrid: a **survey** (what the major positions are and how they relate) and a **syllabus** (annotated, sequenced, with rigor flagged so you can triage). It is deliberately cross-disciplinary — economic history, history of technology, political economy, science and technology studies (STS), and the contemporary economics of AI.

**A note on rigor and genre.** You asked to privilege rigorous academic work over the white-paper / think-piece genre dominant in AI-safety discourse, while still including the influential exceptions. I've used these tags:

- **[canonical]** — foundational scholarship, field-defining
- **[empirical]** — original data / causal identification
- **[framework]** — a conceptual apparatus (powerful but often more heuristic than tested)
- **[survey]** — synthesis of a literature
- **[contested]** — heterodox, or a thesis with serious live objections; read with the critics
- **[discourse-artifact]** — an influential essay or manifesto best read as a *primary source of the debate* rather than an analysis of it

Suggested reading pathways are at the end. If you want only the spine, see **"If you read five things."**

---

## Part I — The Conceptual Toolkit: How to Think About Second-Order Effects

This is the part most directly aimed at your interest. These are the frameworks that let you reason about why a limited innovation cascades, lags, locks in, or redistributes power.

### 1. General Purpose Technologies (GPTs)
The core idea: certain technologies matter not for what they do directly but because they are **pervasive**, keep **improving**, and **spawn complementary innovations** across unrelated sectors. Their value is mostly indirect and downstream — exactly your "limited specific innovation, wide-ranging second-order effects."

- Timothy Bresnahan & Manuel Trajtenberg, *"General Purpose Technologies: 'Engines of Growth'?"* (Journal of Econometrics, 1995). **[canonical/framework]** The founding statement. The three GPT properties and the notion of "innovational complementarities."
- Elhanan Helpman (ed.), *General Purpose Technologies and Economic Growth* (1998). **[survey]**
- Richard Lipsey, Kenneth Carlaw & Clifford Bekar, *Economic Transformations: General Purpose Technologies and Long-Term Economic Growth* (2005). **[canonical]** The most thorough historical-economic treatment; a deep catalogue of GPTs across millennia.
- *AI connection:* Brynjolfsson, Rock & Syverson treat AI as a GPT whose payoff is gated by intangible/complementary investment (see Part VI). The GPT lens is the single most useful import from history into the AI-productivity debate.

### 2. The Productivity Paradox and Reorganization Lag
Why a transformative technology can leave *no trace in the productivity statistics for decades*.

- Paul A. David, *"The Dynamo and the Computer: An Historical Perspective on the Modern Productivity Paradox"* (American Economic Review P&P, 1990). **[canonical]** The essential paper for your interests. Electrification raised productivity only ~40 years after the dynamo, once factories abandoned the steam-era layout (one central shaft, machines arranged by power access) for *unit drive* (each machine its own motor, machines arranged by workflow). The innovation was electric power; the second-order effect was the entire spatial and managerial logic of the factory. Short, lucid, foundational.
- Erik Brynjolfsson, Daniel Rock & Chad Syverson, *"Artificial Intelligence and the Modern Productivity Paradox: A Clash of Expectations and Statistics"* (in *The Economics of AI*, 2019) and *"The Productivity J-Curve"* (AEJ: Macroeconomics, 2021). **[empirical/framework]** Formalizes David's intuition for AI: measured productivity dips before it rises because complementary intangible capital must be built first and is mismeasured.

### 3. Large Technical Systems and Technological Momentum
A corrective to thinking about "an innovation" at all: mature technologies are *systems* with their own inertia.

- Thomas P. Hughes, *Networks of Power: Electrification in Western Society, 1880–1930* (1983). **[canonical]** One of the great works of the history of technology. Concepts you will reuse constantly: **reverse salients** (lagging components that focus innovative effort), **system builders** (Edison, Insull), and **technological momentum** (systems acquire mass and direction, becoming hard to redirect — a middle path between technological determinism and pure social construction). Superb for analyzing why infrastructures, once laid, shape decades of subsequent choices.
- Thomas P. Hughes, *"Technological Momentum"* (essay, in Smith & Marx eds., *Does Technology Drive History?*, 1994). **[framework]** The compact statement of the idea.
- David E. Nye, *Electrifying America: Social Meanings of a New Technology, 1880–1940* (1990). **[canonical]** The cultural/social uptake side — how a power source became a way of life.

### 4. Path Dependence and Lock-In
Why small, even arbitrary, early choices have outsized and durable consequences — the mechanism behind much "second-order" persistence.

- Paul A. David, *"Clio and the Economics of QWERTY"* (AER P&P, 1985). **[canonical/contested]** The keyboard as parable of lock-in; later vigorously disputed by Liebowitz & Margolis, which is itself instructive about how hard these claims are to prove. Read both sides.
- W. Brian Arthur, *Increasing Returns and Path Dependence in the Economy* (1994) and *The Nature of Technology* (2009). **[framework]** Increasing returns, lock-in, and a **combinatorial** theory of technology (new technologies are recombinations of existing ones) — which explains why a single capability can ramify unpredictably.
- Martin Weitzman, *"Recombinant Growth"* (Quarterly Journal of Economics, 1998). **[framework]** A formal model of innovation-as-recombination; useful for thinking about why a general capability (like AI) might accelerate the *production of further innovations*.

### 5. Task-Based and Factor-Bias Models (the labor-economics engine)
The modern workhorse for analyzing *who* a technology helps and hurts. This is where the contemporary AI-labor debate actually lives.

- David Autor, Frank Levy & Richard Murnane, *"The Skill Content of Recent Technological Change: An Empirical Exploration"* (QJE, 2003). **[canonical/empirical]** The "ALM" framework and **routine-biased technological change**: computers substitute for routine (codifiable) tasks and complement non-routine ones, producing job *polarization*. The intellectual parent of nearly everything since.
- Daron Acemoglu & Pascual Restrepo, *"The Race Between Man and Machine"* (AER, 2018); *"Automation and New Tasks"* (JEP, 2019); *"Tasks, Automation, and the Rise in U.S. Wage Inequality"* (Econometrica, 2022). **[canonical/empirical]** The **displacement vs. reinstatement** machinery: automation displaces labor from tasks, but new tasks reinstate it; wages and the labor share depend on the balance. Introduces **"so-so automation"** — technologies just good enough to displace workers but not good enough to raise productivity much (the worst case for labor). Indispensable.
- *Frank Levy & Richard Murnane, The New Division of Labor (2004)* **[canonical]** is the accessible book-length version of the routine/non-routine logic.

### 6. Techno-Economic Paradigms and Long Waves
The most ambitious framework linking technology, finance, and politics over ~50-year cycles. Powerful and influential — and the place to be most epistemically careful.

- Carlota Perez, *Technological Revolutions and Financial Capital: The Dynamics of Bubbles and Golden Ages* (2002). **[framework/contested]** Each technological revolution diffuses through an **installation** phase (finance-led, speculative, inequality-widening — "Gilded Ages") and, after a crash and institutional re-set, a **deployment** phase (production-led "Golden Ages"). A genuinely useful lens for situating the present moment, provided you treat it as a structured heuristic, not a law.
- Christopher Freeman & Francisco Louçã, *As Time Goes By: From the Industrial Revolutions to the Information Revolution* (2001). **[contested]** The Schumpeter–Kondratiev long-wave tradition at its most careful. Note that long-wave theory has serious empirical critics; hold it loosely.
- Joseph Schumpeter, *Capitalism, Socialism and Democracy* (1942), esp. the chapters on **creative destruction**. **[canonical]** The origin of the idea that the essential fact about capitalism is qualitative, technology-driven structural change — not price competition.

### 7. The Determinism Correctives (STS)
Essential to avoid the trap — common in AI discourse — of treating technological trajectories as autonomous and inevitable.

- Langdon Winner, *"Do Artifacts Have Politics?"* (Daedalus, 1980), and *The Whale and the Reactor* (1986). **[canonical]** Technologies embody and enforce political arrangements; some are inherently more compatible with particular power structures. The single best entry point for the "politics embedded in technology" question — directly relevant to AI and centralization.
- Wiebe Bijker, Thomas Hughes & Trevor Pinch (eds.), *The Social Construction of Technological Systems* (1987). **[canonical]** SCOT, interpretive flexibility, and the systems approach, in one volume.
- Donald MacKenzie & Judy Wajcman (eds.), *The Social Shaping of Technology* (2nd ed., 1999). **[survey]** The standard reader; MacKenzie's own work on missile guidance (*Inventing Accuracy*, 1990) is a model of how to study a technology's politics rigorously.
- David Edgerton, *The Shock of the Old: Technology and Global History since 1900* (2007). **[canonical/contested]** A bracing methodological corrective: a *use*-centered (not innovation-centered) history of technology. Argues we systematically overweight novel inventions and underweight old, boring, widely-used technologies. Read this *before* you read any AI forecast, as an inoculation against innovation-centric hype.
- Nathan Rosenberg, *Inside the Black Box* (1982) and *Exploring the Black Box* (1994). **[canonical]** The economics of technological change with the mechanics put back in — learning-by-using, the slow accretion of improvements, why diffusion (not invention) is where the action is.

---

## Part II — Economic History of Automation: The Canonical Episodes

Each module below is a case study chosen because the gap between *narrow innovation* and *systemic consequence* is especially legible. For each I note the mechanics, the second-order effects, and the AI parallel.

### Module A — The (First) Industrial Revolution
*The mechanics:* a cluster of textile and steam innovations; *the second-order effects:* urbanization, a new class structure, the factory as a disciplinary institution, and a half-century in which output soared while real wages did not.

- **Robert C. Allen, *The British Industrial Revolution in Global Perspective* (2009).** **[canonical/empirical]** The premier *material/factor-price* account, and the one most aligned with your interests. Allen's thesis: Britain industrialized first because it was a uniquely **high-wage, cheap-energy (coal)** economy, which made labor-saving machinery *profitable to invent and adopt* there and nowhere else. Technology is endogenous to relative prices — a deeply materialist argument with obvious resonance for where and why AI gets deployed.
- **Robert C. Allen, *"Engels' Pause: Technical Change, Capital Accumulation, and Inequality in the British Industrial Revolution"* (Explorations in Economic History, 2009).** **[empirical]** The crucial paper for the "will workers benefit?" question. Real wages stagnated for roughly four decades (c. 1790s–1840s) even as output and profits surged; gains accrued to capital first. The historical template for the fear that AI raises productivity while leaving workers behind for a generation.
- Joel Mokyr, *The Lever of Riches* (1990) and *The Enlightenment Economy / A Culture of Growth* (2016). **[canonical]** Why *sustained* innovation happened — the role of "useful knowledge," institutions, and a culture that rewarded tinkering. Mokyr is the indispensable historian of *why* technological progress became self-perpetuating.
- David S. Landes, *The Unbound Prometheus* (1969). **[canonical]** The classic narrative technological history of Western European industrialization.
- **E. P. Thompson, *The Making of the English Working Class* (1963)** and *"Time, Work-Discipline, and Industrial Capitalism"* (Past & Present, 1967). **[canonical]** The view from below. The "moral economy," machine-breaking (the Luddites) as rational politics rather than blind reaction, and — in the 1967 essay — the astonishing argument that the clock and the factory *remade the human experience of time itself*. A paradigm case of a technology's second-order effect on consciousness.
- David Ricardo, *On the Principles of Political Economy and Taxation* (1817), Ch. 31 **"On Machinery."** **[canonical/primary]** Ricardo's famous reversal — conceding that machinery could harm workers — is the origin of the entire economic debate. Worth reading in the original; it is short.
- **Daron Acemoglu & Simon Johnson, *"Learning From Ricardo and Thompson: Machinery and Labor in the Early Industrial Revolution and in the Age of Artificial Intelligence"* (Annual Review of Economics, 2024).** **[survey]** The direct bridge: leading economists explicitly reading the early-industrial machinery debates *as a guide to AI*. Start here if you want the single best historically-grounded framing of the current question.

### Module B — The Second Industrial Revolution and Electrification
*The exemplary "reorganization lag" episode* (see Part I.2). Beyond David and Hughes:

- **Vaclav Smil, *Creating the Twentieth Century: Technical Innovations of 1867–1914 and Their Lasting Impact* (2005).** **[canonical]** Smil's "Age of Synergy": the dense cluster of foundational innovations (electricity, internal combustion, synthetic chemistry, telecommunications) that still underpins modern civilization. The most materially-grounded account of how a generation of inventions set the trajectory for a century.
- Robert J. Gordon, *The Rise and Fall of American Growth* (2016). **[canonical/contested]** The major *techno-pessimist* counterweight to all AI optimism. Gordon argues the 1870–1970 "special century" of transformative inventions (electricity, sanitation, the internal combustion engine) was a one-time event, and that IT — and by extension AI — is comparatively minor in its effect on living standards. You must engage this book to take the optimistic case seriously; the disagreement with Brynjolfsson is the central macro fault line.

### Module C — Railroads, Telegraph, and the Managerial Revolution
*The mechanics:* faster transport and instantaneous communication; *the second-order effect:* the invention of the modern corporation and the professional manager. A clean material→organizational cascade.

- **Alfred D. Chandler, *The Visible Hand: The Managerial Revolution in American Business* (1977).** **[canonical]** How railroad and telegraph throughput created coordination problems that markets ("the invisible hand") could not solve, calling forth managerial hierarchies ("the visible hand"). A foundational argument that infrastructure reshapes the *structure of the firm itself*.
- **James Beniger, *The Control Revolution: Technological and Economic Origins of the Information Society* (1986).** **[canonical]** Underread and excellent. Industrial-era throughput produced a "crisis of control" that was resolved by a wave of information-processing innovations (bureaucracy, telegraphy, accounting, eventually computing). Reframes the entire information age as a *continuous* response to industrial throughput — a long-run materialist account of why we compute at all.
- JoAnne Yates, *Control Through Communication: The Rise of System in American Management* (1989). **[canonical]** The granular history of the memo, the file, and internal communication as control technology.

### Module D — The Computer / IT Revolution and the Productivity Paradox
The most direct precedent for the AI productivity debate.

- Paul David (1990, above) is the framing; the empirical core is the firm-level intangibles literature:
- Erik Brynjolfsson & Lorin Hitt, *"Beyond Computation: Information Technology, Organizational Transformation and Business Performance"* (JEP, 2000) and Timothy Bresnahan, Brynjolfsson & Hitt, *"Information Technology, Workplace Organization, and the Demand for Skilled Labor"* (QJE, 2002). **[empirical]** IT pays off only in combination with organizational redesign and skill upgrading — the complementarities are the whole story.
- Robert Solow's 1987 quip ("You can see the computer age everywhere but in the productivity statistics") is the origin of the term; worth knowing as the provocation the field has been answering ever since.

### Module E — Containerization (the model case for your thesis)
*The mechanics:* a standardized steel box and intermodal handling — almost trivially simple. *The second-order effect:* a collapse in freight costs that helped make globalized, geographically-dispersed production possible, reshaping labor markets, port cities, and geopolitics.

- **Marc Levinson, *The Box: How the Shipping Container Made the World Smaller and the World Economy Bigger* (2006; 2nd ed. 2016).** **[canonical]** The single best case study of a "boring" innovation whose downstream effects vastly exceeded the device. Note especially the *resistance, standardization battles, and labor displacement* (the destruction of the longshoring trades) — the politics are integral, not incidental. If you read one thing on "second-order effects dwarfing the innovation," read this.
- Marc Levinson, *An Extraordinary Time* (2016) is a useful companion on the end of the postwar boom and the limits of attributing growth to technology.

### Module F — The Printing Press
*The longest shadow:* a device for reproducing text, whose second-order effects arguably included the Reformation, the Scientific Revolution, and the standardization of knowledge.

- Elizabeth Eisenstein, *The Printing Press as an Agent of Change* (1979). **[canonical/contested]** The maximal claim for print's transformative "logic" (fixity, dissemination, standardization).
- **Adrian Johns, *The Nature of the Book* (1998).** **[canonical]** The essential counterpoint: print's effects were *not* intrinsic to the technology but were achieved through enormous social labor (trust, credit, piracy-policing). The Eisenstein–Johns debate is the deepest available case study in *how much* to attribute to a technology versus its social construction — directly transferable to arguments about what AI will "inevitably" do.

---

## Part III — Material Analysis: Energy, Commodities, and the Physical Substrate

You asked specifically for material analysis. This is the tradition that takes the *physical* properties of a technology — its energy throughput, its supply chain, the materiality of its inputs — as the explanatory variable. It is also where the most arresting "mechanics of second-order political effects" arguments live.

### Energy and the long material view
- **Vaclav Smil, *Energy and Civilization: A History* (2017).** **[canonical]** The grand synthesis: human history as a sequence of energy regimes (somatic → biomass → coal → hydrocarbons → electricity), each setting hard limits on what societies can do. Smil is the indispensable author for thinking materially about technology; rigorous, quantitative, allergic to hype.
- Lewis Mumford, *Technics and Civilization* (1934). **[canonical]** The deep-time periodization (eotechnic / paleotechnic / neotechnic phases keyed to power and materials) and the famous argument that "the clock, not the steam-engine, is the key-machine of the modern industrial age." Dated in places, but foundational and still generative.
- E. A. Wrigley, *Energy and the English Industrial Revolution* (2010). **[canonical/empirical]** The transition from an **organic economy** (bounded by land, sun, and muscle) to a **mineral (coal) economy** that broke the Malthusian ceiling. The cleanest statement of energy as the binding constraint that industrialization relaxed.

### Commodities and political form (the standout material-politics arguments)
- **Timothy Mitchell, *Carbon Democracy: Political Power in the Age of Oil* (2011).** **[canonical/contested]** *The* book for your stated interest. Mitchell argues that the **material properties of coal** — concentrated, moved along fixed rail/canal networks, dug by densely-organized workers who could choke the whole system by striking — gave labor unprecedented leverage and were a material precondition for mass democracy. **Oil** — flowing through dispersed pipelines, capital-intensive, requiring far fewer and less-strategically-placed workers — structurally weakened that leverage and was more compatible with less democratic politics. A model of reasoning from a substance's physical form to its political consequences. Engage the critics (it is a bold thesis), but engage it.
- **Sven Beckert, *Empire of Cotton: A Global History* (2014).** **[canonical]** "War capitalism": industrialization rested on a substrate of slavery, land expropriation, and state violence, organized around a single commodity. The material-and-geopolitical account of how the first industrial sector was actually built. Pair with the debate around Edward Baptist's *The Half Has Never Been Told* (2014) on slavery and capitalist development.
- Daniel Yergin, *The Prize: The Epic Quest for Oil, Money, and Power* (1991). **[survey]** The narrative history of oil and geopolitics; less analytically sharp than Mitchell but encyclopedic and useful as reference.

### The material substrate of AI today
This is where the historical material lens pays off directly — AI is not "immaterial." Its substrate is semiconductors, energy, and data-center capacity, and those are becoming the binding constraints and the geopolitical chokepoints.

- **Chris Miller, *Chip War: The Fight for the World's Most Critical Technology* (2022).** **[canonical]** Written by an economic historian; the essential book on the semiconductor supply chain as the material foundation of computing power and strategic advantage. The dependence of advanced AI on a handful of firms (TSMC for fabrication, ASML for EUV lithography) is the single most consequential material fact about the technology, and Miller is the place to understand it. As of 2026 the export-control / supply-chain dynamics he describes have intensified into open economic-security policy.
- Girish Sastry, Lennart Heim, Haydn Belfield et al., *"Computing Power and the Governance of AI"* (2024). **[framework/discourse-artifact]** Argues that compute is **detectable, excludable, and quantifiable**, and therefore uniquely governable — the closest thing to a serious materialist analysis *within* AI-policy circles (note the economist Diane Coyle among the authors). Read alongside its critics (e.g., Sara Hooker, *"On the Limitations of Compute Thresholds as a Governance Strategy,"* 2024) for the live debate. This is more policy-analytic than academic, but it is rigorous and directly on your theme of physical substrate → strategic consequence.
- *The energy question* — data-center electricity demand, water, and grid constraints — is becoming central but is, as of early 2026, mostly covered in reports and journalism rather than settled scholarship; Smil's framework is the right lens to read those through.

---

## Part IV — Geopolitics, War, and Empire: Technology and the Distribution of Power

Your second explicit interest. This tradition asks how technologies redistribute power *between* states and civilizations, and how the mechanics of a given technology translate into strategic and imperial outcomes.

- **William H. McNeill, *The Pursuit of Power: Technology, Armed Force, and Society since A.D. 1000* (1982).** **[canonical]** The master work. The co-evolution of military technology, organization, and markets — including the "industrialization of war" and the tension between **command and market** mobilization of resources. The indispensable starting point for technology-and-power over the long run.
- **Daniel R. Headrick, *The Tools of Empire: Technology and European Imperialism in the Nineteenth Century* (1981);** *The Tentacles of Progress* (1988); *Power over Peoples* (2010). **[canonical]** Precisely your kind of analysis: the *mechanics* of how specific, individually-modest technologies enabled the conquest and administration of empire — the shallow-draft steamboat (river penetration), quinine prophylaxis (surviving the African interior), the breech-loading rifle, and above all the **submarine telegraph** (real-time imperial command). A masterclass in tracing wide geopolitical effects from narrow technical capabilities.
- **Kenneth Pomeranz, *The Great Divergence: China, Europe, and the Making of the Modern World Economy* (2000).** **[canonical/contested]** The central work of the "California School." Why did Europe (specifically Britain) and not the equally-advanced Yangzi Delta industrialize? Pomeranz's materialist answer: the geographic accident of **conveniently-located coal** plus the **"ghost acres" of New World colonies**, not superior European institutions or culture. The most important debate in global economic history, with obvious stakes for thinking about which regions an AI transition advantages. Read with Allen (Part II.A) and the critics (e.g., Parthasarathi, *Why Europe Grew Rich and Asia Did Not*, 2011).
- **Giovanni Arrighi, *The Long Twentieth Century: Money, Power, and the Origins of Our Times* (1994).** **[contested]** The world-systems account of hegemonic transitions (Genoese → Dutch → British → American "systemic cycles of accumulation"), with finance as the "autumn" of each hegemony. Heterodox and schematic, but the most ambitious framework for thinking about technology, finance, and the *succession of dominant powers* — relevant if your interest in AI geopolitics extends to US–China hegemonic competition.
- Carlota Perez (Part I.6) doubles as geopolitics: techno-economic paradigms are also accounts of which nations rise on each surge.
- *Contemporary:* Miller's *Chip War* (Part III) is the current geopolitics-of-technology text. For the strategic-studies framing of AI as a domain of great-power competition, treat the genre (e.g., national-security commission reports, "AI arms race" essays) as **[discourse-artifact]** — useful as primary sources on how states are *talking themselves into* particular policies, and best read critically against the determinism correctives in Part I.7.

---

## Part V — Political Economy: Who Captures the Gains?

The hinge between the historical and contemporary literatures, and the place where the "will AI help workers?" question is actually adjudicated. The unifying insight: *the distribution of a technology's gains is not determined by the technology; it is determined by institutions, bargaining power, and the direction in which the technology is pushed.*

- **Daron Acemoglu & Simon Johnson, *Power and Progress: Our Thousand-Year Struggle Over Technology and Prosperity* (2023).** **[survey/contested]** The flagship recent statement. Sweeping historical argument that broadly-shared prosperity from technology is the *exception*, achieved only when countervailing power (unions, democratic states, reform movements) forces it and when innovation is directed toward augmenting rather than replacing workers. Programmatic and occasionally tendentious, but the most direct engagement with your question by leading economists. (Acemoglu shared the 2024 Nobel, largely for the institutions work underpinning this view.)
- **Karl Polanyi, *The Great Transformation* (1944).** **[canonical]** The deep theory of the backlash. The **"double movement"**: the expansion of self-regulating markets provokes a protective counter-movement from society. Land, labor, and money as **"fictitious commodities"** that resist full marketization. The framework for understanding why technological disruption reliably generates political reaction — and why AI's labor effects will be mediated by politics, not just markets.
- **Claudia Goldin & Lawrence Katz, *The Race Between Education and Technology* (2008).** **[canonical/empirical]** The definitive account of 20th-century US wage structure as a *race* between skill-biased technological demand and the supply of education. Explains both the mid-century "great compression" and the late-century divergence. The empirical backbone of the inequality side of the automation debate. (Jan Tinbergen originated the "race" metaphor in the 1970s; Katz & Margo, *"Technical Change and the Relative Demand for Skilled Labor: The U.S. in Historical Perspective,"* 2014, extends it back to the 19th century.)
- **Carl Benedikt Frey, *The Technology Trap: Capital, Labor, and Power in the Age of Automation* (2019).** **[survey]** The best single bridge between the history and the present. Distinguishes **worker-enabling** from **worker-replacing** technologies, argues the Luddites were economically rational, and warns of a "technology trap": if the losers from automation are not compensated, political backlash can stall the technology itself. Historically literate, directly applied to AI.
- Erik Brynjolfsson, *"The Turing Trap: The Promise & Peril of Human-Like Artificial Intelligence"* (Daedalus, 2022). **[framework]** Argues the field's fixation on *imitating* humans (automation) over *augmenting* them concentrates wealth and power, and that the augmentation path is both possible and better. The conceptual complement to Acemoglu–Restrepo's "direction of technology" argument.
- Daniel Susskind, *A World Without Work: Technology, Automation, and How We Should Respond* (2020). **[survey/discourse-artifact]** A serious, readable book-length case for the "this time may be different for labor" position and the policy responses (e.g., conditional basic income). More academic than the manifesto genre; a fair statement of the pessimistic-for-labor view.

---

## Part VI — The Contemporary AI Debate Proper

The current economics-of-AI literature, with the genre distinction you asked for kept sharp. The state of play splits into (a) *exposure/empirics*, (b) *field experiments*, (c) *macro/growth*, and (d) the *"is this time different?"* meta-question.

### (a) Exposure and labor-market empirics
- Daron Acemoglu & Pascual Restrepo, *"Robots and Jobs: Evidence from US Labor Markets"* (JPE, 2020). **[empirical]** The benchmark causal estimate for *industrial robots* (one robot per thousand workers lowers employment-to-population and wages). Note the explicit caveat that robots (tangible, rivalrous) may differ fundamentally from AI (intangible, non-rivalrous) — a warning against false analogy.
- Michael Webb, *"The Impact of Artificial Intelligence on the Labor Market"* (2019, working paper). **[empirical]** Ingenious method: overlap *patent text* with task descriptions to measure exposure. Finds AI (unlike software or robots) targets *higher*-skill tasks — the empirical seed of the "AI hits the professions" thesis.
- Edward Felten, Manav Raj & Robert Seamans, AI Occupational Exposure work (2018–2023). **[empirical]** Linking AI capabilities to occupational task profiles.
- Tyna Eloundou, Sam Manning, Pamela Mishkin & Daniel Rock, *"GPTs are GPTs: Labor Market Impact Potential of LLMs"* (Science, 2024). **[empirical]** The widely-cited LLM-exposure study: a large share of the workforce has a meaningful fraction of tasks exposed to LLMs, skewed toward higher-wage work. Read as an *exposure* (not displacement) measure — the distinction matters and is often elided.

### (b) Field and lab experiments on generative AI
The most rigorous *causal* evidence we currently have, though external validity is limited.
- Erik Brynjolfsson, Danielle Li & Lindsey Raymond, *"Generative AI at Work"* (QJE, 2025). **[empirical]** The strongest real-workplace study: ~14% average productivity gain among 5,000+ customer-support agents, concentrated among *novice and low-skill* workers (a 30%+ gain for them, near-zero for the already-expert). Suggests AI can *compress* the skill distribution by diffusing tacit expertise.
- Shakked Noy & Whitney Zhang, *"Experimental Evidence on the Productivity Effects of Generative AI"* (Science, 2023). **[empirical]** Writing tasks: faster, higher quality, and *less* inequality between workers.
- Fabrizio Dell'Acqua et al., *"Navigating the Jagged Technological Frontier"* (2023, working paper). **[empirical]** The crucial corrective: a large BCG experiment showing gains on tasks *inside* the model's frontier but *degraded* performance on tasks just outside it, where consultants over-trusted the tool. The "jagged frontier" is the most important concept for realistic expectations.
- Sida Peng et al. on GitHub Copilot (2023). **[empirical]** Coding tasks completed roughly twice as fast.
- *Read these as a set.* The consistent finding — gains concentrated among the less-skilled, plus a jagged and unreliable frontier — is more interesting and more policy-relevant than any single headline number.

### (c) Macro and growth: the contested range
The spread of credible expert views here is enormous, which is itself the key fact.
- **Daron Acemoglu, *"The Simple Macroeconomics of AI"* (Economic Policy, 2025; NBER WP 2024).** **[empirical/contested]** The deflationary anchor: a back-of-envelope task-based estimate that AI raises total factor productivity by roughly half a percentage point *in total* over a decade (~0.05%/yr) — orders of magnitude below the hype. Whatever you conclude, this is the disciplined low-end benchmark.
- Philippe Aghion, Benjamin Jones & Charles Jones, *"Artificial Intelligence and Economic Growth"* (in *The Economics of AI*, 2019). **[framework]** AI in formal growth models. Key insight via **Baumol's cost disease**: growth ends up *bottlenecked by whatever tasks are hardest to improve*, so automating most tasks may not yield explosive growth — but full automation could, in principle, produce a growth "singularity." The math of both optimism and its limits.
- Charles I. Jones, recent work on AI and growth from a **semi-endogenous** perspective (2023–). **[framework]** Emphasizes that ideas-driven growth depends on inputs (effectively, researchers); if AI dramatically expands "effective researchers," growth could accelerate — but population/ideas constraints discipline the most explosive claims.
- Anton Korinek & Donghyun Suh, *"Scenarios for the Transition to AGI"* (NBER WP 32255, 2024), and Philip Trammell & Anton Korinek, *"Economic Growth under Transformative AI"* (Annual Review of Economics, 2023). **[framework/survey]** The most careful mapping of the *full scenario space* for output, wages, and the labor share if AI becomes truly transformative — including the unsettling result that wages can rise and then *collapse* if automation of tasks outruns the creation of new ones. Trammell–Korinek is the best literature review of the transformative-growth question.
- **Ajay Agrawal, Erik Brynjolfsson & Anton Korinek (eds.), *The Economics of Transformative AI* (University of Chicago Press, 2025).** **[survey]** The current canonical academic volume — the NBER community's collective treatment of competition, organization, labor, distribution, and existential considerations. The best single starting point for the research frontier; Restrepo's chapter *"We Won't Be Missed: Work and Growth in the AGI World"* is a notable contribution.
- Ajay Agrawal, Joshua Gans & Avi Goldfarb, *Prediction Machines* (2018) and *Power and Prediction* (2022). **[framework]** Reframes modern AI as a drop in the **cost of prediction**, then asks which decisions and tasks that re-prices. *Power and Prediction*'s argument that the big gains require *system-level redesign* (not point solutions) is a direct, contemporary restatement of the David/dynamo reorganization-lag thesis — squarely on your theme.

### (d) "Is this time different?" — the meta-question
- **Joel Mokyr, Chris Vickers & Nicolas Ziebarth, *"The History of Technological Anxiety and the Future of Economic Growth: Is This Time Different?"* (JEP, 2015).** **[survey]** The essential historiographical treatment. Surveys two centuries of recurrent automation panic, takes the "this time is different" possibility seriously rather than dismissing it, and is admirably balanced. The best single article on the meta-question.
- **David Autor, *"Why Are There Still So Many Jobs? The History and Future of Workplace Automation"* (JEP, 2015).** **[survey]** Why automation has historically *complemented* rather than replaced labor in aggregate, the role of **Polanyi's paradox** (we can't fully codify tacit knowledge, which bounds automation), and why complementarity and the O-ring structure of production matter. Pairs naturally with Mokyr et al.
- **David Autor, *"Applying AI to Rebuild Middle-Class Jobs"* (NBER WP 32140, 2024).** **[framework]** The optimistic-complementarity thesis stated for AI specifically: because AI can fuse rules-and-information with experiential judgment, it could *extend expert decision-making to a broader set of workers* (some medical, legal, coding, teaching tasks), potentially *reversing* the polarization that computerization caused. Explicitly "an argument about what is possible, not a forecast" — the most intellectually serious optimistic case, from a longtime automation skeptic.
- Robert Gordon (2016, Part II.B) is the standing pessimistic answer; the **Gordon vs. Brynjolfsson** disagreement is the macro debate in miniature.

### A note on the discourse-artifact genre
You flagged skepticism of the white-paper / manifesto style, and the distinction is worth keeping explicit. Pieces like Dario Amodei's *"Machines of Loving Grace"* (2024) and Sam Altman's *"The Gentle Singularity"* (2025) are **[discourse-artifact]**: influential, worth reading as *primary sources* of how the labs frame the stakes, but they are advocacy, not analysis, and should not be weighted as evidence. The rigorous synthesis to set against them is the **International AI Safety Report** (chaired by Yoshua Bengio; 2025, updated 2026), a large expert-consensus document that is the closest thing to an IPCC-style assessment for AI capabilities and risks — methodologically careful and a good antidote to both hype and dismissal.

---

## Reading Pathways

**If you read five things** (the spine):
1. Paul David, *"The Dynamo and the Computer"* (1990) — the mechanism of second-order/lagged effects.
2. Marc Levinson, *The Box* (2006) — the model case of a narrow innovation with vast downstream consequences.
3. Timothy Mitchell, *Carbon Democracy* (2011) — material properties → political form, done rigorously.
4. Acemoglu & Restrepo, *"Automation and New Tasks"* (2019) — the displacement/reinstatement engine driving the labor debate.
5. Mokyr, Vickers & Ziebarth, *"Is This Time Different?"* (2015) — the meta-question, balanced.

**The Materialist Track** (your primary interest): Smil, *Energy and Civilization* → Wrigley, *Energy and the English Industrial Revolution* → Allen, *British Industrial Revolution in Global Perspective* → Mitchell, *Carbon Democracy* → Beckert, *Empire of Cotton* → Miller, *Chip War* → Sastry et al., *Computing Power and the Governance of AI*.

**The Geopolitics-of-Power Track**: McNeill, *The Pursuit of Power* → Headrick, *The Tools of Empire* → Pomeranz, *The Great Divergence* → Arrighi, *The Long Twentieth Century* → Perez, *Technological Revolutions and Financial Capital* → Miller, *Chip War*.

**The Second-Order-Effects / Mechanism Track**: Bresnahan & Trajtenberg, *"Engines of Growth?"* → David, *"The Dynamo and the Computer"* → Hughes, *Networks of Power* → Chandler, *The Visible Hand* → Beniger, *The Control Revolution* → Levinson, *The Box* → Agrawal/Gans/Goldfarb, *Power and Prediction*.

**The Labor-Economics Track** (contemporary core): Autor/Levy/Murnane (2003) → Acemoglu & Restrepo (2018, 2019, 2022) → Goldin & Katz, *The Race Between Education and Technology* → the generative-AI experiments (Brynjolfsson-Li-Raymond; Noy-Zhang; Dell'Acqua et al.) → Acemoglu, *"Simple Macroeconomics of AI"* → Autor, *"Rebuild Middle-Class Jobs"* → Korinek & Suh, *"Scenarios for the Transition to AGI."*

**The Political-Economy / Distribution Track**: Polanyi, *The Great Transformation* → Thompson, *The Making of the English Working Class* → Frey, *The Technology Trap* → Acemoglu & Johnson, *Power and Progress* → Brynjolfsson, *"The Turing Trap."*

---

## Where the live debate happens
Journals and venues worth following for the current frontier: *Journal of Economic Perspectives* (the best accessible surveys), *Econometrica* / *AER* / *QJE* / *JPE* (the empirical core), *Annual Review of Economics* (the surveys), the *NBER* working-paper series and its "Economics of AI" / "Economics of Transformative AI" project, and — for the history-of-technology and STS side — *Technology and Culture* and *Social Studies of Science*. Vaclav Smil's books function as a standing materialist corrective to whatever the discourse is currently overheating about.

---

*A closing methodological note, in the spirit of your framing: the deepest lesson of this literature is that the consequential question is almost never "what can the technology do?" but "what reorganization does it induce, who is positioned to direct that reorganization, and who bears its costs?" The dynamo's payoff waited on the redesigned factory; the container's payoff waited on rebuilt ports and broken unions; coal's politics flowed from how it was dug and moved. The interesting questions about AI are, on this reading, not really about model capabilities at all — they are about the complementary systems, institutions, and power arrangements that will determine whether a genuine but narrow set of capabilities becomes a footnote or an epoch.*
