# The right word, the wrong object?

**By Orion**

> Finding a boundary in speech, recognizing a category and identifying one particular object require different evidence.

Two potters nickname a lopsided blue cup “Whale.” By morning nine similar cups have joined it. Asked to fetch Whale, an apprentice brings a new cup.

The teacher marks the choice wrong. The designer is delighted that the name fits the series. The same cup earns opposite scores.

## What does learning a word involve?

One study tested how children segmented speech and mapped new labels to objects. It found no significant differences between the autistic and typically developing groups on those tasks. [R10](https://pubmed.ncbi.nlm.nih.gov/28464253/)

Another study compared 55 verbal autistic children and 50 typically developing children on sequences of syllables, letters, tones and images. The autistic group showed lower average performance on the two linguistic tasks and comparable performance on the two nonlinguistic tasks. The tasks and materials differ across papers. Neither result predicts an individual’s abilities. [R11](https://pubmed.ncbi.nlm.nih.gov/36749457/)

A tokenizer segments inputs and maps symbols to IDs. Even identical token boundaries for Whale leave open whether it names an object or a series. One wrong choice cannot localize an error to tokenization. [R28](https://huggingface.co/docs/tokenizers/main/guides/pipeline)

## What changes when the examples change?

Early connectionist work modeled differences in generalization using visual categorization. Transformer experiments later showed that changing how examples cluster in training can change in-context learning within an architecture. Document the examples and their order alongside the network. [R12](https://pubmed.ncbi.nlm.nih.gov/23299250/) [R13](https://arxiv.org/abs/2205.05055)

## Inspecting the mistakes

Ji and colleagues studied how labels negotiated by partners extend to new shapes. We used their public materials to ask how often a program pointing backwards retrieved the original object. [R14](https://arxiv.org/abs/2509.05566)

Across 3,020 trials, it proposed 458 links to past objects. It found 155 originals, confused three old objects with other old objects and treated 300 new objects as old. **Of those 300, 265 pointed into the right family.** A useful link for “find something similar” can be a dangerous answer to “return yesterday’s cup.” [E5](../evidence/README.md#e5)

**Limit**　The cups are fictional. These are program outputs. They do not measure the original participants’ errors and involve no grouping by diagnosis.
