# Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit es una cuantizacion en 8 bits del modelo Nemotron-Labs-Cascade-3-30B-A3B de NVIDIA, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion en hardware Apple Silicon. El modelo base es un Mixture-of-Experts (MoE) de 30B parametros totales con 3B parametros activos, entrenado especificamente para tareas de codigo agentico: ingenieria de software, uso de terminal, desarrollo front-end, ciberseguridad y creacion 3D.

La relevancia de esta version concreta radica en que ofrece una cuantizacion de alta fidelidad (8 bits, `group_size=64`) que, segun la model card, alcanza un 95,23% de acuerdo Top-1 con la referencia BF16 de PyTorch y un KL medio de 0,0119, con un tamano de pesos de 33,38 GB. Esto permite ejecutar un modelo MoE de 30B en equipos Apple con memoria unificada suficiente, manteniendo una degradacion muy baja respecto al modelo original.

El modelo base se post-entrena a partir de NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 mediante Cascade RL y destilacion on-policy multidominio (MOPD), y se distribuye bajo licencia OpenMDW 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), tipo `nemotron_h` |
| Parametros totales | 30B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (group_size=64); el autor publica tambien versiones 4-bit y 6-bit |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (`openmdw-1.1`) |
| Formato de pesos | MLX safetensors (libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 30B parametros con 3B activos por token, identificado en los tags como `nemotron_h`. Se post-entrena desde NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16, el mismo modelo base empleado por Nemotron-Cascade 2. El entrenamiento combina Cascade RL con destilacion on-policy multidominio (MOPD), y se escalo el entrenamiento con aproximadamente 1 millon de entornos y tareas repartidas entre ingenieria de software (SWE), uso de terminal, codigo front-end, ciberseguridad y creacion 3D.

La cuantizacion de Xylolabs se genero a partir de la revision `69f8b672dd15` del modelo de NVIDIA con `group_size=64`, y fue evaluada contra la referencia BF16 de PyTorch en los splits Wiki, Chat y Held-out. No se dispone de detalles adicionales sobre la composicion exacta del dataset, el numero de tokens de entrenamiento ni innovaciones tecnicas especificas del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline `text-generation`, tags `conversational`).
- Codigo agentico: ingenieria de software, resolucion de issues, uso de terminal, desarrollo front-end, ciberseguridad y creacion 3D, segun los benchmarks reportados por NVIDIA.
- Razonamiento en tareas de codigo y agentes multi-paso (SWE Verified, SWE Multilingual, SWE Pro V1/V2, GPQA-Diamond en la comparativa del autor).
- Capacidades multilingues en codigo (benchmark SWE Multilingual reportado), aunque los idiomas naturales soportados no estan detallados.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.
- Vision y audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo agentico en local sobre Apple Silicon: el modelo puede ejecutarse con `mlx-lm` en un Mac con memoria unificada suficiente (33,38 GB de pesos en 8 bits) para resolver tareas de programacion multi-paso sin depender de la nube, aprovechando su entrenamiento en SWE y uso de terminal.
- Resolucion automatizada de issues en repositorios: con un 75,7 en SWE Verified y 73,1 en SWE Multilingual, es adecuado para pipelines que reciben un issue y generan un parche candidato que luego se valida con tests en CI.
- Automatizacion de tareas de terminal y scripting: su entrenamiento en "terminal use" lo hace apto para agentes que interpretan comandos, inspeccionan ficheros y ejecutan secuencias de shell bajo supervision.
- Generacion de codigo front-end: el entrenamiento incluye desarrollo front-end, por lo que puede emplearse para prototipado de componentes y paginas a partir de descripciones en lenguaje natural.
- Analisis y asistencia en ciberseguridad: el modelo se entreno en dominios de ciberseguridad, lo que permite usarlo como apoyo en revision de configuraciones, scripts de auditoria y tareas de analisis dentro de un flujo controlado.
- Evaluacion comparativa de cuantizaciones en investigacion: al publicar el autor metricas de KL medio y acuerdo Top-1 frente a BF16 para 4, 6 y 8 bits, este repo sirve como referencia para estudiar el impacto de la cuantizacion en modelos MoE sobre MLX.
- Despliegue de un MoE de 30B en portatiles Apple: con solo 3B parametros activos, la inferencia es mas ligera que la de un modelo denso de 30B, lo que facilita su uso interactivo en estaciones de trabajo Mac.

## Benchmarks y rendimiento

Resultados del modelo base reportados por NVIDIA en la model card (comparativa con modelos de la misma categoria). Un guion indica puntuacion no disponible u omitida en el informe oficial.

| Benchmark | Qwen3.6 35B-A3B | Qwen3.8 27B | Muse Glimmer-30B | Inkling2 Mini 26B-A5B (loop) | Qwen4 35B-A3B | Nemotron-Labs-Cascade-3-30B-A3B |
|---|---:|---:|---:|---:|---:|---:|
| SWE Verified | 73,4 | — | 76,0 | 79,2 | — | 75,7 |
| SWE Multilingual | 67,2 | — | 66,9 | 73,7 | — | 73,1 |
| SWE Pro V1 | 49,5 | 61,7 | 51,2 | — | — | 59,4 |

Metricas de la cuantizacion MLX 8-bit de Xylolabs frente a la referencia BF16 de PyTorch (splits Wiki, Chat y Held-out):

| Repo | Tamano (GB) | KL medio | Top-1 | ans7 |
|---|---:|---:|---:|:---:|
| MLX 4-bit | 17,76 | 0,0802 | 87,60% | 6/7 |
| MLX 6-bit | 26,22 | 0,0227 | 93,45% | 7/7 |
| MLX 8-bit (este repo) | 33,38 | 0,0119 | 95,23% | 7/7 |

El autor indica que existen comparaciones completas frente a 8 builds MLX de la comunidad en `BENCHMARKS.md` y `accuracy-by-size.csv`, no incluidas en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: los pesos en 8 bits ocupan 33,38 GB segun la model card; el repo completo ocupa 66,9 GB (incluye artefactos adicionales). La memoria total necesaria para ejecutar el modelo debe sumar a los pesos la cache KV, no cuantificada en la informacion disponible.
- GPU recomendadas: al ser un formato MLX, el destino natural es hardware Apple Silicon (Mac con chip de la serie M y memoria unificada). No se proporcionan recomendaciones para GPU NVIDIA o AMD.
- Cabe en GPU consumer: en el ecosistema Apple, requiere un equipo con memoria unificada por encima de los 33,38 GB de pesos; no se especifican modelos concretos de Mac en la informacion disponible.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate` documentado en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este repo concreto.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (MLX 8-bit, este repo) | 30B | 3B | no disponible | OpenMDW 1.1 | MLX safetensors |
| Qwen3.6 35B-A3B | 35B | 3B | no disponible | no disponible | no disponible |
| Qwen3.8 27B | 27B | denso (no indicado) | no disponible | no disponible | no disponible |
| Muse Glimmer-30B | 30B | no disponible | no disponible | no disponible | no disponible |
| Inkling2 Mini 26B-A5B | 26B | 5B | no disponible | no disponible | no disponible |

En rendimiento de codigo agentico, el modelo base obtiene 75,7 en SWE Verified (frente a 73,4 de Qwen3.6 35B-A3B, 76,0 de Muse Glimmer-30B y 79,2 de Inkling2 Mini 26B-A5B), 73,1 en SWE Multilingual (superando a Qwen3.6 35B-A3B y Muse Glimmer-30B) y 59,4 en SWE Pro V1 (por encima de Qwen3.6 35B-A3B y Muse Glimmer-30B, por debajo de Qwen3.8 27B con 61,7). Los datos de licencia y contexto de los modelos comparados no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros figura como "sin verificar" en la ficha de Hugging Face; el tamano de 30B/3B proviene del nombre del modelo y de la model card del autor.
- Al tratarse de una cuantizacion de 8 bits, existe una degradacion medible frente a BF16 (KL medio 0,0119 y 95,23% de acuerdo Top-1), aunque baja; para tareas sensibles a precision conviene validar contra el modelo original.
- La licencia OpenMDW 1.1 es una licencia "other" con terminos propios; deben revisarse las condiciones de uso comercial en el enlace oficial antes de desplegar en produccion.
- El repo esta empaquetado exclusivamente para MLX; no se ofrecen pesos GGUF ni safetensors estandar para otros runtimes en la informacion disponible.
- No se detallan sesgos conocidos, riesgos de alucinacion, longitud de contexto ni idiomas naturales soportados.
- El modelo esta orientado a codigo agentico; su rendimiento en tareas generales fuera de ese dominio no esta documentado en la informacion proporcionada.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica poca validacion comunitaria independiente.

## Enlaces

- Repo Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit
- Repo MLX 4-bit del mismo autor: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit
- Repo MLX 6-bit del mismo autor: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-6bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Modelo base de preentrenamiento: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- Blog de NVIDIA sobre Nemotron Cascade-3: https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/
- Coleccion Nemotron-Cascade: https://huggingface.co/collections/nvidia/nemotron-cascade
- Coleccion Nemotron-Cascade-2: https://huggingface.co/collections/nvidia/nemotron-cascade-2
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
