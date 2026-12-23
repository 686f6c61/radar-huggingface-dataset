# Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit es la cuantizacion en 4 bits para MLX (Apple Silicon) del modelo Nemotron-Labs-Cascade-3-30B-A3B de NVIDIA Labs, un Mixture-of-Experts (MoE) de 30.000 millones de parametros totales con 3.000 millones activos por token. El modelo original esta post-entrenado a partir de NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 y se orienta de forma explicita a capacidades de programacion agentica, con entrenamiento sobre cerca de un millon de entornos y tareas que cubren ingenieria de software, uso de terminal, desarrollo front-end, ciberseguridad y creacion 3D.

La relevancia de esta ficha concreta radica en que es un build comunitario de Xylolabs que reduce el peso del repositorio a 17,8 GB (frente a los 33,4 GB de la variante de 8 bits), lo que permite ejecutar un MoE de 30B en equipos con memoria unificada de Apple Silicon. El autor publica metricas de fidelidad frente a la referencia BF16 en PyTorch: KL medio de 0,0531 y una tasa de acuerdo top-1 del 89,83 % en los conjuntos Wiki, Chat y Held-out.

La arquitectura es `nemotron_h` con mezcla de expertos, entrenada con Cascade RL y destilacion on-policy multidominio (MOPD). La licencia es OpenMDW 1.1, no un estandar OSI clasico, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (`nemotron_h`) |
| Parametros totales | 30B (segun el nombre del modelo; el recuento del repo figura como no verificado) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (group_size=64); el autor publica tambien variantes de 3, 4, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (`other`) |
| Formato de pesos | safetensors (formato MLX, libreria `mlx`) |
| Tamano del repositorio | 17,8 GB |
| Modelo base | nvidia/Nemotron-Labs-Cascade-3-30B-A3B (revision 69f8b672dd15) |
| Libreria de inferencia | mlx-lm |
| Pipeline | text-generation |
| Descargas / likes | 142 / 0 |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 30B parametros totales con 3B activos, arquitectura `nemotron_h`, post-entrenado desde NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16, el mismo checkpoint base que Nemotron-Cascade 2. El post-entrenamiento emplea dos tecnicas declaradas por NVIDIA: Cascade RL y destilacion on-policy multidominio (MOPD). El entrenamiento agentico se escalo con cerca de 1M de entornos y tareas repartidos entre ingenieria de software, uso de terminal, programacion front-end, ciberseguridad y creacion 3D. No se detalla el numero de tokens de preentrenamiento ni la composicion del dataset en la informacion disponible.

La cuantizacion de Xylolabs se genero con `group_size=64` y se evaluo contra la referencia BF16 en PyTorch sobre los splits Wiki, Chat y Held-out, con comparaciones frente a 8 builds MLX de la comunidad. Las metricas de fidelidad publicadas para esta variante de 4 bits son KL medio 0,0531 y acuerdo top-1 del 89,83 %, frente a 0,1063 / 85,76 % en 3 bits, 0,0196 / 93,90 % en 6 bits y 0,0119 / 95,23 % en 8 bits.

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline `text-generation`, tag `conversational`).
- Programacion agentica: el modelo esta explicitamente optimizado para tareas de ingenieria de software, uso de terminal, front-end, ciberseguridad y creacion 3D.
- Razonamiento de multiples pasos en entornos de agente, con evaluacion en benchmarks como SWE Verified, SWE Multilingual y SWE Pro V1.
- Capacidad de codigo en varios lenguajes, evidenciada por el benchmark SWE Multilingual (73,1 en el modelo original).
- Razonamiento cientifico evaluado en GPQA-Diamond (aparece en la figura comparativa del model card, sin cifra textual disponible).
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: no disponibles; no se listan idiomas en los metadatos.
- Capacidades de vision o audio: no disponibles.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de ingenieria de software: el modelo esta entrenado sobre tareas SWE y obtiene 75,7 en SWE Verified y 73,1 en SWE Multilingual en su version original, por lo que es adecuado para resolver issues, generar parches y navegar repositorios dentro de un bucle de agente con acceso a herramientas de edicion y ejecucion.
- Automatizacion de terminal y operaciones: el entrenamiento incluye uso de terminal, lo que permite construir agentes que ejecuten comandos, interpreten salidas y encadenen pasos de diagnostico en entornos acotados.
- Asistentes de desarrollo front-end: la inclusion de tareas de programacion front-end en el dataset de entrenamiento lo hace apto para generar y modificar componentes, con iteracion sobre el resultado.
- Analisis de seguridad y ciberseguridad asistida: el modelo se entreno en dominios de ciberseguridad, por lo que puede emplearse en triaje de alertas, revision de configuraciones y generacion de scripts de analisis, siempre con supervision humana.
- Generacion de activos y scripts 3D: el dominio de creacion 3D forma parte del entrenamiento agentico, habilitando asistentes que generen codigo de escena o pipelines de modelado.
- Inferencia local en Apple Silicon: al ser un build MLX de 4 bits de 17,8 GB, permite ejecutar un MoE de 30B en Macs con memoria unificada amplia mediante `mlx-lm`, util para prototipado sin GPU dedicada.
- Evaluacion comparativa de cuantizaciones: el autor publica curvas de KL medio y acuerdo top-1 frente al tamano de pesos, lo que permite seleccionar el nivel de cuantizacion segun la memoria disponible y el presupuesto de fidelidad.

## Benchmarks y rendimiento

Resultados del modelo original Nemotron-Labs-Cascade-3-30B-A3B (BF16) frente a alternativas, segun la tabla publicada en el model card. Un guion indica puntuacion no disponible u omitida en el informe oficial.

| Benchmark | Qwen3.6 35B-A3B | Qwen3.8 27B | Muse Glimmer-30B | Inkling2 Mini 26B-A5B (loop) | Qwen4 35B-A3B | Cascade-3-30B-A3B |
|---|---:|---:|---:|---:|---:|---:|
| SWE Verified | 73,4 | — | 76,0 | 79,2 | — | 75,7 |
| SWE Multilingual | 67,2 | — | 66,9 | 73,7 | — | 73,1 |
| SWE Pro V1 | 49,5 | — | — | — | — | — |

La tabla original continua con mas benchmarks (entre ellos GPQA-Diamond) que no estan completos en la informacion proporcionada. Para la variante cuantizada de 4 bits, las metricas disponibles son de fidelidad frente a BF16, no de tarea: KL medio 0,0531 y acuerdo top-1 del 89,83 % sobre Wiki, Chat y Held-out.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 17,8 GB en pesos de 4 bits; la inferencia necesita ademas memoria para KV cache y activaciones, por lo que conviene disponer de al menos unos 24 GB de memoria unificada para contextos moderados.
- GPU recomendadas: el formato es MLX, orientado a Apple Silicon (series M con memoria unificada); no es un build para CUDA.
- Cabe en GPU de consumo: si, en Macs con 24 GB o mas de memoria unificada; en GPUs NVIDIA de consumo no se puede usar directamente con `mlx-lm`.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate` documentado en el model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este repositorio concreto.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Alternativas de cuantizacion del mismo autor: 3 bits (15,20 GB), 6 bits (26,18 GB) y 8 bits (33,38 GB), utiles para ajustar memoria y fidelidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento agentico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (este, 4-bit MLX) | 30B totales / 3B activos | no disponible | SWE Verified 75,7 (BF16); fidelidad 4-bit: KL 0,0531, top-1 89,83 % | OpenMDW 1.1 | Hugging Face, MLX |
| Qwen3.6 35B-A3B | 35B / 3B activos | no disponible | SWE Verified 73,4; SWE Multilingual 67,2 | no disponible | no disponible |
| Muse Glimmer-30B | 30B | no disponible | SWE Verified 76,0; SWE Multilingual 66,9 | no disponible | no disponible |
| Inkling2 Mini 26B-A5B (loop) | 26B / 5B activos | no disponible | SWE Verified 79,2; SWE Multilingual 73,7 | no disponible | no disponible |
| Qwen4 35B-A3B | 35B / 3B activos | no disponible | sin datos en la tabla | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion de 4 bits introduce perdida de fidelidad medible: 0,0531 de KL medio y 89,83 % de acuerdo top-1 frente a BF16, lo que puede degradar tareas agenticas largas donde los errores se acumulan.
- El recuento de parametros del repositorio figura como no verificado; no deben inferirse tamano de pesos ni VRAM a partir de ese dato.
- Licencia OpenMDW 1.1: no es una licencia OSI clasica; es necesario revisar sus terminos antes de un uso comercial en produccion.
- No se dispone de lista de idiomas soportados ni de longitud de contexto, dos datos criticos para planificar despliegues.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad en la informacion proporcionada.
- El formato MLX limita el despliegue a hardware Apple Silicon; para servidores NVIDIA hay que recurrir al modelo base en PyTorch.
- El modelo esta orientado a dominios agenticos muy especificos (SWE, terminal, ciberseguridad, 3D); su comportamiento fuera de esos dominios no esta documentado.
- El repositorio tiene un uso muy bajo (142 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que la validacion comunitaria es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Checkpoint base de preentrenamiento: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- Blog de NVIDIA Research: https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Variante 3-bit: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-3bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit
- Repositorio de herramientas de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Coleccion Nemotron-Cascade: https://huggingface.co/collections/nvidia/nemotron-cascade
- Coleccion Nemotron-Cascade 2: https://huggingface.co/collections/nvidia/nemotron-cascade-2
