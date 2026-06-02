import type { RecommendationItem } from "@/types"

export default function RecommendationResult({
  item,
  rank,
}: {
  item: RecommendationItem
  rank: number
}) {
  return (
    <div className="p-4 border border-zinc-200 dark:border-zinc-700 rounded-xl bg-white dark:bg-zinc-800 shadow-sm">
      <div className="flex items-center justify-between mb-2">
        <div className="flex items-center gap-2">
          <span className="flex items-center justify-center w-6 h-6 rounded-full bg-green-700 text-white text-xs font-bold">
            {rank}
          </span>
          <h3 className="font-semibold text-lg capitalize">{item.crop}</h3>
        </div>
      </div>

      <div className="grid grid-cols-2 gap-3 text-sm">
        <div>
          <span className="text-zinc-500 dark:text-zinc-400">Ganancia</span>
          <div className="mt-1 h-2 bg-zinc-100 dark:bg-zinc-700 rounded-full overflow-hidden">
            <div
              className="h-full bg-green-600 rounded-full transition-all"
              style={{ width: `${item.profit_score * 100}%` }}
            />
          </div>
          <span className="text-xs text-zinc-500">
            {(item.profit_score * 100).toFixed(0)}%
          </span>
        </div>
        <div>
          <span className="text-zinc-500 dark:text-zinc-400">Riesgo</span>
          <div className="mt-1 h-2 bg-zinc-100 dark:bg-zinc-700 rounded-full overflow-hidden">
            <div
              className="h-full bg-amber-500 rounded-full transition-all"
              style={{ width: `${item.risk_score * 100}%` }}
            />
          </div>
          <span className="text-xs text-zinc-500">
            {(item.risk_score * 100).toFixed(0)}%
          </span>
        </div>
      </div>

      <p className="mt-2 text-sm text-zinc-600 dark:text-zinc-300">
        {item.reason}
      </p>
    </div>
  )
}
