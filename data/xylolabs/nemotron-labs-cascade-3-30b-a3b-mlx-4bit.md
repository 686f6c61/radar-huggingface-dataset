# Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit es una cuantizacion en 4 bits del modelo Nemotron-Labs-Cascade-3-30B-A3B de NVIDIA, publicada por Xylolabs en formato MLX para su ejecucion en hardware Apple Silicon. El modelo base es un Mixture-of-Experts de 30.000 millones de parametros totales con 3.000 millones de parametros activos por token, post-entrenado a partir de NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 y orientado a tareas de programacion agentica.

La relevancia de esta version reside en que reduce el peso del repositorio a 17,76 GB mediante cuantizacion de 4 bits con `group_size=64`, manteniendo una fidelidad declarada de 87,60 % de Top-1 y un KL medio de 0,0802 frente a la referencia en BF16. El modelo base fue entrenado con Cascade RL y destilacion on-policy multidominio (MOPD) sobre cerca de un millon de entornos y tareas que cubren ingenieria de software, uso de terminal, desarrollo front-end, ciberseguridad y creacion 3D.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (tipo `nemotron_h`) |
| Parametros totales | 30B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, `group_size=64` (existe tambien variante de 6 bits del mismo autor) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (`openmdw-1.1`) |
| Formato de pesos | safetensors en formato MLX, repositorio de 17,8 GB |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Mixture-of-Experts identificada en el repositorio como `nemotron_h`, con 30B de parametros totales y 3B activos por token, lo que permite un coste de inferencia cercano al de un modelo denso de 3B. Se post-entreno desde NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16, el mismo checkpoint base que Nemotron-Cascade 2, mediante Cascade RL y destilacion on-policy multidominio (MOPD). El entrenamiento se apoyo en cerca de un millon de entornos y tareas generados para programacion agentica, abarcando ingenieria de software, terminal, front-end, ciberseguridad y creacion 3D.

La cuantizacion de esta ficha es un proceso posterior: Xylolabs partio de la revision `69f8b672dd15` del modelo de NVIDIA con `group_size=64` y evaluo la fidelidad frente a la referencia PyTorch BF16 en particiones Wiki, Chat y Held-out, comparando ademas contra ocho builds MLX de la comunidad. Los detalles de la innovacion tecnica del modelo base (mecanismos de atencion, decodificacion especulativa u otros) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y de proposito general (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Programacion agentica: el modelo base declara capacidades de referencia en benchmarks de SWE, terminal y front-end.
- Razonamiento tecnico y resolucion de problemas de ingenieria de software en multiples lenguajes (SWE Multilingual).
- Uso de terminal y entornos de linea de comandos como dominio de entrenamiento explicito.
- Ciberseguridad y creacion 3D como dominios cubiertos en el entrenamiento.
- Razonamiento cientifico evaluado en GPQA-Diamond segun la comparativa del autor del modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (no se detallan idiomas soportados).
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia en reparacion de bugs sobre repositorios reales: el modelo base obtiene 75,7 en SWE Verified y 59,4 en SWE Pro V1, por lo que es adecuado para flujos de resolucion de issues y generacion de parches en pipelines de integracion.
- Agentes de terminal y automatizacion de shell: el entrenamiento incluye uso de terminal como dominio, lo que lo hace util para agentes que ejecutan comandos, interpretan salidas y encadenan pasos.
- Desarrollo front-end asistido: el modelo fue entrenado en tareas de front-end coding, por lo que puede generar y modificar componentes y corregir errores de interfaz en un bucle iterativo.
- Revisiones de seguridad y analisis de ciberseguridad: el dominio de ciberseguridad forma parte del entrenamiento, permitiendo tareas de analisis estatico asistido y triaje de vulnerabilidades.
- Generacion de activos y scripts de creacion 3D: el modelo cubre creacion 3D como dominio de entrenamiento, aplicable a generacion de scripts y descripciones tecnicas de escenas.
- Despliegue local en Apple Silicon: al estar en formato MLX 4 bits con 17,76 GB de pesos, permite ejecutar el modelo en Macs con memoria unificada suficiente para prototipado y desarrollo sin GPU dedicada.
- Evaluacion comparativa de cuantizaciones: el repositorio publica metricas KL y Top-1 frente a BF16, util para decidir entre la variante de 4 bits y la de 6 bits segun el presupuesto de memoria.

## Benchmarks y rendimiento

Resultados del modelo base Nemotron-Labs-Cascade-3-30B-A3B frente a alternativas, segun la tabla publicada en la model card:

| Benchmark | Qwen3.6 35B-A3B | Qwen3.8 27B | Muse Glimmer-30B | Inkling2 Mini 26B-A5B (loop) | Qwen4 35B-A3B | Cascade-3-30B-A3B |
|---|---:|---:|---:|---:|---:|---:|
| SWE Verified | 73,4 | — | 76,0 | 79,2 | — | 75,7 |
| SWE Multilingual | 67,2 | — | 66,9 | 73,7 | — | 73,1 |
| SWE Pro V1 | 49,5 | 61,7 | 51,2 | — | — | 59,4 |
| SWE Pro V2 | — | — | — | — | — | 95,3 |

Metricas de fidelidad de la cuantizacion MLX 4 bits frente a la referencia PyTorch BF16:

| Version | Tamano (GB) | Mean KL | Top-1 | ans7 |
|---|---:|---:|---:|---:|
| MLX 4bit (este repo) | 17,76 | 0,0802 | 87,60 % | 6/7 |
| MLX 6bit | 26,22 | 0,0227 | 93,45 % | 7/7 |

La tabla de benchmarks del modelo base esta truncada en la informacion disponible; no se incluyen resultados de GPQA-Diamond ni del resto de categorias mencionadas en la figura de resultados.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 17,8 GB solo para los pesos en 4 bits, mas la memoria de la cache KV y overhead del runtime; el total depende de la longitud de contexto, que no esta disponible.
- GPU recomendadas: no disponibles para este formato; el repositorio esta orientado a MLX, es decir, a Apple Silicon con memoria unificada.
- Cabe en GPU consumer: no disponible de forma directa; el formato MLX no es el habitual para GPUs NVIDIA/AMD. En Apple Silicon, requiere un equipo con memoria unificada por encima de los 17,8 GB de pesos.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate` documentado en la model card). vLLM, llama.cpp, Ollama o TGI no estan indicados para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (base) | 30B totales / 3B activos | no disponible | SWE Verified 75,7; SWE Pro V1 59,4 | OpenMDW 1.1 | Hugging Face (NVIDIA) |
| Qwen3.6 35B-A3B | 35B totales / 3B activos | no disponible | SWE Verified 73,4; SWE Pro V1 49,5 | no disponible | Hugging Face |
| Muse Glimmer-30B | 30B | no disponible | SWE Verified 76,0; SWE Pro V1 51,2 | no disponible | no disponible |
| Inkling2 Mini 26B-A5B (loop) | 26B totales / 5B activos | no disponible | SWE Verified 79,2; SWE Multilingual 73,7 | no disponible | no disponible |

La comparativa se limita a los datos de la tabla publicada por el autor del modelo base; no se dispone de informacion de contexto, licencia ni disponibilidad de las alternativas.

## Limitaciones y advertencias

- La cuantizacion de 4 bits degrada la fidelidad respecto a BF16: 87,60 % de Top-1 y KL medio de 0,0802, frente a 93,45 % y 0,0227 en la variante de 6 bits. Para tareas sensibles a la precision conviene evaluar la version de 6 bits.
- El recuento de parametros del repositorio esta marcado como no verificado; no deben inferirse tamanos de pesos ni requisitos de VRAM a partir del nombre.
- No se dispone de informacion sobre longitud de contexto, idiomas soportados ni sesgos conocidos del modelo.
- El riesgo de alucinacion no esta cuantificado en la informacion disponible.
- La licencia OpenMDW 1.1 es una licencia propia de NVIDIA; deben revisarse sus terminos antes de uso comercial.
- El formato MLX limita el despliegue a entornos Apple Silicon y a la libreria `mlx-lm`; no es directamente compatible con stacks de inferencia para GPU NVIDIA como vLLM o TGI.
- El modelo esta especializado en programacion agentica; su comportamiento en dominios ajenos al entrenamiento no esta documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria publicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Checkpoint base de entrenamiento: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- Blog de NVIDIA Research: https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/
- Coleccion Nemotron-Cascade: https://huggingface.co/collections/nvidia/nemotron-cascade
- Coleccion Nemotron-Cascade 2: https://huggingface.co/collections/nvidia/nemotron-cascade-2
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Variante MLX 6 bits: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-6bit
