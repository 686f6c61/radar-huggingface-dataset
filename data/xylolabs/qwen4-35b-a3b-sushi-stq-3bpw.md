# Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw

## Resumen
Qwen4-35B-A3B-Sushi-STQ-3bpw es una cuantizacion de tipo STQ (Sushi) de 3 bits por peso del modelo Qwen4-35B-A3B, publicada por Xylolabs el 5 de diciembre de 2026 (ultima actualizacion el 28 de diciembre de 2026). Su objetivo es reducir el consumo de memoria del modelo base para permitir la ejecucion en entornos con 24 GB o mas de memoria unificada en Apple Silicon, manteniendo un proceso de inferencia especializado (sushi, con variantes PAIR1/SPEC1).

Se trata de un modelo multimodal de la familia Qwen4, heredero de la arquitectura Qwen4 (hibrida de atencion lineal y atencion dispersa con ventana nativa de 1,000,000 tokens), con soporte de vision. El pack incluye el tronco de lenguaje, la torre de vision, un drafter MTP y n-gram embeddings (`ngram-00010`, complementado con `ngram-00000..00009` descargados del repositorio upstream).

El modelo es relevante ahora porque demuestra como las cuantizaciones agresivas (por debajo de 4.5 bpw) se estan extendiendo a modelos MoE de ultima generacion para el despliegue local, permitiendo ejecutar modelos con billions de parametros activos en hardware de consumo como Apple Silicon. El modelo base Qwen4-35B-A3B esta entrenado por el equipo de Qwen (Alibaba), orientado a aplicaciones agente de largo horizonte y a eficiencia de inferencia en contextos extensos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE hibrida (atencion lineal + atencion dispersa), con n-gram embeddings y drafter MTP |
| Parametros totales | no disponible (recuento de parametros sin verificar) |
| Parametros activos | no disponible (el nombre del modelo sugiere 3B activos, no confirmado) |
| Longitud de contexto | 1,000,000 tokens nativos (segun el modelo base Qwen4) |
| Tipos de cuantizacion | STQ 3 bits por peso (3bpw), con cuantizacion de 8-bit mencionada en tags |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (quantized) |

Nota: el tamano del repo es de 18.6 GB. El propio autor indica que el recuento de parametros no esta verificado y advierte de no inferir tamano de pesos ni VRAM a partir de el.

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B se construye sobre la arquitectura Qwen4, que combina un hibrido de atencion lineal y atencion dispersa para reducir la huella de la cache KV en secuencias largas, logrando una ventana nativa de 1,000,000 tokens. Incorpora n-gram embeddings para mejorar la calidad sin coste adicional de computo o memoria de acelerador. Es un modelo MoE (Mixture of Experts) de la serie Qwen4, orientado a aplicaciones agentes de largo horizonte y a tareas de desarrollo frontend, modelado 3D y videojuegos con herramientas profesionales, segun la model card del modelo base.

La cuantizacion realizada por Xylolabs es de tipo Sushi STQ a 3 bits por peso, aplicada sobre el checkpoint `e45bb9529f` del modelo base. El pack incluye el tronco de lenguaje, la torre de vision, un drafter MTP y el modulo `ngram-00010`; los n-gram embeddings `ngram-00000..00009` deben descargarse del repositorio upstream de Qwen y verificarse con el sha256 incluido (`ngram-upstream.sha256`). La inferencia requiere la herramienta `sushi` (repositorio `beamivalice/sushi`, con soporte Qwen4 STQ PAIR1/SPEC1) y esta pensada para Apple Silicon. Se proporcionan tablas de precision en `BENCHMARKS.md` comparando la divergencia KL frente a BF16 en WikiText-2, chat y textos retenidos, con comparativas entre packs de 4bpw, 3bpw y 2.25bpw.

## Capacidades
- Generacion de texto conversacional (pipeline `image-text-to-text`, tags `conversational`).
- Capacidades multimodales: procesamiento de imagen y texto (`image-text-to-text`), gracias a la torre de vision incluida.
- Soporte del drafter MTP (Multi-Token Prediction) para decodificacion especulativa en la herramienta sushi.
- Renos n-gram embeddings integrados para mejorar la calidad de generacion sin coste extra de computo.
- Orientado a tareas de agente de largo horizonte y codigo, segun la model card del modelo base Qwen4.
- Capacidades de razonamiento y eficiencia de tokens (thinking reducido, segun la documentacion del modelo base).
- Soporte de tool calling/function calling (inferido de la orientacion agente del modelo base; no detallado en la model card disponible).
- Capacidades multilingues: no disponible (idiomas no especificados).
- Capacidades de audio: no disponible.

## Casos de uso
- Inferencia local en Apple Silicon: el pack esta disenado para equipos con 24 GB o mas de memoria unificada en Apple Silicon, permitiendo ejecutar un modelo Qwen4 cuantizado con la herramienta sushi en portatiles y equipos de escritorio Mac.
- Asistente conversacional multimodal en produccion: el pipeline `image-text-to-text` permite gestionar interacciones que combinan imagen y texto, con contexto extenso gracias a la ventana nativa de 1,000,000 tokens del modelo base.
- Codigo asistido en local: la orientacion del modelo base a tareas de desarrollo frontend, modelado 3D y videojuegos con herramientas profesionales lo hace adecuado para asistentes de codigo desplegados sin infraestructura cloud.
- Aplicaciones agente de largo horizonte: el modelo base Qwen4 se disena para tareas con multiples pasos y larga duracion, con menor coste de tokens por tarea y reduccion de rondas de interaccion.
- Investigacion en cuantizacion: el pack incluye tablas de precision (KL, top-1) frente a BF16 y sirve como referencia para estudiar el impacto de cuantizaciones agresivas (3bpw) en modelos MoE de gran tamano.
- Prototipado de pipelines MTP: el drafter MTP incluido y la herramienta sushi permiten evaluar decodificacion especulativa y su impacto en latencia en entornos de memoria limitada.
- Evaluacion comparativa de cuantizaciones: el autor publica comparativas entre packs de 4bpw, 3bpw y 2.25bpw, utiles para seleccionar el compromiso optimo calidad-memoria en despliegues con restricciones de VRAM.

## Benchmarks y rendimiento
Datos de precision frente a BF16 publicados por el autor (error KL y top-1):

| Pack | Peso GPU (GiB) | Shards enrutados (GB) | KL medio | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---:|---|---|---|
| Xylolabs 4bpw | 18.671 | 16.263 | 0.044292 | 0.053673 / 90.27% | 0.025427 / 92.50% | 0.053775 / 88.80% |
| **Xylolabs 3bpw (este)** | **14.919** | **12.235** | **0.072025** | **0.089854 / 87.72%** | **0.042563 / 90.48%** | **0.083656 / 86.00%** |
| Xylolabs 2.25bpw | 12.106 | 9.215 | 0.130726 | 0.161252 / 83.91% | 0.084552 / 87.54% | 0.146374 / 80.66% |

El autor indica que los packs por debajo de 4.5 bpw estan pensados para configuraciones con memoria limitada. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria unificada estimada: el pack de 3bpw ocupa 14.919 GiB en pesos GPU y 12.235 GB en shards enrutados; el autor indica como objetivo 24 GB o mas de memoria unificada en Apple Silicon.
- GPU recomendadas: no se especifican modelos concretos de GPU; el pack esta dirigido a Apple Silicon (unified memory). No hay datos sobre A100, H100, RTX 4090 u otras GPU.
- Consumer GPU: no disponible la compatibilidad concreta con GPU de consumo; el foco es Apple Silicon.
- Opciones de despliegue: herramienta `sushi` (repositorio `beamivalice/sushi`, soporte Qwen4 STQ PAIR1/SPEC1) sobre Apple Silicon. El modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed, aunque el pack cuantizado de Xylolabs no detalla compatibilidad con esas herramientas.
- Latencia y throughput: no disponible.
- Instalacion: se requiere descargar el pack y los n-gram embeddings `ngram-00000..00009` del repo upstream de Qwen, verificar con sha256 y ejecutar `sushi serve`. El autor proporciona un prompt para que agentes de codigo realicen la instalacion.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Sushi-STQ-3bpw (este) | MoE 35B-A3B (recuento sin verificar) | 1,000,000 tokens (base) | STQ 3bpw | Apache 2.0 | Hugging Face (Xylolabs) |
| Qwen4-35B-A3B-Sushi-STQ-4bpw | MoE 35B-A3B | 1,000,000 tokens (base) | STQ 4bpw | Apache 2.0 | Hugging Face (Xylolabs) |
| Qwen4-35B-A3B-Sushi-STQ-2.25bpw | MoE 35B-A3B | 1,000,000 tokens (base) | STQ 2.25bpw | Apache 2.0 | Hugging Face (Xylolabs) |
| Qwen/Qwen4-35B-A3B (base) | MoE 35B-A3B | 1,000,000 tokens | BF16 | Apache 2.0 | Hugging Face (Qwen) |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Cuantizacion agresiva (3bpw, por debajo de 4.5 bpw): el autor la recomienda para configuraciones con memoria limitada; implica perdida de precision frente a BF16 (KL medio 0.072, top-1 en WikiText-2 del 87.72%).
- El recuento de parametros no esta verificado; el autor advierte de no inferir tamano de pesos ni VRAM a partir del.
- Dependencia de la herramienta `sushi` y de Apple Silicon: no es un pack desplegable directamente con Transformers, vLLM o SGLang segun la model card.
- Requiere descargar y verificar manualmente los n-gram embeddings `ngram-00000..00009` del repositorio upstream; sin ellos el modelo no funciona correctamente.
- Idiomas soportados no disponibles.
- Riesgo de alucinacion: no se dispone de datos especificos del pack, pero es un riesgo inherente a los modelos de lenguaje; no se han publicado evaluaciones de sesgo.
- La licencia Apache 2.0 permite uso comercial con atribucion; verificar los terminos completos en `LICENSE`.
- El rendimiento en tareas agente, tool calling o multimodal no esta cuantificado en la informacion disponible.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack 4bpw: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-4bpw
- Pack 2.25bpw: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-2.25bpw
- Repositorio sushi: https://github.com/beamivalice/sushi
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen4-35b-a3b-sushi-stq-3bpw/
- Repositorio del proyecto: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud: https://www.qwencloud.com
- Ficha Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
