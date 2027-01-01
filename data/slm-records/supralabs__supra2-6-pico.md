# SLM-Records/SupraLabs__Supra2.6-Pico

## Resumen

Supra2.6-Pico es un modelo de lenguaje de tipo "tiny" desarrollado por SupraLabs y publicado en Hugging Face bajo el identificador SLM-Records/SupraLabs__Supra2.6-Pico. Con 2.972.496 parámetros únicos (2.382.672 no pertenecientes a los embeddings), está diseñado como un experimento de arquitectura híbrida a escala extrema y como modelo base preentrenado desde cero sobre un corpus de casi 10.000 millones de tokens.

Su relevancia reside en la arquitectura: combina 6 bloques de gated-delta-net (GDN-2), un mecanismo de atención lineal con recurrencia de tiempo lineal, con 2 bloques de grouped-query attention (GQA) con compuerta sigmoide, todo ello con attention residuals que permiten a cada capa leer los outputs de todas las capas anteriores mediante un softmax aprendido. La ventana de contexto es de 1.024 tokens, el vocabulario es de 4.096 tokens (BPE) y el modelo está entrenado únicamente en inglés.

El propio autor advierte explícitamente en la model card que a esta escala el modelo no es utilizable como asistente general, chatbot ni para ninguna tarea de producción. Sirve como pieza de investigación para estudiar recetas de entrenamiento (destaca el uso del optimizador Muon) y mezclas de datos en modelos sub-3M de parámetros, y aparece etiquetado para el Open SLM Leaderboard.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: 8 capas con patrón `[GDN-2, GDN-2, GDN-2, gated GQA] × 2` (atención lineal recurrente + atención global), con attention residuals |
| Parámetros totales | 2.972.496 únicos (3.562.320 almacenados en disco, al estar el embedding de 589.824 parámetros atado al LM head y contado dos veces); 2.382.672 no pertenecientes a embeddings |
| Parámetros activos | No es MoE; no aplica |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantización | No se documentan cuantizaciones (pesos en fp32, entrenado con bf16 autocast). El repo incluye `model.pt` (11,9 MB) y `model.safetensors` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.pt` (PyTorch) y `model.safetensors` (155 tensores, LM head atado almacenado una sola vez) |

Detalles adicionales: `d_model` 144, FFN hidden 352 con SwiGLU, 3 cabezas GDN-2 por capa con kernel de convolución 4, GQA con 3 cabezas de query y 1 cabeza KV (`head_dim` 48), RoPE en 24 dimensiones, q/k RMSNorm, norm pre-RMSNorm, embeddings de entrada y salida atados.

## Arquitectura y entrenamiento

El modelo consta de 8 bloques agrupados en dos grupos idénticos de cuatro capas. Cada grupo tiene tres bloques GDN-2 seguidos de un bloque GQA con compuerta sigmoide, de modo que 6 de las 8 capas son recurrencia de tiempo lineal y 2 llevan atención global. La recurrencia GDN-2 usa borrado/escritura por canal con decaimiento logarítmico por canal, implementada con el kernel fragmentado (chunked) de `fla`. Los attention residuals permiten a cada capa, mediante una query y un softmax aprendido, mezclar los outputs de todas las capas anteriores.

El entrenamiento se realizó desde cero sobre 9.998.172.160 tokens, con 262.144 tokens por paso (batch 256 × 1.024) y 38.140 pasos. El optimizador es Muon para matrices 2-D (lr 0,02, momentum 0,95, 5 pasos de Newton-Schulz) combinado con AdamW para embeddings y norms (lr 6e-3, β 0,9/0,95), warmup lineal de 10.000 pasos, clipping de gradiente 1,0, precisión bf16 autocast con pesos maestros en fp32, semilla 0 y hardware de 1× RTX Pro 6000 Blackwell con 20 vCPU. Cada fuente del dataset se recorre como máximo una época. La mezcla ponderada: ClimbMix 36,3 % (3,63B tokens), Cosmopedia v2 19,5 % (1,95B), Ultra-FineWeb L2 HQ 19,5 % (1,95B), TXT360-v2 web-high-medium 13,6 % (1,36B), open-web-math 5,1 % (0,51B), OpenMathInstruct-2 4,8 % (0,48B), NuminaMath-CoT 0,53 % (0,053B), TinyStories 0,48 % (0,048B), OpenStax 0,10 % (0,010B), orca-math-word-problems-200k 0,10 % (0,010B) y GSM8K 0,004 % (0,0004B). No se menciona RLHF ni DPO: es un modelo base. La model card incluye una disculpa por "benchmaxing" accidental en la versión 2.5 Pico.

## Capacidades

- Generación y completado de texto en inglés sobre un contexto de 1.024 tokens.
- Modelo base preentrenado: no incorpora ajuste por instrucciones, RLHF diferencial ni DPO.
- Razonamiento y matemáticas elementales muy limitados, con datos matemáticos en el corpus (open-web-math, OpenMathInstruct-2, NuminaMath-CoT, GSM8K).
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni razonamiento multi-paso fiables.
- No dispone de visión, audio ni modo de razonamiento extendido.
- Soporte multilingüe limitado al inglés.
- Capacidad de atención lineal (GDN-2) en 6 capas, relevante para inspección experimental de mecanismos recurrentes.
- El autor señala que no serve para tareas de producción.

## Casos de uso

- Investigación en arquitecturas híbridas: analizar el comportamiento de bloques GDN-2 frente a bloques GQA en un modelo de menos de 3M de parámetros, útil para estudios de escalado y ablaciones de mecanismos lineales.
- Estudio de recetas de optimización: reproducir el uso de Muon en matrices 2-D con AdamW en embeddings y norms, con una configuración de 38.140 pasos y hardware de una sola GPU Blackwell.
- Experimentos de mezclas de datos en modelos diminutos: replicar la proporción de ClimbMix, Cosmopedia, Ultra-FineWeb y corpus matemáticos para medir el impacto en benchmarks de baja complejidad.
- Benchmarking educativo y didáctico: servir de referencia para ilustrar conceptos de atención lineal, GQA, attention residuals y embeddings atados en cursos o tutoriales de IA.
- Evaluación comparativa en Open SLM Leaderboard: usar el checkpoint como punto de comparación en la categoría sub-3M con las métricas declaradas.
- Pruebas de integración de kernels `fla-core`: validar el kernel chunked de GDN-2 en Triton y su versión pura en PyTorch (`model_h_local.py` + `gdn2_ref.py`) para despliegues en CPU.
- Completado de texto exploratorio en inglés: ejemplos cortos como "The capital of France is" para demostrar el pipeline de carga con `model.pt` y `tokenizer.json`.

## Benchmarks y rendimiento

Se han publicado resultados en la model card. Evaluación con conjuntos completos y puntuación por log-likelihood con normalización por longitud (`acc_norm`):

| Benchmark | Score (acc_norm) | Ítems |
|---|---|---|
| HellaSwag | 26,40 | 10.042 |
| ARC-Easy | 33,54 | 2.376 |
| ARC-Challenge | 23,21 | 1.172 |
| PIQA | 56,09 | 1.838 |
| Arithmark-3 | 38,10 | 1.000 |
| Index compuesto | 8,192 | — |

La fórmula del índice es ( N(HellaSwag, 25) + N(ARC mean, 25) + N(PIQA, 50) + 0,65 · N(Arithmark-3, 25) ) / 3,65, con N(v, c) = 100 · (v − c) / (100 − c). Para el mismo checkpoint, `acc` bruto: HellaSwag 26,49, ARC-Easy 33,50, ARC-Challenge 17,92, PIQA 56,91, Arithmark-3 38,10. No se ofrecen comparaciones frente a otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 12 MB con fp32 (11,9 MB de pesos) más activaciones mínimas para 1.024 tokens; el modelo cabe holgadamente en cualquier GPU consumer, incluida una iGPU o una RTX 4060.
- GPU recomendadas: RTX Pro 6000 Blackwell fue la usada para entrenamiento; para inferencia basta cualquier GPU consumer o CPU moderna.
- Cabe en consumer GPU: sí, sin restricciones; también en CPUs por `model_h_local.py` y `gdn2_ref.py` (PyTorch puro).
- Opciones de despliegue: carga directa con PyTorch y `tokenizers`; `fla-core` 0.6.0 para el kernel Triton de GDN-2. No hay GGUF ni integrales declaradas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Supra2.6 Pico | 2.972.496 | 1.024 | en | Apache 2.0 | Híbrido GDN-2/GQA, base preentrenado |
| No hay alternativas equivalentes documentadas en la información disponible | — | — | — | — | — |

La información proporcionada no incluye otros modelos comparables de la misma categoría sub-3M con contexto y licencia verificado.

## Limitaciones y advertencias

- El propio autor advierte que "a esta escala, no es utilizable como asistente general, chatbot ni para ninguna tarea de producción".
- Riesgo de alucinación máximo: sin ajuste por instrucciones ni alineación (sin RLHF ni DPO).
- Contexto muy limitado: solo 1.024 tokens.
- Vocabulario reducido (4.096 tokens BPE), lo que degrada la cobertura léxica y los costes por token.
- Solo inglés; sin capacidades multilingües.
- Sin tool calling, agentes ni modo de razonamiento extendido.
- Sesgos de los datasets web y matemáticos (ClimbMix, Ultra-FineWeb, TXT360-v2, etc.) heredados en el preentrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no es funcional para tareas comerciales reales.
- La model card menciona un incidente de "benchmaxing" accidental en la versión 2.5 Pico; no hay datos sobre impacto en esta versión.
- El embedding está atado al LM head y en `model.pt` aparece duplicado; al cargar `model.safetensors` debe hacerse con `strict=False`.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/SupraLabs__Supra2.6-Pico
- Modelo base completo en datasets citados (repositorios):
  - https://huggingface.co/datasets/karpathy/climbmix-400b-shuffle
  - https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
  - https://huggingface.co/datasets/openbmb/Ultra-FineWeb
  - https://huggingface.co/datasets/IFM/TxT360-v2
  - https://huggingface.co/datasets/open-web-math/open-web-math
  - https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
  - https://huggingface.co/datasets/project-numina/NuminaMath-CoT
  - https://huggingface.co/datasets/roneneldan/TinyStories
  - https://huggingface.co/datasets/crumb/openstax-text
  - https://huggingface.co/datasets/microsoft/orca-math-word-problems-200k
  - https://huggingface.co/datasets/openai/gsm8k
- No se encontraron papers, blogs, repositorios de código independientes ni demos en la información proporcionada.
