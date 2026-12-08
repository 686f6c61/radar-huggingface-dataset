# Xylolabs/medgemma-2-E4B-it-MLX-6bit

## Resumen

MedGemma 2 E4B IT es un modelo multimodal instruido desarrollado por Google sobre la arquitectura Gemma 4, orientado a tareas de comprensión de texto e imagen en el ámbito sanitario. Esta ficha concreta describe la cuantización MLX de 6 bits publicada por Xylolabs, que reduce el checkpoint original a 7,021 GB manteniendo visión (SigLIP) y audio (Conformer) en BF16 sin cuantizar. El modelo base es de tipo denso con 4B parámetros efectivos y ventana de contexto de hasta 128K tokens, pensado para despliegue en edge, móvil y entornos locales.

La relevancia de esta versión radica en que permite ejecutar un modelo médico multimodal sobre hardware Apple Silicon mediante MLX, con una pérdida de fidelidad respecto al BF16 original medida en KL de 0,034923 sobre WikiText-2 (93,37 % top-1) y 0,023754 sobre held-out (94,56 % top-1). El autor reporta mejoras sustanciales frente a una cuantización RTN equivalente de 6 bits (reducción del 59,8 % en KL de WikiText-2 y del 66,4 % en held-out) gracias a un calibrado OBS de dos pasadas con refit Gauss-Seidel.

El modelo se distribuye con licencia Health AI Developer Foundations de Google, lo que impone condiciones específicas para uso comercial y clínico. Está disponible en formato safetensors con pesos MLX y se integra con `mlx-vlm` y `mlx-lm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E4B denso), con encoder de visión SigLIP y encoder de audio Conformer |
| Parametros totales | 7.941.100.874 (checkpoint cuantizado; modelo base con 4B efectivos) |
| Parametros activos | No aplica (variante densa E4B) |
| Longitud de contexto | Hasta 128K tokens (modelo base) |
| Tipos de cuantizacion | 6 bits afín MLX (grupo), con visión y audio en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations (HAI-DEF), uso sujeto a términos de Google |
| Formato de pesos | safetensors (formato MLX, `format="mlx"`) |
| Tamano del repositorio | 7,1 GB (payload 7,021 GB / 7.020.894.428 bytes) |
| Libreria | mlx |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Gemma 4 sin modificaciones estructurales: un transformer decoder-only denso de 42 capas con PLE (per-layer embeddings) y compartición de KV. Incorpora un encoder visual SigLIP y un encoder de audio Conformer, lo que lo convierte en un modelo multimodal texto-imagen-audio. La variante E4B está diseñada para despliegue en dispositivos con recursos limitados, mientras que la variante A4B (26B MoE) apunta a servidores hospitalarios.

El proceso de cuantización aplicado por Xylolabs preserva visión y audio en BF16 y cuantiza el LM de texto a 6 bits mediante un calibrado de dos pasadas con Hessianos completos por capa (OBS), ordenación de saliencia por grupo y por activación intra-grupo, y un refit acoplado de `(scale, bias)` con Gauss-Seidel de 4 barridos, con guarda monotónica por fila frente a RTN. El corpus de calibración (128 x 2048 tokens) es multilingüe, técnico y de código, disjunto de los conjuntos de evaluación. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset ni si hubo RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento clínico sobre contenido médico.
- Comprensión de imágenes médicas mediante encoder SigLIP (image-text-to-text).
- Procesamiento de audio mediante encoder Conformer.
- Razonamiento multi-paso orientado a flujos clínicos (el modelo base se describe como "reasoning-capable").
- Conversación multi-turno con contexto de hasta 128K tokens.
- Capacidades multilingües: no confirmadas en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Resumen de hallazgos de imagen médica: el modelo puede recibir una imagen (radiografía, entre otras) y generar un resumen textual de hallazgos, aprovechando el encoder SigLIP preservado en BF16 para mantener fidelidad visual.
- Asistencia a la documentación clínica: generación de notas y resúmenes a partir de texto e imágenes en un mismo turno, con contexto de 128K tokens para historiales extensos.
- Triaje conversacional en edge: despliegue local en portátiles Apple Silicon para clasificar y orientar consultas médicas sin enviar datos a la nube, gracias a los 7 GB del checkpoint cuantizado.
- Prototipado de aplicaciones sanitarias en investigación: evaluación rápida de pipelines multimodal sobre MLX antes de migrar a infraestructura mayor con la variante 26B MoE.
- Procesamiento de audio clínico: transcripción y análisis de consultas grabadas mediante el encoder Conformer, combinado con el LM de texto para extraer entidades.
- Educación médica y simulación: generación de explicaciones y casos de estudio a partir de imágenes de referencia en entornos de formación.
- Investigación en cuantización: uso del checkpoint como referencia para comparar técnicas de cuantización (OBS vs RTN) sobre modelos multimédicos.

## Benchmarks y rendimiento

Evaluación en log-softmax FP32 de PyTorch contra el checkpoint BF16 sin cuantizar, sobre 80 fragmentos de WikiText-2, 39 de chat y 40 held-out, con contexto de 512.

| Build | Tamano | WikiText-2 KL (top-1) | Chat KL (top-1) | Held-out KL (top-1) |
|---|---:|---:|---:|---:|
| Xylolabs 6bit | 7,021 GB | 0,034923 (93,37 %) | 0,013198 (96,60 %) | 0,023754 (94,56 %) |
| Xylolabs MLX 3-bit | 4,568 GB | 0,342485 (76,84 %) | 0,341373 (79,71 %) | 0,334280 (77,44 %) |
| Xylolabs MLX 4-bit | 5,139 GB | 0,161905 (84,03 %) | 0,122656 (88,15 %) | 0,160928 (84,60 %) |
| Xylolabs MLX 8-bit | 8,887 GB | 0,015266 (95,88 %) | 0,005897 (98,12 %) | 0,012237 (96,51 %) |

Frente a `nativ-community/medgemma-2-E4B-it-6bit` (7,021 GB, RTN): reducción del 59,8 % en KL de WikiText-2 (0,034923 vs 0,086856) y del 66,4 % en held-out (0,023754 vs 0,070765). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: alrededor de 7-8 GB para los pesos en 6 bits; añadir margen para KV cache y activaciones (con 128K de contexto el consumo crece de forma notable).
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con al menos 16 GB de memoria unificada; el formato MLX no está pensado para CUDA.
- Cabe en GPU consumer Apple: sí, en equipos con 16 GB o más de memoria unificada; en 8 GB es ajustado y requiere contextos cortos.
- Opciones de despliegue: `mlx-vlm` y `mlx-lm` (comando `python -m mlx_vlm.generate`); no se indica soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs medgemma-2-E4B-it-MLX-6bit | 7,94B (4B efectivos) | 128K | safetensors MLX 6-bit | HAI-DEF | Calibrado OBS, visión/audio en BF16 |
| Xylolabs medgemma-2-E4B-it-MLX-4bit | 4B efectivos | 128K | safetensors MLX 4-bit | HAI-DEF | Menor tamano (5,139 GB), mayor KL |
| Xylolabs medgemma-2-E4B-it-MLX-8bit | 4B efectivos | 128K | safetensors MLX 8-bit | HAI-DEF | Mayor fidelidad (8,887 GB) |
| nativ-community medgemma-2-E4B-it-6bit | 4B efectivos | 128K | 6-bit RTN | HAI-DEF | Peor KL que la versión OBS |
| google/medgemma-2-E4B-it (BF16) | 4B efectivos | 128K | safetensors BF16 | HAI-DEF | Referencia sin cuantizar |

## Limitaciones y advertencias

- Modelo de uso sanitario: no sustituye el juicio clínico; requiere validación y supervisión profesional antes de cualquier uso en producción.
- Riesgo de alucinación inherente a los modelos generativos, especialmente crítico en contexto médico.
- La cuantización a 6 bits introduce degradación medible (KL de 0,034923 en WikiText-2); para aplicaciones sensibles a la fidelidad conviene valorar la versión de 8 bits.
- Idiomas soportados no confirmados en la información disponible; el rendimiento multilingüe puede variar.
- Licencia HAI-DEF con condiciones específicas para uso comercial y clínico; es imprescindible revisar los términos de Google antes de desplegar.
- Formato MLX exclusivo para Apple Silicon; no es portable directamente a CUDA sin reconversión.
- El contexto de 128K incrementa el consumo de memoria de forma significativa; en equipos de 16 GB conviene limitar la ventana.
- Soporte de tool calling y modo thinking no confirmados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-6bit
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Variante 3-bit: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-8bit
- Colección MedGemma 2: https://huggingface.co/collections/google/medgemma-2
- GitHub de Google Health: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigación: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentación HAI-DEF: https://developers.google.com/health-ai-developer-foundations/medgemma
- Términos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Arquitectura Gemma 4: https://gemma.ai/models/gemma-4/
