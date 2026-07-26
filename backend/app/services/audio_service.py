"""Audio processing service"""

import librosa
import numpy as np
import soundfile as sf
from typing import List, Dict
import os


async def get_audio_info(file_path: str) -> Dict:
    """Get audio file information"""
    try:
        y, sr = librosa.load(file_path, sr=None)
        duration = librosa.get_duration(y=y, sr=sr)
        
        return {
            "sample_rate": int(sr),
            "duration": float(duration),
            "channels": 1,
            "samples": len(y),
            "bitrate": "unknown"
        }
    except Exception as e:
        raise Exception(f"Error reading audio file: {str(e)}")


async def get_waveform(file_path: str, samples: int = 2048) -> List[float]:
    """Get waveform data for visualization"""
    try:
        y, sr = librosa.load(file_path, sr=None)
        
        # Downsample for visualization
        if len(y) > samples:
            y = librosa.resample(y, orig_sr=sr, target_sr=sr * samples // len(y))
            y = y[:samples]
        
        # Normalize
        y = (y - y.min()) / (y.max() - y.min()) if y.max() > y.min() else y
        
        return y.tolist()
    except Exception as e:
        raise Exception(f"Error extracting waveform: {str(e)}")


async def get_spectrum(file_path: str, n_fft: int = 2048) -> Dict:
    """Get frequency spectrum"""
    try:
        y, sr = librosa.load(file_path, sr=None)
        
        # Compute STFT
        D = librosa.stft(y, n_fft=n_fft)
        S = np.abs(D)
        
        # Compute frequencies
        freqs = librosa.fft_frequencies(sr=sr, n_fft=n_fft)
        
        # Average across time
        magnitude = np.mean(S, axis=1)
        
        return {
            "frequencies": freqs.tolist(),
            "magnitude": magnitude.tolist(),
            "sample_rate": int(sr)
        }
    except Exception as e:
        raise Exception(f"Error computing spectrum: {str(e)}")


async def apply_effects(file_path: str, effects: Dict) -> str:
    """Apply audio effects"""
    try:
        y, sr = librosa.load(file_path, sr=None)
        
        # Apply effects based on config
        if "volume" in effects:
            y = y * effects["volume"]
        
        if "reverb" in effects:
            # Simple reverb simulation
            delay_samples = int(sr * effects["reverb"].get("decay", 0.5))
            reverb = np.zeros_like(y)
            reverb[delay_samples:] = y[:-delay_samples] * effects["reverb"].get("wet", 0.3)
            y = y + reverb
        
        # Normalize to prevent clipping
        y = np.clip(y, -1, 1)
        
        # Save processed audio
        output_path = file_path.replace('.wav', '_processed.wav')
        sf.write(output_path, y, sr)
        
        return output_path
    except Exception as e:
        raise Exception(f"Error applying effects: {str(e)}")