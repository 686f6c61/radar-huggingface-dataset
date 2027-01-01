# wiltodelta/raiw-text-rewriter-12b

## Resumen
RAIW Text Rewriter 12B es un modelo de reescritura de texto en nine idiomas construido como un ajuste fino (SFT con LoRA + DPO) de google/gemma-4-12B-it, desarrollado por wiltodelta (Victor Kuznetsov) dentro del proyecto remove-ai-watermarks. Su objetivo es la "humanizacion" de texto generado por IA: reescribir borradores manteniendo la fidelidad factual (numeros, fechas, listas y estructura Markdown) mientras se transfiere el estilo hacia registros humanos. Resuelve un problema practico concreto: eliminar marcas estilisticas y patrones de texto sintetico sin alterar el contenido semantico.

El modelo hereda la arquitectura multimodal gemma4_unified de la familia Gemma 4 (11.959.730.224 parametros, pipeline image-text-to-text), con cuantizaciones GGUF, MLX y llama.cpp publicadas. Soporta ingles, ruso, aleman, frances, espanol, portugues, chino, japones y coreano, y se distribuye bajo licencia Apache-2.0. Su relevancia actual radica en el despliegue sencillo en local (6,9 GiB en GGUF Q4_K_M) y en la evaluacion declarada por el autor sobre fidelidad numerica y estilo.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal gemma4_unified (familia Gemma 4, base google/gemma-4-12B-it) |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (max_length 2560 durante el entrenamiento) |
| Tipos de cuantizacion | bf16 (original), GGUF Q4_K_M, MLX 4 bits |
| Idiomas soportados | en, ru, de, fr, es, pt, zh, ja, ko (9 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento
El checkpoint es `gemma4-12b-v11-2-dpo`, derivado de google/gemma-4-12B-it (Apache-2.0, bfloat16, ~23,8 GiB de pesos). El entrenamiento consta de dos etapas. La etapa 1 es un SFT monolingue-multilingue sobre 1.182 pares estrictamente filtrados (AI -> humano autentico pre-2022) en 9 idiomas, con LoRA bf16 de 2 epocas (r = 64, alpha = 128, lr = 1e-4, `completion_only_loss = True`, max_length = 2560). El filtrado combina NLI bidireccional con mDeBERTa-v3 (>= 0,88), fidelidad numerica exacta, preservacion de estructura y eliminacion de copia superficial (trigram_jaccard <= 0,35 en ingles). El eval_loss de esta etapa fue 0,890 y la exactitud media de token 0,791.

La etapa 2 aplica DPO estructural con filtrado factual y de Markdown: 2 epocas con LoRA bf16 (r = 32, alpha = 64, beta = 0,10, lr = 6e-6) sobre 341 pares limpios (323 pares de contraste estructural con fidelidad numerica del 100 % y preservacion de listas, mas 18 pares API con mascara de hechos), alcanzando una exactitud de recompensa de 0,886 y un margen de +0,733. La inferencia recomendada usa la plantilla canonica de Gemma 4 con la instruccion de sistema plegada en el turno de usuario, temperatura 1,0, top_p 0,95 y bfloat16 en CUDA/MPS (0,7 / 0,9 en modo API con mascara de hechos).

## Capacidades
- Reescritura de texto y transferencia de estilo con fidelidad factual: conserva numeros, fechas, listas y distinciones semánticas.
- Humanizacion de texto generado por IA en 9 idiomas, con eliminacion de marcas superficiales de estilo sintetico.
- Modo API con mascara de hechos: preservacion exacta de valores numericos y listas.
- Preservacion de estructura Markdown (encabezados, listas, prefijos).
- Instrucciones en formato conversacional con plantilla Gemma 4 canonica.
- Hereda el pipeline image-text-to-text del modelo base, aunque la model card no documenta tareas de vision.
- Soporte de multiples runtimes: llama.cpp, Ollama, MLX y Transformers.

## Casos de uso
- Limpieza editorial de borradores generados por IA: reescribir articulos manteniendo datos, citas y estructura Markdown antes de publicar.
- Reescritura de informes tecnicos y financieros: preservacion numerica exacta en modo API, adecuado para informes con tablas y porcentajes.
- Localizacion multilingue de contenido: tratamiento de documentos en en, ru, de, fr, es, pt, zh, ja, ko con la misma interfaz de inferencia.
- Integracion en pipelines de Markdown: la CLI remove-ai-watermarks permite procesar ficheros completos en lote desde scripts o CI.
- Despliegue en estaciones de trabajo locales: GGUF Q4_K_M de 6,9 GiB ejecutable en Ollama o llama.cpp sin GPU dedicada.
- Investigacion sobre deteccion de texto sintetico: generacion de corpus reescritos para estudiar detectores estilisticos.
- Enriquecimiento de数据集 de entrenamiento: produccion de variantes estilisticas con contenido controlado para tareas de parafraseo.
- Uso en portatiles Apple Silicon: versiones MLX 4-bit de 6,27 GiB compatibles con memoria unificada de 16 GiB.

## Benchmarks y rendimiento
Datos declarados por el autor en el model-index (todos con `verified: false`):

| Metrica | Valor |
|---|---|
| Non-EN Bidirectional NLI (mDeBERTa-v3), tarea "Factual AI Text Humanization (9 Languages)" | 99,1 |
| API-Mode Exact Numeric & List Preservation (N=18) | 100,0 |
| Live GPTZero 5.0b Human Rate (Real Long Posts & Blogs, N=12) | 50,0 |

Dataset declarado: "RAIW 28-Text H2H + 18-Doc Multilingual API Suite (v11)". No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria para 12B en bf16: se recomienda presupuestar 32 GB de memoria unificada en Mac; pesos ~23,8 GiB.
- 12B a 4 bits (GGUF Q4_K_M): 6,9 GiB de fichero; conviene disponer de unos 10 GB de memoria total incluyendo contexto y aplicaciones.
- 12B MLX 4 bits: 6,27 GiB de fichero.
- Variante 4B: 4,94 GiB en GGUF Q4_K_M y 3,94 GiB en MLX 4 bits, apta para equipos de 8 GB.
- GPU recomendadas: no especificadas en la model card; ejecuta en CUDA/MPS con bfloat16.
- Cabe en GPU de consumo: la variante 4-bit de 12B (~7-10 GB) puede ejecutarse en GPUs de 12 GB o superiores; el bf16 completo requiere al menos 24-32 GB.
- Despliegue: Ollama (`ollama run wiltodelta/ai-text-humanizer`), llama.cpp (GGUF), MLX en Apple Silicon y Transformers (bf16).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| wiltodelta/raiw-text-rewriter-12b | ~12B | no disponible | Apache-2.0 | HF, GGUF, MLX, Ollama | Checkpoint principal, 9 idiomas |
| wiltodelta/raiw-text-rewriter-4b | ~4B | no disponible | Apache-2.0 | HF, GGUF, MLX, Ollama | Version reducida para equipos de 8 GB |
| wiltodelta/raiw-text-rewriter-9b | ~9B | no disponible | Apache-2.0 | HF | Antiguo Qwen3.5-9B, solo para reproducibilidad |
| google/gemma-4-12B-it | ~12B | no disponible | Apache-2.0 | HF | Modelo base sin ajuste de humanizacion |

No hay datos publicados que comparen directamente el rendimiento de estos modelos fuera de los benchmarks del autor.

## Limitaciones y advertencias
- Los tres resultados de benchmark son declarados por el autor y no estan verificados (`verified: false`); la tasa de humanizacion frente a GPTZero 5.0b es solo del 50 % en N=12.
- Riesgo de alucinacion y de cambio de matiz semantico: la propia model card advierte que ambas versiones pueden cometer errores, incluso manteniendo los numeros.
- Los datos de entrenamiento (1.182 pares) son reducidos, lo que puede limitar la generalizacion a dominios no vistos.
- Bidireccionalidad limitada a las 9 lenguas indicadas; el rendimiento en otras lenguas no esta documentado.
- Uso relacionado con evadir detectores de IA: su aplicacion puede chocar con politicas de plataformas editoriales y academicas; la licencia Apache-2.0 no impone restricciones de uso, pero el contexto etico debe valorarse.
- No se documenta comportamiento de contexto largo; el entrenamiento se realizo con max_length 2560.
- El modelo base Gemma 4 tiene licencia Apache-2.0 segun la model card, pero conviene verificar los terminos de Google para el modelo base antes de uso comercial.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/wiltodelta/raiw-text-rewriter-12b
- Demo: https://huggingface.co/spaces/wiltodelta/ai-text-humanizer
- Pagina del proyecto: https://wiltodelta.com/projects/ai-text-humanizer/
- Repositorio remove-ai-watermarks: https://github.com/wiltodelta/remove-ai-watermarks
- Modelo 4B GGUF: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-GGUF
- Modelo 12B humanizer (GGUF/Ollama): https://huggingface.co/wiltodelta/ai-text-humanizer
- Modelo 4B MLX 4-bit: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-mlx-4bit
- Modelo 12B MLX 4-bit: https://huggingface.co/wiltodelta/raiw-text-rewriter-12b-mlx-4bit
- Modelo 4B bf16: https://huggingface.co/wiltodelta/raiw-text-rewriter-12b
- Modelo 12B bf16: https://huggingface.co/wiltodelta/raiw-text-rewriter-12b
- Checkpoint anterior Qwen3.5-9B: https://huggingface.co/wiltodelta/raiw-text-rewriter-9b
- Dataset de evaluacion: https://huggingface.co/datasets/wiltodelta/ai-text-humanizer-bench
- Ollama: https://ollama.com/wiltodelta/ai-text-humanizer
- Herramientas alojadas: https://raiw.cc
- Perfil del autor: https://wiltodelta.com/
