# Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-3bit

## Resumen
Nemotron-Labs-Cascade-3-30B-A3B-MLX-3bit es una version cuantizada a 3 bits en el formato MLX del modelo MoE Nemotron-Labs-Cascade-3-30B-A3B, publicado por Xylolabs a partir del original de NVIDIA. El modelo base tiene 30.000 millones de parametros totales con 3.000 millones activos por token, y esta disenado especificamente para tareas de codigo agentico: ingenieria de software, uso de terminal, desarrollo front-end, ciberseguridad y creacion 3D. La variante 3bit reduce los pesos a aproximadamente 15,2 GB, lo que permite ejecutarlo en Macs con memoria unificada equiparable a GPU de consumo.

NVIDIA entrena Cascade-3 mediante Cascade RL y destilacion on-policy multidominio (MOPD) sobre mas de un millon de entornos y tareas, partiendo de NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16. El resultado es un modelo abierto bajo licencia OpenMDW 1.1, con resultados de referencia publicados frente a modelos como Qwen3.6 35B-A3B, Qwen3.8 27B, Muse Glimmer-30B o Inkling2 Mini 26B-A5B.

Esta ficha cubre la conversion MLX de 3 bits de Xylolabs, que evalua la fidelidad frente al BF16 de referencia en terminos de divergencia KL y tasa de coincidencia Top-1, no solo de perdida. Con 15,2 GB de repositorio, es apta para entornos Apple Silicon con 24 GB de memoria unificada o superiores, aunque con una degradacion medible frente a las versiones de 4, 6 y 8 bits del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (familia Nemotron H, `nemotron_h`) |
| Parametros totales | 30B (del modelo base; recuento de parametros sin verificar) |
| Parametros activos | 3B (del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 3 bits (esta version), group_size=64; el autor publica tambien 4, 6 y 8 bits |
| Idiomas soportados | No disponibles |
| Licencia | OpenMDW 1.1 (licencia del modelo base) |
| Formato de pesos | Safetensors en formato MLX (`library_name: mlx`) |

## Arquitectura y entrenamiento
El modelo pertenece a la familia Nemotron H (`nemotron_h`) y utiliza una arquitectura Mixture-of-Experts con 30.000 millones de parametros totales y 3.000 millones activos por token. Cascade-3 se post-entrena a partir de NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16, el mismo checkpoint base empleado en Cascade-2, mediante Cascade RL y destilacion on-policy multidominio (MOPD). El entrenamiento agentico se apoya en cerca de un millon de entornos y tareas repartidas entre ingenieria de software, uso de terminal, codigo front-end, ciberseguridad y creacion 3D.

La conversion de Xylolabs aplica cuantizacion de 3 bits con group_size=64 sobre la revision `69f8b672dd15` del modelo de NVIDIA. La validacion se hace comparando contra la referencia PyTorch BF16 en particiones Wiki, Chat y Held-out, midiendo divergencia KL media y acuerdo Top-1. El autor indica que esta version obtiene un Mean KL de 0,1063 y una tasa Top-1 del 85,76% (7/7 en el criterio ans7), frente a 0,0531/89,83% en 4 bits, 0,0196/93,90% en 6 bits y 0,0119/95,23% en 8 bits.

## Capacidades
- Generacion de texto conversacional y completado de codigo en un pipeline de `text-generation`.
- Razonamiento agentico en tareas de programacion: resolucion de issues, edicion multi-archivo y refactorizacion (SWE Verified 75,7 en el informe del autor).
- Uso de terminal y ejecucion de comandos en entornos de ingenieria de software.
- Desarrollo front-end y generacion de codigo para interfaces.
- Tareas de ciberseguridad y creacion 3D, segun los dominios cubiertos en el entrenamiento.
- Razonamiento cientifico evaluado en el benchmark GPQA-Diamond.
- Formato MLX optimizado para inferencia en Apple Silicon mediante `mlx-lm`.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- Soporte explicito de tool calling, modo thinking o vision: no disponible en la informacion proporcionada.

## Casos de uso
- Revision automatizada de pull requests: el modelo puede analizar diffs y proponer ediciones sobre repositorios reales; su entrenamiento agentico con tareas SWE lo hace adecuado para agentes de codigo en entornos de integracion.
- Agentes de terminal en macOS: integrable con `mlx-lm` para ejecutar flujos de shell, diagnosticar errores y encadenar comandos en local sin salida a la nube.
- Asistente local de programacion en estaciones Apple Silicon: al ocupar unos 15,2 GB en 3 bits, se puede cargar en un Mac Studio o MacBook Pro con memoria unificada de 32 GB para autocompletado y consultas sobre codigo propio.
- Generacion y prototipado de interfaces front-end: el modelo fue entrenado en dominios de front-end coding, por lo que puede producir componentes y maquetacion en marcos web habituales.
- Automatizacion de tareas de ciberseguridad defensiva: revision de configuraciones y scripts en entornos controlados, aprovechando el dominio de ciberseguridad presente en el dataset de entrenamiento.
- Exploracion de activos 3D generativos: el modelo cubre creacion 3D en su entrenamiento, lo que permite generar scripts y descripciones para pipelines graficos.
- Evaluacion comparativa de cuantizaciones: util como referencia para medir el impacto de 3 bits frente a 4/6/8 bits en tareas de codigo si se acompaña de un conjunto de pruebas propio.

## Benchmarks y rendimiento
Resultados publicados por Xylolabs para las cuantizaciones MLX del modelo (frente a la referencia BF16):

| Cuantizacion | Tamano (GB) | Mean KL | Top-1 | ans7 |
|---|---:|---:|---:|:---:|
| 3 bits (este repo) | 15,20 | 0,1063 | 85,76% | 7/7 |
| 4 bits | 17,76 | 0,0531 | 89,83% | 7/7 |
| 6 bits | 26,18 | 0,0196 | 93,90% | 7/7 |
| 8 bits | 33,38 | 0,0119 | 95,23% | 7/7 |

Resultados del modelo base publicados en la model card (extracto disponible):

| Benchmark | Qwen3.6 35B-A3B | Muse Glimmer-30B | Inkling2 Mini 26B-A5B | Cascade-3 30B-A3B |
|---|---:|---:|---:|---:|
| SWE Verified | 73,4 | 76,0 | 79,2 | 75,7 |

Las puntuaciones de Qwen3.8 27B y Qwen4 35B-A3B en SWE Verified aparecen como no disponibles en el informe citado. El resto de filas del informe de benchmarks (por ejemplo GPQA-Diamond) no esta completo en la informacion proporcionada.

## Requisitos de hardware
- VRAM/memoria unificada estimada: el repositorio ocupa 15,2 GB en pesos; con overhead de ejecucion de MLX conviene al menos 20-24 GB de memoria disponible. En Apple Silicon, 24 GB es el minimo ajustado y 32 o 48 GB permite ventanas de contexto mayores.
- GPU recomendadas: el formato es MLX, por lo que el destino natural son Mac con chip M-series (M1 Max y superiores, M2/M3/M4 Pro y Max). En hardware NVIDIA/AMD no aplica sin reconversion (por ejemplo a GGUF), no disponible en esta ficha.
- Cabe en GPU de consumo: si, en Apple Silicon de gama alta con 32 GB o mas de memoria unificada. En GPUs dedicadas de consumo se requeriria otra cuantizacion en formato distinto, no publicada aqui.
- Opciones de despliegue: `mlx_lm.generate` y el ecosistema `mlx-lm` (libreria oficial del repo). No se documenta soporte de vLLM, llama.cpp, Ollama o TGI para esta conversion MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada. La relacion 30B/3B activos reduce el coste por token frente a un 30B denso, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (MLX 3bit) | 30B | 3B | No disponible | OpenMDW 1.1 | Hugging Face (MLX) |
| Qwen3.6 35B-A3B | 35B | 3B | No disponible | No disponible | Reportado en benchmark del autor |
| Qwen3.8 27B (denso) | 27B | 27B | No disponible | No disponible | Reportado en benchmark del autor |
| Muse Glimmer-30B | 30B | No disponible | No disponible | No disponible | Reportado en benchmark del autor |
| Inkling2 Mini 26B-A5B (loop) | 26B | 5B | No disponible | No disponible | Reportado en benchmark del autor |

En SWE Verified, Cascade-3 (75,7) se situa por encima de Qwen3.6 35B-A3B (73,4) y por debajo de Muse Glimmer-30B (76,0) e Inkling2 Mini 26B-A5B (79,2). Para el resto de benchmarks comparativos la informacion disponible es parcial.

## Limitaciones y advertencias
- La cuantizacion a 3 bits introduce una divergencia notable frente al BF16: Mean KL 0,1063 y Top-1 85,76%, frente a 0,0119 y 95,23% en 8 bits. Para tareas de codigo agentico de alta precision puede ser preferible la version de 4 bits o superior.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a modelos generativos; no hay evaluaciones de veracidad publicadas en esta ficha. En tareas de codigo y shell, validar siempre las salidas antes de ejecutarlas.
- Idiomas soportados: no disponibles. El modelo se presenta como text-generation conversacional en ingles predominantemente, pero no se documenta la lista de idiomas.
- Contexto maximo: no disponible; planificar despliegues con prudencia si se requieren ventanas largas.
- Licencia OpenMDW 1.1: es necesario revisar los terminos exactos en https://openmdw.ai/license/1-1/ antes de uso comercial; la model card la enlaza como licencia del base model.
- El recuento de parametros de esta conversion esta sin verificar segun la metadata de Hugging Face; no inferir tamano de pesos ni VRAM a partir de el.
- Conversion realizada por un tercero (Xylolabs) sobre una revision concreta del modelo de NVIDIA (`69f8b672dd15`); no cuenta con validacion oficial de NVIDIA.
- Popularidad muy baja (58 descargas, 0 likes) en el momento de la ficha; conviene validar la estabilidad de la conversion en propio entorno.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-3bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Checkpoint base de entrenamiento: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- Blog de NVIDIA sobre Cascade-3: https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/
- Coleccion Nemotron-Cascade: https://huggingface.co/collections/nvidia/nemotron-cascade
- Coleccion Nemotron-Cascade-2: https://huggingface.co/collections/nvidia/nemotron-cascade-2
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Variantes MLX del mismo autor: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit , https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-6bit , https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit
- Revision especifica del modelo base usada en la conversion: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B/tree/69f8b672dd1512d2c3025183798d2276ef400c52
