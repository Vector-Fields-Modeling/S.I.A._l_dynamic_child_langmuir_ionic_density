# Dynamic Ionic Child-Langmuir Current Density — Coupled Plasma Expansion Model

This component implements the coupled analytical modeling of the **dynamic ionic Child-Langmuir current density** $\(J_{\text{CL},\text{ionic}}(t)\)$ during the adiabatic expansion of a singly-ionized tungsten ($\text{W}^+$) plasma across an ultra-high vacuum (UHV) inter-electrode gap. It resolves the competing dynamics between effective gap contraction and capacitive potential decay.

## 📊 Visual Output

The script renders a high-resolution temporal evolution profile from $0$ to $400\ \text{ns}$:

* **Dynamic Child-Langmuir Density $\(J_{\text{CL},\text{ionic}}(t)\)$:** Tracks the space-charge-limited ionic current density from its initial baseline threshold ($J_{\text{CL}}(0) = 16,934.89\ \text{A/m}^2$, or $5.93\ \text{A}$ across $A_{\text{plasma}} = 3.5 \times 10^{-4}\ \text{m}^2$) through its nonlinear rise.
* **Dynamic Zenith & Transit Collapse:** Identifies the peak current density zenith ($J_{\text{CL}} \approx 62.78\ \text{kA/m}^2$, $I_{\max} \approx 22\ \text{A}$) at $t = 327\ \text{ns}$ prior to full gap closure and anodic impact at the critical transit time $\tau \approx 383.7\ \text{ns}$.

## 🛠️ Technical Details & Specifications

* **Mathematical Foundations:** Models effective gap contraction via $d_{\text{eff}}(t) = d - c_{\text{exp}} t$ ($d = 1.6315\ \text{mm}$, $c_{\text{exp}} = 4252\ \text{m/s}$) coupled with Leyden jar capacitive voltage decay $V(t)$ ($V_0 = 50\ \text{kV}$, $C_{\text{filtro}} = 100\ \text{pF}$) to evaluate $J_{\text{CL}}(t) = K_{\text{CL}} V(t)^{3/2} / d_{\text{eff}}(t)^2$.
* **Core Dependencies:** `numpy`, `matplotlib`.
* **Execution Paradigm:** Computes analytical arrays across 1,200 temporal nodes, prints initial and peak density metrics to the console, and renders a 300 DPI annotated plot.

## 🚀 Quick Start

1. Ensure you have the dependencies installed:
   ```bash
   pip install numpy matplotlib
   ```
2. Run the computational script:
   ```bash
   python dynamic_child_langmuir_ionic_density.py
   ```

## ⚖️ Legal Notice & Institutional Disclaimer

### Copyright & Intellectual Property
**Second Edition: Expanded and Revised**
© 2026, Javier Hidalgo Fernández. All rights reserved.
**ISBN:** 979-81-5319-284-0 
**D.L.:** CO 2406-2026

Without the written authorization of the copyright holder, the reproduction of this work, in whole or in part, is strictly prohibited. This explicitly includes the extraction, isolation, translation, or reuse for commercial purposes of the all-original Python source code scripts, and technical illustrations.

### Institutional Disclaimer & Academic Independence Statement
This academic work is an independent development that builds upon the public solution to the “Week 15: Maximal gravity” problem authored by David Morin (Department of Physics, Harvard University) on December 23, 2002. The simulations and adaptations to the electric field presented herein were designed, coded, and executed independently using Python, without the intervention of the original author.  This publication is an independent academic endeavor and is not affiliated with, sponsored by, or endorsed by David Morin or Harvard University.

### Digital Registry & Indexing
This volume and its associated technical supplements are officially registered in the **Safe Creative** international copyright registry under the verification tracking code: `2612208007842`. 

In strict compliance with global Open Science paradigms, the preliminary research manuscripts, source datasets, and executable computational models linked to this monograph are permanently archived and indexed for scholarly review across international scientific repositories, including **Zenodo (CERN)** and the **ResearchGate Scientific Network**.

* **Zenodo (CERN):** *https://zenodo.org/search?q=metadata.creators.person_or_org.name%3A%22Hidalgo%20Fern%C3%A1ndez%2C%20Javier%22&l=list&p=1&s=10&sort=bestmatch*

* **ResearchGate:**
*https://www.researchgate.net/profile/Javier-Hidalgo-Fernandez-2*

## 📄 Open-Source Code License

The computational Python source code contained in this repository is distributed openly under the **Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International License (CC BY-NC-ND 4.0)**.

Under the explicit legal provisions of this Creative Commons framework:
* **Attribution (BY):** You must give appropriate credit, provide a link to the license, and indicate if changes were made.
* **Non-Commercial (NC):** You may not use this material or the underlying source code for commercial purposes, commercial distributions, or direct financial gain.
* **No-Derivatives (ND):** If you remix, transform, or build upon the material, you may not distribute the modified material or derivative source code.
