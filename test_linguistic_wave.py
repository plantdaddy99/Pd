#!/usr/bin/env python3
import numpy as np

def generate_siren_acoustic_wave(duration_sec=3.0, sample_rate=44100):
    t = np.linspace(0, duration_sec, int(sample_rate * duration_sec))
    
    # 1. Siren Delta: Fundamental Low Bass (110 Hz)
    delta_wave = 0.6 * np.sin(2 * np.pi * 110 * t)
    
    # 2. Siren Rho: Resonant Phase-Shifted Mid Vowel (440 Hz + Phase Shift)
    phi = np.pi / 4 # 45 degree phase reflection
    rho_wave = 0.3 * np.sin(2 * np.pi * 440 * t + phi)
    
    # 3. Siren Theta: High Frequency Consonant Spark (1760 Hz)
    theta_wave = 0.1 * np.sin(2 * np.pi * 1760 * t)
    
    # Composite Linguistic Acoustic Journey
    composite_journey = delta_wave + rho_wave + theta_wave
    return t, composite_journey

if __name__ == "__main__":
    t, wave = generate_siren_acoustic_wave()
    print(f"=== LINGUISTIC ACOUSTIC WAVE SYNTHESIS ===")
    print(f"Total Samples Generated: {len(wave)} (Sample Rate: 44,100 Hz)")
    print(f"Fundamental Frequency (Delta): 110 Hz [Low Bass Ground]")
    print(f"Resonant Frequency (Rho)     : 440 Hz [Mid Vowel Phase Shift pi/4]")
    print(f"High Frequency (Theta)      : 1760 Hz [Consonant Spark]")
    print(f"Peak Displacement Amplitude : {np.max(wave):.4f}")
    print(f"Min Displacement Amplitude  : {np.min(wave):.4f}")
