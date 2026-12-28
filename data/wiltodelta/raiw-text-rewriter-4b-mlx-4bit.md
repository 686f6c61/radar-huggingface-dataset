# wiltodelta/raiw-text-rewriter-4b-mlx-4bit

## Resumen

Raiw text rewriter 4B MLX 4-bit es una cuantización en 4 bits para Apple Silicon del modelo `wiltodelta/raiw-text-rewriter-4b`, un rewriter de texto en inglés orientado a reescribir borradores para eliminar marcas estilísticas habitualmente asociadas a texto generado por IA ("humanización" de texto) manteniendo la fidelidad factual. Lo publica el usuario de Hugging Face `wiltodelta` y se distribuye bajo licencia Apache-2.0.

El modelo base deriva de `google/gemma-4-E4B-it` según declara el autor en la model card, y este checkpoint cuantizado está pensado para ejecutarse en macOS sobre Apple Silicon mediante la librería MLX, con un tamaño de pesos de 3,94 GiB (`q_bits=4, q_group_size=64`). La model card recomienda usarlo cuando la memoria es escasa, por ejemplo en un Mac de 8 GB con borradores cortos.

Su relevancia práctica radica en que ofrece una alternativa local y ligera a servicios en la nube para reescritura de texto multilingüe (tags e ingress de idiomas: en, ru, de, fr, es, pt, zh, ja, ko), integrándose en el ecosistema de la herramienta `remove-ai-watermarks` y con versiones GGUF y MLX de distintos tamaños publicadas por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo Gemma 4 (modelo base `google/gemma-4-E4B-it`, según model card); detalles de capas y atención no disponibles |
| Parametros totales | No disponible (el autor no publica número de parámetros; el nombre comercial es "4B", pero no se ofrece el dato verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits MLX (`q_bits=4, q_group_size=64`, 3,94 GiB) |
| Idiomas soportados | en, ru, de, fr, es, pt, zh, ja, ko (según tags de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con formato MLX (librería `mlx`); existe variante GGUF en `wiltodelta/raiw-text-rewriter-4b-GGUF` |

## Arquitectura y entrenamiento

El checkpoint es una cuantización de 4 bits (grupo de 64) del modelo `wiltodelta/raiw-text-rewriter-4b`, que a su vez parte de `google/gemma-4-E4B-it` (Apache-2.0), según indica la propia model card. La cuantización está orientada a MLX, el framework de Apple para ejecutar modelos en Apple Silicon.

La model card indica que el checkpoint corresponde a la iteración `gemma4-e4b-v11-2-dpo`, lo que sugiere un ajuste con DPO (Direct Preference Optimization) sobre el modelo Gemma 4 E4B instruct. No se proporcionan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni detalles sobre innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). El dataset asociado publicado por el autor es `wiltodelta/ai-text-humanizer-bench`, que parece ser un banco de evaluación del task de humanización de texto.

## Capacidades

- Generación y reescritura de texto en modo conversacional (`pipeline_tag: text-generation`), orientada a reescribir borradores conservando los hechos y cifras originales.
- Eliminación de "marcas" estilísticas asociadas a texto generado por IA (tarea etiquetada como `humanizer` / `ai-text-humanizer` / `remove-ai-watermarks`).
- Multilingüe declarado en 9 idiomas: inglés, ruso, alemán, francés, español, portugués, chino, japonés y coreano.
- Ejecución local en Apple Silicon mediante MLX, con integración en la CLI `remove-ai-watermarks` (`--rewriter-backend mlx`).
- Formato compacto (4-bit, 3,94 GiB) pensado para entornos con poca memoria.
- No se documentan en la información disponible capacidades de visión, audio, tool calling, function calling ni agentes.

## Casos de uso

- Reescritura local de borradores en un Mac: usar la CLI `remove-ai-watermarks text invisible draft.md -o clean.md --rewriter-backend mlx --rewriter-model wiltodelta/raiw-text-rewriter-4b-mlx-4bit` para reelaborar un texto manteniendo los datos factuales; es adecuado porque el modelo está cuantizado a 4 bits (3,94 GiB) y se ejecuta sin GPU dedicada.
- Equipos con Mac de 8 GB: la model card recomienda explícitamente esta variante de 4 bits para memoria ajustada con borradores cortos, ya que deja margen para el sistema operativo.
- Flujos de publicación editorial: reescribir notas de prensa o resúmenes generados automáticamente para reducir marcas estilísticas de IA antes de publicar en inglés.
- Evaluación e investigación en humanización de texto: usar el modelo como baseline dentro del banco `wiltodelta/ai-text-humanizer-bench` y comparar con la variante 12B MLX 4-bit del mismo autor.
- Documentación técnica multilingüe: reescribir borradores en inglés, español, francés, alemán, portugués, ruso, chino, japonés o coreano cuando se trabaja con textos multilingües y se quiere una variante local sin llamadas a API externas.
- Integración en pipelines de contenido con Ollama / `llama.cpp`: usar la variante GGUF (`wiltodelta/raiw-text-rewriter-4b-GGUF` o `ollama.com/wiltodelta/ai-text-humanizer:4b`) cuando el entorno no es Apple Silicon, manteniendo la misma familia de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card referencia un leaderboard interactivo (`wiltodelta/ai-text-humanizer-leaderboard`) y un dataset de evaluación (`wiltodelta/ai-text-humanizer-bench`), pero no se incluyen cifras numéricas en los datos proporcionados.

## Requisitos de hardware

- VRAM equivalente: los pesos ocupan 3,94 GiB en 4 bits MLX (grupo de 64); el consumo total dependerá de la longitud de la ventana de contexto y del runtime, pero la model card sugiere viabilidad en un Mac de 8 GB con borradores cortos.
- GPU/plataforma recomendada: Apple Silicon con macOS y Python 3.11–3.14 (librería `mlx`).
- Compatibilidad con GPU de consumo: diseñado para Apple Silicon (Mac de 8 GB o superior); no se documenta compatibilidad con GPUs NVIDIA en esta variante.
- Opciones de despliegue: MLX en Apple Silicon; para Ollama / `llama.cpp` se ofrece la variante GGUF (`ollama.com/wiltodelta/ai-text-humanizer:4b`, `wiltodelta/raiw-text-rewriter-4b-GGUF`); integración CLI mediante `remove-ai-watermarks[text-mlx]`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| wiltodelta/raiw-text-rewriter-4b-mlx-4bit | No disponible ("4B" en nombre comercial) | No disponible | MLX 4-bit, 3,94 GiB | Apache-2.0 | Variante compacta para Apple Silicon |
| wiltodelta/raiw-text-rewriter-4b | No disponible | No disponible | bf16 (pesos completos) | Apache-2.0 | Modelo base del que deriva esta cuantización |
| wiltodelta/raiw-text-rewriter-12b-mlx-4bit | No disponible ("12B" en nombre comercial) | No disponible | MLX 4-bit, 6,27 GiB | Apache-2.0 (según repo) | Variante "flagship" del mismo autor |
| google/gemma-4-E4B-it | No disponible | No disponible | safetensors bf16 | Apache-2.0 (indicado en la model card) | Modelo base declarado por el autor |

No se dispone de benchmarks publicados en la información proporcionada para comparar rendimiento numérico entre estas variantes.

## Limitaciones y advertencias

- La propia model card advierte de que el modelo puede cometer errores: una reescritura puede alterar el significado aunque conserve los números (por ejemplo, cambiar si una segunda revisión ya ocurrió o está pendiente). Conviene revisar manualmente los resultados en contextos sensibles.
- No hay benchmarks numéricos publicados en la información disponible que permitan estimar calidad frente a otras variantes o frente al modelo base bf16.
- La cuantización a 4 bits introduce pérdida de precisión respecto a los pesos bf16 del modelo base; la model card recomienda esta variante cuando la memoria es escasa, no como opción por defecto para máxima calidad.
- La longitud de contexto no está documentada, lo que limita el diseño de pipelines que dependan de ventanas largas.
- Riesgo de alucinación: al ser un modelo de reescritura generativa, puede introducir o eliminar matices factuales; no se documentan mecanismos de verificación automática.
- Sesgos: no se documentan análisis de sesgos en la información disponible.
- Soporte multilingüe declarado en metadatos y tags (9 idiomas), pero la model card está redactada en inglés y los ejemplos son en inglés; no se aportan evaluaciones por idioma.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y avisos, pero conviene revisar las condiciones del modelo base `google/gemma-4-E4B-it` declaradas por el autor.
- Entorno: la variante MLX requiere macOS sobre Apple Silicon y Python 3.11–3.14; en otros entornos hay que usar la variante GGUF.
- Nombre comercial "4B": el número de parámetros no está verificado en la información proporcionada; no debe tomarse como dato firme para planificación de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-mlx-4bit
- Modelo base (bf16): https://huggingface.co/wiltodelta/raiw-text-rewriter-4b
- Variante GGUF: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-GGUF
- Variante 12B MLX 4-bit: https://huggingface.co/wiltodelta/raiw-text-rewriter-12b-mlx-4bit
- Modelo base original (según model card): `google/gemma-4-E4B-it` (Apache-2.0)
- Dataset de evaluación: https://huggingface.co/datasets/wiltodelta/ai-text-humanizer-bench
- Leaderboard / benchmark interactivo: https://huggingface.co/spaces/wiltodelta/ai-text-humanizer-leaderboard
- Demo: https://huggingface.co/spaces/wiltodelta/ai-text-humanizer
- Ollama: https://ollama.com/wiltodelta/ai-text-humanizer:4b
- GitHub (proyecto): https://github.com/wiltodelta/ai-text-humanizer
- GitHub (herramienta CLI): https://github.com/wiltodelta/remove-ai-watermarks
- Página del proyecto: https://wiltodelta.com/projects/ai-text-humanizer/
- Sitio auxiliar: https://raiw.cc
