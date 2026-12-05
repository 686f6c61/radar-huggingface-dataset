# timesmith/Qwen4-35B-A3B-oQ2h-mtp

## Resumen

Qwen4-35B-A3B-oQ2h-mtp es una cuantizacion mixta del modelo Qwen4-35B-A3B, publicada por el usuario timesmith en Hugging Face. El modelo base es un transformer de tipo mezcla de expertos (MoE) de la familia Qwen4, disenado por Alibaba Qwen, con 35.000 millones de parametros nominales y aproximadamente 3.000 millones de parametros activos por token (de ahi el sufijo A3B). Esta version concreta ha sido procesada con oQ (oMLX v0.8.5), una herramienta de cuantizacion de precision mixta orientada al ecosistema MLX de Apple.

El checkpoint resultante almacena 27.142 millones de parametros logicos en 25,388 GiB, con un promedio efectivo de 8,035 bits por peso considerando el checkpoint completo, o 17,364 bits por peso si se excluye la tabla de embeddings N-gram. La particularidad mas destacable es que el 75,455% de los pesos logicos corresponden a una tabla de embeddings N-gram de 20.480 millones de parametros cuantizada a 4 bits, mientras que el modelo de lenguaje en si solo ocupa 5.357 millones de parametros logicos.

La relevancia de esta ficha radica en que documenta una tecnica de cuantizacion agresiva con preservacion selectiva de precision en componentes criticos (cabezal MTP en BF16, atencion en 8 bits), lo que permite ejecutar un modelo de escala 35B-A3B en hardware Apple Silicon con un consumo de almacenamiento de 27,3 GB. No obstante, se trata de una publicacion de un tercero, sin model card detallada sobre el modelo base, sin licencia declarada y sin resultados de evaluacion publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con cabezal MTP y modulo de vision; formato MLX |
| Parametros totales | 27.142.453.907 (checkpoint cuantizado); modelo base nominal 35B-A3B |
| Parametros activos | Aproximadamente 3.000 millones por token (segun nomenclatura A3B del modelo base; no verificado en la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Precision mixta oQ: affine 4-bit grupo 64, affine 8-bit grupo 128, affine 8-bit grupo 64, BF16, U32, N-gram affine 4-bit grupo 32 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors con metadatos MLX (libreria mlx) |
| Bits efectivos por peso | 8,035 (checkpoint completo); 17,364 excluyendo embeddings N-gram |
| Tamano del repositorio | 27,3 GB (25,388 GiB de pesos) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con capas de mezcla de expertos, en la que solo una fraccion de los parametros se activa por token (aproximadamente 3.000 millones), lo que reduce el coste computacional en inferencia manteniendo una capacidad representacional propia de un modelo de 35.000 millones. Esta version cuantizada incorpora ademas tres componentes estructurales diferenciados: un modulo de vision (0,447B de parametros logicos, 0,832 GiB), un cabezal MTP (multi-token prediction, 0,859B, 0,452 GiB) y una tabla de embeddings N-gram de gran tamano (20,480B, 11,921 GiB).

La cuantizacion aplicada por oQ distribuye la precision de forma no uniforme: los embeddings N-gram se almacenan en affine 4-bit con grupo 32 (5,00 bits efectivos), el grueso del modelo de lenguaje en affine 8-bit grupo 64 (8,50 bits) y grupo 128 (8,25 bits), una pequena porcion en affine 4-bit grupo 64 (4,50 bits, 3,15% de los pesos logicos) y los componentes mas sensibles en BF16 (1,848% de los pesos, 16,00 bits) y U32 (9,210% de los pesos, 32,00 bits). No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens procesados ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B, si bien no se documentan evaluaciones especificas para esta cuantizacion.
- Procesamiento de vision: el checkpoint incluye un modulo de vision de 0,447B de parametros logicos, lo que sugiere capacidad multimodal de entrada de imagenes.
- Prediccion multi-token (MTP): el cabezal MTP de 0,859B de parametros permite decodificacion especulativa y generacion de varios tokens por paso, lo que puede incrementar el throughput en inferencia.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta empaquetado para MLX y ocupa 27,3 GB, por lo que puede cargarse en equipos con memoria unificada de 32 GB o superior (Mac Studio, MacBook Pro con M-series Max), permitiendo ejecutar un modelo de escala 35B-A3B sin GPU dedicada.
- Prototipado de aplicaciones multimodales: la presencia del modulo de vision permite experimentar con pipelines de imagen y texto en local antes de escalar a infraestructura cloud.
- Decodificacion especulativa con MTP: el cabezal multi-token prediction incluido en el checkpoint puede aprovecharse para acelerar la generacion en entornos MLX, reduciendo el numero de pasos de decodificacion necesarios.
- Investigacion sobre cuantizacion de precision mixta: el checkpoint sirve como referencia reproducible para estudiar el impacto de asignar 4 bits a embeddings N-gram, 8 bits al cuerpo del modelo y BF16 a componentes criticos, comparando calidad frente a cuantizaciones uniformes.
- Despliegue de bajo consumo en estaciones de trabajo: al mantener el modelo de lenguaje en 8 bits y los embeddings en 4 bits, se reduce el ancho de banda de memoria respecto a una cuantizacion BF16, lo que resulta util en entornos con memoria unificada limitada.
- Evaluacion comparativa de modelos Qwen4: permite medir la degradacion introducida por la cuantizacion frente al checkpoint original en tareas de texto y vision, siempre que se disponga de dicho original para la comparacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 27,3 GB solo para los pesos; se recomienda un minimo de 32 GB de memoria unificada para dejar margen a la cache KV y a las activaciones.
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon (M1/M2/M3/M4, especialmente variantes Max y Ultra). No es directamente compatible con CUDA sin conversion previa.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada de 32 GB o mas. En GPUs NVIDIA de consumo (RTX 4090 con 24 GB) no cabe en su totalidad sin cuantizacion adicional o offloading.
- Opciones de despliegue: MLX (libreria nativa), mlx-lm y herramientas compatibles con el ecosistema oMLX. No se garantiza compatibilidad directa con vLLM, llama.cpp, Ollama o TGI sin conversion de formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ2h-mtp (este) | 27,142B en checkpoint; base 35B-A3B | No disponible | No disponible | Safetensors MLX | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (modelo base) | 35B totales, ~3B activos | No disponible | No disponible | No disponible | No disponible en la informacion |
| Otras cuantizaciones oQ de Qwen4 | No disponible | No disponible | No disponible | Safetensors MLX | No disponible en la informacion |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion mixta a 4 y 8 bits puede introducir degradacion en la calidad de generacion respecto al modelo base, especialmente en tareas de razonamiento complejo y matematicas; no se han publicado evaluaciones que cuantifiquen esta perdida.
- El checkpoint no declara licencia, lo que impide determinar si su uso comercial esta permitido. Es imprescindible consultar la licencia del modelo base Qwen4-35B-A3B antes de cualquier despliegue en produccion.
- No se documentan los idiomas soportados ni el comportamiento multilingue de esta cuantizacion concreta.
- El autor es un tercero (timesmith) y no el equipo oficial de Qwen; no hay garantias de mantenimiento, soporte ni actualizaciones.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria sobre su funcionamiento.
- El formato MLX limita el despliegue a hardware Apple Silicon o a entornos que soporten esta libreria; no es portable directamente a CUDA.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no mitigado ni evaluado en esta version.
- La tabla de embeddings N-gram de 20,480B de parametros logicos en 4 bits concentra el 75,455% de los pesos logicos; cualquier error de cuantizacion en esta componente afectaria a la mayor parte del checkpoint.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/timesmith/Qwen4-35B-A3B-oQ2h-mtp
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
- Modelo base Qwen4-35B-A3B: no disponible en la informacion proporcionada
- Paper o documentacion tecnica del modelo base: no disponible en la informacion proporcionada
