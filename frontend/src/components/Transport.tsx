import { Play, Pause, SkipBack, SkipForward, Download } from 'lucide-react'

interface TransportProps {
  isPlaying: boolean
  onPlayToggle: () => void
}

export default function Transport({ isPlaying, onPlayToggle }: TransportProps) {
  return (
    <div className="bg-slate-800/50 backdrop-blur border border-slate-700/50 rounded-lg p-4 flex items-center justify-between">
      <div className="flex items-center gap-2">
        <button className="p-2 hover:bg-slate-700 rounded transition">
          <SkipBack className="w-5 h-5" />
        </button>
        <button
          onClick={onPlayToggle}
          className="p-2 bg-amber-500 hover:bg-amber-600 rounded transition"
        >
          {isPlaying ? (
            <Pause className="w-5 h-5 text-white" />
          ) : (
            <Play className="w-5 h-5 text-white" />
          )}
        </button>
        <button className="p-2 hover:bg-slate-700 rounded transition">
          <SkipForward className="w-5 h-5" />
        </button>
      </div>
      
      <div className="flex-1 mx-6 h-1 bg-slate-700 rounded">
        <div className="h-full w-1/3 bg-amber-500 rounded"></div>
      </div>

      <button className="p-2 hover:bg-slate-700 rounded transition flex items-center gap-2">
        <Download className="w-5 h-5" />
        <span className="text-sm">Export</span>
      </button>
    </div>
  )
}
