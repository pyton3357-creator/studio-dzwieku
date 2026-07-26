import { Upload } from 'lucide-react'
import { useState } from 'react'

interface FileUploaderProps {
  onUpload: (trackData: any) => void
}

export default function FileUploader({ onUpload }: FileUploaderProps) {
  const [uploading, setUploading] = useState(false)
  const [error, setError] = useState<string | null>(null)

  const handleFileChange = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0]
    if (!file) return

    setUploading(true)
    setError(null)

    try {
      const formData = new FormData()
      formData.append('file', file)

      const response = await fetch('/api/audio/upload', {
        method: 'POST',
        body: formData,
      })

      if (!response.ok) throw new Error('Upload failed')

      const data = await response.json()
      onUpload({
        filename: data.filename,
        filepath: data.filepath,
        volume: 1.0,
        pan: 0.0,
        muted: false,
      })
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Upload failed')
    } finally {
      setUploading(false)
    }
  }

  return (
    <div className="bg-slate-800/50 backdrop-blur border border-slate-700/50 rounded-lg p-4">
      <label className="flex flex-col items-center justify-center cursor-pointer border-2 border-dashed border-slate-600 rounded-lg p-6 hover:border-amber-500/50 transition">
        <Upload className="w-8 h-8 text-slate-400 mb-2" />
        <span className="text-sm font-medium text-slate-300">
          {uploading ? 'Uploading...' : 'Upload Audio'}
        </span>
        <input
          type="file"
          accept="audio/*"
          onChange={handleFileChange}
          disabled={uploading}
          className="hidden"
        />
      </label>
      {error && <p className="text-xs text-red-400 mt-2">{error}</p>}
    </div>
  )
}
