<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/name-dark.svg">
  <img src="assets/name-light.svg" width="100%" alt="Vijayabalaguroo">
</picture>

### Building ML that stays reliable when the hardware, the data or the network can't be trusted.

Final-year CSE student at SRM IST, Chennai, graduating in 2027.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/desk-dark.svg">
  <img src="assets/desk-light.svg" width="100%" alt="My desk: posters of my projects, a shelf of cans, and my latest commits on the monitor">
</picture>
<sub>My desk: posters of my projects, and my latest commits on the monitor.</sub>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stats-dark.svg">
  <img src="assets/stats-light.svg" width="100%" alt="My GitHub in the last year: commits, pull requests, active days and best streak">
</picture>
<sub>My last 12 months on GitHub, updated through the day.</sub>

My work sits on one question: *how do you keep a model's decisions dependable when the conditions around it are not?* Sometimes that means compressing a model to run on limited compute. Sometimes it means making a model say how unsure it is, so a wrong answer gets flagged instead of trusted.

## Research

**Federated Quantum Conformal Prediction (FQCP)**, first-author paper, under review.
Quantum classifiers trained across several sites pick up each site's hardware noise, and standard conformal prediction loses its coverage guarantee at the noisiest sites. FQCP weights each client's calibration scores by a measured noise index, so every client keeps calibrated prediction sets and the raw calibration data stays local. Applied to network intrusion detection, it raises worst-client coverage over the best baseline from 0.851 to 0.879 on UNSW-NB15 and from 0.841 to 0.868 on CIC-IDS2017 (target 0.90).

Under review at the *International Journal of Communication Systems* (Wiley). Code will be released after acceptance.

## Experience

**Data & Digital System Intern**, SATHLOKHAR Synergys E&C Global, Chennai (Aug – Nov 2026). Project data lived in separate spreadsheets, so I built a Streamlit dashboard that brings together schedule, budget and progress data for 20 active projects. I also trained a random forest on three years of data from about 60 completed projects to estimate schedule overruns a month ahead: 85% of its predictions on held-out projects were within two weeks of the actual delay.

**Intern**, Thinksemi Infotech, Chennai (Jun – Jul 2025). Wrote Python pipelines (Pandas, NumPy) to clean and analyse PCB assembly-line test logs and flag anomalies, cutting manual defect triage time by over 20%.

## Worth opening

<a href="https://github.com/vijay1011-stack11/edge-skin-lesion-compression"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-edge-dark.svg"><img src="assets/card-edge-light.svg" width="49%" alt="edge-skin-lesion-compression: MobileNetV2 on HAM10000, 3.3× smaller with no measurable accuracy loss"></picture></a>
<a href="https://github.com/vijay1011-stack11/pharmdaily"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-pharmdaily-dark.svg"><img src="assets/card-pharmdaily-light.svg" width="49%" alt="pharmdaily: free pharmacology study site for BDS and MBBS students, pharmdaily.in"></picture></a>

**edge-skin-lesion-compression** is independent research. Post-training INT8 kept the model's accuracy; QAT and pruning both hurt it, and pruning hid a rare-class failure behind a better-looking average. INT8 also ran *slower* than float32 on x86 (10.7 ms vs 6.9 ms), which is still an open question. Full write-up: [technical report (PDF)](https://github.com/vijay1011-stack11/edge-skin-lesion-compression/blob/main/reports/technical_report.pdf).

**pharmdaily** is live at [pharmdaily.in](https://www.pharmdaily.in/). I built it solo with Astro on Vercel, build-time content checks and Playwright tests.

Smaller builds: [Netflix data exploration](https://github.com/vijay1011-stack11/Netflix-Data-Exploration) and an [inventory and billing system](https://github.com/vijay1011-stack11/inventory-management-system-).

Team projects: for ECHO, an offline peer-to-peer mesh network, I designed the message-batching protocol. For an AI traffic management system, I worked on the YOLOv8 vehicle-detection module.

Volunteering: in June 2025 I taught aptitude reasoning and basic SQL to underprivileged students through the Don Bosco Vazhikaatti outreach program.

## Tools

Research: Python, PennyLane, federated learning (FedAvg), conformal prediction. Models for small hardware: TensorFlow/Keras, TensorFlow Lite, TF Model Optimization, scikit-learn. Vision and data: YOLOv8, OpenCV, Pandas, Streamlit. Web: Astro, Playwright.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/board-dark.svg">
  <img src="assets/board-light.svg" width="100%" alt="My pinboard: my GitHub contribution graph on a pinned paper, next to posters of my FQCP paper">
</picture>
<sub>The board by my door: my GitHub activity next to my FQCP paper, redrawn through the day. <a href="docs/images.md">How these images are made</a>.</sub>

---

[Email](mailto:vijayabalaguroo.sethu@gmail.com) · [LinkedIn](https://www.linkedin.com/in/vijayabalaguroo-s-593b582b3/) · [ORCID](https://orcid.org/0009-0006-0511-9408)
