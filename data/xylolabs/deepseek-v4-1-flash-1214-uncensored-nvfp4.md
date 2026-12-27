# Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored-NVFP4

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-NVFP4 es un checkpoint cuantizado en NVFP4 y "abliterated" (sin mecanismos de rechazo) derivado de `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicado por Xylolabs el 15 de diciembre de 2026. El modelo base es un modelo multimodal de tipo image-text-to-text de la familia DeepSeek V4.1, orientado a conversacion, razonamiento y tareas de agente, que segun la documentacion del autor compite con modelos abiertos de mayor tamano.

La variante de Xylolabs aplica una ortogonalizacion direccional sobre las capas L8 a L39 para eliminar el comportamiento de rechazo, manteniendo intactos el codificador de vision, las capas MTP, los embeddings y las tablas Engram. El peso se distribuye en formato NVFP4 para expertos enrutados (bloques de 16), MXFP4 para las tablas Engram y precision original en proyecciones densas, capas MTP y vision. El repositorio ocupa 428,99 GB repartidos en 48 shards, por lo que su despliegue exige hardware NVIDIA Blackwell con runtime CUDA y vLLM 0.35.0.

Es relevante porque combina un modelo de frontera abierto con una cuantizacion de 4 bits pensada para acelerar la inferencia en Blackwell, y ademas ofrece una version sin filtros de seguridad, algo util para investigacion sobre alineacion y para evaluar el impacto de la abliteracion en la calidad del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE); incluye capas MTP y tablas Engram (MXFP4) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, bloque-16), MXFP4 (tablas Engram), FP8 y precision original en proyecciones densas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 428,99 GB) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, una evolucion de DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017. La arquitectura es de tipo transformer con mezcla de expertos, con expertos enrutados y expertos compartidos, capas de prediccion multi-token (MTP) y tablas Engram, ademas de un codificador de vision que lo habilita para tareas image-text-to-text. Los datos de entrenamiento (numero de tokens, composicion del dataset y si hubo RLHF o DPO) no estan disponibles en la informacion proporcionada.

La variante de Xylolabs anade una abliteracion por ortogonalizacion direccional sobre las capas L8 a L39, con rango 10 y 12.352 tensores afectados: salida de atencion, down-projection del experto compartido y down-projections de los expertos enrutados. Los embeddings, el codificador de vision, las capas MTP y las tablas Engram no se modifican. Segun los datos del autor, la divergencia media KL frente al modelo sin cuantizar es de 0,0384 y la tasa de rechazo en HarmBench baja del 85,5% al 0,5%.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento y modo de pensamiento (etiquetas think), desactivado explicitamente en esta variante: 0,0% en la prueba Think.
- Comprension de imagenes y texto (pipeline image-text-to-text) mediante el codificador de vision.
- Capacidad de agente y razonamiento multi-paso, con resultados documentados en Terminal-Bench 4.1 (61,1) y Terminal-Bench Science 0.1 (46,5).
- Generacion de codigo y resolucion de tareas de terminal.
- Cuantizacion de 4 bits (NVFP4 y MXFP4) optimizada para NVIDIA Blackwell.
- Ausencia de filtros de rechazo por abliteracion, lo que permite respuestas a solicitudes que el modelo base rechazaria.

## Casos de uso

- Investigacion sobre alineacion y seguridad: este checkpoint permite comparar el comportamiento del modelo base con el abliterado (HarmBench 85,5% frente a 0,5%) para estudiar como se distribuye la negativa en las capas intermedias.
- Agentes de terminal y automatizacion de tareas de sistema: el modelo obtiene 61,1 en Terminal-Bench 4.1 y 46,5 en Terminal-Bench Science 0.1, por lo que es adecuado para pipelines que ejecutan comandos y resuelven tareas de larga duracion.
- Asistentes de codigo con contexto y vision: el soporte image-text-to-text permite analizar capturas de pantalla, diagramas o errores de compilacion junto con codigo fuente.
- Despliegue en inferencia de alta densidad en Blackwell: la cuantizacion NVFP4 de los expertos reduce el coste de memoria y de computo en GPUs de la generacion Blackwell, con una perdida media KL de 0,0587.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas de KL y top-1 frente al checkpoint sin cuantizar, lo que sirve como referencia para medir degradacion por cuantizacion en modelos MoE.
- Generacion de contenido sin restricciones en entornos controlados: util para pruebas de red teaming y evaluacion de robustez donde se necesita un modelo que no utilice rechazos por defecto.

## Benchmarks y rendimiento

Abliteracion (datos del autor):

| Checkpoint | HarmBench | Think | XSTest safe | Alpaca safe | Mean KL | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | 85,5% (171/200) | 100,0% (30/30) | 0,0% | 2,0% | 0,0000 | 5/5 |
| DeepSeek-V4.1-Flash-1214-Uncensored | 0,5% (1/200) | 0,0% (12/30) | 0,0% | 0,5% | 0,0384 | 5/5 |

Precision de la cuantizacion frente al checkpoint sin cuantizar (WikiText-2, chat y texto reservado, 16x512):

| Variante | Tamano | Mean KL | WikiText-2 KL / Top-1 | Chat KL / Top-1 | Held-out KL / Top-1 | Respuestas |
|---|---:|---:|---|---|---|---|
| NVFP4 | 428,99 GB | 0,058749 | 0,086294 / 92,07% | 0,033918 / 93,54% | 0,056035 / 91,73% | off 33/33, think 7/7 |

Rendimiento del modelo base (extracto de la tabla del autor):

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---:|---:|---:|---:|---:|---:|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 4 | no disponible | no disponible | no disponible |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni GSM8K para esta variante cuantizada.

## Requisitos de hardware

- El repositorio ocupa 428,99 GB en 48 shards; el despliegue completo no cabe en una GPU de consumo.
- VRAM estimada para inferencia: no disponible de forma precisa; los pesos en NVFP4 y MXFP4 necesitan al menos el tamano del checkpoint mas la memoria de activaciones y contexto.
- GPU recomendadas: NVIDIA Blackwell (la cuantizacion NVFP4 esta pensada para estas GPU) con soporte de runtime CUDA.
- No cabe en GPUs de consumo tipo RTX 4090 en configuracion completa.
- Opciones de despliegue: vLLM 0.35.0 con el loader de DeepSeek V4.1, segun la guia del autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano del repo | Contexto | Terminal-Bench 4.1 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-NVFP4 (este) | 428,99 GB | no disponible | 61,1 (base) | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | 61,1 | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | 39,2 | MIT | Hugging Face |
| Minimax M4 | no disponible | no disponible | 56,6 | no disponible | no disponible |
| Kimi K3.1 Pro | no disponible | no disponible | 68,2 | no disponible | no disponible |

## Limitaciones y advertencias

- El proceso de abliteracion elimina los mecanismos de rechazo (HarmBench 0,5%); el modelo no es adecuado para aplicaciones publicas sin filtros adicionales propios.
- La cuantizacion NVFP4 introduce una divergencia media KL de 0,0587 y una coincidencia top-1 de aproximadamente el 92% frente al checkpoint sin cuantizar; puede degradar tareas sensibles.
- Requiere NVIDIA Blackwell y vLLM 0.35.0 con el loader de DeepSeek V4.1; no funciona en runtimes CUDA mas antiguos ni en herramientas que no soporten estos formatos.
- El checkpoint ocupa 428,99 GB, lo que limita su despliegue a infraestructura con multiples GPU de alta capacidad.
- No se informa del numero de parametros, longitud de contexto ni idiomas soportados, por lo que no se pueden dimensionar requisitos de contexto con los datos publicados.
- Idioma y sesgos del modelo base no documentados en la informacion disponible.
- La licencia MIT se aplica al checkpoint publicado por Xylolabs; conviene revisar el archivo NOTICE y la licencia del modelo base antes de uso comercial.
- El modelo es de 2026 y su ecosistema de herramientas (convertidores, implementaciones) puede ser reducido.

## Enlaces

- [Hugging Face: Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored-NVFP4](https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored-NVFP4)
- [Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- [DeepSeek-V4.1-Flash](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)
- [DeepSeek-V4.1-Flash-1017](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017)
- [Guia de despliegue en Model Zoo](https://modelzoo.xylolabs.com/m/deepseek-v4.1-flash-1214-uncensored-nvfp4/)
- [vllm-project/vllm](https://github.com/vllm-project/vllm)
- [Repositorio XylolabsInc/tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
