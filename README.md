# Continuous STEM Education Feedback Assessment

Companion Python prototype for the published paper:

> Muhammetberdi Rahymow, Aýkäbe Rahymowa (2025). "An Important Model for Creating Continuous STEM Education" (*Üznüksiz STEM bilimini döretmegiň möhüm bir modeli*). In *Energetika pudagynda innowasion tehnologiýalar: ylym, bilim we önümçilik*, pp. 115–121. Ashgabat: Ylym Publishing. [in Turkmen].

## Model Summary

The paper outlines a feedback-driven automated management model (ADS) connecting theoretical study, computer simulation, and industrial practice across four stages (initial diagnostics, STEM training modules, assessment, and corrective feedback):

* Knowledge gap check: `ε_i = z - y_i` (where `z` is baseline knowledge before training and `y_i` is knowledge measured after stage `i`).
* Cumulative role-readiness score: `d_i = x_i + y_i`, compared against the minimum role threshold `p_i`.

## Running Locally

```bash
python3 assessment.py
```
