export interface RecommendationRequest {
  lat: number
  lon: number
  soil_type: "arenoso" | "arcilloso" | "limoso" | "franco"
  water_access: boolean
  season: "verano" | "invierno" | "otono" | "primavera"
}

export interface RecommendationItem {
  crop: string
  profit_score: number
  risk_score: number
  reason: string
}

export interface RecommendationResponse {
  recommendations: RecommendationItem[]
}
