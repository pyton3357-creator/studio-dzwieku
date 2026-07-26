"""Audio effects routes"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional

router = APIRouter()


class EqualizerSettings(BaseModel):
    """EQ settings"""
    low: float = 0.0  # -12 to +12 dB
    mid: float = 0.0
    high: float = 0.0


class ReverbSettings(BaseModel):
    """Reverb settings"""
    wet: float = 0.3  # 0 to 1
    decay: float = 0.5  # 0 to 1
    room: float = 0.5  # 0 to 1


class CompressorSettings(BaseModel):
    """Compressor settings"""
    threshold: float = -20.0  # dB
    ratio: float = 4.0  # 1 to 8
    attack: float = 0.005  # seconds
    release: float = 0.1  # seconds


class DelaySettings(BaseModel):
    """Delay settings"""
    time: float = 0.5  # seconds
    feedback: float = 0.5  # 0 to 1
    wet: float = 0.3  # 0 to 1


class DistortionSettings(BaseModel):
    """Distortion settings"""
    drive: float = 0.5  # 0 to 1
    tone: float = 0.5  # 0 to 1


@router.post("/eq")
async def apply_eq(settings: EqualizerSettings):
    """Apply EQ effect"""
    return {
        "effect": "eq",
        "settings": settings.dict(),
        "status": "applied"
    }


@router.post("/reverb")
async def apply_reverb(settings: ReverbSettings):
    """Apply reverb effect"""
    return {
        "effect": "reverb",
        "settings": settings.dict(),
        "status": "applied"
    }


@router.post("/compressor")
async def apply_compressor(settings: CompressorSettings):
    """Apply compressor effect"""
    return {
        "effect": "compressor",
        "settings": settings.dict(),
        "status": "applied"
    }


@router.post("/delay")
async def apply_delay(settings: DelaySettings):
    """Apply delay effect"""
    return {
        "effect": "delay",
        "settings": settings.dict(),
        "status": "applied"
    }


@router.post("/distortion")
async def apply_distortion(settings: DistortionSettings):
    """Apply distortion effect"""
    return {
        "effect": "distortion",
        "settings": settings.dict(),
        "status": "applied"
    }


@router.get("/available")
async def get_available_effects():
    """Get list of available effects"""
    return {
        "effects": [
            {"name": "eq", "description": "3-band equalizer"},
            {"name": "reverb", "description": "Reverb effect"},
            {"name": "compressor", "description": "Dynamic range compressor"},
            {"name": "delay", "description": "Time-based delay effect"},
            {"name": "distortion", "description": "Harmonic distortion"}
        ]
    }