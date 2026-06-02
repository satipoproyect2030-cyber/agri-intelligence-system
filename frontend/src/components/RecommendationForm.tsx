"use client"

import type { RecommendationRequest, RecommendationItem } from "@/types"
import { fetchRecommendations } from "@/lib/api"
import RecommendationResult from "./RecommendationResult"
import { useState } from "react"

const SOIL_TYPES = [
  { value: "arenoso", label: "Arenoso" },
  { value: "arcilloso", label: "Arcilloso" },
  { value: "limoso", label: "Limoso" },
  { value: "franco", label: "Franco" },
] as const

const SEASONS = [
  { value: "verano", label: "Verano" },
  { value: "invierno", label: "Invierno" },
  { value: "otono", label: "Otoño" },
  { value: "primavera", label: "Primavera" },
] as const

export default function RecommendationForm() {
  const [loading, setLoading] = useState(false)
  const [results, setResults] = useState<RecommendationItem[] | null>(null)
  const [error, setError] = useState<string | null>(null)

  async function handleSubmit(e: React.FormEvent<HTMLFormElement>) {
    e.preventDefault()
    setLoading(true)
    setError(null)
    setResults(null)

    const form = new FormData(e.currentTarget)
    const data: RecommendationRequest = {
      lat: parseFloat(form.get("lat") as string),
      lon: parseFloat(form.get("lon") as string),
      soil_type: form.get("soil_type") as RecommendationRequest["soil_type"],
      water_access: form.get("water_access") === "on",
      season: form.get("season") as RecommendationRequest["season"],
    }

    try {
      const res = await fetchRecommendations(data)
      setResults(res.recommendations)
    } catch (err) {
      setError(err instanceof Error ? err.message : "Error desconocido")
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="w-full max-w-md mx-auto space-y-6">
      <form onSubmit={handleSubmit} className="space-y-4">
        <div className="grid grid-cols-2 gap-3">
          <div>
            <label htmlFor="lat" className="block text-sm font-medium mb-1">
              Latitud
            </label>
            <input
              id="lat"
              name="lat"
              type="number"
              step="any"
              required
              defaultValue={-12.0}
              className="w-full px-3 py-2 border border-zinc-300 dark:border-zinc-600 rounded-lg bg-white dark:bg-zinc-800 text-sm"
            />
          </div>
          <div>
            <label htmlFor="lon" className="block text-sm font-medium mb-1">
              Longitud
            </label>
            <input
              id="lon"
              name="lon"
              type="number"
              step="any"
              required
              defaultValue={-77.0}
              className="w-full px-3 py-2 border border-zinc-300 dark:border-zinc-600 rounded-lg bg-white dark:bg-zinc-800 text-sm"
            />
          </div>
        </div>

        <div>
          <label htmlFor="soil_type" className="block text-sm font-medium mb-1">
            Tipo de suelo
          </label>
          <select
            id="soil_type"
            name="soil_type"
            required
            className="w-full px-3 py-2 border border-zinc-300 dark:border-zinc-600 rounded-lg bg-white dark:bg-zinc-800 text-sm"
          >
            {SOIL_TYPES.map((st) => (
              <option key={st.value} value={st.value}>
                {st.label}
              </option>
            ))}
          </select>
        </div>

        <div>
          <label htmlFor="season" className="block text-sm font-medium mb-1">
            Temporada
          </label>
          <select
            id="season"
            name="season"
            required
            className="w-full px-3 py-2 border border-zinc-300 dark:border-zinc-600 rounded-lg bg-white dark:bg-zinc-800 text-sm"
          >
            {SEASONS.map((s) => (
              <option key={s.value} value={s.value}>
                {s.label}
              </option>
            ))}
          </select>
        </div>

        <label className="flex items-center gap-2 text-sm">
          <input
            name="water_access"
            type="checkbox"
            defaultChecked
            className="w-4 h-4 rounded border-zinc-300"
          />
          Acceso a agua
        </label>

        <button
          type="submit"
          disabled={loading}
          className="w-full py-2.5 px-4 bg-green-700 hover:bg-green-800 disabled:bg-green-500 text-white font-medium rounded-lg transition-colors text-sm"
        >
          {loading ? "Analizando..." : "Obtener recomendaciones"}
        </button>
      </form>

      {error && (
        <div className="p-3 bg-red-50 dark:bg-red-900/30 border border-red-200 dark:border-red-800 rounded-lg text-sm text-red-700 dark:text-red-300">
          {error}
        </div>
      )}

      {results && (
        <div className="space-y-3">
          <h2 className="text-lg font-semibold">Cultivos recomendados</h2>
          {results.map((item, i) => (
            <RecommendationResult key={i} item={item} rank={i + 1} />
          ))}
        </div>
      )}
    </div>
  )
}
