# zviratko/Qwen4-35B-A3B-oQ4e-mtp-ple8

## Resumen

Qwen4-35B-A3B-oQ4e-mtp-ple8 es una cuantizacion mixta en formato MLX del modelo Qwen4-35B-A3B, un modelo de lenguaje y vision con arquitectura de mezcla de expertos (MoE) desarrollado por el equipo Qwen (Alibaba). El checkpoint lo publica el usuario zviratko y esta pensado para ejecucion local en hardware Apple Silicon mediante la libreria MLX y la herramienta oMLX. El modelo base activa 3B parametros de un total de 35B, lo que permite un equilibrio entre capacidad y coste de inferencia.

La particularidad de esta version es la combinacion de tres elementos: cuantizacion mixta oQ4e (con asignacion de bits por sensibilidad de capa), un modulo de prediccion multi-token (MTP) para decodificacion especulativa y una tabla de embeddings n-grama de 20B parametros que actua como memoria de contexto extendida. El resultado es un checkpoint de 56.823 millones de parametros logisticos que ocupa 32,8 GiB en almacenamiento, con un promedio efectivo de 4,958 bits por peso.

El sufijo "ple8" indica una modificacion local: la tabla de embeddings n-grama se sustituye por la version de 8 bits del checkpoint mlx-community/Qwen4-35B-A3B-oQ8e-mtp, manteniendo el resto de componentes sin cambios. Es relevante para desarrolladores que quieran desplegar un modelo multimodal de gran contexto en un Mac con memoria unificada de 32 GB o mas, sin depender de GPUs de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con Gated DeltaNet, Qwen Sparse Attention (QSA), Gated Residual streams y modulo MTP |
| Parametros totales | 56.823.261.843 (35B del backbone + 20,48B de embeddings n-grama + 0,447B de vision encoder + 0,859B de MTP) |
| Parametros activos | 3B (backbone del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e mixta: affine 4-bit group 64, 6-bit group 64, 8-bit group 64 y 128, BF16; tabla n-grama en affine 4-bit group 32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), requiere Trust Remote Code |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token. Incorpora tres innovaciones arquitectonicas: Gated DeltaNet, un mecanismo de atencion lineal con estado recurrente que reduce el coste computacional en secuencias largas; Qwen Sparse Attention (QSA), una variante de atencion dispersa que selecciona bloques relevantes del contexto; y Gated Residual streams, que modulan la contribucion de las conexiones residuales. Ademas incluye un vision encoder de 0,447B parametros y un modulo de prediccion multi-token (MTP) de 0,859B que permite decodificacion especulativa.

La cuantizacion oQ4e asigna bits por sensibilidad medida de cada capa, redondea cada grupo con una matriz de importancia (1024 muestras x 512 tokens) y aplica un refit de escala y sesgo por minimos cuadrados ponderados. El backbone linguistico queda en 4,797 bits por peso efectivos y el checkpoint completo en 4,958. La tabla n-grama se cuantiza con su propia politica, nunca por debajo de 4 bits, y queda fuera del presupuesto de bits de los pesos residentes. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-turno con el backbone MoE de 3B parametros activos.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el vision encoder integrado.
- Prediccion multi-token (MTP) para decodificacion especulativa y aceleracion de la generacion.
- Memoria de contexto extendida mediante la tabla de embeddings n-grama de 20,48B parametros, que puede residir parcialmente en SSD.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta disenado para MLX y oMLX, con 32,8 GiB de pesos que caben en un Mac Studio o MacBook Pro con memoria unificada de 48 GB o mas. Adecuado para desarrolladores que quieran un modelo multimodal sin GPU dedicada.
- Procesamiento de documentos con imagenes: al combinar vision encoder y contexto extendido por n-gramas, puede extraer y razonar sobre texto en capturas, escaneos o diagramas en flujos de automatizacion documental.
- Prototipado de asistentes multimodales: el pipeline image-text-to-text permite construir demos de chat que aceptan imagenes y texto, con licencia Apache 2.0 que facilita su integracion en productos.
- Decodificacion acelerada por MTP: en escenarios de generacion larga (resumenes, redaccion), el modulo MTP permite especular varios tokens por paso y reducir la latencia percibida en hardware Apple.
- Despliegue con offload a SSD: la opcion SSD N-gram Offload de oMLX reduce los pesos en memoria a 22,4 GB, lo que permite ejecutar el modelo en equipos con 32 GB de memoria unificada a costa de mayor latencia por lectura de disco.
- Investigacion sobre cuantizacion mixta: el checkpoint sirve como referencia para estudiar el impacto de oQ4e (asignacion de bits por sensibilidad) frente a cuantizaciones uniformes en modelos MoE multimodales.
- Fine-tuning o evaluacion comparativa: al estar en safetensors y con licencia permisiva, puede usarse como base para experimentos de ajuste o benchmarks en entornos MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 35,2 GB (32,8 GiB) con la tabla n-grama en memoria; 22,4 GB (20,9 GiB) con SSD N-gram Offload activado. El KV cache y los buffers de ejecucion se suman a estas cifras.
- GPU recomendadas: hardware Apple Silicon con memoria unificada. Para el modo por defecto se recomienda un Mac con 48 GB o mas (M2 Max, M3 Max, M2/M3 Ultra). Para el modo con offload, un Mac con 32 GB puede ser suficiente.
- Cabe en GPU consumer: si, en equipos Apple Silicon; no esta pensado para GPUs NVIDIA consumer por el formato MLX.
- Opciones de despliegue: MLX y oMLX v0.8.5 o superior. Requiere activar Trust Remote Code porque el tokenizer y el chat rendering ejecutan codigo Python incluido en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| zviratko/Qwen4-35B-A3B-oQ4e-mtp-ple8 | 56,8B (3B activos) | no disponible | Apache 2.0 | MLX safetensors | Tabla n-grama 8-bit sustituida; 4,958 bits/peso |
| mlx-community/Qwen4-35B-A3B-oQ8e-mtp | no disponible | no disponible | Apache 2.0 | MLX safetensors | Cuantizacion 8-bit; origen de la tabla n-grama usada en ple8 |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar, sin tabla n-grama adicional |

## Limitaciones y advertencias

- Requiere Trust Remote Code: el tokenizer y el chat rendering ejecutan codigo Python del repositorio, lo que implica un riesgo de seguridad si no se audita el codigo antes de cargarlo.
- Formato exclusivo MLX: no es directamente compatible con vLLM, llama.cpp, TGI ni Ollama; el despliegue esta limitado a hardware Apple Silicon.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar del modelo base, pueden persistir sesgos de los datos de entrenamiento originales.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, puede producir contenido incorrecto, especialmente en tareas de vision o contexto largo.
- Longitud de contexto e idiomas no documentados: no se puede garantizar el rendimiento en contextos muy largos ni en castellano sin evaluacion previa.
- La tabla n-grama de 20,48B parametros representa el 36% de los pesos logicos; su cuantizacion a 4 bits (5,00 bits/peso efectivos) puede degradar la calidad del contexto extendido frente al modelo base.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.
- Uso comercial permitido por Apache 2.0, pero conviene verificar la licencia del modelo base y de los componentes de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/zviratko/Qwen4-35B-A3B-oQ4e-mtp-ple8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint de origen de la tabla n-grama: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8e-mtp
- Repositorio oMLX: https://github.com/jundot/omlx
- Pull request oQe: https://github.com/jundot/omlx/pull/4930
- Pull request oQe rounding: https://github.com/jundot/omlx/pull/5292
