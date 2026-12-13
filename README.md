<p align="center">
  <img src="assets/header.svg" alt="Ahmet Efe Erzurum: ML engineering student working on perception, sensor fusion and autonomy" width="100%">
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/ahmetefeerzurum/"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-ahmetefeerzurum-0A66C2?style=flat-square&logo=linkedin&logoColor=white"></a>
  <a href="https://efeerzurum.com.tr"><img alt="Website" src="https://img.shields.io/badge/Website-efeerzurum.com.tr-0a1418?style=flat-square&logo=googlechrome&logoColor=white"></a>
  <img alt="Open to defense and aerospace internships and junior roles" src="https://img.shields.io/badge/Open_to-defense_%26_aerospace_ML_roles-1f6f4a?style=flat-square">
</p>

## About

I'm an ML and AI engineering student. I build the software that lets a system see, estimate where it is, and decide where to go: **object detection and tracking**, **GPS/IMU state estimation** and **path planning**. My goal is a career as an ML engineer in the **defense and aerospace industry**. I'm open to internships and junior roles in that field.

I hold my work to the standards that field expects:

- **Measured, not assumed:** FPS, latency percentiles, RMSE over Monte Carlo seeds, benchmark medians, with the hardware named
- **Reproducible:** seeded synthetic data, one-command experiment runs, pinned configs
- **Interfaces as contracts:** versioned JSON schemas between modules, so detection, state estimation and planning can be integrated and tested apart
- **Honest limits:** each project documents what was *not* measured and where the model breaks

## Perception → state estimation → planning

These three repositories form one autonomy stack. The navigation simulator takes position estimates from the sensor-fusion module through a versioned JSON interface.

### 🎯 [real-time-object-detection-tracking](https://github.com/ahmetefeerz/real-time-object-detection-tracking): perception
YOLO26 detection with **ByteTrack** persistent IDs (Kalman prediction plus two-stage association) on video streams.
- **Measured** on an RTX 4060 Laptop GPU: **36.2 FPS** end-to-end on 1080p, latency p50 26.3 ms / p95 34.2 ms
- **CPU-only** (yolo26n): 21.7 FPS, which matters for edge hardware without a GPU
- **Exports:** JSON, CSV or MOT under a versioned data contract
- **Evaluation:** CLEAR-MOT and IDF1 tooling, a test suite and CI on Ubuntu and Windows

`Python` `PyTorch` `Ultralytics` `OpenCV` `ByteTrack`

### 🛰️ [gps-imu-sensor-fusion](https://github.com/ahmetefeerz/gps-imu-sensor-fusion): state estimation
A planar GPS/IMU fusion simulator comparing a **linear Kalman filter**, an **EKF** and IMU-only dead reckoning.
- **Monte Carlo:** 30 seeds per scenario
- **Test scenarios:** **GPS outage**, sparse fixes, 50% fix dropout and high noise
- **χ²-gated** measurement updates
- **Result:** the EKF cuts nominal position RMSE to **2.35 m** (raw GPS: 4.23 m), and IMU-only drift reaches 182 m

`Python` `NumPy` `SciPy` `Kalman filtering`

### 🧭 [autonomous-navigation-simulator](https://github.com/ahmetefeerz/autonomous-navigation-simulator): planning
Grid path planning with **A\*** and **Dijkstra**, written from scratch, plus dynamic obstacles with replanning.
- **Correctness:** 2,000 benchmark runs with no reachability or optimal-cost mismatches between the two algorithms
- **Speed:** on open 256² maps A\* expands 188 nodes against Dijkstra's 57,731 (1.1 ms vs. 163 ms)
- **Honest finding:** A\* is *slower* when the goal is unreachable, and the benchmark shows it

`Python` `A*` `Dijkstra` `benchmarking`

### 👁️ [AE-AI-Tracking](https://github.com/ahmetefeerz/AE-AI-Tracking): interactive tracking
A desktop app for single-face, multi-face and operator-selected object tracking.
- **Trackers:** CSRT and KCF, with template-matching re-detection after target loss
- **Interface:** a threaded PyQt6 UI with a live HUD

`Python` `OpenCV` `PyQt6`

## Other engineering work

- **[price-band-forecasting](https://github.com/ahmetefeerz/price-band-forecasting):** ordinal classification with automated leakage checks, time-series cross-validation and a 7-model comparison (scikit-learn, XGBoost)
- **[EFAI](https://github.com/ahmetefeerz/EFAI):** an open-source Android LLM assistant
  - **Security:** chat goes through a server-side Ktor proxy, so no API key ships in the client, and local history is encrypted
  - **Reliability:** model output is schema-validated
  - **Graphics:** real-time ray-marched rendering in OpenGL ES 3
- **[Pagae](https://github.com/ahmetefeerz/Pagae):** a document reader with an AI study assistant that cites its pages, published on [Google Play](https://play.google.com/store/apps/details?id=com.ahmetefe.pagae) under AE Digital Labs. It shows I can take software all the way to release.

## Tech stack

**ML / computer vision**<br>
<img alt="Python" src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white"> <img alt="PyTorch" src="https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white"> <img alt="Ultralytics YOLO" src="https://img.shields.io/badge/Ultralytics_YOLO-111F68?style=flat-square&logo=ultralytics&logoColor=white"> <img alt="OpenCV" src="https://img.shields.io/badge/OpenCV-5C3EE8?style=flat-square&logo=opencv&logoColor=white"> <img alt="scikit-learn" src="https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white"> <img alt="XGBoost" src="https://img.shields.io/badge/XGBoost-337AB7?style=flat-square"> <img alt="NumPy" src="https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white"> <img alt="SciPy" src="https://img.shields.io/badge/SciPy-8CAAE6?style=flat-square&logo=scipy&logoColor=white"> <img alt="pandas" src="https://img.shields.io/badge/pandas-150458?style=flat-square&logo=pandas&logoColor=white">

**Methods**<br>
Object detection · multi-object tracking (ByteTrack, CSRT/KCF) · Kalman filter / EKF · GPS/IMU fusion · A\* / Dijkstra planning · Monte Carlo evaluation · time-series cross-validation · leakage control

**Engineering**<br>
<img alt="Git" src="https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white"> <img alt="GitHub Actions" src="https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white"> <img alt="pytest" src="https://img.shields.io/badge/pytest-0A9EDC?style=flat-square&logo=pytest&logoColor=white"> <img alt="Docker" src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white"> <img alt="Linux" src="https://img.shields.io/badge/Linux-FCC624?style=flat-square&logo=linux&logoColor=black">

**Also:** Kotlin · Java · Jetpack Compose · OpenGL ES / GLSL · Ktor

## Activity

<!-- The sections between AUTO-GENERATED markers are rewritten daily by
     .github/workflows/update-readme.yml (scripts/update_readme.py).
     Edit anything outside the markers by hand; edits inside them are overwritten. -->

<!-- AUTO-GENERATED:LANGUAGES:START -->
**8** public repositories · primary language: Python (5) · Kotlin (2) · Java (1)
<!-- AUTO-GENERATED:LANGUAGES:END -->

**Recently updated**

<!-- AUTO-GENERATED:RECENT:START -->
| Repository | Last push | Language | Summary |
|---|---|---|---|
| [Pagae](https://github.com/ahmetefeerz/Pagae) | 2026-12-13 | Kotlin | Android PDF, EPUB & Office reader that turns documents into a real 3D book, with notebook… |
| [autonomous-navigation-simulator](https://github.com/ahmetefeerz/autonomous-navigation-simulator) | 2026-12-13 | Python | Grid navigation simulator: A* and Dijkstra path planning, measured benchmarks, dynamic re… |
| [gps-imu-sensor-fusion](https://github.com/ahmetefeerz/gps-imu-sensor-fusion) | 2026-12-13 | Python | GPS/IMU sensor fusion simulator: linear Kalman filter vs EKF vs dead reckoning, Monte Car… |
| [EFAI](https://github.com/ahmetefeerz/EFAI) | 2026-12-13 | Kotlin | Open-source Android AI assistant in Kotlin/Jetpack Compose with a real-time ray-marched b… |
| [MaxHeap-MinHeap-Homework](https://github.com/ahmetefeerz/MaxHeap-MinHeap-Homework) | 2026-12-13 | Java | Generic array-based max-heap and min-heap in Java (1-indexed binary heap, bottom-up build… |
<!-- AUTO-GENERATED:RECENT:END -->

**Latest releases**

<!-- AUTO-GENERATED:RELEASES:START -->
- **[Pagae v2.5.0](https://github.com/ahmetefeerz/Pagae/releases/tag/v2.5.0)** · 2026-12-13
- **[Pagae v2.4.0](https://github.com/ahmetefeerz/Pagae/releases/tag/v2.4.0)** · 2026-12-13
- **[Pagae v2.3.0](https://github.com/ahmetefeerz/Pagae/releases/tag/v2.3.0)** · 2026-12-13
- **[Pagae v2.2.0](https://github.com/ahmetefeerz/Pagae/releases/tag/v2.2.0)** · 2026-12-13
- **[EFAI v0.3.0](https://github.com/ahmetefeerz/EFAI/releases/tag/v0.3.0)** · 2026-12-13
<!-- AUTO-GENERATED:RELEASES:END -->

**Latest commits**

<!-- AUTO-GENERATED:COMMITS:START -->
- [Pagae 2.5.0: Blender desk themes, Efai context across pages](https://github.com/ahmetefeerz/Pagae/commit/ea83f4f7c172f7b1bc2e7fed8ee6b4ead20cbebe) in `Pagae` · 2026-12-13
- [Pagae 2.4.0: Tools sheet with categories, cleaner reader bar, DOCX export, bloc…](https://github.com/ahmetefeerz/Pagae/commit/8ed200572f84f7b6b108e3bf23e37c99e8e89dcd) in `Pagae` · 2026-12-13
- [Record passing CI run in task status](https://github.com/ahmetefeerz/autonomous-navigation-simulator/commit/15cd3e2954a462cf64c6957c957e8f7659da5a13) in `autonomous-navigation-simulator` · 2026-12-13
- [Record passing CI run in task status](https://github.com/ahmetefeerz/gps-imu-sensor-fusion/commit/cfdb07d7d2115fdadbf2e6e5fb721214da6a9bb1) in `gps-imu-sensor-fusion` · 2026-12-13
- [Grid navigation simulator with A*, Dijkstra and replanning](https://github.com/ahmetefeerz/autonomous-navigation-simulator/commit/e239b494636197f203a1897d530d301b119a90e0) in `autonomous-navigation-simulator` · 2026-12-13
- [GPS/IMU sensor fusion simulator with linear KF and EKF](https://github.com/ahmetefeerz/gps-imu-sensor-fusion/commit/e3104cebbc8456d26d847cef2d97af7fe14a0795) in `gps-imu-sensor-fusion` · 2026-12-13
<!-- AUTO-GENERATED:COMMITS:END -->

## How I work

I own the design, review and release of everything here. I use AI coding assistants as tools, and some earlier commits record that with `Co-authored-by` lines. I keep those lines as an honest record.

---

<p align="center">
  <a href="https://efeerzurum.com.tr">efeerzurum.com.tr</a> · <a href="https://www.linkedin.com/in/ahmetefeerzurum/">LinkedIn</a> · <a href="https://github.com/ahmetefeerz?tab=repositories">All repositories</a><br>
<!-- AUTO-GENERATED:STAMP:START -->
<sub>Generated sections refreshed 2026-12-13 by a scheduled GitHub Action.</sub>
<!-- AUTO-GENERATED:STAMP:END -->
</p>
