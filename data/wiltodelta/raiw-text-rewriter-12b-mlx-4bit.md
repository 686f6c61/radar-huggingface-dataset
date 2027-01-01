# wiltodelta/raiw-text-rewriter-12b-mlx-4bit

## Resumen

RAIW Text Rewriter 12B MLX 4-bit es una cuantización de 4 bits para Apple Silicon del modelo `wiltodelta/raiw-text-rewriter-12b`, un reescritor de texto orientado a la "humanización" de textos generados por IA. Lo publica el desarrollador independiente wiltodelta (Victor Kuznetsov) y deriva del checkpoint base `google/gemma-4-12B-it` con ajuste fino y DPO (checkpoint `gemma4-12b-v11-2-dpo`).

La tarea que aborda es la reescritura con preservación factual: reformular borradores manteniendo nombres, fechas, cifras y relaciones semánticas, mientras se eliminan marcas estilísticas típicas de texto sintético. Es relevante para flujos de publicación y edición que necesitan prosa con estilo más natural sin alterar el contenido, y para pipelines que quieren reducir la detección por herramientas como GPTZero.

Esta variante está empaquetada con `mlx-lm` para macOS en Apple Silicon, con cuantización de 4 bits por grupo (`q_bits=4, q_group_size=64`, 4.501 bpw, 6.27 GiB de pesos). El repo ocupa 6.7 GB y el autor recomienda reservar unos 10 GB de memoria para ejecutarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4, checkpoint base `google/gemma-4-12B-it`); el campo `gemma4_unified` de los tags no se detalla en la información disponible |
| Parametros totales | 12B (según el nombre del modelo y la model card; no se declara un recuento verificado) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit por grupos: `q_bits=4`, `q_group_size=64`, 4.501 bpw, 6.27 GiB de pesos |
| Idiomas soportados | en, ru, de, fr, es, pt, zh, ja, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (6.7 GB de repo); existe GGUF en `wiltodelta/ai-text-humanizer` |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint `wiltodelta/raiw-text-rewriter-12b`, a su vez derivado de `google/gemma-4-12B-it`, lo que lo sitúa en la familia de transformers densos de Gemma 4. El autor identifica el checkpoint final como `gemma4-12b-v11-2-dpo`, lo que indica un ajuste fino seguido de una etapa de optimización de preferencias (DPO) orientada a la reescritura con preservación de hechos. No se publican en la información disponible detalles sobre el volumen de tokens, la composición del dataset o hiperparámetros de entrenamiento.

La cuantización se realizó con `mlx-lm` en 4 bits con tamaño de grupo 64, logrando 4.501 bits por peso y un peso total de 6.27 GiB. El modelo se integra en la herramienta `remove-ai-watermarks` (extra `text-mlx`), que expone el subcomando `remove-ai-watermarks text invisible` para reescribir borradores en Markdown.

## Capacidades

- Generación de texto y reescritura estilística con preservación factual (nombres, fechas, cifras y relaciones semánticas).
- Parafraseo y transferencia de estilo sobre borradores de texto, con énfasis en reducir el registro "sintético".
- Preservación exacta de números y listas en modo API, según el benchmark declarado por el autor.
- Generación conversacional (`text-generation`, pipeline `conversational`).
- Multilingüe en 9 idiomas: inglés, ruso, alemán, francés, español, portugués, chino, japonés y coreano.
- Integración en CLI mediante `remove-ai-watermarks` y backend MLX.

No se documentan en la información disponible capacidades de razonamiento multi-paso, tool calling, uso de agentes, visión o audio.

## Casos de uso

- Edición de artículos de blog: reescribir un borrador Markdown con la CLI (`remove-ai-watermarks text invisible draft.md -o clean.md --rewriter-backend mlx`) para suavizar clichés de IA antes de publicar, manteniendo intactos nombres, fechas y cifras.
- Preservación de datos en informes: el checkpoint declara 100% de acierto en preservación exacta de números y listas en modo API (N=18), lo que lo hace apto para reescribir textos con tablas y cifras donde cualquier alteración numérica sería un error crítico.
- Reescritura multilingüe de corpora: actor que trabaja con documentación o publicaciones en inglés, español, francés, alemán, ruso, portugués, chino, japonés y coreano y quiere homogeneizar un estilo más natural sin traducir.
- Flujos editoriales en equipos con Mac: al ser una cuantización MLX 4-bit con ~6.27 GiB de pesos, permite ejecutar en local en Apple Silicon (con unos 10 GB de memoria recomendados) sin enviar borradores a servicios en la nube.
- Limpieza de texto antes de revisión humana: reescritura previa para eliminar patrones estilísticos repetitivos y dejar una versión base más natural que un editor acabe de pulir.
- Pruebas comparativas de estilometría: utilizarlo como referencia en experimentos sobre detectores de texto generado (la model card cita una tasa del 50% en GPTZero 5.0b con N=12, dato útil para evaluar expectativas realistas).

## Benchmarks y rendimiento

Datos declarados por el autor en `model-index` (no verificados; `verified: false`).

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Humanización factual de texto (9 idiomas) | RAIW 28-Text H2H + 18-Doc Multilingual API Suite (v11) | Non-EN Bidirectional NLI (mDeBERTa-v3), accuracy | 99.1 |
| Humanización factual de texto (9 idiomas) | RAIW 28-Text H2H + 18-Doc Multilingual API Suite (v11) | API-Mode Exact Numeric & List Preservation (N=18), accuracy | 100.0 |
| Humanización factual de texto (9 idiomas) | RAIW 28-Text H2H + 18-Doc Multilingual API Suite (v11) | Live GPTZero 5.0b Human Rate (Real Long Posts & Blogs, N=12), accuracy | 50.0 |

No hay datos de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria para inferencia: el autor recomienda unos 10 GB para el modelo 12B a 4 bits; los pesos ocupan 6.27 GiB, más overhead de MLX y KV cache.
- Plataforma objetivo: macOS en Apple Silicon con Python 3.11-3.14. No está pensado para GPU CUDA ni para `llama.cpp` directamente (existe una variante GGUF separada en `wiltodelta/ai-text-humanizer`).
- En máquinas de 8 GB el autor recomienda usar la variante de 4B (`wiltodelta/raiw-text-rewriter-4b-mlx-4bit`) con borradores cortos.
- Despliegue: MLX (`mlx-lm`) o la CLI `remove-ai-watermarks text invisible ... --rewriter-backend mlx`. Existe una demo ZeroGPU en el Space `wiltodelta/ai-text-humanizer`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `wiltodelta/raiw-text-rewriter-12b-mlx-4bit` | 12B (4 bits, 6.27 GiB) | no disponible | Apache-2.0 | MLX, Apple Silicon | Cuantización MLX del 12B; tarea de reescritura humanizante |
| `wiltodelta/raiw-text-rewriter-12b` | 12B | no disponible | Apache-2.0 | safetensors bf16 | Mismos pesos en precisión completa; referenciado como base |
| `wiltodelta/raiw-text-rewriter-4b-mlx-4bit` | 4B (4 bits) | no disponible | no disponible en la información | MLX, Apple Silicon | Variante compacta para equipos de 8 GB |
| `wiltodelta/raiw-text-rewriter-9b-mlx-4bit` | 9B (4 bits) | no disponible | no disponible en la información | MLX, Apple Silicon | Legado basado en Qwen3.5-9B, para reproducir evaluaciones antiguas |
| `wiltodelta/ai-text-humanizer` (GGUF) | no disponible | no disponible | no disponible en la información | GGUF para Ollama / llama.cpp | Misma tarea, formato GGUF para otros entornos |

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo "puede cometer errores": la reescritura puede alterar el sentido de una frase aun conservando todas las cifras (ejemplo en la model card sobre "second review" vs. "second look").
- Los benchmarks están declarados como no verificados (`verified: false`) y con tamaños de muestra muy pequeños (N=12 y N=18); el 50% de tasa humana en GPTZero 5.0b indica que la humanización no es fiable de forma consistente.
- El modelo se comercializa en parte con la etiqueta `ai-watermark-removal`: su uso puede entrar en conflicto con políticas de plataformas, controles de calidad editorial y requisitos regulatorios de transparencia sobre contenido generado por IA.
- Cuantización 4-bit: previsible pérdida de calidad frente al checkpoint bf16 `raiw-text-rewriter-12b`.
- Solo se ejecuta en macOS/Apple Silicon con MLX; para otros entornos hay que usar la variante GGUF o los pesos bf16.
- No se han documentado límites de contexto, sesgos ni evaluaciones de seguridad; desconfianza de uso en dominios sensibles sin revisión humana.
- Licencia Apache-2.0 favorable al uso comercial, pero el repo base `google/gemma-4-12B-it` lleva la misma licencia según la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wiltodelta/raiw-text-rewriter-12b-mlx-4bit
- Base bf16: https://huggingface.co/wiltodelta/raiw-text-rewriter-12b
- Variante 4B MLX 4-bit: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-mlx-4bit
- Variante legado 9B MLX 4-bit: https://huggingface.co/wiltodelta/raiw-text-rewriter-9b-mlx-4bit
- GGUF / Ollama: https://huggingface.co/wiltodelta/ai-text-humanizer
- Demo ZeroGPU: https://huggingface.co/spaces/wiltodelta/ai-text-humanizer
- GitHub `ai-text-humanizer`: https://github.com/wiltodelta/ai-text-humanizer
- GitHub `remove-ai-watermarks`: https://github.com/wiltodelta/remove-ai-watermarks
- Página del proyecto: https://wiltodelta.com/projects/ai-text-humanizer/
- Herramientas alojadas: https://raiw.cc
