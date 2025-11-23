import numpy as np
import scipy.signal as signal
import scipy.io.wavfile as wav
import matplotlib.pyplot as plt
import os

class AudioFilter:
    def __init__(self, file_path):
        self.file_path = file_path
        self.file_name = os.path.basename(file_path).split('.')[0]
        # Ses dosyasını oku
        self.sample_rate, self.data = wav.read(file_path)
        # Eğer stereo ise mono yap (Tek kanala düşür)
        if len(self.data.shape) > 1:
            self.data = self.data.mean(axis=1)
        
        self.nyquist = 0.5 * self.sample_rate

    def apply_filter(self, filter_type, cutoff, order=6):
        """
        filter_type: 'low', 'high', 'band'
        cutoff: int or list (e.g. 2500 or [2000, 3000])
        """
        # Frekansları normalize et
        if isinstance(cutoff, list):
            normal_cutoff = [x / self.nyquist for x in cutoff]
        else:
            normal_cutoff = cutoff / self.nyquist

        # Butterworth filtresini oluştur
        b, a = signal.butter(order, normal_cutoff, btype=filter_type, analog=False)
        
        # Filtreyi uygula
        filtered_data = signal.filtfilt(b, a, self.data)
        return filtered_data

    def save_audio(self, output_path, data):
        # Veriyi int16 formatına çevirip kaydet
        wav.write(output_path, self.sample_rate, np.int16(data))
        print(f"File saved: {output_path}")

    def plot_comparison(self, filtered_data, title, output_image_path):
        # Zaman Domeni
        plt.figure(figsize=(12, 8))
        
        plt.subplot(2, 1, 1)
        plt.plot(self.data, label='Original Signal', alpha=0.7)
        plt.plot(filtered_data, label='Filtered Signal', alpha=0.7, color='orange')
        plt.title(f'{title} - Time Domain')
        plt.legend()
        plt.grid(True)

        # Frekans Domeni (FFT)
        n = len(self.data)
        freq = np.fft.rfftfreq(n, d=1/self.sample_rate)
        
        fft_original = np.abs(np.fft.rfft(self.data))
        fft_filtered = np.abs(np.fft.rfft(filtered_data))

        plt.subplot(2, 1, 2)
        plt.plot(freq, fft_original, label='Original Spectrum', alpha=0.7)
        plt.plot(freq, fft_filtered, label='Filtered Spectrum', alpha=0.7, color='orange')
        plt.title(f'{title} - Frequency Domain')
        plt.legend()
        plt.grid(True)
        
        plt.tight_layout()
        plt.savefig(output_image_path)
        print(f"Graph saved: {output_image_path}")
        plt.close()