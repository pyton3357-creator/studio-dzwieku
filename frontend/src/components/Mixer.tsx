import { Trash2, Volume2, Zap } from 'lucide-react'

interface MixerProps {
  tracks: any[]
}

export default function Mixer({ tracks }: MixerProps) {
  return (
    <div className="flex overflow-x-auto gap-4 pb-4">
      {tracks.map((track, idx) => (
        <div
          key={idx}
          className="flex-shrink-0 w-24 bg-slate-700/50 border border-slate-600 rounded-lg p-3"
        >
          <div className="text-xs font-semibold text-slate-300 truncate mb-3">
            Track {idx + 1}
          </div>
          
          {/* Volume Slider */}
          <div className="mb-3">
            <div className="flex items-center justify-between mb-1">
              <Volume2 className="w-3 h-3 text-slate-400" />
              <span className="text-xs text-slate-400">100%</span>
            </div>
            <input
              type="range"
              min="0"
              max="100"
              defaultValue="100"
              className="w-full h-1 rounded"
            />
          </div>
          
          {/* Pan Slider */}
          <div className="mb-3">
            <div className="flex justify-between text-xs text-slate-400 mb-1">
              <span>L</span>
              <span>R</span>
            </div>
            <input
              type="range"
              min="-100"
              max="100"
              defaultValue="0"
              className="w-full h-1 rounded"
            />
          </div>
          
          {/* Effects */}
          <div className="mb-3">
            <button className="w-full px-2 py-1 bg-slate-600 hover:bg-slate-500 rounded text-xs flex items-center justify-center gap-1 transition">
              <Zap className="w-3 h-3" />
              FX
            </button>
          </div>
          
          {/* Delete */}
          <button className="w-full px-2 py-1 bg-red-900/50 hover:bg-red-800/50 rounded text-xs text-red-300 flex items-center justify-center gap-1 transition">
            <Trash2 className="w-3 h-3" />
          </button>
        </div>
      ))}
    </div>
  )
}
