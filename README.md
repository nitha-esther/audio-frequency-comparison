# 🎧 Audio Frequency Comparison & Voice Similarity Evaluation

## 📌 Problem Statement
The objective of this project is to analyze and compare two audio recordings to determine how similar they are based on **frequency-related and perceptual features**.

Instead of relying only on pitch, the project performs:
- Time-domain analysis
- Frequency-domain analysis
- MFCC-based perceptual analysis  

A **numerical similarity score (0–100)** is computed to indicate how closely the two audio recordings match.

---

## 🎯 Project Objectives
- Compare two audio signals in both **time and frequency domains**
- Extract meaningful voice characteristics using **MFCCs**
- Visualize audio behavior using graphs and heatmaps
- Compute a **robust similarity score** between two audio samples

---

## 🔍 Methodology

### 1. Time Domain Analysis
- Displays waveform amplitude vs time
- Helps analyze loudness, pauses, and speaking patterns

### 2. Frequency Domain Analysis (FFT)
- Uses Fast Fourier Transform
- Shows dominant frequency components
- Helps analyze pitch range and harmonic structure

### 3. MFCC Feature Extraction
- MFCCs (Mel Frequency Cepstral Coefficients) model **human auditory perception**
- Widely used in speaker recognition systems
- MFCC mean and standard deviation are extracted for stability

### 4. Similarity Computation
- A feature vector is created using:
  - MFCC mean
  - MFCC standard deviation
  - Spectral centroid
  - Spectral bandwidth
  - RMS energy
  - Zero-crossing rate
- Feature vectors are normalized individually
- **Cosine similarity** is used to compute a final similarity score

---

## 📊 Outputs
The project generates the following:

- **Time-domain waveform comparison**
- **Frequency-domain (FFT) comparison**
- **MFCC heatmaps for both audio files**
- **Similarity score (0–100)**

### 🎯 Similarity Score Interpretation
| Score Range | Meaning |
|------------|--------|
| 90 – 100 | Very high similarity (likely same speaker) |
| 70 – 89 | High similarity |
| 50 – 69 | Moderate similarity |
| Below 50 | Low similarity / different speakers |

---

## 🛠️ Technologies Used
- Python 3.10+
- Librosa
- NumPy
- SciPy
- Matplotlib
- Scikit-learn

---

## 📁 Project Structure
```

audio_similarity_hackathon_project/
├── main.py
├── requirements.txt
├── README.md
├── time_domain.png
├── frequency_domain.png
└── mfcc_heatmap.png

````

---

## ⚙️ Installation

### 1️⃣ Check Python Version
```bash
python3 --version
````

Python 3.10 or higher is required.

---

### 2️⃣ Install Dependencies

```bash
python3 -m pip install -r requirements.txt
```

---

## ▶️ How to Run the Project

1. Place your two audio files in the project directory
2. Run the command:

```bash
python3 main.py audio1.wav audio2.wav
```

### Supported Audio Formats

* `.wav`
* `.mp3`
* `.m4a`
* `.flac`

---

## 🔧 FFmpeg Installation (Recommended)

FFmpeg improves audio decoding support.

### Download Link

[https://ffmpeg.org/download.html](https://ffmpeg.org/download.html)

### macOS

```bash
brew install ffmpeg
```

### Ubuntu / Linux

```bash
sudo apt install ffmpeg
```

---

## 🧠 Explanation (For Viva / Judges)

> The audio signals are analyzed in both time and frequency domains.
> MFCC features are extracted to capture perceptual voice characteristics.
> Statistical feature vectors are normalized per sample, and cosine similarity is used to compute a similarity score between the two recordings.

---

## 🌟 Applications

* Speaker similarity analysis
* Voice authentication systems
* Audio forensics
* Deepfake voice comparison
* Speech signal analysis

---

## 🚀 Future Enhancements

* Speaker verification thresholding
* Machine learning–based classification
* Noise reduction and silence trimming
* Web interface using Streamlit
* Automated report generation

---

## 👩‍💻 Author

**Nitha Esther**
Computer Science Engineering

---

## 📜 License

This project is for educational and academic use.
