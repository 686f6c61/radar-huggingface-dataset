# Xylolabs/Qwen4-35B-A3B-EXL3-4.0bpw

## Resumen
Xylolabs/Qwen4-35B-A3B-EXL3-4.0bpw es una cuantizacion en formato EXL3 (4,0 bits por peso) del modelo Qwen/Qwen4-35B-A3B, un modelo MoE de la familia Qwen4 publicada por el equipo Qwen. La cuantizacion incluye la torre de vision y la cabeza MTP (Multi-Token Prediction), por lo que mantiene el pipeline image-text-to-text del modelo original. El objetivo es doble: reducir la huella de memoria lo suficiente para ejecutar un modelo de 35B parametros en una GPU de 24 GB con 32.768 tokens de contexto, y ofrecer una alternativa para TabbyAPI/exllamav3 con una calidad medida frente al BF16 original.

La relevancia de este checkpoint es practica para despliegues locales: la cuantizacion 4,0 bpw consume 19,3 GiB de VRAM a 4.096 tokens de contexto y 20,3 GiB a 32.768 tokens, con 159 tokens por segundo en una NVIDIA H200, quedando muy cerca de la cuantizacion Q5_K_M (25,7 GiB) en fidelidad (KL media 0,0401 frente a 0,0302). Se distribuye bajo licencia Apache-2.0, igual que el modelo base.

El modelo subyacente Qwen4 es un MoE de 35B parametros totales y 3B parametros activos, con atencion lineal hibrida, atencion dispersa, una ventana de contexto nativa de 1.000.000 de tokens, embeddings n-gram y decodificacion especulativa mediante MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (hibrido de atencion lineal y atencion dispersa) con embeddings n-gram |
| Parametros totales | 10.265.124.480 (metadatos del Hub; el nombre del modelo indica 35B, discrepancia no aclarada en la model card) |
| Parametros activos | 3B (segun el nombre Qwen4-35B-A3B) |
| Longitud de contexto | 32.768 tokens en esta configuracion de inferencia; el modelo base anuncia 1.000.000 nativo |
| Tipos de cuantizacion | EXL3 4,0 bpw (este repo); la misma serie incluye EXL3 3,0/5,0 bpw y GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, IQ4_NL, IQ3_S |
| Idiomas soportados | no disponible (el campo `languages` del Hub esta vacio; la model card no lista idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3), libreria exllamav3; tamano del repo 41,4 GB |

## Arquitectura y entrenamiento
La arquitectura Qwen4 combina atencion lineal y atencion dispersa (hibrida), lo que reduce el cache KV y acelera la inferencia en secuencias largas, ademas de soportar ventanas nativas de 1.000.000 de tokens segun la model card del modelo base. La familia incluye embeddings n-gram que mejoran la calidad sin coste extra de calculo ni memoria, y un modulo MTP (Multi-Token Prediction) que actua como decodificacion especulativa; el equipo Qwen actualizo el modulo MTP el 7 de diciembre de 2026 para acelerar la generacion. El modelo subyacente tiene 3B parametros activos sobre un total de 35B y ha pasado por un proceso de post-entrenamiento (fase post-trained indicada en la model card del base, sin detalle de datos ni de si hubo RLHF/DPO).

La cuantizacion de Xylolabs aplica EXL3 a 4,0 bpw sobre Qwen4-35B-A3B con revision `c93e56b8`, preservando la torre de vision y la cabeza MTP. El autor reporta que la tabla n-gram de 20,8 GB se lee desde disco y no ocupa VRAM. No se documentan los datos de calibracion ni el conjunto de evaluacion mas alla de WikiText-2, chat y texto retenido.

## Capacidades
- Generacion de texto en modo conversacional.
- Razonamiento y cadenas de pensamiento; el modo think puede desactivarse con `chat_template_kwargs: {"enable_thinking": false}`.
- Capacidades de vision: el modelo conserva la torre de vision y el pipeline image-text-to-text.
- Codigo y matematicas (soporte no documentado de forma explicita en esta model card, aunque heredado del base Qwen4).
- Multi-step reasoning y agentes de largo horizonte (el base Qwen4 se presenta como modelo para agentes de largo alcance).
- Tool calling / function calling: no documentado en esta model card; el servicio cloud de Qwen lo menciona para su API, no para los pesos locales.
- Multilinguismo: no disponible; no se listan idiomas en el Hub ni en la card.
- Decodificacion especulativa con MTP.

## Casos de uso
- Asistente de vision en un portatil con GPU de 24 GB: con 20,3 GiB de VRAM a 32.768 tokens, el modelo puede describir imagenes, responder preguntas sobre capturas o documentos escaneados y mantener conversacion multi-turno sin salir del equipo.
- Atencion al cliente con contexto largo: utilizar TabbyAPI con `--max-seq-len 32768` para conversaciones multi-turno largas (historial de tickets, politicas internas) en una sola GPU consumer.
- Copiloto de codigo local con razonamiento desactivado: la opcion de apagar think reduce tokens generados, util para autocompletado en entornos sin conexion con una RTX 4090 o similar.
- Analisis de agentes de largo alcance: la arquitectura Qwen4 con MTP y n-gram embeddings esta pensada para tareas encadenadas; usar la cuantizacion 4,0 bpw como servidor de bajo coste en una H200 o A100.
- Prototipado de pipelines de vision-lenguaje: al conservar la torre de vision, permite evaluar extraccion de informacion de imagenes (facturas, formularios) en entornos de desarrollo antes de saltar a un despliegue con cuantizacion mayor.
- Evaluacion y benchmarking de cuantizaciones: con los datos de KL y memoria publicados por Xylolabs, sirve como referencia de calidad para comparar 4,0 bpw con Q4_K_M (0,0423) o IQ4_NL (0,0484) en el mismo modelo.
- Chat local en estaciones con 24 GB: combinacion de 32.768 tokens de contexto, modos think on/off y conversacion sin telemetria ni subir datos a la nube.

## Benchmarks y rendimiento

La model card del repositorio no publica resultados de benchmarks tipo MMLU, HumanEval o GSM8K. Publica, en cambio, fidelidad frente a BF16 (KL divergencia media y Top-1 en texto retenido, a 4.096 tokens de contexto) para la serie de cuantizaciones del modelo.

| Cuantizacion | VRAM | Tamano | Mean KL | Top-1 |
|---|---:|---:|---:|---:|
| Q8_0 | 35,6 GiB | 60,82 GB | 0,0242 | 94,05% |
| Q6_K | 28,4 GiB | 52,68 GB | 0,0259 | 93,73% |
| Q5_K_M | 25,7 GiB | 42,96 GB | 0,0302 | 93,39% |
| EXL3 5,0 bpw | 23,2 GiB | 45,55 GB | 0,0247 | 93,93% |
| Q4_K_M | 22,7 GiB | 35,76 GB | 0,0423 | 91,85% |
| ProCreations 4,5 bpw | 21,6 GiB | 38,95 GB | 0,0371 | 92,41% |
| IQ4_NL | 20,7 GiB | 33,55 GB | 0,0484 | 91,07% |
| **EXL3 4,0 bpw (este repo)** | **19,3 GiB** | **41,35 GB** | **0,0401** | **92,12%** |
| Q3_K_M | 18,8 GiB | 31,44 GB | 0,0605 | 90,22% |
| IQ3_S | 17,7 GiB | 30,36 GB | 0,0711 | 89,48% |
| spiritbuun KFC-3,25bpw | 16,3 GiB | 37,87 GB | 0,0628 | 89,39% |
| EXL3 3,0 bpw | 15,3 GiB | 37,14 GB | 0,0842 | 88,83% |

El autor destaca que, a igualdad de VRAM (interpolando entre 4,0 y 5,0 bpw a 21,6 GiB), su KL estimada es 0,030 frente a 0,037 de ProCreations 4,5 bpw. Las cifras de rendimiento de velocidad reportadas son 20,3 GiB de memoria GPU y 159 tok/s en una NVIDIA H200 a 32.768 tokens de contexto.

## Requisitos de hardware
- VRAM: 19,3 GiB a 4.096 tokens de contexto; 20,3 GiB a 32.768 tokens. La tabla n-gram de 20,8 GB se lee de disco y no consume VRAM.
- GPU recomendada: NVIDIA H200 (referencia de velocidad del autor); funciona en GPU de 24 GB (RTX 4090, RTX 3090, A5000, L4/RTX 6000 Ada con margen).
- Cabe en GPU consumer de 24 GB: si, con 32.768 tokens de contexto.
- Requisitos: Python 3.10 a 3.14, git y una GPU NVIDIA con 24 GB; SSD para la tabla n-gram y los pesos (repo de 41,4 GB).
- Despliegue: TabbyAPI (libreria exllamav3); no se documenta compatibilidad con vLLM, llama.cpp u Ollama para este formato EXL3, aunque los GGUF equivalentes de la misma serie cubren llama.cpp.
- Throughput: 159 tok/s en una H200 a 32.768 tokens segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs Qwen4-35B-A3B EXL3 4,0 bpw (este) | 35B totales / 3B activos | 32.768 (base: 1M) | Apache-2.0 | Hugging Face | 19,3 GiB, KL 0,0401 |
| Xylolabs Qwen4-35B-A3B EXL3 3,0 bpw | 35B / 3B | 32.768 | Apache-2.0 | Hugging Face | 15,3 GiB, KL 0,0842 |
| Xylolabs Qwen4-35B-A3B Q4_K_M | 35B / 3B | 32.768 | Apache-2.0 | Hugging Face | 22,7 GiB, formato GGUF, KL 0,0423 |
| ProCreations Qwen4-35B-A3B EXL3 4,5 bpw | 35B / 3B | no disponible | Apache-2.0 (heredada) | ModelScope | 21,6 GiB, KL 0,0371 |
| Qwen/Qwen4-35B-A3B (BF16) | 35B / 3B | 1.000.000 | Apache-2.0 | Hugging Face | Referencia de calidad, requiere mucha mas VRAM |

## Limitaciones y advertencias
- La cuantizacion 4,0 bpw introduce perdida de fidelidad: KL media 0,0401 y Top-1 92,12% frente al 94,05% de Q8_0; en tareas sensibles a precision conviene subir a EXL3 5,0 bpw o Q6_K.
- El formato es EXL3 y depende de exllamav3/TabbyAPI; no es portable a vLLM, llama.cpp ni Transformers sin reconvertir.
- La model card no lista idiomas soportados ni datos de sesgo o alucinacion del modelo base; estos aspectos no estan documentados en el repositorio.
- Discrepancia de parametros: los metadatos del Hub reportan 10.265.124.480 parametros, mientras el nombre indica 35B; no se aclara en la card.
- El contexto practico anunciado en esta publicacion es 32.768 tokens; el contexto nativo de 1.000.000 corresponde al modelo base y depende de implementaciones compatibles con atencion lineal.
- La tabla n-gram de 20,8 GB se lee de disco: sin SSD el rendimiento se degrada.
- La torre de vision y la cabeza MTP estan incluidas, pero no se documenta calidad especifica para tareas multimodales en este checkpoint cuantizado.
- La licencia Apache-2.0 permite uso comercial; se recomienda revisar el archivo NOTICE y las condiciones del modelo base Qwen4-35B-A3B.
- El repositorio lleva publicado el mismo dia de su creacion (28/12/2026) con 0 descargas y 0 likes: no hay validacion de la comunidad.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-EXL3-4.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- TabbyAPI (fork/repo del autor): https://github.com/theroyallab/tabbyAPI
- Assets del proyecto (repo XylolabsInc): https://github.com/XylolabsInc/tensix-bfp-gptq
- Cuantizacion ProCreations 4,5 bpw: https://modelscope.cn/models/ProCreations/Qwen4-35B-A3B-EXL3-4.5bpw
- Cuantizacion spiritbuun KFC-3,25bpw: https://modelscope.cn/models/hf/spiritbuun-Qwen4-35B-A3B-EXL3-KFC-3.25bpw
- Qwen4-Max (blog): https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud, vista de Qwen4-35B-A3B: https://www.qwencloud.com/models/qwen4-35b-a3b
