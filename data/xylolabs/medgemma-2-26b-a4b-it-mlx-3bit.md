# Xylolabs/medgemma-2-26B-A4B-it-MLX-3bit

## Resumen

MedGemma 2 26B MoE (A4B) es un modelo multimodal de Google especializado en texto e imagen de ambito medico, construido sobre la arquitectura Gemma 4 sin modificaciones en el diseno base. La variante A4B es un Mixture-of-Experts de 26.000 millones de parametros totales con aproximadamente 4.000 millones activos por token, pensada para despliegues en servidores hospitalarios on-premise y nube privada, con una ventana de contexto de hasta 256.000 tokens.

Esta ficha corresponde a la cuantizacion MLX de 3 bits publicada por Xylolabs (`Xylolabs/medgemma-2-26B-A4B-it-MLX-3bit`), derivada de `google/medgemma-2-26B-A4B-it`. El objetivo es reducir el peso en disco hasta 12,953 GB manteniendo los codificadores de vision (SigLIP) en BF16 sin cuantizar, para permitir la ejecucion en Apple Silicon mediante `mlx-lm` y `mlx-vlm`.

La relevancia actual radica en que MedGemma 2 pasa de responder preguntas multimodales de forma pasiva a modelos con capacidad de razonamiento orientados a flujos de trabajo clinicos reales, y esta cuantizacion permite probar el modelo de 26B en hardware de consumo con perdida medible de fidelidad respecto a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), Mixture-of-Experts en la variante 26B |
| Parametros totales | 26B (segun la model card de MedGemma 2) |
| Parametros activos | Aproximadamente 4B por token (MoE, diseno A4B) |
| Longitud de contexto | Hasta 256.000 tokens |
| Tipos de cuantizacion | 3 bits (MLX), con codificadores de vision y audio en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations (HAI-DEF) Terms of Use |
| Formato de pesos | MLX safetensors (repo de 13,0 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura decoder-only de Gemma 4 sin cambios estructurales; la variante de 26B emplea un diseno Mixture-of-Experts con aproximadamente 4B parametros activos por token. El componente de lenguaje se post-entrena a partir de Gemma 4 sobre un conjunto de datos medicos desidentificados (la model card original queda truncada en este punto, por lo que no se detalla el numero de tokens ni la composicion completa del dataset). El pipeline es `image-text-to-text`, con codificador visual SigLIP.

La cuantizacion de Xylolabs emplea un metodo OBS (Optimal Brain Surgeon) en dos pasadas con reajuste de escalas y sesgos. Los codificadores de vision y audio se mantienen en BF16 sin cuantizar. Segun la propia model card, la evaluacion de fidelidad se realizo en NVIDIA H200 con PyTorch frente a BF16, midiendo divergencia KL y acuerdo Top-1 sobre WikiText-2, chat y texto reservado.

## Capacidades

- Generacion de texto y comprension de imagen en contexto medico (image-text-to-text).
- Razonamiento orientado a flujos de trabajo clinicos, segun la model card de MedGemma 2.
- Procesamiento de imagenes medicas mediante el codificador SigLIP (la model card menciona tambien codificador de audio mantenido en BF16).
- Ventana de contexto de hasta 256.000 tokens, adecuada para historiales clinicos extensos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Resumen de hallazgos de imagen: el modelo recibe una radiografia o imagen diagnostica y genera un resumen estructurado de hallazgos; la ventana de 256K permite adjuntar informes previos e historial del paciente en la misma peticion.
- Asistencia a la documentacion clinica: transcripcion o notas de consulta combinadas con imagenes para redactar informes preliminares que un profesional revisa antes de firmar.
- Triaje y soporte a la decision en entornos on-premise: al ser un MoE con ~4B parametros activos, el coste de inferencia por token es bajo para un modelo de 26B, lo que facilita despliegues privados en servidores hospitalarios sin salida a la nube.
- Prototipado en Apple Silicon: la cuantizacion MLX de 3 bits (12,953 GB) permite ejecutar el modelo en equipos Mac con memoria unificada alta mediante `mlx-vlm`, util para validar prompts y flujos antes de pasar a produccion.
- Analisis de literatura medica con contexto largo: ingesta de articulos o guias clinicas extensas (hasta 256K tokens) para extraer respuestas con citas del propio documento.
- Formacion e investigacion: comparacion de cuantizaciones (3, 4, 6 y 8 bits del mismo repo) para medir el impacto de la compresion en tareas medicas concretas antes de elegir el build de produccion.

## Benchmarks y rendimiento

La model card de la cuantizacion publica metricas de fidelidad frente a BF16 (divergencia KL y acuerdo Top-1) medidas en NVIDIA H200 con PyTorch:

| Build | Tamano | WikiText-2 KL (Top-1) | Chat KL (Top-1) | Held-out KL (Top-1) |
|---|---:|---:|---:|---:|
| Xylolabs 3-bit | 12,953 GB | 0,262191 (79,31 %) | 0,318644 (82,16 %) | 0,223417 (82,44 %) |
| Xylolabs MLX 4-bit | 15,346 GB | 0,239316 (80,50 %) | 0,286998 (83,30 %) | 0,212312 (83,40 %) |
| Xylolabs MLX 6-bit | 21,651 GB | 0,133846 (86,24 %) | 0,101730 (90,50 %) | 0,110569 (88,30 %) |
| Xylolabs MLX 8-bit | 27,957 GB | 0,113084 (87,44 %) | 0,071283 (92,26 %) | 0,097301 (89,24 %) |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- El repo pesa 13,0 GB en pesos MLX de 3 bits; como referencia, los builds de 4, 6 y 8 bits ocupan 15,346 GB, 21,651 GB y 27,957 GB respectivamente.
- La cuantizacion esta orientada a Apple Silicon con memoria unificada; el requisito real de memoria depende de la longitud de contexto y del cache KV, que no se detalla en la informacion disponible.
- GPU recomendadas: no disponible. El modelo esta empaquetado en formato MLX, no en pesos para CUDA.
- Cabe en equipos Mac con memoria unificada alta (configuraciones de 32 GB o superiores son el escenario razonable para 13 GB de pesos mas cache, aunque la cifra exacta no figura en la documentacion).
- Opciones de despliegue: `mlx-vlm` y `mlx-lm` (comando de ejemplo incluido en la model card: `python -m mlx_vlm.generate --model Xylolabs/medgemma-2-26B-A4B-it-MLX-3bit --prompt "..."`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MedGemma 2 26B A4B (este build, 3-bit MLX) | 26B totales / ~4B activos | 256K | HAI-DEF Terms of Use | Hugging Face (Xylolabs) |
| MedGemma 2 26B A4B (BF16 original) | 26B totales / ~4B activos | 256K | HAI-DEF Terms of Use | Hugging Face (google) |
| MedGemma 2 26B A4B (MLX 8-bit) | 26B totales / ~4B activos | 256K | HAI-DEF Terms of Use | Hugging Face (Xylolabs) |
| MedGemma 2 4B (E4B) | ~4B efectivos (denso) | 128K | HAI-DEF Terms of Use | Hugging Face (google) |

La comparativa de rendimiento entre estos modelos en benchmarks de tarea no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia HAI-DEF Terms of Use: no es una licencia de codigo abierto estandar; el uso comercial esta sujeto a terminos especificos de Google que deben revisarse antes de produccion.
- La cuantizacion de 3 bits es la de menor fidelidad de la serie: el acuerdo Top-1 baja al 79,31 % en WikiText-2 y al 82,16 % en chat, frente al 87,44 % y 92,26 % del build de 8 bits.
- Riesgo de alucinacion en contexto clinico: es un modelo de lenguaje y no un dispositivo medico; cualquier salida requiere revision por un profesional cualificado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingue completa.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente ejecutable en CUDA sin reconvertir pesos.
- La model card original del modelo base aparece truncada, por lo que faltan detalles de entrenamiento, datos y evaluaciones clinicas.
- Cuantizar los codificadores de vision a 3 bits no se ha hecho (se mantienen en BF16), lo que explica parte del tamano del repo.

## Enlaces

- Hugging Face (este build): https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-3bit
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Build MLX 4-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-4bit
- Build MLX 6-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-6bit
- Build MLX 8-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-8bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/medgemma-2-26b-a4b-it-mlx-3bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Terminos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Documentacion MedGemma: https://developers.google.com/health-ai-developer-foundations/medgemma
- Model card MedGemma 1.5: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1.5
- Model card MedGemma 1: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1
- Coleccion MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- GitHub google-health/medgemma: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigacion: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Gemma 4: https://gemma.ai/models/gemma-4/
- Model card de Gemma 4: https://gemma.ai/models/gemma-4/model-card/
