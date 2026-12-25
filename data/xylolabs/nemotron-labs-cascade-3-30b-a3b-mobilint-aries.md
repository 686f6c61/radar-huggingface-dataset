# Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-Mobilint-ARIES

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-Mobilint-ARIES es una version cuantizada y empaquetada del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, un Mixture-of-Experts (MoE) de 30.000 millones de parametros totales con 3.000 millones activos por token. La publica Xylolabs Inc. como proyecto comunitario independiente, no afiliado a Mobilint, y su objetivo es ejecutar el modelo en la tarjeta aceleradora MLA100 de Mobilint, que dispone de 16 GiB de memoria, mediante un unico archivo `.mxqpack`.

El modelo base lo desarrolla NVIDIA y esta orientado a coding agentico: se ha post-entrenado con Cascade RL y distillation on-policy multidominio (MOPD) sobre casi un millon de entornos y tareas de ingenieria de software, uso de terminal, front-end, ciberseguridad y creacion 3D. La relevancia de esta variante concreta reside en que demuestra que un MoE de 30B puede comprimirse hasta 17,47 GB en disco y ejecutarse integramente en una NPU de 16 GiB, con una velocidad de decodificacion de 16,04 tok/s y un consumo de 22,6 W en las condiciones medidas por el autor del empaquetado.

La arquitectura del modelo base se etiqueta como `nemotron_h` e incluye capas Mamba-2 y atencion, con 2.944 expertos enrutados. La ficha se centra en esta version empaquetada para ARIES, por lo que los datos de entrenamiento, licencia y capacidades proceden del modelo base y del repositorio de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido `nemotron_h` con capas Mamba-2 y atencion (familia Nemotron-3) |
| Parametros totales | 30B (30.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4 para 2.944 expertos enrutados (W6 en proyecciones de entrada de 104 expertos); W8 en proyecciones Mamba-2, atencion, expertos compartidos y LM head; activaciones de entrada/salida en 16 bits (W8A16O16) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (heredada del modelo base) |
| Formato de pesos | `.mxqpack` (un unico archivo para Mobilint MLA100); no se ofrecen safetensors ni GGUF en este repositorio |
| Tamano del archivo | 17,47 GB |
| Libreria | `mobilint` (runtime `aries-open-runtime` v0.3.0 o superior, driver `aries-open-driver`) |
| Modelo base | `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` (commit `69f8b672dd15`) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 30B con 3B de parametros activos, etiquetado como `nemotron_h`, que combina capas Mamba-2 (state space model) con atencion y un total de 2.944 expertos enrutados. El post-entrenamiento se realizo sobre `NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16` con Cascade RL y distillation on-policy multidominio, apoyandose en cerca de un millon de entornos y tareas generados especificamente para coding agentico. El modelo se presenta como un modelo de razonamiento: genera una fase de "pensamiento" antes de responder, y el autor del empaquetado indica que existe un parametro `--thought-stub true` para desactivarla y responder directamente.

El empaquetado de Xylolabs aplica una cuantizacion mixta: los expertos enrutados usan 4 bits (excepto las proyecciones de entrada de los 104 expertos mas activos, en 6 bits), mientras que las proyecciones de Mamba-2, la atencion, los expertos compartidos y el LM head se mantienen en 8 bits. La tarjeta recibe y devuelve valores de 16 bits; el lookup de embeddings, el enrutamiento, el estado de Mamba-2, las puntuaciones de atencion y la cache KV permanecen en el host. Frente al modelo en BF16, el archivo reporta una divergencia de logits (mean KL) de 0,0441 y una coincidencia top-1 del 91,23% sobre 40.800 posiciones de WikiText-2, datos de chat y texto retenido.

## Capacidades

- Generacion de texto con fase de razonamiento previa ("thinking"), desactivable mediante `--thought-stub`.
- Coding agentico: el modelo base se post-entreno con casi 1M de entornos y tareas de ingenieria de software, terminal, front-end, ciberseguridad y creacion 3D.
- Uso como modelo de chat mediante el flag `--chat` del runtime `aries-rt`.
- Ejecucion en hardware NPU de Mobilint (tarjeta MLA100) a traves de `aries-open-runtime`.
- Capacidades multilingues: no disponible (el repositorio no declara idiomas).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de vision, audio u otras modalidades: no disponible; el pipeline declarado es unicamente `text-generation`.
- Modo de evaluacion de logits: el autor proporciona metricas de KL y top-1 frente a BF16, util para validar la fidelidad de la cuantizacion.

## Casos de uso

- Automatizacion de tareas de programacion en entornos aislados: el modelo puede generar codigo y razonar paso a paso dentro de un flujo agentico empleando los entornos de SWE y terminal usados en el post-entrenamiento, ejecutandose sobre una MLA100 sin GPU dedicada.
- Asistentes de terminal para desarrollo local: con el runtime `aries-rt` y el flag `--chat`, se puede levantar un asistente que propone comandos, los explica y corrige errores en entornos de baja potencia (22,6 W medidos), adecuado para estaciones de trabajo pequenas.
- Prototipado front-end en memoria limitada: el modelo de 3B activos con cuantizacion W4 permite generar componentes de interfaz y razonar sobre estos en un dispositivo de 16 GiB, utiles cuando no hay GPU disponible.
- Analisis de ciberseguridad asistido: al haberse entrenado sobre tareas de ciberseguridad, puede emplearse para explicar vulnerabilidades o proponer correcciones en un entorno controlado, siempre con revision humana.
- Tareas de creacion 3D asistida: el modelo base incluye datos de creacion 3D; puede usarse para generar descripciones y scripts auxiliares, aunque las capacidades especificas de este dominio no estan detalladas en el repositorio cuantizado.
- Evaluacion de hardware y cuantizacion: investigadores pueden usar este paquete junto con `BENCHMARKS.md` y `accuracy-by-size.csv` para comparar fidelidad de cuantizacion frente a GGUF y decidir que configuracion desplegar.
- Despliegue en entornos sin GPU: la tarjeta MLA100 con 16 GiB y 22,6 W de consumo en decodificacion abre la posibilidad de inferencia local en equipos perimetrales o industriales donde una GPU no es viable.

## Benchmarks y rendimiento

El autor del empaquetado publica metricas de fidelidad y velocidad para el archivo `.mxqpack` en una MLA100:

| Metrica | Valor |
|---|---|
| Mean KL frente a BF16 | 0,0441 |
| Top-1 agreement | 91,23% |
| Decodificacion (greedy, prompt de 128 tokens) | 16,04 tok/s |
| Lectura de prompt | 17,66 tok/s (512 tokens tardan 29 s) |
| Consumo en decodificacion | 22,6 W |
| Energia por token | 1,41 J/token |
| Memoria de tarjeta ocupada | 16.035 MiB |
| Tamano del archivo | 17,47 GB |
| Firmware usado | 1.2.8 |

Los benchmarks del modelo base (comparaciones con Qwen3.6, Qwen3.8, Qwen4, Inkling2 Mini y Muse Glimmer-30B en ocho benchmarks de coding agentico y GPQA-Diamond) se anuncian en la model card, pero los valores numericos no estan disponibles en la informacion proporcionada; el bloque HTML de la tabla aparece truncado. Para el modelo empaquetado no se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K).

## Requisitos de hardware

- Memoria: el archivo `.mxqpack` requiere 16.035 MiB en la tarjeta Mobilint MLA100 (16 GiB).
- Hardware objetivo: tarjeta aceleradora Mobilint MLA100, con el driver `aries-open-driver` y el runtime `aries-open-runtime` v0.3.0 o superior.
- GPU consumer: no aplica; este repositorio no incluye pesos en formatos consumibles por GPUs (safetensors, GGUF). Para GPU convencional habria que acudir al modelo base `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` u otros empaquetados.
- Despliegue: `aries-rt` mediante el comando `aries-rt pack-llm <archivo>.mxqpack`. No hay soporte declarado para vLLM, llama.cpp, Ollama o TGI en este repositorio.
- Rendimiento: 16,04 tok/s en decodificacion y 17,66 tok/s en lectura de prompt con firmware 1.2.8; consumo de 22,6 W y 1,41 J/token.
- Consideracion de latencia: la lectura de prompt es secuencial token a token, por lo que prompts largos penalizan (512 tokens tardan 29 s). La cache KV y el estado de Mamba-2 residen en el host.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Formato |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (base NVIDIA) | 30B totales / 3B activos | no disponible | OpenMDW-1.1 | Hugging Face, BF16 | safetensors (esperado, no confirmado en esta fuente) |
| Nemotron-Labs-Cascade-3-30B-A3B-Mobilint-ARIES (este) | 30B totales / 3B activos | no disponible | OpenMDW-1.1 | Hugging Face, para MLA100 | `.mxqpack` |
| Qwen3.6 35B-A3B | 35B (A3B activos) | no disponible | no disponible | comparada en la model card del base | no disponible |
| Qwen3.8 27B | 27B | no disponible | no disponible | comparada en la model card del base | no disponible |
| Muse Glimmer-30B | 30B | no disponible | no disponible | comparada en la model card del base | no disponible |

La comparativa de rendimiento entre estos modelos se publica en la model card de NVIDIA, pero los valores numericos no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Paquete especifico de hardware: solo funciona en la tarjeta Mobilint MLA100 con el runtime `aries-open-runtime` y el driver `aries-open-driver`; no es directamente utilizable en GPUs convencionales ni en CPU sin adaptacion.
- Fidelidad reducida de la cuantizacion: mean KL de 0,0441 y top-1 del 91,23% frente a BF16 implican degradacion medible de la distribucion de probabilidad.
- Bucle de razonamiento: en 40 preguntas de prueba una respuesta quedo atascada en un bucle durante la fase de pensamiento; los autores recomiendan `--thought-stub true` cuando ocurra.
- Prefijo de lectura lento: 17,66 tok/s de lectura de prompt implican 29 s para 512 tokens, lo que limita escenarios con prompts largos o multi-turno intensivo.
- Aviso de marcas y afiliacion: proyecto comunitario independiente, no afiliado, respaldado ni patrocinado por Mobilint, Inc.; Mobilint y ARIES son marcas registradas de Mobilint.
- Licencia: OpenMDW-1.1 permite uso comercial segun los terminos del acuerdo, pero los pesos, la arquitectura y el tokenizador son Copyright (c) NVIDIA Corporation, y la cuantizacion y empaquetado son Copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc. Es necesario revisar los terminos completos antes de produccion.
- Idiomas soportados no declarados: no se puede asumir cobertura multilingue sin verificar el modelo base.
- Riesgo de alucinacion: al no existir evaluacion publicada del paquete cuantizado en tareas factuales o de reasoning, el riesgo es igual al del modelo base y no se cuantifica en esta fuente.
- Sesgos: no se publican analisis de sesgos para el modelo base ni para el empaquetado.
- Cada archivo de cuantizacion cambia el balance tamano/precision; los autores publican `accuracy-by-size.csv` y `BENCHMARKS.md` para elegir la configuracion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-Mobilint-ARIES
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B (commit `69f8b672dd15`)
- Blog de NVIDIA sobre Nemotron-Cascade-3: https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/
- Modelo base de post-entrenamiento: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- Coleccion Nemotron-Cascade: https://huggingface.co/collections/nvidia/nemotron-cascade
- Coleccion Nemotron-Cascade-2: https://huggingface.co/collections/nvidia/nemotron-cascade-2
- Driver abierto ARIES: https://github.com/XylolabsInc/aries-open-driver
- Runtime abierto ARIES: https://github.com/XylolabsInc/aries-open-runtime
- Repositorio de cuantizacion Tensix-BFP-GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Documentacion de benchmarks del paquete: `BENCHMARKS.md` y `accuracy-by-size.csv` en el repositorio
- Graficas de fidelidad: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-Mobilint-ARIES/resolve/main/accuracy-mean-kl-dark.png y https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-Mobilint-ARIES/resolve/main/accuracy-top1-dark.png
- Grafica de resultados del modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B/resolve/main/fig/nemotron-cascade-3-results.png
