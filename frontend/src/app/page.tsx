import RecommendationForm from "@/components/RecommendationForm"

export default function Home() {
  return (
    <div className="max-w-lg mx-auto py-6">
      <p className="text-sm text-zinc-500 dark:text-zinc-400 text-center mb-6">
        Ingrese los datos de su terreno para recibir los 3 cultivos más recomendados
      </p>
      <RecommendationForm />
    </div>
  )
}
