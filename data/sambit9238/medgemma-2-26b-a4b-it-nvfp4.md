# sambit9238/medgemma-2-26B-A4B-it-NVFP4

## Resumen

MedGemma 2 26B-A4B-it-NVFP4 es un checkpoint cuantizado en NVFP4 (FP4 W4A4) de MedGemma 2 26B-A4B-it, un modelo multimodal de imagen y texto especializado en dominio médico desarrollado originalmente por Google. Esta versión ha sido generada por el usuario sambit9238 mediante NVIDIA Model Optimizer (ModelOpt) 0.49.0, aplicando la misma receta que NVIDIA emplea para su Gemma-4-26B-A4B-NVFP4, pero calibrada con datos clínicos.

El modelo base es una arquitectura Gemma 4 de tipo Mixture of Experts (MoE) con 26.000 millones de parámetros totales y aproximadamente 4.000 millones activos por token (denominación A4B), lo que permite un rendimiento de inferencia propio de un modelo mucho más pequeño. La cuantización solo afecta a los 128 expertos enrutados de cada capa (11.520 lineales en total: 30 capas × 128 expertos × 3 proyecciones), manteniendo en BF16 la atención, el MLP denso, el router, la torre de visión, los embeddings y el `lm_head`.

La relevancia de esta ficha radica en que reduce el checkpoint de 51,6 GB a 18,8 GB (17,5 GiB) y los pesos en memoria GPU de ~48 GiB a 18,1 GiB, con una pérdida de precisión agregada de solo 0,8 puntos en texto y una ganancia de 0,3 puntos en imagen cerrada, además de duplicar el throughput de decodificación (448 tok/s frente a 219 tok/s a 32 peticiones concurrentes). Está pensado para desplegarse con vLLM sobre GPUs NVIDIA Blackwell (B200, GB200, RTX 50xx, GB10) y en equipos como DGX Spark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (Gemma 4), multimodal imagen-texto |
| Parametros totales | 26B (denominacion 26B-A4B; recuento sin verificar segun la plataforma) |
| Parametros activos | ~4B (A4B) |
| Longitud de contexto | 16.384 tokens en la configuracion de servicio recomendada (`--max-model-len 16384`) |
| Tipos de cuantizacion | NVFP4 (FP4 W4A4) en expertos MoE; BF16 en atención, MLP denso, router, normas, embeddings, torre de visión y `lm_head`; KV cache en FP8 E4M3 (cast, escala constante 1.0) |
| Idiomas soportados | no disponible |
| Licencia | `health-ai-developer-foundations` (licencia "other" con enlace a los términos de Google) |
| Formato de pesos | safetensors (librería transformers; repo de 37,6 GB; checkpoint de 18,8 GB / 17,5 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de tipo MoE con 30 capas y 128 expertos enrutados por capa. La torre de visión procesa imágenes y las integra con el flujo de texto (`image-text-to-text`). En esta versión cuantizada, únicamente las proyecciones `gate`, `up` y `down` de los expertos están en NVFP4 (formato E2M1 con bloques de 16, escalas de bloque FP8-E4M3 y escala global FP32); las activaciones de los expertos usan NVFP4 con `input_scale` estática por tensor y calibración por máximo. El resto de componentes permanece en BF16, bit a bit idéntico al original.

La cuantización se realizó con NVIDIA ModelOpt 0.49.0 (`hf_ptq.py`, receta `nvfp4_experts_only-kv_fp8_cast`) sobre 512 muestras de chat médico de hasta 4.096 tokens: medical-o1-reasoning-SFT (160), MedQA-USMLE train (96), MedMCQA train (96), PubMedQA etiquetado (64), ChatDoctor-HealthCareMagic (64) y Medical Meadow WikiDoc (32). No se emplearon ítems de evaluación en la calibración. El layout de tensores coincide exactamente con `nvidia/Gemma-4-26B-A4B-NVFP4`. La model card menciona el uso de etiquetas think con `--reasoning-parser gemma4`, lo que indica soporte de modo de razonamiento en el modelo base.

## Capacidades

- Generación de texto y razonamiento clínico en dominio médico, con modo de razonamiento (etiquetas think) gestionado por el parser `gemma4` de vLLM.
- Comprensión de imágenes médicas en tareas de respuesta cerrada y abierta (radiología, patología, preguntas visuales clínicas).
- Respuesta a preguntas médicas de opción múltiple (MedQA-USMLE, MedMCQA, MMLU médico).
- Generación conversacional multi-turno con plantilla de chat.
- Inferencia con cadenas de razonamiento cortas y formato de respuesta parseable (`Answer: ...`).
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Triaje clínico asistido por imagen: el modelo puede recibir una imagen (por ejemplo, una radiografía) junto con una pregunta de opción múltiple y responder con una cadena de razonamiento corta; su precisión en MedXpertQA MM (44,8% en ambos formatos) y PathVQA (66,2%) lo hace adecuado como segunda opinión, no como diagnóstico autónomo.
- Educación médica y simulacros de examen: con un 87,5% en MedQA-USMLE y un 91,2% en MMLU médico, puede generar explicaciones razonadas para preguntas de licenciatura y servir de tutor interactivo en ventanas de hasta 16.384 tokens.
- Sistemas de soporte a la decisión en entornos con GPU Blackwell: el checkpoint de 18,8 GB cabe en una sola GPU de 24 GB o en un DGX Spark, lo que permite desplegar el modelo en clínicas o laboratorios con hardware local y sin depender de la nube.
- Procesamiento por lotes de literatura biomédica con imágenes: la mejora de throughput (448 tok/s a 32 concurrentes, 2,04× frente a BF16) y la reducción del tiempo de benchmark completo de 116 a 73 minutos lo hacen viable para evaluar grandes volúmenes de ítems (por ejemplo, 5.923 ítems en poco más de una hora).
- Investigación en cuantización de modelos médicos: al publicarse las métricas de fidelidad teacher-forced (95,2% de acuerdo top-1 en texto, tasa de cambio de letra de respuesta del 0,3%) y el ruido de decodificación, sirve como referencia reproducible para estudiar el impacto de NVFP4 en dominios sensibles.
- Integración en pipelines de evaluación clínica automatizada: mediante la API compatible con OpenAI de vLLM (`image_url` en estilo OpenAI) y el parser de razonamiento `gemma4`, se puede conectar a frameworks de evaluación existentes sin cambios en el cliente.
- Chat conversacional con contexto largo para revisión de casos: la ventana de 16.384 tokens permite incluir historiales clínicos extensos junto con una o varias imágenes en una misma conversación.

## Benchmarks y rendimiento

Evaluación pareada BF16 frente a NVFP4 sobre el mismo conjunto congelado de ítems, decodificación greedy (temperatura 0), máximo 2.048 tokens nuevos, prompt de cadena de razonamiento corta y los mismos flags de servidor (`--max-num-seqs 128 --max-logprobs 20 --no-enable-prefix-caching --reasoning-parser gemma4`).

| Benchmark | n | BF16 | NVFP4 | Δ (pt) [IC 95%] |
|---|---|---|---|---|
| MedQA-USMLE (4 opciones, test, todos) | 1273 | 88,9 | 87,5 | −1,4 [−3,0; +0,2] |
| MedMCQA (validación, 2.000 muestreados) | 2000 | 75,4 | 74,0 | −1,5 [−3,0; +0,1] |
| MMLU médico (6 asignaturas, test, todos) | 1089 | 90,2 | 91,2 | +1,0 [−0,3; +2,3] |
| SLAKE-EN sí/no (test) | 355 | 83,7 | 84,8 | +1,1 [−0,8; +3,0] |
| SLAKE-EN abierto (test), exacto / recall de tokens | 706 | 38,0 / 51,8 | 37,0 / 50,1 | −1,0 [−2,3; +0,3] |
| PathVQA sí/no (test, 1.000 muestreados) | 1000 | 66,1 | 66,2 | +0,1 [−2,1; +2,3] |
| MedXpertQA MM (test, 500 muestreados) | 500 | 44,8 | 44,8 | 0,0 [−3,7; +3,7] |
| Todos los de texto (agregado) | 4362 | 83,0 | 82,2 | −0,8 [−1,7; +0,1] |
| Todos los de imagen cerrada (agregado) | 1855 | 63,7 | 64,0 | +0,3 [−1,3; +1,9] |

Fidelidad teacher-forced (determinista, independiente del ruido de decodificación), evaluando las salidas greedy de BF16 sobre 500 ítems (300 de texto, 200 de imagen):

| Métrica | Texto (300 ítems, 96k tokens) | Imagen (200 ítems, 33k tokens) |
|---|---|---|
| Acuerdo top-1 con BF16 | 95,2% | 94,7% |
| KL media (BF16 ‖ NVFP4) por token (aprox. top-20) | 0,036 | 0,030 |
| ΔNLL de tokens BF16 (nats/token) | +0,039 | +0,016 |
| Cambio de letra de respuesta en la posición `Answer:` | 0,3% | 1% (dato parcial en la model card) |

Ruido de decodificación: al reejecutar BF16 contra sí mismo en MedQA cambió el 5,0% de las respuestas (29 ganadas / 29 perdidas, Δ = 0,0); NVFP4 frente a BF16 cambió el 9,4% (46 ganadas / 64 perdidas), de modo que aproximadamente la mitad de los cambios observados se deben al ruido de batching y no a la cuantización.

Rendimiento medido en DGX Spark con vLLM `0.31.1rc1.dev376` (CUDA 13, aarch64):

| Métrica | BF16 original | NVFP4 (este repo) |
|---|---|---|
| Tamaño del checkpoint | 51,6 GB | 18,8 GB (17,5 GiB) |
| Pesos en memoria GPU con vLLM | ~48 GiB | 18,1 GiB |
| Throughput de decodificación a 32 concurrentes | 219 tok/s | 448 tok/s (2,04×) |
| Tiempo total del benchmark (5.923 ítems) | 116 min | 73 min (1,6×) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18,1 GiB solo para pesos en vLLM; con KV cache en FP8 y `--max-model-len 16384` y `--max-num-seqs 64`, añadir varios GiB adicionales según la concurrencia. El checkpoint completo ocupa 18,8 GB en disco (17,5 GiB).
- GPU recomendadas: NVIDIA Blackwell con soporte NVFP4, es decir B200, GB200, RTX 50xx y GB10 (DGX Spark). El modelo requiere hardware capable de NVFP4; no está pensado para GPUs Ampere o Hopper sin conversión previa.
- Cabe en GPU de consumo: sí, en tarjetas de la serie RTX 50xx con al menos 24 GB de VRAM, con margen para KV cache a concurrencias moderadas.
- Opciones de despliegue: vLLM (probado con `0.31.1rc1.dev376` y `0.36.0rc1.dev355`; selecciona automáticamente los kernels `FLASHINFER_CUTLASS` de MoE NVFP4 y KV cache FP8). La librería declarada es transformers, pero la model card solo documenta el servicio con vLLM; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 448 tok/s de decodificación a 32 peticiones concurrentes en DGX Spark; la versión de vLLM `0.36.0rc1.dev355` carga sin cambios y funciona ligeramente más rápido, sin cifra concreta publicada.
- Comando de servicio recomendado: `vllm serve <repo> --served-model-name medgemma --max-model-len 16384 --reasoning-parser gemma4 --max-num-seqs 64`. Las imágenes se envían como partes de contenido `image_url` en estilo OpenAI.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma 2 26B-A4B-it-NVFP4 (este repo) | 26B totales / ~4B activos, cuantizado NVFP4 | 16.384 tokens (configuración de servicio) | Agregado texto 82,2%; imagen cerrada 64,0% | health-ai-developer-foundations | Hugging Face, 295 descargas, 2 likes |
| `google/medgemma-2-26B-A4B-it` (BF16, base) | 26B totales / ~4B activos, BF16 | no disponible | Agregado texto 83,0%; imagen cerrada 63,7% | health-ai-developer-foundations | Hugging Face (modelo base) |
| `nvidia/Gemma-4-26B-A4B-NVFP4` | 26B totales / ~4B activos, NVFP4 | no disponible | no disponible | no disponible | Hugging Face; misma receta y layout, calibración general en lugar de médica |

La comparación con otros modelos médicos de tamaño comparable (por ejemplo, variantes de MedGemma 1 o Med-PaLM) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia `health-ai-developer-foundations`: es una licencia "other" con términos específicos de Google para IA sanitaria; es imprescindible revisar las condiciones antes de cualquier uso comercial o clínico.
- Riesgo de alucinación: como todo modelo de lenguaje en dominio médico, puede generar respuestas plausibles pero incorrectas; los resultados de MedXpertQA MM (44,8%) y SLAKE-EN abierto (38,0% exacto) muestran que las tareas abiertas y complejas siguen siendo difíciles.
- No es un dispositivo médico: la model card y la licencia no lo presentan como herramienta diagnóstica; cualquier uso clínico requiere validación regulatoria y supervisión profesional.
- Dependencia de hardware: solo funciona con GPUs NVIDIA Blackwell con soporte NVFP4; no se documenta compatibilidad con Ampere, Hopper ni aceleradores no NVIDIA.
- Ruido de decodificación: el batching de vLLM no es bit-determinista; en MedQA, reejecutar BF16 contra sí mismo cambia el 5,0% de las respuestas, por lo que comparaciones de una sola pasada deben interpretarse con cautela.
- Idiomas soportados: no disponibles en la información proporcionada; no se puede asumir cobertura multilingüe más allá de lo que indique la documentación del modelo base.
- Contexto limitado a 16.384 tokens en la configuración recomendada; no se documenta si el modelo base soporta ventanas mayores.
- Calibración con datos médicos en inglés (MedQA-USMLE, MedMCQA, PubMedQA, ChatDoctor, WikiDoc), lo que puede introducir sesgos hacia terminología y formatos de EE. UU.
- La cuantización solo afecta a los expertos MoE; el resto en BF16 mantiene el consumo de memoria de atención y torre de visión, por lo que el ahorro total (de ~48 a 18,1 GiB) no escala linealmente con el número de parámetros.
- El recuento de parámetros de la plataforma está sin verificar y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/sambit9238/medgemma-2-26B-A4B-it-NVFP4
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Referencia de receta NVIDIA: https://huggingface.co/nvidia/Gemma-4-26B-A4B-NVFP4
- Términos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
