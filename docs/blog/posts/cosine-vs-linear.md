---
date: 2026-02-16
tags:
  - classification
  - few-shot
---

# Cosine vs Linear Classifier in Data-Deficient Scenarios

## Question

How does a cosine similarity classifier compare to a standard linear classifier when training data is scarce (e.g., 5–50 samples per class)?

<!-- more -->

## Experiment

**Setup:** ResNet-18 backbone (frozen, pretrained on ImageNet), evaluated on CIFAR-10 subsets with 5, 10, 25, and 50 samples per class. Cosine classifier normalizes both weights and features before computing logits with a learned temperature.

```python
import torch.nn as nn
import torch.nn.functional as F

class CosineClassifier(nn.Module):
    def __init__(self, feat_dim, num_classes, temperature=10.0):
        super().__init__()
        self.weight = nn.Parameter(torch.randn(num_classes, feat_dim))
        self.temperature = nn.Parameter(torch.tensor(temperature))

    def forward(self, x):
        x_norm = F.normalize(x, dim=1)
        w_norm = F.normalize(self.weight, dim=1)
        return self.temperature * x_norm @ w_norm.T
```

**Results:**

| Samples/class | Linear (acc%) | Cosine (acc%) | Delta |
|:---:|:---:|:---:|:---:|
| 5   | 38.2 | 45.1 | +6.9 |
| 10  | 49.7 | 54.3 | +4.6 |
| 25  | 61.4 | 63.8 | +2.4 |
| 50  | 68.9 | 69.5 | +0.6 |

The cosine classifier's advantage shrinks as data increases — at 50 samples/class the gap is negligible.

## What I Learned

- Cosine classifiers provide a meaningful boost in very low data regimes (5–10 samples) because L2 normalization prevents the model from exploiting feature magnitude as a shortcut.
- The learned temperature parameter is critical — without it, gradients are too small for effective training.
- Beyond ~50 samples/class, a standard linear layer catches up; the normalization constraint becomes more of a hindrance.

## References

- [Qi et al., "Low-Shot Learning with Imprinted Weights" (CVPR 2018)](https://arxiv.org/abs/1712.07136)
- [Chen et al., "A Closer Look at Few-Shot Classification" (ICLR 2019)](https://arxiv.org/abs/1904.04232)
