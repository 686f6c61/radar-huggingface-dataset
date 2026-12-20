# zax-studio/Nemotron-Labs-Cascade-3-30B-A3B

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 30.000 millones de parametros totales y 3.000 millones activos por token, desarrollado por NVIDIA Labs dentro de la familia Nemotron-Cascade. Se trata de un ajuste fino (post-training) sobre el modelo base NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16, orientado especificamente a coding agentico, uso de terminal, ciberseguridad, creacion 3D y razonamiento general con capacidad de tool calling.

El modelo se distribuye a traves del repositorio de Hugging Face `zax-studio/Nemotron-Labs-Cascade-3-30B-A3B`, que replica la model card oficial de NVIDIA. Su relevancia actual radica en que combina un coste de inferencia bajo (solo 3B parametros activos) con resultados competitivos frente a modelos de la misma categoria como Qwen3.6 35B-A3B, Qwen3.8 27B, Muse Glimmer-30B o Inkling2 Mini 26B-A5B en benchmarks de SWE, terminal y agentes.

La arquitectura declarada en los metadatos es `nemotron_h` (hibrida, con atencion y componentes de estado recurrente propios de la familia Nemotron), y se publica bajo la licencia OpenMDW 1.1. El repositorio ocupa 63,2 GB en formato safetensors en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H (hibrida, tipo transformer con componentes recurrentes), Mixture-of-Experts |
| Parametros totales | 30B (segun nombre del modelo; recuento sin verificar por el autor) |
| Parametros activos | 3B (segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (openmdw.ai/license/1-1/) |
| Formato de pesos | safetensors (BF16), requiere `trust_remote_code` por `custom_code` |

## Arquitectura y entrenamiento

El modelo parte del base NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 y se post-entrena mediante Cascade RL y multi-domain on-policy distillation (MOPD). La arquitectura es un Mixture-of-Experts de 30B parametros con 3B activos, sobre la arquitectura hibrida `nemotron_h` de NVIDIA, que combina capas de atencion con capas recurrentes de estado (SSM/Mamba-like) para reducir el coste de inferencia en contextos largos.

El entrenamiento se escalo en entornos y datos para coding agentico: cerca de 1 millon de entornos y tareas cubriendo ingenieria de software (SWE), uso de terminal, coding front-end, ciberseguridad y creacion 3D. Este enfoque de RL sobre entornos ejecutables es lo que explica los resultados en benchmarks como SWE Verified, Terminal Bench o CyberGym. No se especifican en la informacion disponible el numero exacto de tokens de preentrenamiento, la composicion del dataset ni si se aplico DPO o RLHF adicional mas alla de Cascade RL y MOPD.

## Capacidades

- Generacion de texto y razonamiento general, con modo de razonamiento (etiquetas think) segun los tags del modelo.
- Coding agentico: resolucion de issues en repositorios reales (SWE Verified, SWE Multilingual, SWE Pro).
- Uso de terminal y entornos de linea de comandos (Terminal Bench 2.1, 4.0 y 4.1).
- Tool calling y function calling, con soporte de agentes multi-paso.
- Navegacion web y busqueda agentica (BrowseComp, Tau3).
- Ciberseguridad ofensiva/defensiva en entornos controlados (CyberGym).
- Generacion de repositorios completos a partir de lenguaje natural (NL2Repo).
- Razonamiento matematico y cientifico de nivel competitivo (AIME26, GPQA-Diamond, LiveCodeBench v6).
- Capacidades multilingues en codigo (SWE Multilingual), aunque los idiomas naturales soportados no estan detallados.
- Creacion 3D como dominio de entrenamiento declarado.

## Casos de uso

- Resolucion automatica de issues en repositorios: el modelo puede recibir un issue y el arbol del repositorio, generar un parche y validarlo contra tests, gracias a su entrenamiento en SWE Verified y SWE Multilingual con entornos ejecutables.
- Agentes de terminal autonomos: integrado en un bucle de agente con acceso a shell, puede ejecutar comandos, interpretar salidas y corregir errores, como demuestran sus resultados en Terminal Bench 2.1 (85,3).
- Asistentes de coding en IDE: con tool calling y 3B parametros activos, es viable servirlo en local o en una GPU consumer para autocompletado, refactorizacion y explicacion de codigo con latencia baja.
- Generacion de repositorios desde especificacion: NL2Repo (55,6) lo hace adecuado para prototipado rapido de proyectos completos a partir de un prompt en lenguaje natural.
- Analisis de seguridad y pentesting asistido: CyberGym (74,5) sugiere uso en pipelines de auditoria de codigo y deteccion de vulnerabilidades en entornos sandbox.
- Agentes de navegacion web: BrowseComp (70,5) y Tau3 (72,9) lo posicionan para tareas de investigacion autonoma con busqueda y sintesis.
- Tutoria STEM: AIME26 (93,8) y GPQA-Diamond (84,8) permiten usarlo en resolucion de problemas matematicos y cientificos de nivel avanzado con modo de razonamiento.
- Creacion 3D asistida: como dominio declarado de entrenamiento, puede emplearse en generacion de scripts y escenas 3D en pipelines de diseno.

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
| Terminal Bench 2.1 | 85,3 | 44,9 | 73,0 | 51,7 | 71,6 | 85,7 |
| Terminal Bench 4.0 | 19,1 | 0 | 3,3 | — | 5,6 | 19,9 |
| Terminal Bench 4.1 | 18,5 | 0 | — | — | — | 21,2 |
| NL2Repo | 55,6 | 29,4 | 42,3 | — | — | 51,7 |
| CyberGym | 74,5 | 38,5 | 73,6 | — | — | — |
| BrowseComp | 70,5 | 66,0 | 70,5 | — | — | — |
| Tau3 | 72,9 | 67,2 | 75,5 | — | — | — |
| AIME26 | 93,8 | 92,7 | — | 94,7 | — | — |
| LiveCodeBench v6 | 84,2 | 80,4 | 90,3 | — | — | — |
| GPQA-Diamond | 84,8 | 86,0 | 89,2 | 83,5 | — | — |

El dato de HLE (no tool) para Cascade-3 aparece truncado en la informacion disponible (21,4 en Qwen3.6), por lo que no se incluye como resultado completo.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 60 GB para los 30B parametros totales (el repositorio ocupa 63,2 GB); no cabe en GPUs consumer en precision completa.
- En cuantizacion de 8 bits: ~30-32 GB de VRAM, viable en A100 40GB, H100 o dos RTX 4090.
- En cuantizacion de 4 bits: ~16-18 GB de VRAM, cabe en una RTX 4090 (24 GB) o RTX 3090.
- Con solo 3B parametros activos por token, el throughput en generacion es notablemente superior al de un denso de 30B, aunque el requisito de memoria viene marcado por los pesos totales.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por `custom_code`), vLLM y TGI si soportan la arquitectura `nemotron_h`; llama.cpp/Ollama solo si existe conversion a GGUF (no disponible en la informacion).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B | 30B totales / 3B activos | no disponible | OpenMDW 1.1 | Hugging Face |
| Qwen3.6 35B-A3B | 35B totales / 3B activos | no disponible | no disponible | Hugging Face |
| Qwen3.8 27B | 27B densos | no disponible | no disponible | Hugging Face |
| Muse Glimmer-30B | 30B | no disponible | no disponible | no disponible |
| Inkling2 Mini 26B-A5B | 26B totales / 5B activos | no disponible | no disponible | no disponible |

En rendimiento, Cascade-3 destaca en Terminal Bench 2.1 (85,3 frente a 44,9 de Qwen3.6, 73,0 de Qwen3.8, 51,7 de Muse Glimmer y 71,6 de Inkling2), en CyberGym (74,5 frente a 38,5 y 73,6) y en NL2Repo (55,6 frente a 29,4, 42,3 y 51,7). Queda por detras de Qwen3.8 27B en SWE Pro V1 (59,4 frente a 61,7), LiveCodeBench v6 (84,2 frente a 90,3) y GPQA-Diamond (84,8 frente a 89,2), y por detras de Inkling2 en SWE Verified (75,7 frente a 79,2). Frente a Qwen4 35B-A3B queda ligeramente por debajo en Terminal Bench 4.0/4.1 y DeepSWE.

## Limitaciones y advertencias

- El repositorio `zax-studio/Nemotron-Labs-Cascade-3-30B-A3B` no es el oficial de NVIDIA: tiene 0 descargas y 0 likes, y el autor no es `nvidia`. Conviene verificar la procedencia de los pesos antes de usarlos en produccion.
- El recuento de parametros (30B/3B) proviene del nombre del modelo y no esta verificado por el autor, segun los propios metadatos.
- La licencia OpenMDW 1.1 es una licencia de pesos abiertos con condiciones especificas; es necesario revisar sus terminos para uso comercial.
- Requiere `trust_remote_code` por el codigo personalizado de la arquitectura `nemotron_h`, lo que implica ejecutar codigo no auditado.
- No hay informacion sobre longitud de contexto, idiomas soportados ni sesgos conocidos.
- Riesgo de alucinacion en tareas de codigo no validado contra tests; se recomienda ejecucion en sandbox y verificacion automatica.
- Los benchmarks son autoinformados por el autor del modelo; no se han reproducido de forma independiente.
- El rendimiento en Terminal Bench 4.0/4.1 es bajo en terminos absolutos (19,1 y 18,5), lo que sugiere limitaciones en tareas de terminal mas dificiles.
- No se dispone de resultados de HLE completos ni de benchmarks de seguridad/red-teaming.

## Enlaces

- Hugging Face: https://huggingface.co/zax-studio/Nemotron-Labs-Cascade-3-30B-A3B
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- Blog de Nemotron Cascade 3: https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/
- Coleccion Nemotron-Cascade: https://huggingface.co/collections/nvidia/nemotron-cascade
- Coleccion Cascade-2: https://huggingface.co/collections/nvidia/nemotron-cascade-2
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
