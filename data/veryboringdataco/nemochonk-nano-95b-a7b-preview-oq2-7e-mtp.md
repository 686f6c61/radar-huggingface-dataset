# VeryBoringDataCo/NemoChonk-Nano-95B-A7B-Preview-oQ2.7e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-oQ2.7e-mtp es una cuantización MLX del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por VeryBoringDataCo y generada con el cuantizador de precisión mixta oQ de oMLX en nivel oQ2.7e (variante enhanced con matriz de importancia). El modelo conserva la cabeza de predicción multi-token (MTP) y el torreón de visión del modelo original, y está pensado para ejecutarse en Apple Silicon mediante MLX.

El checkpoint almacena 100.162B parámetros lógicos en 40.923 GiB (44.0 GB en disco), con una media efectiva de 3.510 bits por peso. El modelo base es un modelo multimodal de tipo image-text-to-text con arquitectura Mistral Large 5, etiquetado como MoE (A7B sugiere 7B parámetros activos sobre 95B totales), aunque la model card no detalla la configuración de expertos ni la longitud de contexto.

La relevancia de esta ficha radica en que permite ejecutar un modelo de ~95B parámetros en equipos Apple con memoria unificada de 48-64 GB, manteniendo el rendimiento en generación de código (72,0% en LiveCodeBench v6) con una pérdida mínima frente a cuantizaciones de mayor precisión. La licencia es la Mistral 5 Ecosystem Open-Weight License, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral Large 5 (transformer, presumiblemente MoE; no detallado en la model card) |
| Parametros totales | 100.162B lógicos (95.192B LM + 1.670B visión + 3.300B cabeza MTP) |
| Parametros activos | No disponible (el sufijo A7B sugiere ~7B, sin confirmar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ2.7e (precisión mixta: 2-bit affine, 3-bit affine, MXFP4, 8-bit affine y BF16; grupo 64) |
| Idiomas soportados | 47 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | MLX safetensors (solo Apple Silicon) |

## Arquitectura y entrenamiento

El modelo base es Mistral Large 5, un transformer multimodal con torreón de visión y cabeza de predicción multi-token (MTP). La model card de esta cuantización no documenta la arquitectura interna (número de capas, atención, configuración de expertos) ni los datos de entrenamiento del modelo original. El sufijo A7B indica una arquitectura de mezcla de expertos con aproximadamente 7B parámetros activos sobre 95B totales, pero no se confirma en la información disponible.

La cuantización oQ2.7e utiliza una matriz de importancia para asignar precisión por tensor: 48,24% de los pesos quedan en 2 bits affine, 41,81% en 3 bits affine, 3,22% en MXFP4, 4,99% en 8 bits affine y 1,75% en BF16. La calibración se realizó con el conjunto oqe_code_multilingual (128 muestras de 512 tokens, semilla por defecto). El proceso es determinista y reproducible. La cabeza MTP se preserva para habilitar decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text).
- Generación de código: 72,0% en LiveCodeBench v6 con modo thinking activado.
- Modo thinking (etiquetas think) para razonamiento extendido.
- Capacidad multimodal: el torreón de visión está incluido (1.670B parámetros).
- Decodificación especulativa mediante la cabeza MTP preservada.
- Multilingüe: 47 idiomas etiquetados, incluyendo español, catalán no listado, pero sí gaélico, nepalí, urdu y otros.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo thinking y MTP lo habilitan parcialmente.
- Capacidades de audio: no disponibles.

## Casos de uso

- Generación de código en local para desarrolladores con Mac: el modelo alcanza 72,0% en LiveCodeBench v6, suficiente para asistencia de programación en entornos sin GPU NVIDIA, usando MLX y la cabeza MTP para acelerar la decodificación.
- Análisis de imágenes y documentos con razonamiento: gracias al torreón de visión y al modo thinking, se puede usar para extraer información de capturas, diagramas o documentos y razonar sobre ellos en local.
- Asistencia multilingüe en 47 idiomas: atención al cliente o traducción automática en español, francés, alemán, árabe, hindi, etc., con un único checkpoint cuantizado de 44 GB.
- Prototipado de agentes con decodificación especulativa: la cabeza MTP preservada permite generar varios tokens por paso, reduciendo la latencia en bucles de razonamiento multi-paso.
- Evaluación de cuantizaciones en investigación: el repositorio documenta seis niveles oQ con métricas de LiveCodeBench, útil para estudiar el impacto de la precisión mixta en modelos MoE grandes.
- Despliegue en estaciones de trabajo Apple con 64 GB de memoria unificada: el pico de memoria medido es de 49,4 GB con prompt de 8K y 1024 tokens de salida, encajando en Mac Studio M5 Ultra o MacBook Pro de gama alta.
- Generación de código con modo thinking para tareas complejas: 32.768 tokens máximos de salida permiten resolver problemas de programación competitiva o refactorizaciones largas.

## Benchmarks y rendimiento

LiveCodeBench v6 (175 problemas, ejecución local con harness independiente, thinking on, muestreo determinista, 32.768 tokens máximos, 4 peticiones en paralelo, mediana de 3 ejecuciones):

| Nivel | Tamaño | LiveCodeBench v6 | Cortes por límite | Memoria pico |
|---|---|---|---|---|
| oQ2e-mtp | 38,7 GB | 69,1% | 46/175 | 45,0 GB |
| oQ2.5e-mtp | 42,4 GB | 72,6% | 35/175 | 48,0 GB |
| **oQ2.7e-mtp (este)** | **44,0 GB** | **72,0%** | **35/175** | **49,4 GB** |
| oQ3e-mtp | 50,0 GB | 73,7% | 35/175 | 55,2 GB |
| oQ3.5e-mtp | 52,4 GB | 72,6% | 39/175 | 55,1 GB |
| oQ4e-mtp | 58,5 GB | 73,7% | 35/175 | 60,5 GB |

Las tres ejecuciones de este repo dieron 72,0%, 72,0% y 71,4%. La variación entre semillas de calibración es de varios puntos (76,0% y 73,1% con otras semillas), por lo que diferencias de 1-2 puntos entre niveles no son significativas; solo oQ2e es claramente inferior.

Rendimiento en Mac Studio (M5 Ultra, 256 GB) con oMLX v0.8.6rc2, prompt de 8K y 1024 tokens de salida:

| Peticiones paralelas | Prefill tok/s | Output tok/s | Memoria pico |
|---|---|---|---|
| 1 | 4.503 | 101 | 48,3 GB |
| 2 | 4.061 | 117 | 51,3 GB |
| 4 | 4.030 | 171 | 55,2 GB |
| 8 | 3.936 | 220 | no disponible (truncado) |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 48-55 GB para inferencia con prompts de 8K y 1024 tokens de salida; 49,4 GB de pico medido con 4 peticiones en paralelo.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o superior (Mac Studio M5 Ultra 256 GB es el equipo de referencia). No compatible con CUDA ni con GPUs NVIDIA, ya que el formato es MLX safetensors.
- Cabe en consumer GPU: no en GPUs NVIDIA de consumo; sí en MacBook Pro de gama alta con 64 GB o más de memoria unificada.
- Opciones de despliegue: oMLX v0.8.6rc2 (servidor usado en las mediciones). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no soportan MLX safetensors.
- Latencia y throughput: 101 tok/s con 1 petición y prompt 8K; hasta 220 tok/s con 8 peticiones en paralelo; prefill de ~4.000-4.500 tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | LiveCodeBench v6 | Licencia | Formato |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-oQ2.7e-mtp (este) | 100,162B lógicos, 3,51 bits/peso | No disponible | 72,0% | Mistral 5 Ecosystem Open-Weight | MLX safetensors |
| NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp | 100,162B lógicos, ~3,0 bits/peso | No disponible | 69,1% | Mistral 5 Ecosystem Open-Weight | MLX safetensors |
| NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp | 100,162B lógicos, ~4,5 bits/peso | No disponible | 73,7% | Mistral 5 Ecosystem Open-Weight | MLX safetensors |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B+ (no detallado) | No disponible | No disponible | Mistral 5 Ecosystem Open-Weight | safetensors |

No se dispone de comparativas con modelos de otras familias (Llama, Qwen, DeepSeek) en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con MLX; no es desplegable en GPUs NVIDIA ni en entornos CUDA.
- La cuantización a 2-3 bits dominante (más del 90% de los pesos) puede degradar tareas sensibles a precisión numérica no medidas en LiveCodeBench (matemáticas, razonamiento largo).
- La puntuación de LiveCodeBench varía varios puntos según la semilla de calibración del cuantizador (72,0% con semilla por defecto frente a 76,0% y 73,1% con otras), lo que introduce incertidumbre en la evaluación.
- La model card no documenta la longitud de contexto del modelo base, dato crítico para aplicaciones de contexto largo.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser una cuantización sin fine-tuning, hereda los del modelo base.
- La licencia Mistral 5 Ecosystem Open-Weight License impone restricciones de uso comercial que deben revisarse en LICENSE.md antes de producción.
- El repositorio tiene 62 descargas y 0 likes; es una cuantización de terceros (VeryBoringDataCo), no oficial de Mistral.
- El modelo base almacena los pesos de expertos enrutados en MXFP4, lo que limita los niveles oQ disponibles a 4 como máximo.
- El benchmark de velocidad se midió en un Mac Studio M5 Ultra de 256 GB; en equipos con menos memoria el rendimiento y el paralelismo serán menores.
- No se dispone de datos sobre soporte de tool calling, agentes o capacidades de audio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VeryBoringDataCo/NemoChonk-Nano-95B-A7B-Preview-oQ2.7e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Cuantizador oMLX: https://github.com/jundot/omlx
- Licencia: LICENSE.md (en el repositorio)
- Otros niveles oQ (enlazados en la model card, bajo allenfp20): oQ2e-mtp, oQ2.5e-mtp, oQ3e-mtp, oQ3.5e-mtp, oQ4e-mtp
