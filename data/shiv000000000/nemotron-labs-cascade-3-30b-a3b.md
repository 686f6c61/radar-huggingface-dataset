# Shiv000000000/Nemotron-Labs-Cascade-3-30B-A3B

## Resumen

Nemotron-Labs Cascade-3-30B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 30.000 millones de parametros totales y 3.000 millones activos por token, desarrollado por NVIDIA Labs y publicado en Hugging Face bajo el identificador Shiv000000000/Nemotron-Labs-Cascade-3-30B-A3B. Su objetivo es ofrecer capacidades de codigo agentico de primer nivel en un tamano que pueda desplegarse con recursos moderados, gracias a que solo se activa una fraccion pequena de los parametros en cada pasada.

El modelo se obtiene mediante post-entrenamiento a partir de NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16, la misma base que Nemotron-Cascade 2, y se entrena con Cascade RL y destilacion on-policy multidominio (MOPD). Su entrenamiento se apoya en cerca de un millon de entornos y tareas repartidos entre ingenieria de software, uso de terminal, codigo front-end, ciberseguridad y creacion 3D, lo que explica su enfoque marcadamente orientado a agentes y tool calling.

Es relevante ahora porque los modelos MoE de ~30B con ~3B activos se han convertido en el punto dulce para tareas de codigo agentico en produccion: permiten ejecutar bucles de razonamiento multi-paso y llamadas a herramientas con un coste de inferencia cercano al de un modelo de 3B, y compiten directamente con alternativas como Qwen3.6 35B-A3B o Muse Glimmer-30B. La licencia OpenMDW 1.1 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (tipo `nemotron_h`), con codigo personalizado (`custom_code`) |
| Parametros totales | 30B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente BF16 por el modelo base) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (`openmdw-1.1`, licencia "other") |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo Mixture-of-Experts identificado en los tags como `nemotron_h`, con 30B parametros totales y 3B activos por token. El modelo base es NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16, sobre el que se aplica un post-entrenamiento especifico de la familia Cascade. No se detalla en la informacion disponible el numero de capas, dimension de atencion, mecanismo de enrutamiento ni la longitud de contexto nativa.

El entrenamiento combina Cascade RL con destilacion on-policy multidominio (MOPD) y se apoya en una infraestructura masiva de entornos: cerca de un millon de entornos y tareas que cubren ingenieria de software (SWE), uso de terminal, codigo front-end, ciberseguridad y creacion 3D. No se especifica el numero total de tokens de entrenamiento ni la composicion detallada del dataset, ni si se empleo RLHF o DPO convencional mas alla del esquema Cascade RL. El modelo hereda el peso `model_type: nemotron_h` y requiere `trust_remote_code` en transformers por su codigo personalizado.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso, con soporte de modo de razonamiento (etiquetas think segun la model card).
- Codigo agentico: resolucion de incidencias de software (SWE), edicion de repositorios y generacion de codigo front-end.
- Uso de terminal y ejecucion de comandos en entornos controlados (Terminal Bench).
- Tool calling y function calling, orientado a agentes que invocan herramientas externas.
- Razonamiento de tipo STEM: matematicas (AIME) y conocimiento cientifico (GPQA-Diamond).
- Capacidades de ciberseguridad ofensiva/defensiva evaluadas en CyberGym.
- Navegacion y busqueda web agentica (BrowseComp) y tareas de agente general (Tau3).
- Creacion 3D dentro del conjunto de entornos de entrenamiento.
- Capacidades multilingues: no disponibles de forma explicita, aunque existe evaluacion SWE Multilingual.
- Capacidad especial: generacion de repositorios a partir de lenguaje natural (NL2Repo).

## Casos de uso

- Resolucion automatica de incidencias en repositorios: el modelo puede recibir un issue y el arbol del proyecto, generar un parche y validarlo ejecutando tests, gracias a su entrenamiento en SWE Verified y SWE Pro.
- Agentes de terminal en pipelines de CI/CD: con soporte de tool calling y uso de terminal, puede ejecutar comandos, interpretar salidas y corregir errores en bucles multi-paso.
- Asistentes de programacion en IDE: generacion y refactorizacion de codigo en varios lenguajes (SWE Multilingual 73.1) con coste de inferencia de un modelo de 3B activos.
- Generacion de front-end a partir de especificaciones: creacion de componentes y paginas completas en entornos de codigo front-end, util para prototipado rapido.
- Agentes de investigacion web: combinacion de BrowseComp y Tau3 permite construir agentes que buscan, sintetizan y actuan sobre informacion externa.
- Automatizacion de tareas de ciberseguridad: analisis de vulnerabilidades y generacion de pruebas en entornos controlados (CyberGym 74.5).
- Tutoria STEM y resolucion de problemas matematicos: AIME26 93.8 y GPQA-Diamond 84.8 lo hacen adecuado para asistentes tecnicos de alta exigencia.
- Generacion de repositorios completos desde descripcion textual (NL2Repo 55.6) para prototipos y pruebas de concepto.

## Benchmarks y rendimiento

Resultados reportados en la model card (un guion indica puntuacion no disponible):

| Benchmark | Cascade-3-30B-A3B | Qwen3.6 35B-A3B | Qwen3.8 27B | Muse Glimmer-30B | Inkling2 Mini 26B-A5B | Qwen4 35B-A3B |
|---|---|---|---|---|---|---|
| SWE Verified | 75.7 | 73.4 | — | 76.0 | 79.2 | — |
| SWE Multilingual | 73.1 | 67.2 | — | 66.9 | 73.7 | — |
| SWE Pro V1 | 59.4 | 49.5 | 61.7 | 51.2 | — | — |
| SWE Pro V2 | 95.3 | — | — | — | — | — |
| SWE Pro V2 (Hard) | 79.2 | — | — | — | 77.9 | — |
| DeepSWE v1.1 | 55.4 | — | 42.2 | — | 48.2 | 61.8 |
| Terminal Bench 2.1 | 85.3 | 44.9 | 73.0 | 51.7 | 71.6 | 85.7 |
| Terminal Bench 4.0 | 19.1 | 0 | 3.3 | — | 5.6 | 19.9 |
| Terminal Bench 4.1 | 18.5 | 0 | — | — | — | 21.2 |
| NL2Repo | 55.6 | 29.4 | 42.3 | — | — | 51.7 |
| CyberGym | 74.5 | 38.5 | 73.6 | — | — | — |
| BrowseComp | 70.5 | 66.0 | 70.5 | — | — | — |
| Tau3 | 72.9 | 67.2 | 75.5 | — | — | — |
| AIME26 | 93.8 | 92.7 | — | 94.7 | — | — |
| LiveCodeBench v6 | 84.2 | 80.4 | 90.3 | — | — | — |
| GPQA-Diamond | 84.8 | 86.0 | 89.2 | 83.5 | — | — |
| HLE (no tool) | no disponible | 21.4 | — | — | — | — |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa y no verificada, un MoE de 30B en BF16 ronda los 60 GB de pesos, por lo que requiere al menos 2x A100 40GB o 1x H100 80GB; en cuantizacion de 8 bits bajaria a ~30 GB y en 4 bits a ~15-18 GB.
- GPU recomendadas: H100 80GB o A100 80GB para BF16 sin cuantizar; A100 40GB en configuracion tensor-parallel 2.
- Cabe en GPU de consumo: previsiblemente si, en cuantizaciones de 4 bits (RTX 4090 24GB o RTX 3090 24GB), aunque no hay datos oficiales confirmados.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama solo si existen conversiones GGUF (no publicadas en la informacion disponible); al requerir `custom_code` de transformers, la integracion en vLLM/TGI depende de soporte para `nemotron_h`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE Verified | Terminal Bench 2.1 | Licencia |
|---|---|---|---|---|---|
| Cascade-3-30B-A3B | 30B (3B activos) | no disponible | 75.7 | 85.3 | OpenMDW 1.1 |
| Qwen3.6 35B-A3B | 35B (3B activos) | no disponible | 73.4 | 44.9 | no disponible |
| Muse Glimmer-30B | 30B | no disponible | 76.0 | 51.7 | no disponible |
| Inkling2 Mini 26B-A5B | 26B (5B activos) | no disponible | 79.2 | 71.6 | no disponible |

Cascade-3 destaca en tareas de terminal (85.3 frente a 44.9-71.6 de los competidores) y en SWE Multilingual (73.1), mientras que Inkling2 Mini mantiene ventaja en SWE Verified (79.2) y Qwen3.8 27B en LiveCodeBench v6 (90.3). En GPQA-Diamond y AIME26 las diferencias son pequenas y los modelos estan muy igualados.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: inherente a modelos de lenguaje; en tareas de codigo y agentes puede generar parches o comandos incorrectos que deben validarse con tests y sandboxing.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada y los idiomas soportados no se detallan; el rendimiento fuera del ingles no esta garantizado, aunque existe evaluacion SWE Multilingual.
- Restricciones de licencia: OpenMDW 1.1; conviene revisar sus terminos exactos antes de uso comercial. El modelo se publica bajo el espacio de un usuario no oficial (Shiv000000000) y no en el espacio oficial de NVIDIA, lo que anade incertidumbre sobre su procedencia y mantenimiento.
- Caveats para produccion: requiere `trust_remote_code` por su codigo personalizado (`nemotron_h`); las fechas de creacion y actualizacion del repositorio (2026-12-21) son anomalas y las descargas (43) y likes (0) son muy bajos, por lo que la verificacion de pesos y la reproducibilidad de los benchmarks no estan confirmadas por terceros.
- El tamano del repo (63.2 GB) sugiere pesos en precision alta; no hay versiones cuantizadas publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shiv000000000/Nemotron-Labs-Cascade-3-30B-A3B
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- Blog de Nemotron Cascade 3: https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/
- Coleccion Nemotron Cascade: https://huggingface.co/collections/nvidia/nemotron-cascade
- Coleccion Cascade 2: https://huggingface.co/collections/nvidia/nemotron-cascade-2
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
