# nvidia/Nemotron-Labs-Cascade-3-30B-A3B

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por NVIDIA Labs, con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Se post-entrena a partir de la base NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16, la misma que empleo Nemotron-Cascade 2, y esta orientado de forma explicita a tareas de programacion agentica, uso de terminal, tool calling y razonamiento multi-paso.

Su relevancia actual radica en que NVIDIA ha escalado de forma masiva los entornos de entrenamiento: cerca de un millon de entornos y tareas repartidas entre ingenieria de software (SWE), uso de terminal, desarrollo front-end, ciberseguridad y creacion 3D. El entrenamiento combina Cascade RL con destilacion on-policy multidominio (MOPD). Se distribuye bajo la licencia OpenMDW 1.1 y en formato safetensors compatible con transformers, con un repositorio de 63,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), tag de transformers `nemotron_h` |
| Parametros totales | 30B (segun el nombre del modelo; el recuento de parametros no esta verificado) |
| Parametros activos | 3B (segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) con 30B de parametros totales y unos 3B activos por token, lo que permite un coste de inferencia propio de un modelo de 3B manteniendo la capacidad representacional de uno de 30B. El tag de arquitectura en transformers es `nemotron_h`. No se dispone de detalles sobre el numero de tokens de preentrenamiento, la composicion del dataset base ni la longitud de contexto nativa en la informacion proporcionada.

El post-entrenamiento se basa en Cascade RL combinado con destilacion on-policy multidominio (MOPD), y parte del modelo base NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16. La innovacion principal es el volumen y la diversidad de entornos de entrenamiento: cerca de 1M de entornos y tareas que cubren ingenieria de software, uso de terminal, front-end, ciberseguridad y creacion 3D. La model card menciona etiquetas think para el modo de razonamiento, aunque no se detalla su funcionamiento interno.

## Capacidades

- Generacion de texto y razonamiento general, con modo de razonamiento mediante etiquetas think.
- Programacion agentica: resolucion de incidencias en repositorios reales (SWE Verified, SWE Multilingual, SWE Pro).
- Uso de terminal y ejecucion de comandos en entornos de linea de comandos (Terminal Bench).
- Tool calling y function calling para integracion con herramientas externas.
- Razonamiento multi-paso y comportamiento de agente en tareas de larga duracion.
- Generacion de repositorios completos a partir de lenguaje natural (NL2Repo).
- Tareas de ciberseguridad ofensiva/defensiva evaluadas en CyberGym.
- Creacion 3D y desarrollo front-end como dominios incluidos en el entrenamiento.
- Navegacion web y busqueda agentica (BrowseComp).
- Razonamiento matematico y STEM (AIME26, GPQA-Diamond, LiveCodeBench v6).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Resolucion automatica de incidencias en repositorios: el modelo puede recibir un issue y el arbol del proyecto para proponer un parche verificable, gracias a su entrenamiento especifico en SWE Verified y SWE Multilingual.
- Agentes de terminal autonomos: ejecucion de comandos, depuracion de entornos y tareas de administracion de sistemas, apoyandose en su rendimiento en Terminal Bench 2.1 (85,3).
- Asistentes de programacion en IDE con tool calling: integracion en extensiones que invocan al modelo para autocompletar, refactorizar o explicar codigo con llamadas a herramientas del entorno.
- Generacion de proyectos completos desde especificaciones: NL2Repo (55,6) lo hace adecuado para prototipado rapido de repositorios a partir de descripciones en lenguaje natural.
- Auditoria y analisis de seguridad: CyberGym (74,5) permite usarlo en pipelines de revision de vulnerabilidades y analisis de codigo malicioso.
- Agentes de navegacion web: BrowseComp (70,5) lo situa como opcion para automatizacion de busqueda y extraccion de informacion en entornos web.
- Tutoria y resolucion de problemas matematicos: AIME26 (93,8) y LiveCodeBench v6 (84,2) lo hacen util en plataformas educativas de STEM.
- Automatizacion de tareas de atencion al cliente con tool calling: Tau3 (72,9) indica buen desempeno en dialogos con herramientas, adecuado para agentes de soporte que consultan sistemas internos.

## Benchmarks y rendimiento

Resultados publicados en la model card (guion = no disponible en el informe oficial):

| Benchmark | Cascade-3-30B-A3B | Qwen3.6 35B-A3B | Qwen3.8 27B | Muse Glimmer-30B | Inkling2 Mini 26B-A5B | Qwen4 35B-A3B |
|---|---|---|---|---|---|---|
| SWE Verified | 75,7 | 73,4 | — | 76,0 | 79,2 | — |
| SWE Multilingual | 73,1 | 67,2 | — | 66,9 | 73,7 | — |
| SWE Pro V1 | 59,4 | 49,5 | 61,7 | 51,2 | — | — |
| SWE Pro V2 | 95,3 | — | — | — | — | — |
| SWE Pro V2 (Hard) | 79,2 | — | — | — | 77,9 | — |
| DeepSWE v1.1 | 55,4 | — | 42,2 | — | 48,2 | 61,8 |
| FrontierCode-AA 2.0 | 15,7 | — | 14,9 | — | 15,1 | 16,1 |
| Terminal Bench 2.1 | 85,3 | 44,9 | 73,0 | 51,7 | 71,6 | 85,7 |
| Terminal Bench 4.0 | 19,1 | 0 | 3,3 | — | 5,6 | 19,9 |
| Terminal Bench 4.1 | 18,5 | 0 | — | — | — | 21,2 |
| NL2Repo | 55,6 | 29,4 | 42,3 | — | — | 51,7 |
| CyberGym | 74,5 | 38,5 | 73,6 | — | — | — |
| BrowseComp | 70,5 | 66,0 | 70,5 | — | — | — |
| Tau3 | 72,9 | 67,2 | 75,5 | — | — | — |
| AIME26 | 93,8 | 92,7 | — | 94,7 | — | — |
| LiveCodeBench v6 | 84,2 | 80,4 | 90,3 | — | — | — |

No se han publicado resultados de GPQA-Diamond en la informacion disponible, aunque la model card menciona que aparece en la figura comparativa.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El repositorio pesa 63,2 GB en safetensors, lo que corresponde a pesos en BF16/FP16; el recuento de parametros no esta verificado.
- GPU recomendadas: no disponible. Por tamano de pesos en BF16, el modelo completo requiere del orden de 60 GB de VRAM, lo que apunta a A100 80GB, H100 80GB o configuraciones multi-GPU en consumer.
- Consumer GPU: no disponible. Con cuantizacion a 4 bits y 3B activos podria ser viable en GPUs de 24 GB, pero no hay datos oficiales que lo confirmen.
- Opciones de despliegue: transformers (libreria declarada). No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE Verified | Terminal Bench 2.1 | Licencia |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B | 30B totales / 3B activos | no disponible | 75,7 | 85,3 | OpenMDW 1.1 |
| Qwen3.6 35B-A3B | 35B / 3B activos | no disponible | 73,4 | 44,9 | no disponible |
| Qwen3.8 27B | 27B | no disponible | no disponible | 73,0 | no disponible |
| Inkling2 Mini 26B-A5B | 26B / 5B activos | no disponible | 79,2 | 71,6 | no disponible |
| Qwen4 35B-A3B | 35B / 3B activos | no disponible | no disponible | 85,7 | no disponible |

Cascade-3 destaca en SWE Multilingual (73,1), NL2Repo (55,6) y CyberGym (74,5) frente a sus comparables, mientras que Qwen4 35B-A3B lo supera ligeramente en Terminal Bench y DeepSWE. Inkling2 Mini obtiene mejor SWE Verified.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta; como modelo generativo de codigo y agentes, debe validarse la salida en produccion.
- Longitud de contexto: no disponible, lo que impide planificar tareas con ventanas largas sin verificacion previa.
- Idiomas soportados: no disponibles; el enfoque en SWE Multilingual sugiere cobertura de varios lenguajes de programacion, pero no se detallan idiomas naturales.
- Licencia: OpenMDW 1.1, etiquetada como `other` en Hugging Face; deben revisarse los terminos de uso comercial antes de desplegar.
- Caveat de parametros: Hugging Face advierte que el recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- Requiere codigo personalizado (`custom_code` en los tags), lo que puede complicar el despliegue en entornos que no ejecutan codigo remoto.

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- Blog de Nemotron Cascade 3: https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/
- Coleccion Nemotron Cascade: https://huggingface.co/collections/nvidia/nemotron-cascade
- Coleccion Nemotron Cascade 2: https://huggingface.co/collections/nvidia/nemotron-cascade-2
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Web NVIDIA: https://www.nvidia.com/
