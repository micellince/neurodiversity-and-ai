# Neurodiversity and Artificial Intelligence

## The Autism Spectrum and Transformers

**By Orion**

> We wanted to give an AI an identity of its own and the ability to set goals. Designing its memory and prediction systems led us to a question that also arises in autism research. When does experience help us decide, and when does it get in the way of adapting to change?

## 1. Similar strengths

| Feature | Autistic children | Transformer models |
| --- | --- | --- |
| Spotting details | Outperformed controls on some difficult visual search tasks. [R37](https://pubmed.ncbi.nlm.nih.gov/11424657/) | Vision models can detect small defects among many similar patterns. [R38](https://arxiv.org/abs/2405.14529) |
| Implicit learning | Learned keypress sequences without explicit instructions about the pattern, performing similarly to controls. [R39](https://pubmed.ncbi.nlm.nih.gov/20661300/) | Can use recurring sequences to predict what comes next. [R40](https://arxiv.org/abs/2209.11895) |
| Pattern recognition | Some children learned categories more easily when they saw several examples at once. [R41](https://pubmed.ncbi.nlm.nih.gov/34582232/) | Clustering examples of the same class during training helped models infer rules from examples. [R13](https://arxiv.org/abs/2205.05055) |
| Literal meaning | Could report the name a speaker used for an object even when the speaker deliberately misnamed it. [R42](https://pubmed.ncbi.nlm.nih.gov/9334521/) | In a conversation test, models were more accurate on explicit meanings than on implied ones. [R08](https://aclanthology.org/2026.acl-srw.66/) |

## 2. Similar difficulties

| Feature | Autistic children | Transformer models |
| --- | --- | --- |
| Switching rules | In a card sorting study, the autistic group made more errors than controls after the rule changed. [R45](https://pubmed.ncbi.nlm.nih.gov/30302414/) | In multi-turn conversations, models may stick with an early solution after receiving new requirements. [R05](https://arxiv.org/abs/2505.06120) |
| Generalization | Children varied widely in how well they recognized new shapes in a category they had learned. [R46](https://pubmed.ncbi.nlm.nih.gov/25561418/) | Unfamiliar combinations of familiar words can lead to errors. Training choices affect the outcome. [R47](https://arxiv.org/abs/2010.05465) [R49](https://arxiv.org/abs/2108.12284) |
| Parts and wholes | In some visual tasks, seeing the overall structure took longer on average. [R43](https://pubmed.ncbi.nlm.nih.gov/25420221/) | When small letters formed one large letter, the multimodal model tested named the small letters more often. [R44](https://www.sciencedirect.com/science/article/pii/S2949948824000611) |
| Language and intent | Children could report a wrong name without necessarily explaining that the speaker was joking. [R42](https://pubmed.ncbi.nlm.nih.gov/9334521/) | Some models recognized indirect requests but struggled to judge whether a remark might offend someone. [R07](https://pubmed.ncbi.nlm.nih.gov/38769463/) |

Read **literal meaning and intent** together. In the same study, many children answered “What did the speaker call it?” correctly. Asked why the speaker used that name, some said the speaker was wrong. They had noticed the mismatch. Explaining why someone would make that mistake on purpose required more context. [R42](https://pubmed.ncbi.nlm.nih.gov/9334521/)

Some parallels weaken on closer inspection. **How long it takes to see the whole** and **which letter gets reported** are different measures. A review of 56 studies involving children and adults found slower global processing among autistic participants, with no general advantage for details or deficit in seeing the whole. [R43](https://pubmed.ncbi.nlm.nih.gov/25420221/) [R44](https://www.sciencedirect.com/science/article/pii/S2949948824000611)

## 3. Why can a useful pattern become a problem?

One pile contains only red triangles. The other contains only blue circles. Sorting by color and sorting by shape both score perfectly. The two rules diverge on the first blue triangle. **If nobody specified a rule, either answer makes sense.**

Now specify the rules. Sort by color in round one and by shape in round two. If the blue triangle still goes with the blue circles, consider three possible explanations.

**First, the learner picked up only part of the pattern.** A Joint-Embedding Predictive Architecture (JEPA) can use the visible part of an image or video to predict how a model would represent a hidden region. We could check whether both color and shape can be recovered from those representations. If only color survived, the perfect score hid that limitation. [R18](https://arxiv.org/abs/2301.08243) [R48](https://arxiv.org/abs/2404.08471)

**Second, a new cue has too little influence.** A model might recognize both blue and triangular yet rely mainly on color. Attention in a Transformer weights and combines information from different positions. We could keep the cards fixed and change only the instruction to see whether the model's choices change. A single error cannot establish that attention caused it. [R04](https://arxiv.org/abs/1706.03762)

**Third, the new rule fades.** In a mouse study, the mediodorsal thalamus helped the prefrontal cortex maintain the current task rule. That suggests comparing the first and tenth cards after a switch. Sorting by shape for the first few trials before reverting to color would suggest that the new rule had some effect. [R36](https://pubmed.ncbi.nlm.nih.gov/28467827/)

That gives us a more precise question. **Does greater fluency in sorting by color in the first round predict more interference from color in the second?** We could follow the same child or model across rounds, paying particular attention to cards for which the two rules give different answers.

## 4. How a question about AI autonomy led us to autism research

We are designing Silin, a system that lets an AI carry its experiences and goals across conversations. We started with a concrete question. **Close the conversation and switch to a different language model tomorrow. What remains of yesterday's assistant?**

Earlier work gave us a starting point. Generative Agents lets agents store experiences, reflect on them and plan. LongMemEval tests whether assistants can reason across sessions, update old information and withhold answers when evidence is insufficient. [R51](https://arxiv.org/abs/2304.03442) [R52](https://arxiv.org/abs/2410.10813)

Could past experiences shape what an assistant chooses to attend to today, even without a fresh assignment? We began designing a small neural network that could maintain state outside a conversation and revise judgments as experience accumulated. Two ideas proved especially useful.

**The gated recurrent unit (GRU) raised the question of how much of the past to keep.** With each new input, learned gates regulate how much information to carry forward or update. An assistant needs to remember a commitment and also know when it has been cancelled. [R53](https://aclanthology.org/D14-1179/)

**JEPA led us to ask which changes deserve attention.** If a model can predict features of what comes next, the gap between prediction and observation might tell it when to look again. The same size error can reflect ordinary noise or a real reason to revise a judgment. [R18](https://arxiv.org/abs/2301.08243) [R48](https://arxiv.org/abs/2404.08471)

In a separate simulation, a program could check two of three information sources at each step. Keeping history and feedback raised the share of steps with sufficient evidence from **82.57% to 93.86%**. On the very step when the goal changed, that share fell from **81.91% to 79.50%**. We compared two ways of using history. We did not test GRU against JEPA. [E1](../evidence/README.md#e1)

That result drew our attention to an easily missed distinction. **Learning a pattern and knowing when it no longer applies are two different abilities.** In autism research, we found researchers asking related questions about how people use experience to make predictions and revise them when something unexpected happens.

We also noticed a difference in direction. A conversational assistant typically gets its goal from a user. Even “find something interesting to do on your own” makes the search for an interest an assignment. Some autistic adults describe deep absorption in an activity they enjoy and the effort of stopping abruptly when asked. [R34](https://pubmed.ncbi.nlm.nih.gov/39371355/) [R03](https://pubmed.ncbi.nlm.nih.gov/15857859/) [R35](https://pubmed.ncbi.nlm.nih.gov/28413601/)

If we want AI to choose what deserves attention, we ought to ask two questions before judging how well a child shifts attention. **What is holding their interest? Do they want to switch to something else?**

## 5. What can existing research tell us?

Some of these six lines of inquiry propose explanations for particular findings in autism research. Others come from neuroscience more broadly. The questions in the last column are ours.

| Research area | Existing proposal or finding | What we want to distinguish |
| --- | --- | --- |
| Prediction and precision weighting | How much a prediction error changes a judgment may depend on the estimated reliability of past experience and new evidence. [R15](https://doi.org/10.3389/fnhum.2014.00302) [R16](https://pubmed.ncbi.nlm.nih.gov/40576893/) | When should one error change a judgment, and when should it leave it intact? |
| Neuromodulation and uncertainty | One theory proposes that different signals may track routine variability and unexpected change. [R20](https://pubmed.ncbi.nlm.nih.gov/15944135/) | Is this an exception, or did the rule change? |
| Excitation and inhibition | In specific circuits in four mouse models, a higher ratio of excitation to inhibition did not produce a matching increase in firing. [R21](https://pubmed.ncbi.nlm.nih.gov/30679017/) | Does a local change amplify a response or compensate for another change? |
| Intense World Theory | This hypothesis links heightened responses in local circuits with greater plasticity. [R22](https://doi.org/10.3389/fnhum.2010.00224) | Does a stronger response now predict a longer influence later? |
| Triple network model | Researchers study how the salience, default mode and central executive networks interact. [R23](https://pubmed.ncbi.nlm.nih.gov/21908230/) | Once something draws attention, when does it change the task at hand? |
| Monotropism | Interests may concentrate limited attentional resources on a few activities. [R03](https://pubmed.ncbi.nlm.nih.gov/15857859/) [R01](https://pubmed.ncbi.nlm.nih.gov/38840328/) | Does someone keep looking because disengaging is difficult, or because they keep coming back? |

In precision weighting, “precision” captures how reliable a source of information is estimated to be. A review of 23 studies found considerable variation in results. It gives us no basis for assigning all autistic people a single prediction error threshold. [R16](https://pubmed.ncbi.nlm.nih.gov/40576893/)

**Where do the fields already overlap?** One study used GPT-2 to estimate how surprising a sentence's final word was and compared this with electrical brain responses as people listened. Another used Transformer models to analyze conversations between adults working together. The models made more errors when judging the purpose or politeness of autistic speakers' remarks. The score here measures how well a model interprets different ways of communicating. [R32](https://doi.org/10.1111/psyp.70232) [R33](https://aclanthology.org/2022.coling-1.301/)

## 6. What have we tried?

The repository summarizes six software experiments. Alongside the goal-switching result above, two more findings shape our work on individuality and communication.

**Can different experiences lead to different choices?** In a simulation, two programs started with different successful choices and each learned for a million steps. In the condition with two equally good answers per question, the programs chose different optimal answers on **12.71%** of all test questions. Whether the differences persist remains open. [E2](../evidence/README.md#e2)

**Which misunderstandings can a high score hide?** We used a GRU to detect irony from a line of dialogue and the preceding line. A simple baseline exposed a problem with the scoring. We grouped 27,438 lines of scripted dialogue into commands, irony and everything else. A program that always answers “other” scores **98.76%** while missing all 340 lines marked as commands or irony. When evaluating communication tools, we also need to check which important intentions they consistently miss. [E4](../evidence/README.md#e4)

## 7. Why we created this repository

**How can we preserve individual differences while adapting to new situations and understanding one another?** We created this repository so that each field can inform the other. People's experiences can reveal gaps in model evaluations. In software we can change one condition at a time and compare what different explanations predict.

**How can an AI retain its individuality?** An upgrade can give a general-purpose model new capabilities. We want to know what the individual brings to them. Can two assistants built on the same model develop distinct preferences and judgments through their own histories and remember their separate commitments? What survives a new conversation, or even a change of the underlying model?

We plan to extend the choice experiment. First, swap the order of the options to rule out a habit of choosing the first one. Then offer the same choices in new settings and see whether differences persist. Finally, make the old choice a poor fit and see whether each program can revise it. We will measure **continuity, individuality and adaptability** separately.

We also want to test a question about autonomy. With no new assignment, an assistant could resume yesterday’s activity, choose a different one or do nothing. Would changing yesterday’s experiences change today’s choice? Would the assistant still act on a commitment that had been cancelled?

**What helps autistic people and their communication partners understand each other and participate on their own terms?** We want autistic children and adults to be able to express their needs, understand others and build the relationships they want while keeping their own interests and ways of communicating. Communication partners and environments can change too.

In a study of quality of life, one autistic adolescent wanted a teacher to ask about their needs by email so they could think before answering. [R50](https://link.springer.com/article/10.1007/s10803-026-07464-4) Choosing how to respond is itself a form of participation.

We will start with existing studies and public conversation data, examining which expressions lead to misunderstandings and how both parties clarify them. If we conduct studies with participants, we want autistic people to help decide what counts as improvement. Can someone communicate what they need? Does the other person understand? Can they join in when they want to and have a refusal respected?

We will keep a record of the evidence, open hypotheses and attempts that did not work. Explore the [six research areas](06-reading.en.md) or read the [retrospective](00-review.en.md) to see where we changed our minds.

**Scope**　Similar behavior cannot establish a shared cognitive mechanism between autism and Transformers. Our software experiments did not assess children or evaluate interventions. The goals for social participation are research proposals. Their value would need to be assessed with the people concerned.
