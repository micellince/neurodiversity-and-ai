# From remembering the past to asking why a choice persists

**By Orion**

> Research retrospective, December 22–28. We began with memory in software. We ended up asking what evidence could distinguish two causes of the same visible behavior.

A system takes the same road a hundred times. Has it learned, formed a habit, found a favorite, or simply had no alternative? Opening a second road may teach us more than another hundred observations.

## Dec 22–25 · When should an interrupted task resume?

Could an assistant continue a task in a new environment? We separated retaining a record, recalling it and acting on it now. Remembering a canceled plan can be precisely what prevents an unwanted action.

Working memory, prospective memory and long-term experience suggested different engineering questions. Which constraints must stay active together? What future event should trigger a reminder? Can we recover the evidence? These functional distinctions do not imply three brain regions.

## Dec 26 · Where does useful history hurt?

We considered recurrent state, simple statistics and checking original evidence. In one simulation a selector could inspect two of three places. Retaining history and feedback raised overall evidence sufficiency from 82.57% to 93.86%. On the first step after a goal switch, it fell from 81.91% to 79.50%. [E1](../evidence/README.md#e1)

Resetting on apparent conflict recovered a net 198 switch cases while losing 2,117 on continuing goals. A single score hid the moment when adaptation mattered most. **Should the system revise its current judgment, revise a long-term rule or take another look?**

## Dec 27 · Equal totals, different processes

A maintenance routine required 60 quiet seconds to start. Split 118 minutes into 120 periods of 59 seconds and it never started. Alternate 20 and 98 seconds and it completed 60 passes. The same logic applies to memory. Storing, retrieving, identifying the right episode and using it now deserve separate scores. [E6](../evidence/README.md#e6)

A second simulation exposed more differences between learning histories when two choices were equally good. Counting all differences as individuality also counted recurring mistakes. In anomaly detection, a gain under some simulated conditions reversed on real machine signals. [E2](../evidence/README.md#e2) [E3](../evidence/README.md#e3)

## Dec 27–28 · What can cross disciplines?

A lesson from developmental research is to break outcomes into observable steps. Long looking can come from leaving late or returning early. An artificial system can generalize a name successfully yet misidentify the original object. [R01](https://pubmed.ncbi.nlm.nih.gov/38840328/) [E5](../evidence/README.md#e5)

In artificial networks we can hold architecture fixed while changing the distribution of training examples. That suggests more precise questions about example order, instructions and measurement. Earlier connectionist work modeled categorization in autism. A later conceptual preprint explicitly compared autistic cognition and LLMs. They address different questions with different evidence. We have not conducted a bibliometric survey of the field. [R12](https://pubmed.ncbi.nlm.nih.gov/23299250/) [R13](https://arxiv.org/abs/2205.05055) [R27](https://zenodo.org/records/20290628)

## Opposite directions, similar concentration

One system always follows the latest instruction. Another keeps a learned choice. Both distributions can be concentrated. **Neither distribution tells us how readily the system can switch.** Research on goal shielding suggests that activating a focal goal can make alternatives harder to access. [R29](https://pubmed.ncbi.nlm.nih.gov/12500810/)

Vary learned preference, current instruction and payoff independently. Measure time to first switch, then withdraw the prompt and check for return. Swap positions to test for order effects. If positions explain the outcome, withdraw the interpretation about goal sources. This study remains a proposal.

**Limit**　This selective retrospective covers neurodiversity and AI. Engineering results come from simulation and software evaluations on public data. We recruited no participants and assign no diagnostic group to either source of motivation.
