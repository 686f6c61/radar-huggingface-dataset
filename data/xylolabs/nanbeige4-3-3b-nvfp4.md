# Xylolabs/Nanbeige4.3-3B-NVFP4

## Resumen

Nanbeige4.3-3B-NVFP4 es la version cuantizada en NVFP4 del modelo Nanbeige4.3-3B, un modelo compacto de tipo agente desarrollado por Nanbeige y cuantizado por Xylolabs. El modelo base emplea una arquitectura Looped Transformer con 3.000 millones de parametros no de embedding, disenado para tareas de programacion, uso de herramientas, trabajo de oficina profesional, investigacion profunda y razonamiento. Esta variante concreta aplica cuantizacion NVFP4 (formato FP4 E2M1 con grupos de 16) mediante la herramienta modelopt de NVIDIA, con metodo OBS/GPTQ, para su despliegue en motores de inferencia como SGLang, vLLM y TensorRT-LLM.

La relevancia de esta ficha radica en que ofrece un modelo de 3B con capacidades de agente y razonamiento en un formato de pesos de 3,81 GB, lo que reduce los requisitos de memoria frente a la version BF16 y facilita su despliegue en GPU con soporte de FP4. La cuantizacion se ha validado frente a BF16 con metricas de divergencia KL y acuerdo top-1 en WikiText-2, chat y texto reservado, con dos variantes de activacion (W4A16 y W4A4).

El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial, y mantiene la compatibilidad con el ecosistema transformers. La informacion disponible no incluye detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (modelo base Nanbeige4.3-3B) |
| Parametros totales | 3B no de embedding (segun model card del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, group-16, OBS/GPTQ); variantes W4A16 y W4A4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 3,8 GB; pesos cuantizados de 3,81 GB) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B se construye sobre Nanbeige4.2-3B y utiliza una arquitectura Looped Transformer, en la que el bloque transformer se aplica de forma iterativa, lo que permite aumentar la profundidad efectiva sin incrementar el numero de parametros. El modelo base fue entrenado con un proceso que combina SFT, On-Policy Distillation (OPD) desde Nanbeige4.3-33B y refinamiento con RL. La OPD alinea a nivel de token con ponderacion de recompensa a nivel de respuesta, centrandose en turnos criticos y propensos a errores donde el modelo profesor destaca y el estudiante aun falla.

Esta variante NVFP4 no modifica la arquitectura: aplica cuantizacion post-entrenamiento con modelopt de NVIDIA y el metodo OBS/GPTQ, con grupos de 16 y formato FP4 E2M1. Los pesos, tokenizador y ficheros de configuracion del modelo base corresponden a la revision 3c941ac5 (byte-identica a e46ac262, usada para la calibracion). La cuantizacion se evaluo en NVIDIA H200 con PyTorch CUDA y dequantizacion empaquetada NVFP4 frente a BF16.

## Capacidades

- Generacion de texto y razonamiento en tareas de agente.
- Programacion y generacion de codigo.
- Uso de herramientas (tool calling) y function calling.
- Flujos de agente multi-paso y razonamiento de largo horizonte.
- Trabajo de oficina profesional y tareas de investigacion profunda.
- Modo Non-Thinking para flujos locales de baja latencia.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con razonamiento y uso de herramientas para consultar sistemas internos; su tamano de 3B y su modo Non-Thinking permiten respuestas rapidas en despliegue local.
- Generacion de codigo en produccion: al soportar tool calling y razonamiento multi-paso, puede integrarse en pipelines de CI/CD para generar parches, revisar codigo o ejecutar tareas de agente sobre repositorios.
- Agentes de investigacion profunda: el modelo base destaca en tareas de largo horizonte y busqueda iterativa, por lo que es adecuado para flujos que requieren planificacion y consulta de fuentes.
- Automatizacion de tareas de oficina: generacion de documentos, resumenes y hojas de calculo mediante tool calling en entornos de escritorio o servidor.
- Despliegue en servidores con GPU de gama media: la cuantizacion NVFP4 reduce el peso a 3,81 GB, lo que permite servir el modelo en GPU con soporte FP4 y menor huella de memoria que BF16.
- Evaluacion y prototipado de agentes: el modelo sirve como base para probar harnesses de agente y comparar el impacto de la cuantizacion NVFP4 frente a BF16 en tareas reales.
- Ejecucion local en estaciones de trabajo: con variantes W4A16 y W4A4, el modelo puede desplegarse en entornos con recursos limitados para tareas de asistencia y generacion de texto.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente a BF16 en NVIDIA H200 (PyTorch CUDA, dequantizacion NVFP4 empaquetada):

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Xylolabs NVFP4 (W4A16) | 3,81 GB | 0,111586 | 87,23% | 0,078547 | 89,70% | 0,119722 | 86,32% | 0,103285 | 25/33 + 4/7 |
| Xylolabs NVFP4 (W4A4) | 3,81 GB | 0,259470 | 79,30% | 0,185738 | 83,24% | 0,339559 | 76,32% | 0,261589 | 23/33 + 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para esta variante cuantizada. La model card del modelo base menciona que supera a todos los baselines de 4B o menos en 41 benchmarks y lidera frente a modelos de 9B y 15B, pero no se incluyen cifras concretas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos NVFP4 ocupan 3,81 GB; el consumo total depende de la longitud de contexto y del motor de inferencia, pero se situa por encima de los 4 GB.
- GPU recomendadas: NVIDIA H200 (usada para la evaluacion), y GPU con soporte de FP4 como las de arquitectura Blackwell; para W4A16 puede requerirse soporte de dequantizacion en CUDA.
- Cabe en GPU consumer: no disponible de forma explicita; el formato NVFP4 requiere soporte de hardware o dequantizacion en software, por lo que no se garantiza en GPU consumer sin ese soporte.
- Opciones de despliegue: SGLang (comando `python3 -m sglang.launch_server --model-path Xylolabs/Nanbeige4.3-3B-NVFP4 --quantization modelopt_fp4`), vLLM y TensorRT-LLM. Existen formatos alternativos GGUF y MLX (8, 6 y 4 bits) para otros entornos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-NVFP4 (este) | 3B no de embedding | no disponible | Apache 2.0 | safetensors NVFP4 | Cuantizado por Xylolabs, 3,81 GB |
| Nanbeige4.3-3B (base) | 3B no de embedding | no disponible | Apache 2.0 | safetensors BF16 | Modelo base sin cuantizar |
| Nanbeige4.3-33B | 33B (segun nombre) | no disponible | no disponible | no disponible | Modelo profesor usado en OPD |
| Nanbeige4.2-3B | 3B (segun nombre) | no disponible | no disponible | no disponible | Modelo predecesor |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce divergencia respecto a BF16: la variante W4A4 presenta un Mean KL de 0,261589 y un acuerdo top-1 de 76,32% en texto reservado, notablemente inferior a W4A16 (Mean KL 0,103285, top-1 86,32%).
- El modelo base puede presentar sesgos y alucinaciones; no se han publicado analisis especificos de sesgo en la informacion disponible.
- No se dispone de informacion sobre idiomas soportados ni sobre limitaciones de contexto.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse los ficheros LICENSE y NOTICE del repositorio.
- El despliegue en NVFP4 requiere motores y hardware con soporte de FP4 (SGLang, vLLM, TensorRT-LLM); en entornos sin ese soporte deben usarse los formatos GGUF o MLX alternativos.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- La model card advierte de que el modelo base es un modelo de agente compacto; su rendimiento en tareas fuera de su dominio de entrenamiento no esta documentado en la informacion disponible.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Xylolabs/Nanbeige4.3-3B-NVFP4
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Modelo predecesor: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Modelo profesor: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Formato GGUF: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-GGUF
- MLX 8-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-8bit
- MLX 6-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-6bit
- MLX 4-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-4bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/nanbeige4.3-3b-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Organizacion Nanbeige en GitHub: https://github.com/Nanbeige/
- Organizacion Nanbeige en ModelScope: https://modelscope.cn/organization/nanbeige
- Revision del modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/3c941ac514081ebd081626c3cdb8b5c8b89eb6ac
