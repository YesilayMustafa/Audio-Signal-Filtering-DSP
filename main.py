from src.audio_filter import AudioFilter
import os

def main():
    # Klasörleri kontrol et
    if not os.path.exists('output'):
        os.makedirs('output')

    # 1. Senaryo: Low Pass Filter (2500 Hz)
    print("Processing Low Pass Filter...")
    processor = AudioFilter('data/2500_lowpass.wav')
    filtered_data = processor.apply_filter('low', 2500)
    processor.save_audio('output/2500_filtered.wav', filtered_data)
    processor.plot_comparison(filtered_data, "Low Pass (2500Hz)", "output/lowpass_graph.png")

    # 2. Senaryo: High Pass Filter (3500 Hz)
    print("\nProcessing High Pass Filter...")
    processor = AudioFilter('data/3500_high.wav')
    filtered_data = processor.apply_filter('high', 3500)
    processor.save_audio('output/3500_filtered.wav', filtered_data)
    processor.plot_comparison(filtered_data, "High Pass (3500Hz)", "output/highpass_graph.png")

    # 3. Senaryo: Band Pass Filter (2000-3000 Hz)
    print("\nProcessing Band Pass Filter...")
    processor = AudioFilter('data/2000_3000_bandpass.wav')
    filtered_data = processor.apply_filter('band', [2000, 3000])
    processor.save_audio('output/bandpass_filtered.wav', filtered_data)
    processor.plot_comparison(filtered_data, "Band Pass (2000-3000Hz)", "output/bandpass_graph.png")

if __name__ == "__main__":
    main()