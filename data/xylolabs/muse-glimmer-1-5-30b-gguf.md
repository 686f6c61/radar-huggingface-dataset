# Xylolabs/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse Glimmer 1.5 30B es un modelo de lenguaje causal denso de aproximadamente 29,6 mil millones de parametros desarrollado por Meta Superintelligence Labs, publicado en diciembre de 2026 bajo licencia Apache 2.0. Incluye un codificador de percepcion dedicado que le permite procesar entradas de imagen y video de forma nativa, ademas de texto. La ficha que nos ocupa es la cuantizacion GGUF de Xylolabs, orientada a inferencia local con llama.cpp.

El modelo esta disenado especificamente para flujos de trabajo agenticos y generacion de codigo, con enfasis en despliegue local eficiente. Frente a la version 1.0 mantiene el mismo tamano pero mejora las capacidades agenticas y de programacion, reduce la longitud de las trazas de razonamiento y de las secuencias de llamadas a herramientas, amplia el contexto hasta mas de 1 millon de tokens y acelera la inferencia local mediante destilacion con conciencia de cuantizacion y decodificacion especulativa.

La relevancia actual de esta publicacion radica en que ofrece un modelo multimodal de ~30B con contexto de 1M+ tokens, licencia permisiva y una bateria completa de builds GGUF (desde IQ2_XXS de 7,95 GB hasta Q8_0 de 29,6 GB) con metricas de degradacion KL medidas frente a BF16, lo que facilita su evaluacion y despliegue en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (patron de atencion [Local, Local, Local, Global] repetido) |
| Parametros totales | ~29,6B (incluye el codificador de vision); 27.854.794.240 parametros de pesos segun metadatos del Hub |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1M+ tokens (soporte extendido mediante entrenamiento en contexto largo) |
| Tipos de cuantizacion | GGUF: IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyector de vision mmproj en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); checkpoint base en BF16 |

Otras especificaciones del modelo base: dimension oculta 6656, 52 capas.

## Arquitectura y entrenamiento

Muse Glimmer 1.5 emplea un transformer causal denso con un codificador de percepcion dedicado para entradas multimodales (imagen y video). La atencion sigue un patron hibrido [Local, Local, Local, Global] repetido a lo largo de las 52 capas, combinando atencion local con capas de atencion global para gestionar contexto muy largo de forma eficiente. El modelo deriva de la arquitectura de Muse Glimmer 1.0 y no aumenta el numero de parametros respecto a la version anterior.

Segun la model card, el entrenamiento incluye entrenamiento extendido en contexto largo para alcanzar 1M+ tokens, junto con tecnicas de destilacion con conciencia de cuantizacion (quantization-aware distillation) y decodificacion especulativa para acelerar la inferencia en hardware de consumo. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion GGUF de Xylolabs utiliza imatrix (segun los tags del repositorio) y publica metricas de divergencia KL frente a BF16 en WikiText-2, chat y texto retenido, con validacion de usabilidad en 9 builds por debajo de 4,5 bpw (7/7 prompts superados).

## Capacidades

- Generacion de texto y razonamiento, con trazas de razonamiento mas concisas que en la version 1.0.
- Generacion de codigo y tareas de programacion complejas, con mejora explicita frente a Muse Glimmer 1.0.
- Capacidades agenticas multi-paso: el modelo completa tareas agenticas complejas con secuencias de llamadas a herramientas mas cortas.
- Uso de herramientas (tool calling / function calling), con secuencias de llamadas mas eficientes.
- Multimodalidad nativa: entrada de imagen y video mediante el codificador de percepcion (pipeline image-text-to-text).
- Contexto largo de 1M+ tokens para flujos de trabajo de codigo y agentes de larga duracion.
- Decodificacion especulativa para acelerar la inferencia local en hardware compatible.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes de programacion en local: el modelo puede generar y revisar codigo en el IDE con contexto de 1M+ tokens, lo que permite cargar repositorios completos y mantener conversaciones largas sin truncar archivos relevantes.
- Agentes autonomos multi-paso: gracias al soporte de tool calling y a trazas de razonamiento reducidas, es adecuado para pipelines de agentes que encadenan busquedas, edicion de archivos y ejecucion de comandos con menor coste computacional.
- Atencion al cliente multimodal: puede gestionar conversaciones multi-turno con imagenes adjuntas (capturas de pantalla, fotos de productos) gracias al codificador de percepcion y a la ventana de 1M+ tokens.
- Analisis de documentacion tecnica y videos: la entrada nativa de imagen y video permite resumir tutoriales, extraer informacion de diagramas o revisar grabaciones de pantalla en flujos de soporte interno.
- Despliegue en estaciones de trabajo con GPU de consumo: los builds Q4_K_M (16,9 GB) o IQ4_XS (15,2 GB) caben en GPUs de 24 GB como la RTX 4090, con una degradacion KL media de 0,0176 y 0,0280 respectivamente frente a BF16.
- Entornos con memoria muy limitada: los builds IQ2_XXS (7,95 GB) e IQ2_XS (8,71 GB) permiten ejecutar el modelo en equipos con 8-12 GB de VRAM o RAM, con top-1 de 78,25% y 80,78% respectivamente.
- Procesamiento por lotes en servidor con llama.cpp: el formato GGUF y la compatibilidad con endpoints permiten servir el modelo con llama-server y el proyector mmproj para cargas multimodales.

## Benchmarks y rendimiento

La model card de la cuantizacion publica metricas de divergencia KL media y acuerdo top-1 frente a BF16 (medidas con llama-perplexity sobre WikiText-2, chat y texto retenido, 512 tokens por chunk):

| Build | Pesos (GB) | KL media | KL Wiki | KL chat | KL retenido | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| IQ2_XXS | 7,955 | 0,376293 | 0,290041 | 0,511061 | 0,327777 | 78,25% |
| IQ2_XS | 8,714 | 0,292331 | 0,215417 | 0,410171 | 0,251404 | 80,78% |
| IQ2_S | 9,131 | 0,263456 | 0,187672 | 0,388408 | 0,214289 | 82,01% |
| IQ2_M | 9,845 | 0,209236 | 0,146710 | 0,308409 | 0,172590 | 83,60% |
| Q2_K | 10,687 | 0,149334 | 0,114182 | 0,203844 | 0,129975 | 85,69% |
| IQ3_XXS | 11,142 | 0,127780 | 0,090521 | 0,179970 | 0,112849 | 86,99% |
| IQ3_S | 12,512 | 0,072925 | 0,050682 | 0,106487 | 0,061605 | 90,67% |
| Q3_K_M | 13,680 | 0,048934 | 0,033234 | 0,075085 | 0,038483 | 91,99% |
| IQ4_XS | 15,218 | 0,028041 | 0,017631 | 0,044786 | 0,021706 | 94,15% |
| Q4_K_S | 15,686 | 0,024529 | 0,015673 | 0,038081 | 0,019834 | 94,52% |
| Q4_K_M | 16,935 | 0,017570 | 0,010941 | 0,027714 | 0,014056 | 95,33% |
| Q5_K_M | 19,194 | 0,009057 | 0,005371 | 0,015405 | 0,006396 | 96,76% |
| Q6_K | 22,864 | 0,003972 | 0,001897 | 0,007759 | 0,002261 | 97,99% |
| Q8_0 | 29,613 | 0,002327 | 0,000892 | 0,005161 | 0,000927 | 98,68% |

Los 9 builds por debajo de 4,5 bpw superaron la prueba de usabilidad de 7 prompts (7/7). El repositorio incluye ademas una comparativa completa frente a 39 builds GGUF de la comunidad y QAD sobre la misma base (BENCHMARKS.md y accuracy-by-size.csv).

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) para el modelo base Muse Glimmer 1.5 30B.

## Requisitos de hardware

- VRAM estimada para inferencia segun build: desde ~8 GB (IQ2_XXS) hasta ~30 GB (Q8_0); Q4_K_M requiere ~17 GB de pesos mas overhead de contexto KV.
- Proyector de vision: 2,055 GB adicionales (mmproj-Muse-Glimmer-1.5-30B-Q8_0.gguf) si se usa entrada multimodal.
- GPU de consumo: los builds Q4_K_M e IQ4_XS caben en GPUs de 24 GB (RTX 4090, RTX 3090); IQ3_S y Q3_K_M caben en GPUs de 12-16 GB; los builds IQ2 permiten ejecucion en GPUs de 8-12 GB.
- GPU de datacenter: A100 40/80 GB, H100 o similares permiten cargar Q6_K, Q8_0 o el checkpoint BF16 completo (el repo GGUF ocupa 205,2 GB en total, pero cada build es un archivo independiente).
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), con soporte de -ngl 99, flash attention (-fa on) y --jinja; compatible con endpoints. El modelo base requiere una guia de inicio temporal hasta que llegue soporte nativo a los motores upstream.
- Latencia y throughput: no disponible en la informacion proporcionada; se menciona decodificacion especulativa como acelerador en hardware de consumo compatible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B (esta ficha, GGUF) | ~29,6B | 1M+ tokens | Si (imagen y video) | Apache 2.0 | GGUF en Hugging Face |
| Muse Glimmer 1.0 | ~30B (misma arquitectura) | no disponible | no disponible | Apache 2.0 (segun coleccion) | Checkpoint base en Hugging Face |
| Otros modelos de ~30B | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible solo permite comparar con Muse Glimmer 1.0, del que se indica que 1.5 mejora capacidades agenticas y de codigo, eficiencia de razonamiento, manejo de contexto largo e inferencia local sin aumentar el tamano. No hay datos suficientes para comparar con modelos de terceros.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta en la model card; como modelo generativo de ~30B, debe validarse en tareas criticas.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento en castellano ni en otros idiomas.
- Contexto: aunque se anuncia 1M+ tokens, la degradacion en contextos muy largos no esta cuantificada en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben revisarse las condiciones del checkpoint base de Meta Superintelligence Labs y las dependencias del codificador de percepcion.
- Los builds por debajo de 4,5 bpw (IQ2, Q2_K, IQ3_XXS) tienen degradacion KL notable (hasta 0,376 en IQ2_XXS) y solo se validaron con una prueba de usabilidad de 7 prompts; no se recomiendan para tareas sensibles a la precision.
- El soporte nativo de Muse Glimmer 1.5 en motores upstream es temporalmente limitado; la model card remite a una guia de inicio temporal.
- El repositorio ocupa 205,2 GB en total; descargar todos los builds no es necesario, pero conviene seleccionar un unico archivo.
- La cuantizacion GGUF es una conversion de terceros (Xylolabs); la calidad final depende de la implementacion de llama.cpp y del build elegido.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/muse-glimmer-1.5-30b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper referenciado (arXiv 2504.13181): https://arxiv.org/abs/2504.13181
- Paper referenciado (arXiv 2609.19969): https://arxiv.org/abs/2609.19969
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
