interface TrackPanelProps {
  name: string
  volume: number
  onVolumeChange: (volume: number) => void
}

export default function TrackPanel({ name, volume, onVolumeChange }: TrackPanelProps) {
  return (
    <div className="bg-slate-800 p-4 rounded-lg">
      <h3 className="text-sm font-semibold text-slate-300 mb-3">{name}</h3>
      <input
        type="range"
        min="0"
        max="100"
        value={volume * 100}
        onChange={(e) => onVolumeChange(Number(e.target.value) / 100)}
        className="w-full"
      />
    </div>
  )
}
