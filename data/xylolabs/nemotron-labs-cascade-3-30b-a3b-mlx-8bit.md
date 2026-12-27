# Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Nemotron-Labs-Cascade-3-30B-A3B, publicado por Xylolabs. Se trata de un modelo de mezcla de expertos (MoE) de 30.000 millones de parametros totales con 3.000 millones de parametros activos, pensado para generacion de texto, conversacion y, segun la documentacion del modelo base, para tareas de coding agentico. El modelo original lo desarrolla NVIDIA Labs (nvidia) y esta disponible en el Hub bajo el identificador nvidia/Nemotron-Labs-Cascade-3-30B-A3B.

La relevancia de esta ficha concreta es que Xylolabs ha reempaquetado el modelo original en el formato nativo de Apple MLX con una cuantizacion de 8 bits, de modo que puede ejecutarse en Apple Silicon mediante la libreria mlx-lm. Segun la model card, la cuantizacion se genero con group_size=64 a partir de la revision 69f8b672dd15 del modelo base y se evaluo frente a la referencia PyTorch en BF16 sobre conjuntos Wiki, Chat y Held-out.

El repo ocupa 33,4 GB y emplea safetensors con codigo personalizado (custom_code). La cuantizacion se valida con metricas de fidelidad reproducidas en la model card: KL media de 0,0119 y una tasa de acuerdo Top-1 del 95,23 % frente a la referencia, frente a, por ejemplo, 0,0531 y 89,83 % en la variante de 4 bits del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (tipo `nemotron_h`), transformer con codigo personalizado (`custom_code`) |
| Parametros totales | 30B (segun denominacion del modelo base; no disponible el recuento exacto verificado) |
| Parametros activos | 3B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX), group_size=64; el mismo autor publica variantes de 3, 4 y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW License Agreement, version 1.1 (`openmdw-1.1`) |
| Formato de pesos | safetensors (formato MLX) |

Datos adicionales del repositorio: libreria `mlx`, pipeline `text-generation`, tamano del repo de 33,4 GB, 186 descargas y 0 likes en el momento de la consulta. El modelo base declarado es `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` (relacion: quantized).

## Arquitectura y entrenamiento

Segun la informacion del modelo base recogida en la model card, Nemotron-Labs-Cascade-3 es un modelo MoE abierto de 30B con 3B de parametros activos. Se encuadra en la familia de arquitectura `nemotron_h` y, al ser un modelo cuantizado, incluye codigo personalizado que debe cargarse con la libreria MLX. No se detalla en la informacion proporcionada la composicion exacta de capas, el numero de expertos ni el mecanismo de enrutamiento.

En cuanto al entrenamiento, la model card del base indica que Cascade-3 se construye sobre trabajos previos (Nemotron-Cascade y Cascade-2), que se entrena con Cascade RL y destilacion on-policy multidominio (MOPD), y que se post-entrena a partir de NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16. Tambien menciona el escalado de entornos y datos para coding agentico, con cerca de 1 millon de entornos y tareas repartidos entre ingenieria de software (SWE), uso de terminal, coding de front-end, ciberseguridad y creacion 3D. No se ha proporcionado informacion sobre el numero total de tokens de preentrenamiento ni sobre la composicion detallada del dataset.

La aportacion tecnica concreta de este repositorio es el proceso de cuantizacion MLX de 8 bits con group_size=64 y la evaluacion de fidelidad frente a la referencia BF16 en PyTorch, documentada en `BENCHMARKS.md` y `accuracy-by-size.csv`, con comparaciones frente a otras 8 construcciones MLX de la comunidad. El detalle del algoritmo de cuantizacion empleado no esta disponible en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tags `conversational` y `text-generation`).
- Coding agentico: la model card del base describe rendimiento destacado en tareas de ingenieria de software, uso de terminal, coding de front-end, ciberseguridad y creacion 3D.
- Razonamiento y resolucion de problemas en dominios tecnicos, con evaluacion publicada en GPQA-Diamond segun la descripcion de los graficos del modelo base.
- Ejecucion local en Apple Silicon gracias al formato MLX y a la libreria `mlx-lm`.
- Cuantizacion en 8 bits con group_size=64, orientada a reducir huella de memoria frente al BF16 de referencia manteniendo alta fidelidad (KL media 0,0119 y Top-1 95,23 %).
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling explicito ni modo de razonamiento extendido para esta cuantizacion concreta.

## Casos de uso

- Asistencia a desarrollo de software en local en equipos Apple Silicon: el modelo puede cargarse con `mlx_lm.generate` y utilizarse para escribir, revisar y explicar codigo, aprovechando el entrenamiento agentico del modelo base en ingenieria de software y terminal.
- Automatizacion de tareas de terminal y scripting: el modelo base se entreno explicitamente en uso de terminal, por lo que la cuantizacion de 8 bits es adecuada para generar comandos y flujos de shell con un coste de memoria contenido (repo de 33,4 GB).
- Prototipado de agentes de coding en entornos sin GPU NVIDIA: MLX permite ejecutar el modelo en Mac con Metal, lo que facilita probar flujos agenticos antes de desplegarlos en infraestructura mayor.
- Revision de codigo y deteccion de errores en pipelines locales: con un modelo MoE de 3B activos el coste por token es bajo en comparacion con modelos densos de tamano equivalente, lo que permite integrarlo en herramientas de pre-commit o revision bajo demanda.
- Generacion de codigo de front-end y utilidades 3D: la model card del base menciona entrenamiento especifico en front-end coding y creacion 3D, areas en las que puede emplearse como asistente en prototipado rapido.
- Evaluacion e investigacion de cuantizacion: las metricas KL y Top-1 publicadas por Xylolabs permiten usar este repo como referencia para estudiar el compromiso entre fidelidad y tamano de pesos en modelos MoE.
- Tareas de ciberseguridad asistida en laboratorio: el entrenamiento del base incluye dominios de ciberseguridad, por lo que puede emplearse en entornos controlados para analisis y generacion de scripts.

## Benchmarks y rendimiento

La model card incluye dos conjuntos de resultados: metricas de fidelidad de cuantizacion publicadas por Xylolabs y una tabla comparativa parcial de benchmarks del modelo base con otros modelos.

Metricas de cuantizacion (todas las variantes del mismo autor):

| Repo | Tamano (GB) | KL media | Top-1 | ans7 |
|---|---:|---:|---:|:---:|
| MLX-3bit | 15,20 | 0,1063 | 85,76 % | 7/7 |
| MLX-4bit | 17,76 | 0,0531 | 89,83 % | 7/7 |
| MLX-6bit | 26,18 | 0,0196 | 93,90 % | 7/7 |
| MLX-8bit (este repo) | 33,38 | 0,0119 | 95,23 % | 7/7 |

Benchmarks del modelo base (tabla parcial disponible; el resto de filas queda truncado en la informacion proporcionada):

| Benchmark | Qwen3.6 35B-A3B | Qwen3.8 27B | Muse Glimmer-30B | Inkling2 Mini 26B-A5B (loop) | Qwen4 35B-A3B | Nemotron-Labs-Cascade-3-30B-A3B |
|---|---:|---:|---:|---:|---:|---:|
| SWE Verified | 73,4 | no disponible | 76,0 | 79,2 | no disponible | 75,7 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni GPQA-Diamond con cifras numericas completas.

## Requisitos de hardware

- Tamanos de pesos publicados por el propio autor para las distintas cuantizaciones MLX: 15,20 GB (3 bits), 17,76 GB (4 bits), 26,18 GB (6 bits) y 33,38 GB (8 bits). El repo de esta ficha ocupa 33,4 GB.
- Al ser una cuantizacion MLX, el despliegue objetivo es Apple Silicon con memoria unificada; no hay requisitos de VRAM de GPU NVIDIA publicados en la informacion disponible.
- Cabe en equipos Apple con memoria unificada igual o superior al tamano de pesos mas el margen para KV cache y runtime; para la variante de 8 bits, 33,4 GB de pesos implican configuraciones de al menos 48 GB de memoria unificada. Este calculo es orientativo y no procede de la documentacion del autor.
- No se dispone de datos de latencia ni de throughput.
- Opciones de despliegue documentadas: `mlx-lm` (comando `mlx_lm.generate`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- El sistema de ejecucion indicado en la model card para agentes es `mlx-lm`, siguiendo los pasos de la seccion "Slowstart for humans".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit (este repo) | 30B totales / 3B activos | no disponible | SWE Verified 75,7 (modelo base, segun tabla del autor); fidelidad de cuantizacion KL 0,0119 | openmdw-1.1 | Hugging Face (repo Xylolabs) |
| Xylolabs Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit | 30B / 3B | no disponible | KL 0,0531, Top-1 89,83 % | openmdw-1.1 | Hugging Face |
| Xylolabs Nemotron-Labs-Cascade-3-30B-A3B-MLX-6bit | 30B / 3B | no disponible | KL 0,0196, Top-1 93,90 % | openmdw-1.1 | Hugging Face |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (base BF16) | 30B / 3B | no disponible | referencia para las metricas KL/Top-1 | openmdw-1.1 | Hugging Face |
| Qwen3.6 35B-A3B | 35B / 3B activos | no disponible | SWE Verified 73,4 | no disponible en la informacion | no disponible |
| Muse Glimmer-30B | 30B | no disponible | SWE Verified 76,0 | no disponible en la informacion | no disponible |
| Inkling2 Mini 26B-A5B (loop) | 26B / 5B activos | no disponible | SWE Verified 79,2 | no disponible en la informacion | no disponible |

## Limitaciones y advertencias

- Es una cuantizacion de 8 bits: introduce una perdida de fidelidad respecto a la referencia BF16 (KL media 0,0119; Top-1 95,23 %), por lo que el 4,77 % restante de tokens no coincide con la salida del modelo original.
- El repo utiliza `custom_code`; es necesario confiar en el codigo de modelado incluido para cargarlo con MLX y verificar su origen antes de usarlo en produccion.
- El alcance del recuento de parametros no esta verificado; no debe inferirse el tamano de pesos ni los requisitos de memoria a partir del nombre del modelo.
- No hay informacion publicada sobre sesgos, idiomas soportados ni longitud de contexto en la informacion disponible.
- La licencia OpenMDW 1.1 es una licencia distinta de las habituales tipo Apache 2.0 o MIT; debe revisarse el texto completo en https://openmdw.ai/license/1-1/ antes de aplicar el modelo en productos comerciales.
- La licencia y las condiciones de uso del repositorio cuantizado deben conciliarse con las del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B.
- La model card del base esta enfocada a coding agentico; no se documentan capacidades multimodales ni garantia de calidad en idiomas distintos del ingles (no disponible).
- El modelo puede alucinar contenido en tareas abiertas; para uso agentico conviene validar salidas en pipelines con pruebas automatizadas.
- No hay datos de la comunidad sobre esta cuantizacion concreta (0 likes y 186 descargas en el momento de la consulta), lo que reduce el soporte externo disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Revision base referenciada: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B/tree/69f8b672dd1512d2c3025183798d2276ef400c52
- Modelo base de preentrenamiento: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Blog de Nemotron-Labs Cascade-3: https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/
- Coleccion Nemotron-Cascade: https://huggingface.co/collections/nvidia/nemotron-cascade
- Coleccion Cascade-2: https://huggingface.co/collections/nvidia/nemotron-cascade-2
- Variante MLX 3 bits: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-3bit
- Variante MLX 4 bits: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit
- Variante MLX 6 bits: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-6bit
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de evaluacion de cuantizaciones: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit/blob/main/BENCHMARKS.md (referenciado en la model card)
- Datos por tamano de cuantizacion: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit/blob/main/accuracy-by-size.csv (referenciado en la model card)
