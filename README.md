<p align="center">
  <img src="assets/header.svg" alt="Ahmet Efe Erzurum: AI engineering student and Android developer" width="100%">
</p>

<p align="center">
  <a href="https://efeerzurum.com.tr"><img alt="Website" src="https://img.shields.io/badge/Website-efeerzurum.com.tr-0b1226?style=flat-square&logo=googlechrome&logoColor=white"></a>
  <a href="https://www.linkedin.com/in/ahmetefeerzurum/"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-ahmetefeerzurum-0A66C2?style=flat-square&logo=linkedin&logoColor=white"></a>
  <a href="https://play.google.com/store/apps/details?id=com.ahmetefe.pagae"><img alt="Pagae on Google Play" src="https://img.shields.io/badge/Google_Play-Pagae-01875f?style=flat-square&logo=googleplay&logoColor=white"></a>
</p>

## About

I'm an AI engineering student who builds complete products, from the model or algorithm to the shipped app. Under **AE Digital Labs** I publish Android apps on Google Play. I write down how I measure things, and what I haven't measured.

- **AI and machine learning:** LLM-backed features, computer vision, forecasting, leakage-safe evaluation
- **Android:** Kotlin, Jetpack Compose, release engineering for Google Play
- **3D graphics:** real-time rendering with OpenGL ES and GLSL, ray marching, cinematic scenes on mobile GPUs
- **Engineering habits:** tests and CI, versioned data contracts, measured performance, plain documentation

## Featured projects

### 📖 [Pagae](https://github.com/ahmetefeerz/Pagae) · live on Google Play
An Android PDF, EPUB and Office reader that turns documents into a real 3D book. It includes a notebook, a scanner, a cover studio, and **Efai**, an AI study assistant that cites the pages it draws from.
`Kotlin` `Jetpack Compose` `3D rendering` `LLM integration` · [Get it on Google Play](https://play.google.com/store/apps/details?id=com.ahmetefe.pagae)

### 🕳️ [EFAI](https://github.com/ahmetefeerz/EFAI) · open-source Android AI assistant
An AI assistant built around a real-time **ray-marched black hole** (OpenGL ES 3). Chat goes through a Ktor proxy to Groq, so no API key ships in the app. Answers become schema-validated cards, mini-games work offline, and the local history is encrypted.
`Kotlin` `Jetpack Compose` `GLSL` `Ktor` `Groq`

### 🎯 [real-time-object-detection-tracking](https://github.com/ahmetefeerz/real-time-object-detection-tracking)
A video pipeline that runs YOLO26 detection with ByteTrack identities. FPS and latency are measured on CPU and CUDA. Results export as JSON, CSV or MOT under a versioned data contract. The repo has a test suite and CI on Ubuntu and Windows.
`Python` `PyTorch` `Ultralytics` `OpenCV`

### 📈 [price-band-forecasting](https://github.com/ahmetefeerz/price-band-forecasting)
Ordinal price-band prediction from daily sales data. It includes automated leakage checks, time-series cross-validation, a 7-model comparison and commission-aware profit analysis. The demo uses synthetic data, and the README explains the accuracy ceiling that implies.
`Python` `scikit-learn` `XGBoost` `pandas`

<details>
<summary><b>More projects</b></summary>

- **[gps-imu-sensor-fusion](https://github.com/ahmetefeerz/gps-imu-sensor-fusion):** a linear Kalman filter vs. an EKF vs. dead reckoning, compared with Monte Carlo evaluation
- **[autonomous-navigation-simulator](https://github.com/ahmetefeerz/autonomous-navigation-simulator):** A\* and Dijkstra grid planning with measured benchmarks and dynamic replanning
- **[AE-AI-Tracking](https://github.com/ahmetefeerz/AE-AI-Tracking):** a PyQt6 + OpenCV desktop app for single-face, multi-face and object tracking with CSRT/KCF trackers
- **[MaxHeap-MinHeap-Homework](https://github.com/ahmetefeerz/MaxHeap-MinHeap-Homework):** generic array-based heaps in Java (coursework)

</details>

## Tech stack

**Languages**<br>
<img alt="Python" src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white"> <img alt="Kotlin" src="https://img.shields.io/badge/Kotlin-7F52FF?style=flat-square&logo=kotlin&logoColor=white"> <img alt="Java" src="https://img.shields.io/badge/Java-ED8B00?style=flat-square&logo=openjdk&logoColor=white"> <img alt="GLSL" src="https://img.shields.io/badge/GLSL-5586A4?style=flat-square&logo=opengl&logoColor=white"> <img alt="TypeScript" src="https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white">

**AI / ML / computer vision**<br>
<img alt="PyTorch" src="https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white"> <img alt="Ultralytics YOLO" src="https://img.shields.io/badge/Ultralytics_YOLO-111F68?style=flat-square&logo=ultralytics&logoColor=white"> <img alt="OpenCV" src="https://img.shields.io/badge/OpenCV-5C3EE8?style=flat-square&logo=opencv&logoColor=white"> <img alt="scikit-learn" src="https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white"> <img alt="XGBoost" src="https://img.shields.io/badge/XGBoost-337AB7?style=flat-square"> <img alt="pandas" src="https://img.shields.io/badge/pandas-150458?style=flat-square&logo=pandas&logoColor=white"> <img alt="NumPy" src="https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white">

**Android and graphics**<br>
<img alt="Jetpack Compose" src="https://img.shields.io/badge/Jetpack_Compose-4285F4?style=flat-square&logo=jetpackcompose&logoColor=white"> <img alt="Android" src="https://img.shields.io/badge/Android-34A853?style=flat-square&logo=android&logoColor=white"> <img alt="OpenGL ES" src="https://img.shields.io/badge/OpenGL_ES-5586A4?style=flat-square&logo=opengl&logoColor=white"> <img alt="Blender" src="https://img.shields.io/badge/Blender-E87D0D?style=flat-square&logo=blender&logoColor=white">

**Backend and tooling**<br>
<img alt="Ktor" src="https://img.shields.io/badge/Ktor-087CFA?style=flat-square&logo=ktor&logoColor=white"> <img alt="Docker" src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white"> <img alt="GitHub Actions" src="https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white"> <img alt="Vercel" src="https://img.shields.io/badge/Vercel-000000?style=flat-square&logo=vercel&logoColor=white"> <img alt="Git" src="https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white">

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
