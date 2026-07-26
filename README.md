# Studio Dźwięku (Audio Studio)

A professional, browser-based Digital Audio Workstation (DAW) for music production, audio mixing, and sound design.

## Features

🎚️ **Multi-Track Mixing** - Combine multiple audio tracks with individual volume and pan controls
🎵 **Real-time Waveform Visualization** - Visual feedback during playback and recording
🔊 **Audio Effects** - EQ, Reverb, Compression, Delay, Distortion
🎹 **MIDI Support** - Play and record with MIDI instruments
📊 **Spectrum Analyzer** - Real-time frequency analysis
🎛️ **Professional Interface** - Intuitive mixing console and transport controls
💾 **Export** - Save projects and export audio to WAV/MP3
🎨 **Theme Support** - Dark/Light mode

## Tech Stack

- **Backend**: Python FastAPI + librosa (audio processing)
- **Frontend**: React + Vite + TypeScript + Tailwind CSS
- **Audio Engine**: Web Audio API + tone.js
- **Real-time Visualization**: Canvas + WebGL

## Quick Start

### Prerequisites
- Python 3.9+
- Node.js 16+
- npm or yarn

### Installation

```bash
# Clone the repository
git clone https://github.com/pyton3357-creator/studio-dzwieku.git
cd studio-dzwieku

# Install backend dependencies
cd backend
pip install -r requirements.txt

# Install frontend dependencies
cd ../frontend
npm install

# Start the development servers
# Terminal 1: Backend
cd backend
python main.py

# Terminal 2: Frontend
cd frontend
npm run dev
```

The application will be available at `http://localhost:5173`

## Project Structure

```
studio-dzwieku/
├── backend/              # Python FastAPI server
│   ├── main.py          # Application entry point
│   ├── requirements.txt  # Python dependencies
│   ├── app/
│   │   ├── api/         # API routes
│   │   ├── services/    # Audio processing services
│   │   ├── models/      # Data models
│   │   └── utils/       # Utility functions
│   └── uploads/         # Temporary audio files
├── frontend/            # React + Vite application
│   ├── src/
│   │   ├── components/  # React components
│   │   ├── pages/       # Page components
│   │   ├── services/    # API client services
│   │   ├── hooks/       # Custom React hooks
│   │   ├── store/       # State management (Zustand)
│   │   ├── styles/      # Tailwind CSS
│   │   └── App.tsx      # Main application
│   ├── public/
│   ├── index.html
│   └── package.json
└── docs/                # Documentation
```

## Usage

1. **Upload Audio**: Use the file uploader to import WAV, MP3, or other audio formats
2. **Create Tracks**: Add multiple tracks to your project
3. **Mix & Balance**: Adjust volume, pan, and effects for each track
4. **Add Effects**: Apply EQ, reverb, compression to individual tracks or master
5. **Monitor**: Use the spectrum analyzer and waveform display for visual feedback
6. **Export**: Export your final mix as WAV or MP3

## Development

### Backend Development

```bash
cd backend
python main.py --reload  # Run with auto-reload
```

### Frontend Development

```bash
cd frontend
npm run dev              # Start dev server
npm run build            # Build for production
npm run preview          # Preview production build
```

### Testing

```bash
cd backend
pytest tests/

cd ../frontend
npm run test
```

## API Documentation

Visit `http://localhost:8000/docs` for interactive API documentation (Swagger UI)

## Contributing

Contributions are welcome! Please:

1. Create a feature branch (`git checkout -b feature/amazing-feature`)
2. Commit your changes (`git commit -m 'Add amazing feature'`)
3. Push to the branch (`git push origin feature/amazing-feature`)
4. Open a Pull Request

## Roadmap

- [ ] Advanced MIDI editor
- [ ] VST plugin support
- [ ] Automation curves
- [ ] Time-stretching and pitch-shifting
- [ ] Collaborative editing
- [ ] Cloud project storage
- [ ] Mobile app

## License

MIT License - see LICENSE file for details

## Support

For issues, feature requests, or questions, please open an issue on GitHub.

---

**Made with ❤️ for music producers and audio engineers**
