# Xylolabs/gemma-4-E2B-GGUF

## Resumen

`Xylolabs/gemma-4-E2B-GGUF` es una coleccion de pesos cuantizados en formato GGUF del modelo `google/gemma-4-E2B`, publicada por Xylolabs para su uso con `llama.cpp`. El modelo base es un Gemma 4 de la variante E2B, con 4.647.450.147 parametros totales segun los metadatos del Hub, orientado a generacion de texto conversacional y con torres de vision y audio en el modelo original (que esta publicacion distribuye por separado como ficheros `mmproj`).

La relevancia de esta ficha radica en que ofrece un abanico muy amplio de cuantizaciones (desde Q8_0 de 4.958 GB hasta IQ1_S de 2.348 GB, pasando por Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K y varias variantes IQ pendientes de publicar), acompanadas de mediciones de degradacion frente a los pesos BF16 mediante divergencia KL sobre WikiText-2. Esto permite elegir el compromiso entre tamano y fidelidad de forma cuantitativa, algo poco habitual en repositorios GGUF de terceros.

El repositorio esta etiquetado con licencia Apache 2.0, admite los idiomas ingles y coreano, e incluye un imatrix propio (`gemma-4-E2B.imatrix`, 5,66 MB) empleado para las cuantizaciones IQ. La fecha de creacion es el 27 de noviembre de 2026 y la ultima actualizacion el 14 de diciembre de 2026, con 27.812 descargas y 3 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4; detalles de arquitectura no incluidos en la informacion proporcionada) |
| Parametros totales | 4.647.450.147 |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (segun la tabla de recomendaciones de hardware del autor; el ejemplo de ejecucion usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K; pendientes: IQ4_NL, IQ3_M, IQ3_S, IQ3_XXS, IQ2_M, IQ2_XS, IQ2_S, IQ2_XXS, IQ1_M, IQ1_S; proyecciones multimodales mmproj en BF16 y Q8_0 |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria `gguf`, compatible con `llama.cpp`) |

## Arquitectura y entrenamiento

No se ha publicado en la informacion disponible la arquitectura interna del modelo base `google/gemma-4-E2B` (tipo de transformer, atencion, capas, dimensiones de embeddings ni si emplea mezcla de expertos). Tampoco se detallan los datos de entrenamiento: numero de tokens, composicion del corpus, ni si hubo fases de RLHF, DPO o similares. La model card enlaza al informe tecnico en arXiv (2607.02770) y a la documentacion oficial de Gemma 4, que serian las fuentes donde consultar esos detalles.

Lo que si documenta esta publicacion es el proceso de cuantizacion: los pesos se derivan de los BF16 del modelo base y se generan con distintos esquemas (K-quants clasicos e IQ-quants), usando un fichero `gemma-4-E2B.imatrix` de 5,66 MB como matriz de importancia para las variantes IQ. Las torres de vision y audio se omiten de los ficheros de texto y se distribuyen aparte como `mmproj-gemma-4-E2B-BF16.gguf` (0,987 GB) y `mmproj-gemma-4-E2B-Q8_0.gguf` (0,557 GB), lo que permite cargar solo el texto cuando no se necesita multimodalidad.

## Capacidades

- Generacion de texto conversacional en ingles y coreano.
- Capacidad multimodal de vision y audio en el modelo base, disponible en esta publicacion mediante los ficheros `mmproj` y la herramienta `llama-mtmd-cli` de `llama.cpp`.
- Ejecucion local con `llama.cpp` (version `b8730` o superior segun el autor) y compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de cuantizacion agresiva hasta ~4 bits por peso (IQ1_S, IQ2_XXS) para entornos con memoria muy limitada.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, modo agente, modo razonamiento ni capacidades multilingues mas alla de ingles y coreano.

## Casos de uso

- Asistente conversacional local en ingles o coreano: el modelo puede desplegarse con `llama.cpp` en un portatil o estacion de trabajo usando Q4_K_M (3,4 GB) o Q5_K_M (3,6 GB), manteniendo una ventana de hasta 32K tokens para conversaciones multi-turno con historial extenso.
- Generacion de texto en entornos sin GPU: las variantes Q2_K (2,987 GB) e IQ2/IQ1 (2,3-2,6 GB) permiten ejecutar el modelo en CPU con memoria RAM limitada, asumiendo la perdida de fidelidad documentada (top-1 del 69,0% en Q2_K frente al 98,2% de Q8_0).
- Procesamiento de imagenes y audio en local: cargando `mmproj-gemma-4-E2B-Q8_0.gguf` con `llama-mtmd-cli`, se pueden hacer consultas sobre imagenes o audio sin depender de APIs externas, util en entornos con requisitos de privacidad.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye tablas de divergencia KL y acuerdo top-1 sobre WikiText-2 y un conjunto held-out, lo que permite a un equipo de infraestructura decidir objetivamente que fichero usar segun su presupuesto de VRAM.
- Prototipado rapido de aplicaciones de texto en ingles/coreano: el tamano reducido (3-5 GB) permite iterar en una RTX 4090 o 3090 con contexto de 32K sin necesidad de infraestructura dedicada.
- Integracion en pipelines de inferencia con `llama.cpp` o servidores compatibles OpenAI: la etiqueta `endpoints_compatible` sugiere que puede servirse a traves de endpoints estandar, util para pruebas de integracion en CI.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de cuantizacion frente a los pesos BF16 del propio modelo (divergencia KL y acuerdo top-1 sobre WikiText-2 y un conjunto held-out, mas una comprobacion de respuestas):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 4,958 GB | 0,001667 | 98,167% | 0,002171 | 97,706% | 6/7 |
| Q6_K | 3,840 GB | 0,004696 | 96,990% | 0,005515 | 95,745% | 6/7 |
| Q5_K_M | 3,627 GB | 0,011240 | 95,147% | 0,012424 | 93,961% | 6/7 |
| Q4_K_M | 3,427 GB | 0,040073 | 91,225% | 0,043000 | 88,922% | 6/7 |
| Q4_K_S | 3,365 GB | 0,043101 | 90,696% | 0,048305 | 88,216% | 7/7 |
| IQ4_XS | 3,303 GB | 0,048299 | 90,480% | 0,057354 | 88,000% | 6/7 |
| Q3_K_M | 3,200 GB | 0,177145 | 82,275% | 0,191855 | 78,745% | 6/7 |
| Q2_K | 2,987 GB | 0,526959 | 69,039% | 0,675012 | 62,902% | 5/7 |

No se han publicado en la informacion disponible resultados de benchmarks estandar de calidad del modelo (MMLU, HumanEval, GSM8K u otros) para `gemma-4-E2B` ni para estas cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,3 GB (IQ1_S) y 5,0 GB (Q8_0) solo para pesos; hay que sumar la cache KV para el contexto deseado (hasta 32K tokens segun las recomendaciones del autor).
- GPU recomendadas por el autor: RTX 4090 / RTX 3090 (24 GB) con Q8_0 y contexto 32K; RTX 5090 (32 GB); RTX 6000 Ada o 2 x 24 GB (48 GB); H100 (80 GB); RTX PRO 6000 Blackwell (96 GB); B200 (192 GB); B300 (288 GB).
- Cabe en GPU de consumo: si, desde tarjetas con 8-12 GB de VRAM usando Q4_K_M o inferiores; en 24 GB se recomienda directamente Q8_0 con 32K de contexto.
- Plataformas unificadas: DGX Spark (128 GB), Mac Studio M5 Max (128 GB), Mac Studio M5 Ultra (256 GB y 512 GB), todas con Q8_0 y 32K de contexto.
- Opciones de despliegue: `llama.cpp` (version `b8730` o superior), `llama-completion`, `llama-mtmd-cli` para multimodal; la etiqueta `endpoints_compatible` indica compatibilidad con servidores de endpoints.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma categoria (mismo tamano o misma tarea) para establecer una comparativa cuantitativa. El repositorio menciona un fichero `BENCHMARKS.md` con "all files and rivals", pero su contenido no esta incluido en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-GGUF | 4.647.450.147 | 32K | apache-2.0 | Hugging Face (GGUF) |
| google/gemma-4-E2B (base) | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las cuantizaciones por debajo de 4,5 bits por peso (marcadas con asterisco en la model card: IQ2_M, IQ2_XS, IQ2_S, IQ2_XXS, IQ1_M, IQ1_S) estan pensadas para entornos con memoria muy limitada y presentan una degradacion notable: Q2_K ya cae al 69,0% de acuerdo top-1 y 0,527 de KL en WikiText-2.
- Las variantes IQ4_NL, IQ3_M, IQ3_S, IQ3_XXS, IQ2_M, IQ2_XS, IQ2_S, IQ2_XXS, IQ1_M e IQ1_S figuran como "pending" en la model card, por lo que su disponibilidad y resultados no estan confirmados.
- El modelo solo declara soporte de ingles y coreano; no hay evidencia en la informacion disponible de rendimiento en castellano.
- Las torres de vision y audio no estan incluidas en los ficheros de texto; para multimodalidad hay que cargar ademas los `mmproj` y usar `llama-mtmd-cli`, lo que anade memoria y complejidad.
- No se documentan en la informacion disponible sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad del modelo base.
- La licencia Apache 2.0 aparece tanto en los metadatos como en la model card, pero la model card del modelo base de Google no esta incluida en la informacion proporcionada; conviene verificar los terminos de uso del modelo original antes de un despliegue comercial.
- Requiere `llama.cpp` version `b8730` o superior; versiones anteriores pueden no soportar los ficheros o el formato de cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Model card del modelo base (referencia): https://huggingface.co/google/gemma-4-E2B/blob/433813a669639fd7eaa83155828e9000ed357d53/README.md
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion oficial: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Repositorio del autor (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
