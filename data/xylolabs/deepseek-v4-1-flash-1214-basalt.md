# Xylolabs/DeepSeek-V4.1-Flash-1214-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-Basalt es una cuantizacion en formato propietario Basalt v8 STQ del modelo multimodal deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por Xylolabs. Se distribuye como ficheros unicos `.basalt` pensados para estaciones de trabajo NVIDIA Blackwell y combina un tronco y una cabeza en `Q8_0`, embeddings en `Q6_K`, el modulo Engram en `Q5_K`, un drafter DSpark en `Q8_0` y vision en BF16, con expertos enrutados cuantizados mediante trellis `PAIR1` por experto.

El modelo base es un modelo de lenguaje de tipo MoE con capacidad de vision (pipeline `image-text-to-text`) orientado a tareas de agente, uso de herramientas y razonamiento de varios pasos. La relevancia de esta ficha concreta es que permite ejecutar un modelo de gran tamano en GPUs Blackwell con un peso en disco de entre 271,67 GB y 337,87 GB segun el pack, manteniendo metricas de divergencia KL bajas frente al modelo original.

La licencia declarada es MIT y el repositorio ocupa 609,5 GB. No se dispone de informacion sobre parametros totales, longitud de contexto ni idiomas soportados en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base DeepSeek-V4.1-Flash-1214) con modulo Engram y drafter DSpark |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Basalt v8 STQ (tronco `Q8_0`, cabeza `Q8_0`, embedding `Q6_K`, Engram `Q5_K`, drafter DSpark `Q8_0`, vision BF16, expertos enrutados trellis `PAIR1`); packs STQ-2.7bpw y STQ-1.75bpw |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.basalt` (single-file); tambien disponibles GGUF, NVFP4, MLX-4bit, MLX-3bit y Sushi-STQ |
| Tamano en disco | 337,87 GB (STQ-2.7bpw) / 271,67 GB (STQ-1.75bpw) |
| Memoria cargada | 188,8 GiB (STQ-2.7bpw) / 127,1 GiB (STQ-1.75bpw) |
| Libreria | basalt |
| Hardware objetivo | NVIDIA Blackwell (estaciones de trabajo); metricas medidas en 2x NVIDIA H200 |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es una iteracion sobre DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017. La model card del base describe mejoras sistematicas sobre las versiones anteriores, pero no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La arquitectura es de tipo MoE con expertos enrutados, un modulo denominado Engram y un drafter DSpark, lo que sugiere decodificacion especulativa en el pipeline de inferencia. El pipeline declarado es `image-text-to-text`, por lo que incorpora un codificador de vision.

La cuantizacion Basalt v8 STQ es una aportacion de Xylolabs: mantiene el tronco y la cabeza en `Q8_0` para preservar la calidad de las capas sensibles, cuantiza los embeddings en `Q6_K`, el modulo Engram en `Q5_K` y aplica trellis `PAIR1` por experto a los expertos enrutados. La model card menciona que el modelo base incorpora llamadas a herramientas en paralelo para reducir el numero de rondas de invocacion y el tiempo de espera en tareas de agente.

## Capacidades

- Generacion de texto y razonamiento de varios pasos.
- Capacidad multimodal de imagen a texto (pipeline `image-text-to-text`), con vision en BF16.
- Llamadas a herramientas y funciones, incluyendo llamadas en paralelo para reducir rondas.
- Ejecucion de tareas de agente de codigo y terminal (evaluado con el harness Claude Code en Terminal-Bench y SWE-sweep).
- Razonamiento matematico de nivel investigacion (evaluado en THU-ResearchMath).
- Interaccion con entornos de escritorio (evaluado en OSWorld V2.1).
- Decodificacion especulativa mediante el drafter DSpark.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agentes de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD y en asistentes de desarrollo que ejecutan comandos en terminal, gracias a sus resultados en Terminal-Bench 4.1 (61,1) y SWE-sweep (13,1) y al soporte de llamadas a herramientas en paralelo.
- Automatizacion de tareas de escritorio: con OSWorld V2.1 en 83,3, es adecuado para agentes que operan interfaces graficas y flujos de trabajo administrativos en entornos controlados.
- Asistentes de investigacion matematica: THU-ResearchMath de 65,7 lo hace util para apoyo en problemas de nivel investigacion, siempre con verificacion humana de los resultados.
- Analisis de documentos con imagenes: el pipeline `image-text-to-text` permite procesar capturas, diagramas y documentos escaneados junto con texto en una misma conversacion.
- Despliegue en estaciones de trabajo Blackwell: los packs STQ-1.75bpw (127,1 GiB cargados) permiten servir el modelo en configuraciones de una o varias GPUs Blackwell mediante `basalt serve --gpu 0,1 --gpu-mode split`.
- Evaluacion comparativa de cuantizaciones: los ficheros `.basalt` permiten medir la divergencia KL frente al modelo original en WikiText-2, chat y texto reservado, util para decidir el equilibrio entre tamano y calidad.
- Servicio de chat multimodal con requisitos de licencia permisiva: al ser MIT, puede integrarse en productos comerciales sin restricciones adicionales conocidas.

## Benchmarks y rendimiento

Metricas del modelo base DeepSeek-V4.1-Flash-1214 frente a alternativas, segun la model card del base:

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---:|---:|---:|---:|---:|---:|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 42,9 | 38,1 | 67,1 | 63,3 |
| SWE-sweep | 13,1 | 4,9 | 3,9 | 2,9 | 11,6 | 10,1 |
| OSWorld V2.1 | 83,3 | 74,9 | 80,0 | 79,6 | 75,5 | 87,2 |
| THU-ResearchMath | 65,7 | 42,7 | 44,3 | 53,9 | 86,2 | 81,3 |

Metricas de fidelidad de la cuantizacion Basalt, medidas en 2x NVIDIA H200 frente al modelo original (8.176 tokens por split, 40 prompts greedy):

| Pack | Fichero | Tamano en disco | Cargado | WikiText-2 KL | Chat KL | Held-out KL | Answer check |
|---|---|---:|---:|---:|---:|---:|---:|
| Xylolabs STQ-2.7bpw | `DeepSeek-V4.1-Flash-1214-STQ-2.7bpw.basalt` | 337,87 GB | 188,8 GiB | 0,095238 | 0,053625 | 0,075499 | 40/40 |
| Xylolabs STQ-1.75bpw | `DeepSeek-V4.1-Flash-1214-STQ-1.75bpw.basalt` | 271,67 GB | 127,1 GiB | 0,285300 | 0,162303 | 0,172852 | 40/40 |

## Requisitos de hardware

- VRAM estimada: 188,8 GiB cargados para el pack STQ-2.7bpw y 127,1 GiB para el pack STQ-1.75bpw; el repositorio completo ocupa 609,5 GB en disco.
- GPU recomendadas: NVIDIA Blackwell para servir los ficheros `.basalt`; las metricas de fidelidad se midieron en 2x NVIDIA H200.
- Consumer GPU: no disponible; los requisitos de memoria cargada (127,1 GiB minimo) exceden la VRAM de GPUs de consumo habituales.
- Despliegue: `basalt serve <fichero>.basalt`, con soporte de multiples GPUs mediante `--gpu 0,1 --gpu-mode split`. Existen formatos alternativos GGUF, NVFP4, MLX-4bit, MLX-3bit y Sushi-STQ para otros entornos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Basalt | no disponible | no disponible | KL 0,095 en WikiText-2 (STQ-2.7bpw); 40/40 answer check | MIT | Hugging Face (Xylolabs) |
| DeepSeek-V4.1-Flash-1214 (original) | no disponible | no disponible | Terminal-Bench 4.1: 61,1; OSWorld V2.1: 83,3 | MIT | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | Terminal-Bench 4.1: 39,2; OSWorld V2.1: 74,9 | MIT | Hugging Face (deepseek-ai) |
| Kimi K3.1 Pro | no disponible | no disponible | Terminal-Bench 4.1: 68,2; OSWorld V2.1: 79,6 | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion introduce divergencia frente al modelo original: la KL en WikiText-2 sube de 0,095238 (STQ-2.7bpw) a 0,285300 (STQ-1.75bpw), por lo que el pack de menor peso degrada mas la fidelidad.
- Requiere hardware NVIDIA Blackwell para el formato `.basalt`; no es portable a GPUs de generaciones anteriores sin usar los formatos alternativos.
- El modelo base, segun su propia model card, sigue por detras de los modelos propietarios lideres en los benchmarks publicados.
- No se dispone de informacion sobre sesgos, idiomas soportados ni comportamiento fuera de los benchmarks citados.
- La licencia MIT es permisiva, pero conviene revisar las condiciones del modelo base y de los formatos derivados antes de uso comercial.
- Riesgo de alucinacion no cuantificado en la informacion disponible; en tareas de matematica y agentes se recomienda verificacion humana.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Hugging Face (Basalt): https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Version anterior del base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Version inicial del base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Formato GGUF: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-GGUF
- Formato NVFP4: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-NVFP4
- Formato MLX-4bit: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-4bit
- Formato MLX-3bit: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-3bit
- Sushi-STQ-2.7bpw: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw
- Sushi-STQ-1.75bpw: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw
- Repositorio basalt: https://github.com/jesdga95/basalt
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Web de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Perfil de DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
