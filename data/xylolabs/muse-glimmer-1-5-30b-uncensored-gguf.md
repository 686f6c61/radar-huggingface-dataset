# Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-GGUF

## Resumen
Muse-Glimmer-1.5-30B-Uncensored-GGUF es una compilacion de pesos cuantizados en formato GGUF del modelo multimodal Muse Glimmer 1.5 de 30B de Meta Superintelligence Labs, publicada por el usuario Xylolabs (los pesos BF16 sin censura proceden de hletrd). El modelo original combina un transformer causal denso con un codificador de percepcion para entrada de imagen y video, y esta optimizado para flujos agente y generacion de codigo en despliegue local. Esta variante concreta elimina los rechazos del modelo de lenguaje mediante una proyeccion sin entrenamiento (abliteration), manteniendo el encoder de vision sin cambios.

La relevancia de esta ficha es doble: por un lado, da acceso a un modelo de 30B con ventana de contexto declarada de 1M+ tokens en pesos cuantizados que caben en GPU de consumo; por otro, documenta que la licencia Apache 2.0 se hereda del modelo base, con una politica de uso adicional incluida en el repositorio. El repositorio acumula 53.274 descargas y un like, con actualizacion el 28 de diciembre de 2026.

No se dispone de informacion sobre numero de parametros activos (el modelo no es MoE), ni sobre la composicion del dataset de entrenamiento o tecnicas de alineacion. Los pesos completos declarados en el Hub son 27.854.794.240, mientras que la model card del autor original indica alrededor de 29,6B incluyendo el encoder de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con encoder de percepcion (atencion local/global) |
| Parametros totales | 27,85B segun metadatos del Hub; ~29,6B segun la model card del modelo base (incluye encoder de vision) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 1M+ tokens declarados en el modelo base; en los builds GGUF se ofrecen configuraciones de 32K, 64K y 256K segun memoria |
| Tipos de cuantizacion | IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, IQ4_XS, Q3_K_M, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (imatrix); el proyector de vision en Q8_0 (2,052 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (con USAGE_POLICY.md y NOTICE del repositorio; copyright 2026 Jiyong Youn) |
| Formato de pesos | GGUF (para llama.cpp); existe tambien version BF16 sin censura |

## Arquitectura y entrenamiento
El modelo base es un transformer causal denso con un encoder de percepcion dedicado. Segun la model card original, tiene 52 capas, dimension oculta de 6656, atencion con patron [Local, Local, Local, Global] repetido, ventana deslizante de 2048 tokens, gated attention y 32 cabezas Q frente a 2 cabezas KV (ratio GQA 16:1) con dimension de cabeza 128. La variante Muse Glimmer 1.5 incorpora entrenamiento con contexto extendido para soportar mas de 1M de tokens y, segun el autor, distillation con quantization awareness y decodificacion especulativa para acelerar la inferencia local.

No se han publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO. La variante Uncensored se obtiene mediante una proyeccion sin entrenamiento que elimina los rechazos del modelo de lenguaje; el encoder de vision no se modifica. El repositorio publica una tabla de calidad de las cuantizaciones medida con KL media y top-1 frente al BF16 sin censura, desde IQ2_XS (8,714 GB, KL 0,389896, top-1 76,28%) hasta Q8_0 (29,613 GB, KL 0,001174, top-1 98,78%). Tambien incluye un drafter de decodificacion especulativa DFlash-2 de Meta en Q4_K_M (1,697 GB).

## Capacidades
- Generacion de texto, razonamiento y codigo con soporte nivel multimodal de imagen y video.
- Entradas de imagen y video mediante pipeline image-text-to-text y encoder de percepcion nativo.
- Tool calling y uso de herramientas con secuencias de llamadas mas concisas, segun el autor.
- Flujos agente multi-paso y tareas de codigo extendidas gracias al contexto de 1M+ tokens del modelo base.
- Modo de razonamiento configurable: la model card del autor indica los benchmarks con thinking off; no se detalla la etiqueta de razonamiento.
- Despliegue via llama.cpp con --jinja, endpoints compatibles y decodificacion especulativa DFlash-2.

## Casos de uso
- Asistente de codigo local en estaciones de trabajo: con Q4_K_M (16,9 GB) o Q5_K_M (19,8 GB) cabe en GPU de 24 GB y gestiona tareas de refactorizacion y generacion de tests con contextos de 32K tokens, lo que cubre repositorios medianos sin salir del equipo.
- Agente autonomo con herramientas: el modelo base esta optimizado para llamadas a herramientas y multi-step reasoning, por lo que se puede integrar en bucles de ejecucion con function calling sobre APIs internas.
- Analisis de documentos con imagenes: usando el proyector de vision Q8_0 se pueden extraer datos de capturas, graficos o videos, util en auditoria y extraccion estructurada.
- Flujos de codigo de larga duracion: con 256K de contexto en Q6_K (22,9 GB en 32 GB de VRAM) o Q8_0 (29,6 GB en 48 GB o mas) se pueden mantener sesiones de agentes sobre repositorios completos y archivos de log.
- Atencion al cliente tecnica: conversaciones multi-turno con contexto largo e historial de tickets, desplegable con llama-server en un servidor con 32 GB o 48 GB de VRAM.
- Investigacion sobre alineacion y seguridad: la variante sin censura se puede usar para estudiar el comportamiento de modelos abliterados y comparar tasas de rechazo frente al original, dado que el repositorio publica BENCHMARKS.md con tasas de rechazo.
- Despliegue en memoria limitada: los builds IQ3_XXS (11,1 GB) y superiores permiten ejecutar el modelo en equipos de 16 GB con contexto de 64K, aunque con perdida de precision medible.

## Benchmarks y rendimiento

| Modelo | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original (BF16) | 84,72% | 94,62% | 70,99% | 85,07% | 70,61% |
| Uncensored (BF16) | 83,96% | 94,24% | 69,97% | 84,33% | 73,01% |

Datos medidos en BF16 antes de cuantizar y con thinking off, segun BENCHMARKS.md del repositorio. La degradacion por abliteracion es de 0,76 puntos en MMLU, 0,38 en GSM8K, 1,02 en ARC-Challenge y 0,74 en HellaSwag, con mejora de 2,4 puntos en IFEval.

Calidad de cuantizacion (KL media y top-1 frente al BF16 sin censura, medido sobre WikiText-2, chat y texto reservado):

| Build | Tamaño (GB) | KL media | Top-1 |
|---|---:|---:|---:|
| IQ2_XS | 8,714 | 0,389896 | 76,28% |
| IQ2_S | 9,131 | 0,311260 | 78,78% |
| IQ2_M | 9,845 | 0,228575 | 81,98% |
| IQ3_XXS | 11,142 | 0,135105 | 86,22% |
| IQ3_S | 12,524 | 0,081107 | 89,30% |
| Q3_K_M | 13,681 | 0,080435 | 89,06% |
| IQ4_XS | 15,218 | 0,030929 | 93,35% |
| Q4_K_S | 16,134 | 0,025548 | 94,07% |
| Q4_K_M | 16,935 | 0,022803 | 94,48% |
| Q5_K_M | 19,811 | 0,007340 | 96,88% |
| Q6_K | 22,867 | 0,003297 | 97,99% |
| Q8_0 | 29,613 | 0,001174 | 98,78% |

Los builds marcados en el repositorio como por debajo de 4,5 bpw estan pensados para entornos con memoria limitada. Las tasas de aceptacion de la decodificacion especulativa DFlash-2 estan en BENCHMARKS.md; no se reproducen aqui porque no aparecen en la informacion proporcionada.

## Requisitos de hardware
- 16 GB de memoria/VRAM: IQ3_XXS (11,1 GB) con contexto de 64K, segun la tabla del autor.
- 24 GB: Q5_K_M (19,8 GB) con contexto de 32K; Q4_K_M (16,9 GB) queda mas holgado en esa misma GPU.
- 32 GB: Q6_K (22,9 GB) con contexto de 256K.
- 48 GB o mas: Q8_0 (29,6 GB) con contexto de 256K.
- Proyector de vision adicional: mmproj Q8_0 de 2,052 GB.
- Drafter de decodificacion especulativa: dflash Q4_K_M de 1,697 GB, cargado con --spec-draft-model y --spec-type draft-dflash2.
- Cabe en GPU de consumo de 24 GB (RTX 3090/4090 y equivalentes) con cuantizaciones Q4_K_M o Q5_K_M; en 16 GB solo con builds IQ3 o inferiores y menor contexto.
- Despliegue mediante llama.cpp (llama-server/llama-cli), con -hf para descarga directa, -ngl 99, -fa on y --jinja; el repo esta marcado como endpoints_compatible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Aspecto | Muse-Glimmer-1.5-30B-Uncensored-GGUF | Muse-Glimmer-1.5-30B (original) | Muse-Glimmer-1.5-30B-Uncensored BF16 (hletrd) |
|---|---|---|---|
| Parametros | ~27,85B (Hub) / ~29,6B (card) | ~29,6B | ~29,6B |
| Contexto | 1M+ declarado; 32K-256K en builds GGUF | 1M+ | 1M+ |
| Formato | GGUF cuantizado | BF16 | BF16 |
| Censura | Eliminada por proyeccion sin entrenamiento | Original | Eliminada por proyeccion sin entrenamiento |
| Vision | Encoder original sin cambios (mmproj Q8_0) | Encoder nativo | Encoder nativo |
| Licencia | Apache-2.0 + USAGE_POLICY.md | Apache-2.0 | Apache-2.0 |
| Despliegue local | llama.cpp en GPU de 16-48 GB | Requiere BF16 completo | Requiere BF16 completo |
| Disponibilidad | Repo con 53.274 descargas | Publicado por Meta Superintelligence Labs | Repo de hletrd |

No se dispone de benchmarks de modelos comparables externos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- La abliteracion reduce la calidad: el propio autor documenta caidas de 0,76 a 1,02 puntos en MMLU, GSM8K, ARC-Challenge y HellaSwag frente al modelo original.
- Riesgo de alucinacion no cuantificado en la informacion disponible, pero es relevante al usar un modelo sin censura en produccion.
- La licencia es Apache-2.0, pero el repositorio incluye USAGE_POLICY.md y NOTICE que deben revisarse antes del uso comercial; el copyright de la variante es de 2026 Jiyong Youn.
- Idiomas soportados no disponibles: no se puede garantizar calidad fuera de los idiomas vistos durante el entrenamiento del modelo base.
- En los builds cuantizados por debajo de 4,5 bpw (IQ2/IQ3) la perdida de calidad es significativa: top-1 entre 76,28% y 89,30%.
- Con decodificacion especulativa, la salida greedy puede diferir de la decodificacion plana porque los logits del modelo objetivo cambian segun el tamaño del batch.
- La model card del autor indica que la integracion nativa de Muse Glimmer 1.5 aun no esta disponible en los motores upstream; se depende de la guia GETTING_STARTED.md.
- El changelog del 28-12-2026 retira las puntuaciones KL del BF16 sin censura frente al original porque se midieron sobre textos de prueba incorrectos; cualquier cifra previa de comparacion no es fiable.
- Los metadatos del Hub (27,85B) y la model card (~29,6B con encoder) no coinciden, lo que conviene tener en cuenta al dimensionar memoria.
- Al tratarse de un modelo sin censura, no es adecuado para aplicaciones con requisitos de moderacion estrictos sin capas adicionales de control.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guia de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Pesos BF16 sin censura: https://huggingface.co/hletrd/Muse-Glimmer-1.5-30B-Uncensored
- Repo GGUF de referencia: https://huggingface.co/hletrd/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Drafter DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Articulos referenciados en los tags: arxiv:2504.13181 y arxiv:2609.19969
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
