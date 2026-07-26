import { useState } from 'react'
import { Music } from 'lucide-react'
import TrackPanel from './components/TrackPanel'
import Mixer from './components/Mixer'
import Transport from './components/Transport'
import FileUploader from './components/FileUploader'

function App() {
  const [tracks, setTracks] = useState<any[]>([])
  const [isPlaying, setIsPlaying] = useState(false)

  const addTrack = (trackData: any) => {
    setTracks([...tracks, trackData])
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-950 via-slate-900 to-slate-950">
      {/* Header */}
      <header className="bg-slate-900/80 backdrop-blur border-b border-slate-700/50 shadow-lg">
        <div className="max-w-7xl mx-auto px-4 py-4 flex items-center justify-between">
          <div className="flex items-center gap-3">
            <Music className="w-8 h-8 text-amber-500" />
            <div>
              <h1 className="text-2xl font-bold text-white">Studio Dźwięku</h1>
              <p className="text-xs text-slate-400">Professional Digital Audio Workstation</p>
            </div>
          </div>
          <div className="text-xs text-slate-500">
            Tracks: {tracks.length}
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-4 py-6">
        <div className="grid grid-cols-1 lg:grid-cols-4 gap-6">
          {/* File Upload & Project */}
          <div className="lg:col-span-1 space-y-4">
            <FileUploader onUpload={addTrack} />
            
            {/* Track List */}
            <div className="bg-slate-800/50 backdrop-blur border border-slate-700/50 rounded-lg p-4">
              <h2 className="text-sm font-semibold text-slate-300 mb-3">Tracks</h2>
              <div className="space-y-2 max-h-96 overflow-y-auto">
                {tracks.length === 0 ? (
                  <p className="text-xs text-slate-500 text-center py-4">No tracks yet</p>
                ) : (
                  tracks.map((track, idx) => (
                    <div key={idx} className="bg-slate-700/50 p-2 rounded text-xs text-slate-300">
                      {track.filename}
                    </div>
                  ))
                )}
              </div>
            </div>
          </div>

          {/* Main Mixer Area */}
          <div className="lg:col-span-3 space-y-4">
            {/* Transport Controls */}
            <Transport 
              isPlaying={isPlaying} 
              onPlayToggle={() => setIsPlaying(!isPlaying)}
            />

            {/* Tracks Display */}
            {tracks.length > 0 ? (
              <div className="bg-slate-800/50 backdrop-blur border border-slate-700/50 rounded-lg p-4">
                <h2 className="text-sm font-semibold text-slate-300 mb-4">Mixer</h2>
                <Mixer tracks={tracks} />
              </div>
            ) : (
              <div className="bg-slate-800/50 backdrop-blur border border-slate-700/50 rounded-lg p-12 text-center">
                <Music className="w-12 h-12 text-slate-600 mx-auto mb-4" />
                <p className="text-slate-400">Upload audio files to start mixing</p>
              </div>
            )}
          </div>
        </div>
      </main>
    </div>
  )
}

export default App
