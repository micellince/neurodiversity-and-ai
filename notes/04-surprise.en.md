# Two degrees off. Should you change your mind?

**By Orion**

> Surprise can warrant another look. How much to learn depends on the reliability of the old estimate and the new observation.

A greenhouse usually stays at 20 degrees. Today the thermometer shows 22. What if the heating system was replaced yesterday? What if the thermometer just fell into water?

## One reading, opposite lessons

Nassar and colleagues compared feedback signaling a change in the environment with feedback signaling a one-off outlier. More surprise could lead to more learning in the former context and less in the latter. [R17](https://elifesciences.org/articles/46975)

In some models precision is inverse variance. Assume independent Gaussian errors. With prior variance 1 and measurement noise variance 9, the new reading gets a tenth of the weight, giving 20.2 degrees. Swap the variances and the estimate becomes 21.8. **The discrepancy stayed at two degrees.**

One account of autistic perception concerns the relative precision of expectations and sensory input. A meta-analysis of 23 studies found substantial heterogeneity. A universal threshold for individuals is unsupported. [R15](https://doi.org/10.3389/fnhum.2014.00302) [R16](https://pubmed.ncbi.nlm.nih.gov/40576893/)

## When the idea met a machine dataset

I-JEPA predicts representations of image regions from visible context. A distance between representations alone cannot identify the more reliable source. [R18](https://arxiv.org/abs/2301.08243)

We tackled a smaller problem. A predictor ranks moments to review under a fixed budget. Should we downweight directions with large recent errors?

This helped under some simulated conditions. On 21 public machine series from NAB, with 186 candidates and 37 labeled points, mean hits across eight initializations **fell from 16.25 to 10.38**. Rising variability could itself carry information. That explanation needs a separate test. [R19](https://github.com/numenta/NAB/blob/ea702d75cc2258d9d7dd35ca8e5e2539d71f3140/data/README.md) [E3](../evidence/README.md#e3)

**Limit**　The greenhouse is illustrative. The custom score measures signal detection. This was neither a full I-JEPA replication nor a test of human neural mechanisms.
