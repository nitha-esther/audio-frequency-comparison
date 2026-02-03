import sys
import librosa
import librosa.display
import numpy as np
import matplotlib.pyplot as plt
from scipy.spatial.distance import cosine

def extract_features(file):
    y, sr = librosa.load(file, sr=None)

    # MFCC
    mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=20)
    mfcc_mean = np.mean(mfcc, axis=1)
    mfcc_std = np.std(mfcc, axis=1)

    # Spectral features
    centroid = np.mean(librosa.feature.spectral_centroid(y=y, sr=sr))
    bandwidth = np.mean(librosa.feature.spectral_bandwidth(y=y, sr=sr))
    rms = np.mean(librosa.feature.rms(y=y))
    zcr = np.mean(librosa.feature.zero_crossing_rate(y))

    # Final feature vector
    feature_vector = np.hstack([
        mfcc_mean,
        mfcc_std,
        centroid,
        bandwidth,
        rms,
        zcr
    ])

    return y, sr, mfcc, feature_vector

def plot_time_domain(y1, y2, sr1, sr2):
    plt.figure(figsize=(12,4))
    plt.plot(np.linspace(0, len(y1)/sr1, len(y1)), y1, label="Audio 1", alpha=0.7)
    plt.plot(np.linspace(0, len(y2)/sr2, len(y2)), y2, label="Audio 2", alpha=0.7)
    plt.title("Time Domain Comparison")
    plt.xlabel("Time (seconds)")
    plt.ylabel("Amplitude")
    plt.legend()
    plt.tight_layout()
    plt.show()

def plot_frequency_domain(y1, y2, sr1, sr2):
    fft1 = np.abs(np.fft.rfft(y1))
    fft2 = np.abs(np.fft.rfft(y2))
    freq1 = np.fft.rfftfreq(len(y1), 1/sr1)
    freq2 = np.fft.rfftfreq(len(y2), 1/sr2)

    plt.figure(figsize=(12,4))
    plt.plot(freq1, fft1/np.max(fft1), label="Audio 1")
    plt.plot(freq2, fft2/np.max(fft2), label="Audio 2")
    plt.title("Frequency Domain (FFT)")
    plt.xlabel("Frequency (Hz)")
    plt.ylabel("Normalized Amplitude")
    plt.legend()
    plt.tight_layout()
    plt.show()

def plot_mfcc(mfcc1, mfcc2):
    fig, ax = plt.subplots(2,1, figsize=(10,6))
    librosa.display.specshow(mfcc1, ax=ax[0], x_axis="time")
    ax[0].set_title("MFCC Heatmap – Audio 1")
    librosa.display.specshow(mfcc2, ax=ax[1], x_axis="time")
    ax[1].set_title("MFCC Heatmap – Audio 2")
    plt.tight_layout()
    plt.show()

def compute_similarity(vec1, vec2):
    # Normalize vectors (unit length)
    vec1 = vec1 / np.linalg.norm(vec1)
    vec2 = vec2 / np.linalg.norm(vec2)

    similarity = 1 - cosine(vec1, vec2)
    return similarity * 100

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python3 main.py audio1.wav audio2.wav")
        sys.exit(1)

    y1, sr1, mfcc1, feat1 = extract_features(sys.argv[1])
    y2, sr2, mfcc2, feat2 = extract_features(sys.argv[2])

    similarity = compute_similarity(feat1, feat2)

    plot_time_domain(y1, y2, sr1, sr2)
    plot_frequency_domain(y1, y2, sr1, sr2)
    plot_mfcc(mfcc1, mfcc2)

    print(f"🎯 Similarity Score: {similarity:.2f}/100")
