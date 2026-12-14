# Xylolabs/Nanbeige4.3-3B-NVFP4

## Resumen

Nanbeige4.3-3B-NVFP4 es la version cuantizada a NVFP4 (FP4 E2M1 con grupos de 16) del modelo Nanbeige4.3-3B, publicada por Xylolabs. El modelo original lo desarrolla Nanbeige y es un modelo compacto orientado a tareas agénticas, construido sobre Nanbeige4.2-3B, con una arquitectura Looped Transformer y 3B parametros no de embedding. Esta version concreta reduce el peso a 3,81 GB mediante cuantizacion NVFP4 generada con modelopt y OBS/GPTQ, pensada para servir el modelo en SGLang, vLLM y TensorRT-LLM sobre hardware Blackwell.

La relevancia de esta ficha esta en que permite ejecutar un modelo agéntico de 3B con un peso muy reducido y precision FP4 en GPUs de ultima generacion, manteniendo una fidelidad razonable frente a BF16 (KL medio de 0,103 en la variante W4A16). El modelo base cubre codigo, uso de herramientas, trabajo de oficina, investigacion profunda y razonamiento, y segun su model card supera a todas las lineas base de hasta 4B y lidera de forma global frente a modelos de 9B-15B. La licencia es Apache 2.0 tanto en el modelo base como en la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (modelo base Nanbeige4.3-3B) |
| Parametros totales | 3B no de embedding (modelo base); recuento del repo sin verificar |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (modelopt, grupo 16, FP4 E2M1); variantes W4A16 y W4A4; tambien existen GGUF y MLX 8/6/4-bit en otros repos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (2 shards, 3,81 GB, 7,316 bits por peso incluyendo embeddings y LM head en BF16) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura Looped Transformer con 3B parametros no de embedding, construida sobre Nanbeige4.2-3B. El entrenamiento del modelo base introduce On-Policy Distillation (OPD) desde Nanbeige4.3-33B entre las fases de SFT y RL: combina alineacion densa a nivel de token con ponderacion de recompensa a nivel de respuesta, y centra la curacion de datos en turnos criticos, dificiles y propensos a error donde el profesor destaca y el alumno aun falla. Segun la model card, esta destilacion cierra la brecha de capacidad entre escalas antes del refinamiento por RL.

La cuantizacion la realiza Xylolabs sobre la revision upstream 3c941ac5 (identica byte a byte a e46ac262, usada para calibracion). Se aplica NVFP4 con modelopt y OBS/GPTQ, con embeddings y LM head mantenidos en BF16. Se ofrecen dos builds: W4A16 (pesos en FP4, activaciones en 16 bits) y W4A4 (pesos y activaciones en FP4). La model card no detalla el numero de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de texto conversacional y razonamiento, con un modo Non-Thinking rapido para flujos locales.
- Codigo y uso de herramientas (tool use / function calling), orientado a entornos agénticos.
- Tareas de oficina profesionales y flujos de investigacion profunda.
- Razonamiento multi-paso y generalizacion entre distintos harness agénticos.
- Capacidades multilingues: no disponibles en la informacion.
- Vision, audio u otras modalidades: no disponibles en la informacion.

## Casos de uso

- Agentes de codigo en local: el modelo soporta tool use y codigo, y con 3,81 GB en NVFP4 puede servirse en una GPU Blackwell consumer para asistentes de edicion y generacion de codigo con llamadas a herramientas.
- Automatizacion de oficina: redaccion de correos, resumenes y hojas de calculo guiadas por instrucciones, aprovechando el enfoque del modelo base en trabajo profesional de oficina.
- Investigacion profunda asistida: pipelines multi-paso que consultan fuentes y sintetizan resultados, apoyados en el razonamiento multi-paso del modelo.
- Despliegue de bajo coste en produccion: servir con SGLang (`--quantization modelopt_fp4`), vLLM o TensorRT-LLM sobre H200 o GPUs Blackwell para obtener throughput alto con un peso de 3,81 GB.
- Prototipado rapido en estaciones de trabajo: el modo Non-Thinking permite respuestas agiles en flujos interactivos locales sin depender de la nube.
- Evaluacion de agentes en harness heterogeneos: el modelo base generaliza entre distintos entornos agénticos, util para pruebas de integracion de herramientas y pipelines de CI/CD.

## Benchmarks y rendimiento

La model card de la cuantizacion aporta datos de fidelidad frente a BF16 medidos en NVIDIA H200 (PyTorch CUDA, dequantizacion NVFP4 empaquetada):

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | KL medio | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Xylolabs NVFP4 (W4A16) | 3,81 GB | 0,111586 | 87,23% | 0,078547 | 89,70% | 0,119722 | 86,32% | 0,103285 | 25/33 + 4/7 |
| Xylolabs NVFP4 (W4A4) | 3,81 GB | 0,259470 | 79,30% | 0,185738 | 83,24% | 0,339559 | 76,32% | 0,261589 | 23/33 + 6/7 |

No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) para esta cuantizacion. La model card del modelo base menciona comparaciones frente a lineas base de hasta 4B y modelos de 9B-15B, pero sin cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,81 GB de pesos en NVFP4; el consumo real anade overhead de activaciones y cache KV, no cuantificado en la informacion.
- GPU recomendadas: NVIDIA H200 (usada para las mediciones de precision) y GPUs con soporte de FP4 de NVIDIA (Blackwell) para SGLang, vLLM y TensorRT-LLM.
- GPU consumer: el peso reducido sugiere viabilidad en GPUs consumer con soporte NVFP4; la informacion no confirma modelos concretos.
- Opciones de despliegue: SGLang (`python3 -m sglang.launch_server --model-path Xylolabs/Nanbeige4.3-3B-NVFP4 --quantization modelopt_fp4`), vLLM y TensorRT-LLM; para otros entornos existen variantes GGUF y MLX publicadas por el mismo autor.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-NVFP4 (Xylolabs) | 3B no de embedding | no disponible | NVFP4 (W4A16/W4A4) | Apache 2.0 | Hugging Face |
| Nanbeige4.3-3B (base) | 3B no de embedding | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Nanbeige4.3-33B | 33B (segun nombre) | no disponible | no disponible | no disponible | Hugging Face |

La model card del modelo base afirma que supera a todas las lineas base de hasta 4B y lidera globalmente frente a modelos de 9B-15B, pero no se aportan cifras concretas ni nombres de esos modelos en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce perdida de fidelidad frente a BF16; la variante W4A4 muestra un KL medio de 0,262 y top-1 de 76-83%, claramente inferior a W4A16.
- El recuento de parametros del repo figura como no verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Sesgos conocidos: no disponibles en la informacion.
- Riesgo de alucinacion: no cuantificado en la informacion; es un riesgo inherente a modelos generativos de 3B.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingue.
- Longitud de contexto: no disponible, lo que limita planificar cargas de contexto largo.
- Requiere hardware y stacks con soporte NVFP4 (SGLang, vLLM, TensorRT-LLM); en entornos sin FP4 conviene usar las variantes GGUF o MLX.
- Licencia Apache 2.0 permite uso comercial, pero deben revisarse los ficheros LICENSE y NOTICE del repo por las modificaciones de Xylolabs.

## Enlaces

- Hugging Face (cuantizacion NVFP4): https://huggingface.co/Xylolabs/Nanbeige4.3-3B-NVFP4
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Revision upstream usada: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/3c941ac514081ebd081626c3cdb8b5c8b89eb6ac
- Modelo profesor: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Version anterior del modelo base: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Variante GGUF: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-GGUF
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-4bit
- Organizacion Nanbeige en Hugging Face: https://huggingface.co/Nanbeige
- Organizacion Nanbeige en ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub de Nanbeige: https://github.com/Nanbeige/
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Discord de Nanbeige: https://discord.gg/H6pNjbt8Ad
- Twitter/X de Nanbeige: https://x.com/nanbeige
