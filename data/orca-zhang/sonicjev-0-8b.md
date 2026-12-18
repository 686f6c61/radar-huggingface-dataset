# orca-zhang/SonicJev-0.8B

## Resumen

SonicJev-0.8B es un modelo de decisión y enrutamiento de herramientas (tool-routing) multimodal desarrollado por orca-zhang, obtenido mediante destilación del modelo Cloudflare/clef-2 (57B) sobre el modelo base Qwen/Qwen3.5-0.8B. Su propósito es sustituir la generación autoregresiva de tokens (JSON o prosa) por una lectura lineal de 24 vías en una única pasada (`tool-route.json`), de modo que el modelo evalúa texto, estado estructurado, imágenes y vídeo de varios fotogramas y devuelve probabilidades calibradas sin latencia de decodificación.

El modelo se distribuye en formato GGUF cuantizado con la técnica SLIM-Q (Sensitivity- and Layer-Informed Mixed Quantization), que combina la energía de activación de `imatrix` con priors de sensibilidad arquitectónica para comprimir los pesos a IQ3_XS/IQ4_XS sin degradar la calibración de la salida. El checkpoint de 0.8B ocupa 427,5 MiB en IQ3_XS (más 195,5 MiB de `mmproj`) y funciona sobre `llama.cpp` y `llama-server` sin parches de runtime personalizados.

Es relevante porque demuestra que tareas de enrutamiento de herramientas, clasificación y guardrails pueden resolverse en una sola pasada con un modelo sub-1000M, con latencias de 17,19 ms por petición en una RTX 4060 y 169,9 ms en CPU de 8 hilos, manteniendo el 100 % de acierto en los benchmarks de visión y razonamiento temporal de vídeo del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.5-0.8B, con cabeza de lectura lineal de 24 vías (single-pass readout) |
| Parametros totales | 752.393.024 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XS, IQ4_XS (SLIM-Q con imatrix); GGUF |
| Idiomas soportados | en, zh (según model card); evaluación zero-shot en 20 idiomas con `sib200` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y se afina mediante destilación supervisada con las distribuciones de probabilidad suaves de Cloudflare/clef-2 (57B) en cuatro dominios: enrutamiento de herramientas, clasificación general y guardrails, clasificación visual y razonamiento temporal sobre vídeo de 4 fotogramas. En lugar de generar tokens, la cabeza de lectura lineal de 24 vías produce probabilidades calibradas en un único forward pass, eliminando la latencia asociada a la decodificación token a token.

La compresión se realiza con SLIM-Q, que usa la energía de activación calculada con `imatrix` junto con priors de sensibilidad por capa (`scripts/auto_quant_plan.py`) para asignar cuantizaciones mixtas (IQ4_XS, IQ3_XS, IQ2_XS) preservando la calibración de la cabeza de lectura. El resultado es un GGUF compatible con el formato upstream `qwen35`, ejecutable en `llama.cpp` y `llama-server` sin modificaciones del runtime. El repositorio incluye además un proyector multimodal (`mmproj`) para el procesamiento de imagen y vídeo.

## Capacidades

- Enrutamiento de herramientas (tool-routing) en una sola pasada con 24 vías de salida y probabilidades calibradas.
- Clasificación general y guardrails (evaluado en AG News, SST-2, BBH, Financial PhraseBank, JudgeBench, RAGTruth, WinoGrande, Banking77, MASSIVE 1.1 y DAIR Emotion).
- Clasificación de imagen (evaluado en beans y CIFAR-10).
- Razonamiento temporal sobre vídeo de 4 fotogramas.
- Procesamiento multimodal de texto e imagen (pipeline `image-text-to-text`).
- Capacidades multilingües: inglés y chino declarados; 93,0 % de precisión zero-shot en `sib200` sobre 20 idiomas en el checkpoint de 0.8B.
- Compatibilidad con `llama.cpp`, `llama-server` y endpoints compatibles con la API de Hugging Face.
- No se documenta soporte explícito de tool calling generativo, agentes multi-paso ni modo de razonamiento extendido; la función principal es la decisión y el enrutamiento, no la generación de texto libre.

## Casos de uso

- Enrutamiento de herramientas en asistentes: el modelo recibe el texto del usuario y el estado estructurado de la conversación y devuelve, en una sola pasada, la distribución de probabilidad sobre 24 herramientas candidatas, con 17,19 ms de latencia en RTX 4060, lo que permite integrarlo como paso previo a un LLM generador.
- Guardrails y moderación de contenido: clasificación de entradas de usuario en categorías de riesgo con el conjunto de benchmarks de guardrails (RAGTruth, JudgeBench), aprovechando la salida calibrada para fijar umbrales de rechazo.
- Triaje de imágenes en pipelines de visión: clasificación de imágenes en beans y CIFAR-10 con 20/20 aciertos en el checkpoint de 0.8B, útil como filtro previo antes de invocar un modelo de visión mayor.
- Análisis temporal de vídeo de baja latencia: evaluación de 4 fotogramas por petición con 20/20 en el benchmark de razonamiento temporal, adecuado para detección de eventos en cámaras o clips cortos.
- Clasificación de tickets y correo entrante: uso de la cabeza de 24 vías para asignar categorías (Banking77, AG News) en servicios de atención al cliente con requisitos de latencia estrictos.
- Detección de emociones y análisis de sentimiento: evaluación en DAIR Emotion (82,0 % en el checkpoint de 0.8B) y Financial PhraseBank para moderación y análisis de opiniones.
- Despliegue en dispositivos de borde: el GGUF IQ4_XS de 495,0 MiB cabe en CPU de 8 hilos con 169,9 ms por petición, lo que permite ejecutar el enrutador localmente sin GPU.

## Benchmarks y rendimiento

Resultados publicados por el autor para SonicJev-0.8B (IQ3_XS salvo indicación):

| Benchmark | SonicJev-0.8B | SonicJev-2B | SonicJev-4B | SonicJev-9B | SonicJev-27B |
|---|---|---|---|---|---|
| Tool-Route (`eval.json`) | 7/11 (63,6 %) | 9/11 (81,8 %) | 10/11 (90,9 %) | 11/11 (100 %) | 11/11 (100 %) |
| General (`ag_news`+`sst2`) | 16/20 (80,0 %) | 18/20 (90,0 %) | 19/20 (95,0 %) | 20/20 (100 %) | 19/20 (95,0 %) |
| Vision (`beans`+`cifar10`) | 20/20 (100 %) | 19/20 (95,0 %) | 19/20 (95,0 %) | 20/20 (100 %) | 20/20 (100 %) |
| Video Temporal (4-frame) | 20/20 (100 %) | 20/20 (100 %) | 20/20 (100 %) | 20/20 (100 %) | 20/20 (100 %) |
| BBH | 45,8 % | 60,4 % | 54,2 % | 64,6 % | 72,9 % |
| Financial PhraseBank | 32,0 % | 48,0 % | 62,0 % | 62,0 % | 74,0 % |
| JudgeBench | 44,0 % | 70,0 % | 74,0 % | 80,0 % | 72,0 % |
| RAGTruth | 38,0 % | 44,0 % | 38,0 % | 40,0 % | 68,0 % |
| WinoGrande | 50,0 % | 52,0 % | 62,0 % | 66,0 % | 82,0 % |
| JevBench (hard) | 26,0 % | 22,0 % | 24,0 % | 24,0 % | 34,0 % |
| Banking77 | 32,0 % | 42,0 % | 22,0 % | 22,0 % | 34,0 % |
| MASSIVE 1.1 | 56,0 % | 54,0 % | 72,0 % | 84,0 % | 88,0 % |
| AG News | 90,0 % | 98,0 % | 94,0 % | 98,0 % | 98,0 % |
| DAIR Emotion | 82,0 % | 46,0 % | 60,0 % | 62,0 % | 68,0 % |

Rendimiento y latencia:

| Metrica | SonicJev-0.8B |
|---|---|
| Throughput L4 (`pp256/tg32`) | 18.107,5 / 297,9 tok/s |
| Throughput A100 (`pp256/tg32`) | 12.635,3 / 475,0 tok/s |
| Latencia CPU 8 hilos `p50` (IQ4_XS) | 169,9 ms/peticion |
| Latencia RTX 4060 CUDA `p50` (IQ4_XS) | 17,19 ms/peticion |
| Precisión zero-shot `sib200` (20 idiomas) | 93,0 % |

## Requisitos de hardware

- VRAM para inferencia: 427,5 MiB de pesos en IQ3_XS más 195,5 MiB de `mmproj` (unos 623 MiB en total); en IQ4_XS el disco ocupa 495,0 MiB.
- GPU recomendadas: RTX 4060 (17,19 ms por petición), L4 (18.107,5 tok/s de preprocesado y 297,9 tok/s de generación), A100 (12.635,3 / 475,0 tok/s).
- Cabe holgadamente en cualquier GPU de consumo con 1 GB de VRAM o más; también funciona en CPU de 8 hilos a 169,9 ms por petición.
- Despliegue: `llama.cpp`, `llama-server` (formato GGUF upstream `qwen35`), `transformers` con safetensors y endpoints compatibles con la API de Hugging Face.
- No se proporcionan datos de latencia para vLLM, TGI u Ollama en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool-Route | Vision | Video temporal | Licencia | Formato |
|---|---|---|---|---|---|---|---|
| SonicJev-0.8B | 752 M | no disponible | 7/11 (63,6 %) | 20/20 | 20/20 | Apache 2.0 | safetensors, GGUF |
| SonicJev-2B | no disponible | no disponible | 9/11 (81,8 %) | 19/20 | 20/20 | Apache 2.0 | GGUF |
| SonicJev-4B | no disponible | no disponible | 10/11 (90,9 %) | 19/20 | 20/20 | Apache 2.0 | GGUF |
| Original Jev (Cloudflare/clef-2, 57B) | 57 B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base Qwen/Qwen3.5-0.8B no dispone de benchmarks comparables en la información proporcionada. En la comparativa interna de la familia SonicJev, el checkpoint de 0.8B es el más rápido (1,00× frente a 1,44×–1,93× de latencia de los modelos superiores) pero el que menor precisión obtiene en Tool-Route y en la mayoría de los benchmarks de decisión; en visión y vídeo temporal iguala o supera a los modelos mayores.

## Limitaciones y advertencias

- El modelo está diseñado como clasificador/enrutador de una sola pasada, no como generador de texto libre; no se documenta su calidad en generación conversacional abierta.
- Precisión limitada en tareas de razonamiento complejo: BBH 45,8 %, JevBench 26,0 %, RAGTruth 38,0 % y Banking77 32,0 % en el checkpoint de 0.8B.
- El rendimiento es muy sensible al dominio: DAIR Emotion alcanza 82,0 % mientras que Financial PhraseBank cae al 32,0 %.
- La cuantización IQ3_XS puede degradar la calibración de la salida; el autor recomienda SLIM-Q para preservarla, pero no se ofrecen garantías formales.
- Idiomas declarados: inglés y chino; el resto del soporte multilingüe se limita a la evaluación zero-shot en `sib200`.
- La longitud de contexto no está documentada, lo que impide planificar despliegues con entradas largas.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el aviso de licencia y la atribución.
- Riesgo de alucinación no evaluado en la información disponible; al tratarse de un modelo de decisión, el riesgo se traslada a la calibración de las probabilidades de salida.
- El modelo está destilado de Cloudflare/clef-2 (57B); las condiciones de uso de ese modelo origen no se detallan en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/orca-zhang/SonicJev-0.8B
- Repositorio GitHub: https://github.com/orca-zhang/SonicJev
- README en chino: https://github.com/orca-zhang/SonicJev/blob/master/README_zh.md
- Licencia: https://github.com/orca-zhang/SonicJev/blob/master/LICENSE
- Modelo hermano en Hugging Face: https://huggingface.co/orca-zhang/SonicJev-2B
- ModelScope: https://modelscope.cn/models/orcazhang/SonicJev-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
