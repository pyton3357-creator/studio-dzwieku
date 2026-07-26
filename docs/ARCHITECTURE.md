# Studio Dźwięku - Architecture

## Overview

Studio Dźwięku is a full-stack Digital Audio Workstation built with:
- **Backend**: Python FastAPI for audio processing and project management
- **Frontend**: React with TypeScript for UI and real-time visualization

## Backend Architecture

### API Layers

```
┌─────────────────────────────┐
│      FastAPI Routes         │
│  (audio, projects, effects) │
└────────────┬────────────────┘
             │
┌────────────▼────────────────┐
│   Service Layer             │
│  (audio_service, etc)       │
└────────────┬────────────────┘
             │
┌────────────▼────────────────┐
│   Librosa / SoundFile       │
│   (Audio Processing)        │
└─────────────────────────────┘
```

### Key Modules

- **audio_service.py**: Handles audio loading, analysis, effects processing
- **project_routes.py**: CRUD operations for projects and tracks
- **effects_routes.py**: Audio effects (EQ, reverb, compressor, etc.)

## Frontend Architecture

### Component Hierarchy

```
App
├── Header
├── FileUploader (left panel)
├── TrackList (left panel)
└── Main Area
    ├── Transport Controls
    ├── Mixer
    └── Effects Panel
```

### State Management

- React hooks for local component state
- Ready for Zustand integration for global state

## Data Flow

### Upload Flow

```
User selects file
    ↓
FileUploader component
    ↓
POST /api/audio/upload
    ↓
Backend saves file
    ↓
Extract audio info (sample rate, duration)
    ↓
Return file metadata
    ↓
Add to tracks in UI
```

### Playback Flow

```
User clicks play
    ↓
Transport sends play command
    ↓
Web Audio API initializes
    ↓
Load audio buffer
    ↓
Apply track effects/volume
    ↓
Stream to speakers
```

## Audio Processing Pipeline

```
Input Audio File
    ↓
Load (librosa)
    ↓
Apply Effects Chain
    ├── EQ
    ├── Compressor
    ├── Reverb
    ├── Delay
    └── Distortion
    ↓
Mix (combine tracks)
    ↓
Master Volume
    ↓
Export (WAV/MP3)
```

## Database & Storage

- **Projects**: JSON file (`projects.json`)
- **Audio Files**: Local filesystem (`uploads/`)
- **Future**: PostgreSQL for production

## API Endpoints

### Audio
- `POST /api/audio/upload` - Upload audio file
- `GET /api/audio/waveform/{filename}` - Get waveform data
- `GET /api/audio/spectrum/{filename}` - Get frequency spectrum
- `POST /api/audio/process` - Apply effects
- `GET /api/audio/download/{filename}` - Download audio

### Projects
- `POST /api/projects/create` - Create project
- `GET /api/projects/list` - List projects
- `GET /api/projects/{id}` - Get project
- `POST /api/projects/{id}/track/add` - Add track
- `DELETE /api/projects/{id}` - Delete project

### Effects
- `POST /api/effects/eq` - Apply EQ
- `POST /api/effects/reverb` - Apply reverb
- `POST /api/effects/compressor` - Apply compressor
- `POST /api/effects/delay` - Apply delay
- `POST /api/effects/distortion` - Apply distortion
- `GET /api/effects/available` - List available effects

## Performance Considerations

- **Audio Processing**: Offload heavy processing to backend
- **Real-time Visualization**: Use WebGL for spectrum analysis
- **Caching**: Cache waveform data for quick updates
- **Streaming**: Support streaming for large files
