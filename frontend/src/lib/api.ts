import type { RecommendationRequest, RecommendationResponse } from "@/types"

export async function fetchRecommendations(
  data: RecommendationRequest
): Promise<RecommendationResponse> {
  const res = await fetch("/api/recommendations", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  })
  if (!res.ok) {
    const err = await res.json().catch(() => null)
    throw new Error(err?.detail || `Error ${res.status}`)
  }
  return res.json()
}
