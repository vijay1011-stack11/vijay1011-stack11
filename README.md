<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img src="assets/hero-light.svg" width="100%" alt="Vijayabalaguroo S. Building ML that stays reliable when the hardware, the data or the network can't be trusted.">
</picture>

My work sits on one question: *how do you keep a model's decisions dependable when the conditions around it are not?* Sometimes that means compressing a model to run on limited compute. Sometimes it means making a model say how unsure it is, so a wrong answer gets flagged instead of trusted.

### Research

**Federated Quantum Conformal Prediction (FQCP)**, my first journal paper, as first author (Nov 2026).
Quantum classifiers trained across several sites pick up each site's hardware noise, and standard conformal prediction loses its coverage guarantee at the noisiest sites. FQCP weights each client's calibration scores by a measured noise index, so every client keeps calibrated prediction sets and the raw calibration data stays local. Applied to network intrusion detection on UNSW-NB15 and CIC-IDS2017.

Under review at the *International Journal of Communication Systems* (Wiley). Code will be released after acceptance.

### Experience

**Data & Digital System Intern**, SATHLOKHAR Synergys E&C Global, Chennai (Aug – Nov 2026).
Construction project data lived in separate spreadsheets, so I built a Streamlit dashboard that brings together schedule, budget and progress data for 20 active projects. I also trained a random forest on three years of data from about 60 completed projects to estimate schedule overruns a month ahead; 85% of its predictions on held-out projects landed within two weeks of the actual delay.

**Intern**, Thinksemi Infotech, Chennai (Jun – Jul 2025).
Wrote Python pipelines (Pandas, NumPy) to clean and analyse test logs from PCB assembly lines and flag anomalies, which cut manual defect triage time by over 20%.

### Worth opening

[**edge-skin-lesion-compression**](https://github.com/vijay1011-stack11/edge-skin-lesion-compression): independent research. MobileNetV2 on HAM10000, compressed with quantization, pruning and QAT to **3.3× smaller** with no measurable loss in accuracy. It also surfaced a rare-class failure that aggregate metrics hid. Still chasing one open question: INT8 ran *slower* than float32 on x86 (10.7 ms vs 6.9 ms). The full write-up is in the [technical report (PDF)](https://github.com/vijay1011-stack11/edge-skin-lesion-compression/blob/main/reports/technical_report.pdf).

[**pharmdaily**](https://github.com/vijay1011-stack11/pharmdaily): [pharmdaily.in](https://www.pharmdaily.in/), a free pharmacology study site for BDS and MBBS students. Built solo, live, with Astro on Vercel, build-time content checks and Playwright tests.

Smaller builds: [Netflix data exploration](https://github.com/vijay1011-stack11/Netflix-Data-Exploration), [inventory and billing system](https://github.com/vijay1011-stack11/inventory-management-system-).

I also worked on two team projects. For **ECHO**, an offline peer-to-peer mesh network, I designed the message-batching protocol. For an **AI traffic management system**, I contributed to the YOLOv8 vehicle-detection module. Details are on [LinkedIn](https://www.linkedin.com/in/vijayabalaguroo-s-593b582b3/).

In June 2025 I spent my evenings teaching aptitude reasoning and basic SQL to underprivileged students through the Don Bosco Vazhikaatti outreach program.

### Tools

For research, Python with PennyLane, federated learning (FedAvg) and conformal prediction. For models on small hardware, TensorFlow/Keras, TensorFlow Lite and the TF Model Optimization toolkit, plus scikit-learn. For vision and data, YOLOv8, OpenCV, Pandas and Streamlit. For the web, Astro and Playwright.

---

Write to me at [vijayabalaguroo.sethu@gmail.com](mailto:vijayabalaguroo.sethu@gmail.com), or find me on [LinkedIn](https://www.linkedin.com/in/vijayabalaguroo-s-593b582b3/) and [ORCID](https://orcid.org/0009-0006-0511-9408).
