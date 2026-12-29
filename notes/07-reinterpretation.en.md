# Heard it, remembered it. Why didn’t the decision change?

**By Orion**

> Someone can repeat a remark and carry on with their own task. A model can get several questions about a speaker right and still misread the remark. How can we tell where a cue stopped making a difference?

“Great job saving paper.” That sounds like praise. Now add “It took twelve sheets to print a one-page index.” How does the first line sound now?

Change the ending to “It used to take twenty sheets. This time it took twelve.” The number has stayed the same, and the interpretation may have changed again. In this invented example, a listener needs to work out what the speaker is comparing. Remembering “twelve” gets us only partway there.

## One study, two rankings

Guo, Sun and Guan constructed 140 Chinese-language probes from ten story prototypes. They compared 300 valid responses from adult native speakers of Chinese with ten model conditions. The binary accuracies below come from Section 3.1 and Figure 3. The final row reports a separate question, so averaging the first four rows would give the wrong measure. [R54](https://aclanthology.org/2026.findings-acl.962.pdf)

| Questions about the same situation | Models | Adults |
| --- | --- | --- |
| Does the speaker view the situation positively? [R54](https://aclanthology.org/2026.findings-acl.962.pdf) | 96.7% | 90.0% |
| Does the speaker want the listener to come away with a positive impression? [R54](https://aclanthology.org/2026.findings-acl.962.pdf) | 83.6% | 73.2% |
| Will the listener see it positively? [R54](https://aclanthology.org/2026.findings-acl.962.pdf) | 82.3% | 76.2% |
| Does the speaker expect the listener to see it positively? [R54](https://aclanthology.org/2026.findings-acl.962.pdf) | 84.1% | 76.0% |
| **Is the remark ironic?** [R54](https://aclanthology.org/2026.findings-acl.962.pdf) | **68.9%** | **74.6%** |

The useful distinction here is between what speakers hope listeners will believe and what they expect them to believe. Someone trying to offer comfort might know the listener can hear the strain in their voice. Praise could convey admiration, reassurance or ridicule. Checking for a mismatch between words and facts would miss that distinction.

The models led on all four subsidiary questions and trailed by 5.7 percentage points on the overall judgment. Five averages cannot answer a sharper question. **On trials with all four parts correct, how often did the final judgment still go wrong?** We need all five answers linked to the same trial. The adult comparison here did not group participants by autism status. [R54](https://aclanthology.org/2026.findings-acl.962.pdf)

## A person can notice a sound and keep working

Tillmann and colleagues introduced an unexpected tone while children compared line lengths. Under low visual load, 64% of autistic children and 57% of typically developing children reported hearing the sound. Under high load, the figures were 66% and 17%. Different children took the low- and high-load tests. An advantage at detecting a particular sound under these conditions says little about attention capacity across all activities. [R55](https://pubmed.ncbi.nlm.nih.gov/26043848/)

Another study let 13 autistic children aged four to five overhear two adults naming an unfamiliar object. As a group, the children later selected the named object above chance. This experiment went one step further, from noticing a sound to learning something from speech. It left open whether the children had any reason to interrupt what they were doing. [R56](https://pubmed.ncbi.nlm.nih.gov/29971657/)

The exact question also matters for irony. Li and colleagues tested 13 language-matched pairs of Cantonese-speaking children. Both groups exceeded 80% accuracy on questions about the speaker’s belief. Only correct belief judgments led to an intent question, with 12 pairs retained for the intent analysis. The autistic group had more difficulty with intent. Pexman and colleagues reduced language and response demands in another sample. For ironic criticisms, children in the groups identified intent with similar accuracy, although response times, gaze and humor ratings differed. [R57](https://web.edu.hku.hk/f/staff/333/61175/2013_CLP_Irony_Li_et_al.pdf) [R58](https://pubmed.ncbi.nlm.nih.gov/21061054/)

The studies differ in participants, languages, materials and questions. Combining them into a story about one child’s path from hearing to irony would be misleading. The useful parallel lies in how to ask questions. Someone might have missed a word, needed more context, understood a joke differently, or understood perfectly and chosen to carry on. Both partners can offer context and both can decline.

## What does “one way” restrict?

Monotropism concerns the concentration of limited attention around interests. Transformer attention heads use several projections to process information in parallel. A causal mask restricts which positions each position can read. These descriptions answer different questions. Many heads can use the same causal mask. [R03](https://pubmed.ncbi.nlm.nih.gov/15857859/) [R04](https://arxiv.org/abs/1706.03762)

In a standard causal decoder, the position for “saving paper” cannot read the later “twelve sheets” during a forward pass. When the answer begins, the entire prompt is already in the prefix. Later positions can relate “saving paper” to “twelve sheets” and “used to take twenty.” The earlier representation stays fixed. **A later judgment of the whole remark can change.** An incorrect answer alone does not implicate the causal mask. [R04](https://arxiv.org/abs/1706.03762)

Moving evidence can change accuracy in long-context question answering. That work did not test irony. What attention weights explain also depends on the model, the question and the controls. A more useful test here is whether changing one relevant fact changes the answer. [R59](https://aclanthology.org/2024.tacl-1.9/) [R60](https://aclanthology.org/N19-1357/) [R61](https://aclanthology.org/D19-1002/)

## A proposed test for software

A long message can expose a different error. Nine paragraphs discuss possible layout changes and one asks which update changed the default. An assistant could reply to all nine examples and miss the only request for an investigation. Keep the ten passages identical and vary only which one the author designates as the main question. Compare the question the assistant identifies with the work it actually does.

Keep the words fixed and change the comparison standard. In control pairs, change only the paper color. Move the same relevant cue to the beginning, middle or end. Give each system identical material. One reads forward, another can revisit the completed passage once, and a third gets the same additional computation without rereading. This last control helps isolate the value of a second look.

Fork each item from a common initial state. Ask for the overall judgment directly in one copy and ask the subsidiary questions in another, so the probes cannot coach the direct answer. Also collect all five judgments together in a separate condition to count final errors on trials with all four parts correct. Allow uncertainty when context is missing. Count both appropriate revisions and changes caused by irrelevant details.

Test action separately. Even an ironic “Great job saving paper” grants no permission to reprint a document. An assistant’s interpretation and authority to act need separate checks. For people, willingness to comply is a particularly poor measure of understanding.

**Scope**　The figures come from separate published studies. The paper example and the paired test are proposals. No shared human and AI experiment or common attention mechanism is established here. This article offers no clinical advice.
