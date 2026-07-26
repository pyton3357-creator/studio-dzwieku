"""Audio processing routes"""

from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import FileResponse
import aiofiles
import os
from app.services import audio_service

router = APIRouter()


@router.post("/upload")
async def upload_audio(file: UploadFile = File(...)):
    """Upload an audio file"""
    try:
        contents = await file.read()
        file_path = f"uploads/{file.filename}"
        
        async with aiofiles.open(file_path, "wb") as f:
            await f.write(contents)
        
        # Get audio info
        info = await audio_service.get_audio_info(file_path)
        
        return {
            "status": "success",
            "filename": file.filename,
            "filepath": file_path,
            "info": info
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/waveform/{filename}")
async def get_waveform(filename: str):
    """Get waveform data for an audio file"""
    try:
        file_path = f"uploads/{filename}"
        waveform = await audio_service.get_waveform(file_path)
        return {"waveform": waveform}
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/spectrum/{filename}")
async def get_spectrum(filename: str):
    """Get frequency spectrum data for an audio file"""
    try:
        file_path = f"uploads/{filename}"
        spectrum = await audio_service.get_spectrum(file_path)
        return {"spectrum": spectrum}
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.post("/process")
async def process_audio(filename: str, effects: dict):
    """Process audio with effects"""
    try:
        file_path = f"uploads/{filename}"
        output_path = await audio_service.apply_effects(file_path, effects)
        return {
            "status": "success",
            "output": output_path
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/download/{filename}")
async def download_audio(filename: str):
    """Download processed audio file"""
    try:
        file_path = f"uploads/{filename}"
        if not os.path.exists(file_path):
            raise HTTPException(status_code=404, detail="File not found")
        return FileResponse(path=file_path, filename=filename)
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))