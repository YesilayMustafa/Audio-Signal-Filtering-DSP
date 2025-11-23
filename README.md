# Audio Signal Processing & Filtering (DSP)

This project demonstrates **Digital Signal Processing (DSP)** techniques using Python. It applies **Butterworth filters** (Low-pass, High-pass, and Band-pass) to audio signals and visualizes the results in both Time and Frequency domains using **Fast Fourier Transform (FFT)**.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![SciPy](https://img.shields.io/badge/Library-SciPy-red)
![Matplotlib](https://img.shields.io/badge/Visualization-Matplotlib-orange)

## Project Overview

In signal processing, filters are used to allow certain frequencies to pass while attenuating others. This project implements:

1.  **Low-Pass Filter:** Attenuates frequencies above a cutoff (e.g., remove high-pitched noise).
2.  **High-Pass Filter:** Attenuates frequencies below a cutoff (e.g., remove low rumble).
3.  **Band-Pass Filter:** Passes frequencies within a certain range.

## Results & Visualization

The code processes raw `.wav` files and generates comparative graphs.

### 1. Low-Pass Filter (Cutoff: 2500 Hz)
* **Objective:** Keep frequencies below 2500 Hz.
* **Result:** High-frequency noise is removed.
*(Note: Run the script to generate `output/lowpass_graph.png` and it will appear here)*
### 2. High-Pass Filter (Cutoff: 3500 Hz)
* **Objective:** Keep frequencies above 3500 Hz.
* **Result:** Low-frequency components are suppressed.

### 3. Band-Pass Filter (2000 Hz - 3000 Hz)
* **Objective:** Isolate specific frequency range.

## Technical Details

* **Sampling Rate:** 22050 Hz (Standard for audio processing)
* **Filter Type:** Butterworth (Order 6) - Chosen for its flat frequency response in the passband.
* **Zero-Phase Filtering:** Used `scipy.signal.filtfilt` to prevent phase distortion during filtering.

## How to Run

1.  **Clone the repo**
    ```bash
    git clone [https://github.com/YesilayMustafa/Audio-Signal-Filtering-DSP.git](https://github.com/YesilayMustafa/Audio-Signal-Filtering-DSP.git)
    cd Audio-Signal-Filtering-DSP
    ```

2.  **Install Requirements**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the Processing Script**
    ```bash
    python main.py
    ```
    *This will process audio files in `data/` folder and save results to `output/` folder.*

## Project Structure 

```text
├── src/
│   └── audio_filter.py    # Main Logic Class (OOP)
├── data/                  # Raw Audio Files
├── output/                # Processed Audio & Plots
├── main.py                # Execution Script
└── requirements.txt       # Dependencies