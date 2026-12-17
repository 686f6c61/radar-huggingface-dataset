# orca-zhang/SonicJev-27B

## Resumen

SonicJev-27B es un modelo de decisión y enrutamiento de herramientas (tool routing) multimodal desarrollado por orca-zhang, obtenido mediante destilación del modelo Cloudflare/clef-2 (57B) sobre el modelo base Qwen/Qwen3.5-27B. A diferencia de un LLM generativo convencional, SonicJev sustituye la decodificación token a token por una cabeza de lectura lineal de 24 vías (`tool-route.json`) que evalúa texto, estado estructurado, imágenes y vídeo de múltiples fotogramas en un único pase forward, devolviendo probabilidades calibradas.

El modelo está pensado para eliminar la latencia asociada a generar JSON o prosa para elegir una herramienta, clasificar una imagen o aplicar una barrera de seguridad (guardrail). La versión de 27B se comprime con SLIM-Q (Sensitivity- and Layer-Informed Mixed Quantization), una técnica de cuantización mixta que combina la energía de activación de `imatrix` con priors de sensibilidad arquitectónica para producir GGUF en `IQ2_XS` sin degradar la calibración de la cabeza de lectura.

Es relevante ahora porque demuestra que un modelo de decisión especializado puede alcanzar el 100% en el conjunto de enrutamiento de herramientas (`eval.json`) y en las pruebas de visión y razonamiento temporal de vídeo, manteniéndose compatible con el runtime estándar `qwen35` de `llama.cpp` y `llama-server` sin parches personalizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (derivada de Qwen3.5-27B) con cabeza de lectura lineal de 24 vías para decisión y enrutamiento |
| Parametros totales | 26.895.998.464 (26,9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XS (GGUF publicado para esta variante); el proyecto SLIM-Q contempla IQ3_XS e IQ4_XS en otras variantes |
| Idiomas soportados | en, zh (evaluación zero-shot en 20 idiomas `sib200` reportada para las variantes 0.8B/2B/4B) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF (con `mmproj` para multimodal) |

## Arquitectura y entrenamiento

SonicJev-27B parte de Qwen/Qwen3.5-27B y se afina como modelo de decisión multimodal. En lugar de generar texto, incorpora una cabeza de lectura lineal de 24 vías (`tool-route.json`) que produce probabilidades calibradas en un único pase forward sobre texto, estado estructurado, imágenes y vídeo de 4 fotogramas. La supervisión proviene de las distribuciones de probabilidad soft de Cloudflare/clef-2 (57B), destiladas en cuatro dominios: enrutamiento de herramientas, clasificación general y guardrails, clasificación de visión y razonamiento temporal sobre vídeo.

La compresión se realiza con SLIM-Q, que usa la energía de activación de `imatrix` junto con priors de sensibilidad por capa (`scripts/auto_quant_plan.py`) para asignar precisión mixta a los pesos. El resultado es un GGUF `IQ2_XS` de 10.123,1 MiB más un `mmproj` de 884,6 MiB, ejecutable en el runtime `qwen35` estándar de `llama.cpp` y `llama-server` sin modificaciones. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Decisión y enrutamiento de herramientas en un solo pase, con salida de probabilidades calibradas en lugar de texto generado.
- Clasificación general y guardrails (categorización de contenido, detección de temas).
- Clasificación de imágenes (visión) en tareas como `beans` y `cifar10`.
- Razonamiento temporal sobre vídeo de 4 fotogramas.
- Evaluación multimodal de texto más imagen más vídeo en una misma pasada.
- Capacidad multilingüe: inglés y chino declarados; evaluación zero-shot en 20 idiomas reportada para variantes menores.
- Compatibilidad con `llama.cpp` y `llama-server` mediante el runtime `qwen35` estándar.
- Soporte de cuantización GGUF con `mmproj` para despliegue en CPU y GPU.
- No se documenta soporte explícito de tool calling generativo, agentes multi-paso ni modo de razonamiento extendido, dado que el modelo sustituye la generación por una lectura lineal.

## Casos de uso

- Enrutamiento de herramientas en asistentes: el modelo evalúa la consulta del usuario y devuelve la probabilidad de cada una de las 24 rutas en un único pase, eliminando la latencia de generar JSON; en `eval.json` alcanza 11/11 (100%).
- Guardrails y moderación de contenido: clasifica entradas de texto e imagen para filtrar contenido antes de llegar a un LLM generativo, con 19/20 (95%) en el conjunto general `ag_news`+`sst2`.
- Clasificación de imágenes en pipelines de visión: con 20/20 (100%) en `beans`+`cifar10`, sirve para etiquetar imágenes en producción sin coste de decodificación autoregresiva.
- Análisis temporal de vídeo: con 20/20 (100%) en razonamiento temporal de 4 fotogramas, es adecuado para detectar eventos o cambios en secuencias cortas de vídeo.
- Clasificación de intenciones y emociones en conversaciones: con 68% en DAIR Emotion y 88% en MASSIVE 1.1, puede alimentar sistemas de enrutamiento de diálogo y análisis de sentimiento.
- Evaluación de respuestas y jueces automáticos: con 72% en JudgeBench y 68% en RAGTruth, puede actuar como componente de verificación en pipelines de RAG.
- Despliegue en entornos con recursos limitados: el GGUF `IQ2_XS` de ~10 GiB permite ejecutar la variante de 27B en GPU de gama alta o en CPU con `llama.cpp`, manteniendo el 100% en enrutamiento.

## Benchmarks y rendimiento

Resultados publicados por el autor (checkpoints más recientes, conjuntos held-out):

| Modelo | Base | Cuantización SLIM-Q | Tamaño GGUF | `mmproj` | Tool-Route (`eval.json`) | General (`ag_news`+`sst2`) | Visión (`beans`+`cifar10`) | Vídeo temporal (4 fotogramas) |
|---|---|---|---|---|---|---|---|---|
| SonicJev-0.8B | Qwen3.5-0.8B | IQ3_XS | 427,5 MiB | 195,5 MiB | 7/11 (63,6%) | 16/20 (80,0%) | 20/20 (100,0%) | 20/20 (100,0%) |
| SonicJev-2B | Qwen3.5-2B | IQ4_XS | 1.173,4 MiB | 637,3 MiB | 9/11 (81,8%) | 18/20 (90,0%) | 19/20 (95,0%) | 20/20 (100,0%) |
| SonicJev-4B | Qwen3.5-4B | IQ4_XS | 2.483,2 MiB | 641,3 MiB | 10/11 (90,9%) | 19/20 (95,0%) | 19/20 (95,0%) | 20/20 (100,0%) |
| SonicJev-9B | Qwen3.5-9B | IQ3_XS | 4.097,8 MiB | 875,6 MiB | 11/11 (100,0%) | 20/20 (100,0%) | — | — |
| SonicJev-27B | Qwen3.5-27B | IQ2_XS | 10.123,1 MiB | 884,6 MiB | 11/11 (100,0%) | 19/20 (95,0%) | 20/20 (100,0%) | 20/20 (100,0%) |

Benchmarks de decisión en 10 suites (`scripts/eval_10_benchmarks.py`, n=50 por suite):

| Modelo | BBH | Financial PhraseBank | JudgeBench | RAGTruth | WinoGrande | JevBench (hard) | Banking77 | MASSIVE 1.1 | AG News | DAIR Emotion |
|---|---|---|---|---|---|---|---|---|---|---|
| Original Jev (publicado) | 94,3% | 77,0% | 78,6% | 77,3% | 90,7% | 74,1% | 80,3% | 81,7% | 91,0% | 48,0% |
| SonicJev-0.8B | 45,8% | 32,0% | 44,0% | 38,0% | 50,0% | 26,0% | 32,0% | 56,0% | 90,0% | 82,0% |
| SonicJev-2B | 60,4% | 48,0% | 70,0% | 44,0% | 52,0% | 22,0% | 42,0% | 54,0% | 98,0% | 46,0% |
| SonicJev-4B | 54,2% | 62,0% | 74,0% | 38,0% | 62,0% | 24,0% | 22,0% | 72,0% | 94,0% | 60,0% |
| SonicJev-9B | 64,6% | 62,0% | 80,0% | 40,0% | 66,0% | 24,0% | 22,0% | 84,0% | 98,0% | 62,0% |
| SonicJev-27B | 72,9% | 74,0% | 72,0% | 68,0% | 82,0% | 34,0% | 34,0% | 88,0% | 98,0% | 68,0% |

Throughput publicado: SonicJev-9B en A100 `pp512` alcanza 4.020,6 tok/s; SonicJev-27B se mide en A100 CUDA (sin cifra de throughput detallada en la información disponible). En comparativa de latencia sobre 8 hilos de CPU y RTX 4060, SonicJev-0.8B registra `p50` de 169,9 ms/req en CPU y 17,19 ms/req en GPU; SonicJev-2B, 245,1 ms/req en CPU y 33,11 ms/req en GPU; SonicJev-4B, 562,4 ms/req en CPU y 62,42 ms/req en GPU. Los datos de latencia de la variante 27B no aparecen completos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF `IQ2_XS` ocupa 10.123,1 MiB (~9,9 GiB) y el `mmproj` 884,6 MiB (~0,86 GiB); en total, aproximadamente 11 GiB para pesos, más overhead de contexto y activaciones.
- GPU recomendadas: A100 (referencia de medición del autor para la variante 27B), H100 y RTX 4090/3090 para despliegue con holgura; en RTX 4060 solo caben variantes menores (hasta 4B en la comparativa de latencia publicada).
- Cabe en GPU de consumo: sí, en GPUs con 16 GB o más de VRAM (RTX 4080/4090, RTX 3090) usando `IQ2_XS`; en GPUs de 12 GB puede requerir descarga parcial a CPU.
- Opciones de despliegue: `llama.cpp` y `llama-server` con el runtime `qwen35` estándar (sin parches); también es compatible con `transformers` mediante safetensors. No se documenta despliegue con vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput estimados: en A100 CUDA la variante 27B se ha medido sin cifra de throughput detallada; las variantes menores ofrecen referencias de `p50` en CPU de 8 hilos y RTX 4060 (ver sección de benchmarks).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool-Route (`eval.json`) | General (`ag_news`+`sst2`) | Visión (`beans`+`cifar10`) | Vídeo temporal | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|---|
| SonicJev-27B | 26,9B | no disponible | 11/11 (100%) | 19/20 (95%) | 20/20 (100%) | 20/20 (100%) | Apache 2.0 | Hugging Face (GGUF IQ2_XS) |
| SonicJev-9B | ~9B | no disponible | 11/11 (100%) | 20/20 (100%) | — | — | Apache 2.0 | Hugging Face (GGUF IQ3_XS) |
| SonicJev-4B | ~4B | no disponible | 10/11 (90,9%) | 19/20 (95%) | 19/20 (95%) | 20/20 (100%) | Apache 2.0 | Hugging Face (GGUF IQ4_XS) |
| Cloudflare/clef-2 (profesor) | 57B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos externos de la misma categoría (modelos de decisión o enrutamiento multimodal) no está disponible en la información proporcionada; las alternativas listadas son variantes del propio proyecto SonicJev y el modelo profesor empleado en la destilación.

## Limitaciones y advertencias

- El modelo no es un LLM generativo: no produce texto libre, sino probabilidades sobre 24 rutas; no debe usarse para generación de código, matemáticas o diálogo abierto.
- Riesgo de alucinación reducido por diseño al no generar tokens, pero la calibración de las probabilidades depende de la cuantización; el autor advierte que SLIM-Q busca preservar la calibración de la cabeza de lectura.
- Rendimiento inferior al modelo profesor en varias suites de decisión: BBH 72,9% frente a 94,3%, JudgeBench 72% frente a 78,6%, JevBench 34% frente a 74,1% y Banking77 34% frente a 80,3%.
- Idiomas soportados oficialmente: inglés y chino; la evaluación multilingüe en 20 idiomas solo se reporta para variantes 0.8B/2B/4B, no para la 27B.
- Longitud de contexto no documentada; no se garantiza el comportamiento en entradas largas.
- La cuantización `IQ2_XS` es agresiva y puede degradar tareas sensibles a precisión; para máxima fidelidad conviene considerar variantes con cuantizaciones mayores (`IQ3_XS`/`IQ4_XS`) si el hardware lo permite.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-27B y el profesor Cloudflare/clef-2 tienen sus propias condiciones que deben verificarse antes de producción.
- El proyecto tiene 177 descargas y 0 likes en Hugging Face; es un modelo reciente (creado el 17 de diciembre de 2026) con validación comunitaria limitada.
- No se documenta soporte de tool calling generativo, agentes multi-paso ni modo de razonamiento extendido.

## Enlaces

- Hugging Face: https://huggingface.co/orca-zhang/SonicJev-27B
- Repositorio GitHub: https://github.com/orca-zhang/SonicJev
- README en chino: https://github.com/orca-zhang/SonicJev/blob/master/README_zh.md
- Licencia: https://github.com/orca-zhang/SonicJev/blob/master/LICENSE
- Variante 2B en Hugging Face: https://huggingface.co/orca-zhang/SonicJev-2B
- ModelScope: https://modelscope.cn/models/orcazhang/SonicJev-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
