# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-GGUF es la coleccion de cuantizaciones GGUF calibradas que Xylolabs publica sobre el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano Preview), un modelo de lenguaje de tipo mixture-of-experts (MoE) con 95.192.439.439 parametros totales y unos 6.700 millones de parametros activos. El modelo base fue preentrenado conjuntamente por Mistral AI y NVIDIA dentro de la Nemotron Coalition y esta pensado para cargas de produccion con huella de GPU reducida, con una ventana de contexto de 1M tokens y entrada multimodal de texto e imagen.

El repositorio de Xylolabs resuelve el problema practico de desplegar un MoE de 95B en hardware asequible: ofrece variantes desde MXFP4_MOE (53,35 GB, 4,48 bpw) hasta IQ1_S (21,53 GB, 1,81 bpw), calibradas con imatrix y evaluadas frente a la referencia nativa. Los expertos enrutados se cuantizan de forma agresiva, mientras que el router, el indexador de atencion dispersa, los pesos de hiperconexion y las proyecciones no enrutadas se mantienen en F32/BF16 o Q5_K, lo que preserva la fidelidad de la ruta de enrutamiento.

Es relevante ahora porque permite ejecutar un modelo de clase fronteriza con ~6,7B activos en una unica GPU o incluso en configuraciones con cuantizacion extrema, con soporte directo en llama.cpp (b13439 o superior), plantilla de chat separada en chat_template.jinja y control de esfuerzo de razonamiento por peticion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) con atencion dispersa, expertos enrutados e hiperconexiones |
| Parametros totales | 95.192.439.439 (95,2B) |
| Parametros activos | 6,7B |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | MXFP4_MOE, Q3_K_XL, IQ3_XXS, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | no disponible en los metadatos del Hub; la model card del base indica aproximadamente 50 idiomas |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta license: other) |
| Formato de pesos | GGUF (llama.cpp), shardings de 1 o 2 ficheros segun variante |

Datos adicionales: repositorio de 266,6 GB, tokenizer n4-v6 con vocabulario de ~262k, 41.933 descargas, 2 likes, creado el 18 de diciembre de 2026 y actualizado el 24 de diciembre de 2026.

## Arquitectura y entrenamiento

El modelo base es un MoE de 95,2B parametros totales con 6,7B activos por token, de modo que el coste de inferencia equivale al de un modelo denso de ~7B mientras la capacidad representacional se acerca a una red de 95B. Emplea atencion dispersa con un indexador dedicado y mecanismos de hiperconexion entre bloques. La model card del base describe el preentrenamiento conjunto con NVIDIA en el marco de la Nemotron Coalition y una ventana de contexto de 1M tokens; no se detallan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni la existencia de fases de RLHF o DPO.

La cuantizacion de Xylolabs es selectiva por tipo de tensor: los expertos enrutados pueden bajar hasta MXFP4 nativo o hasta IQ1_S calibrado con imatrix, mientras que el router, el indexador de atencion dispersa y las pesos de hiperconexion permanecen en F32/BF16, y las proyecciones no enrutadas se conservan entre BF16 y Q5_K. La evaluacion se hace con llama-perplexity sobre 160x512 tokens en WikiText-2, Mistral v15 chat y texto retenido, midiendo KL media y top-1 frente a la referencia nativa MXFP4 + BF16.

Tabla de fidelidad de cuantizaciones publicada por el autor:

| Cuantizacion | Tamano | bpw | KL media | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|
| MXFP4_MOE | 53,35 GB | 4,48 | 0,00243 | 98,04% | 7/7 |
| Q3_K_XL | 44,20 GB | 3,71 | 0,03340 | 92,75% | 7/7 |
| IQ3_XXS | 40,60 GB | 3,41 | 0,09464 | 87,91% | 7/7 |
| IQ2_XS | 32,44 GB | 2,73 | 0,34821 | 76,97% | 7/7 |
| IQ2_XXS | 28,21 GB | 2,37 | 0,52928 | 71,63% | 7/7 |
| IQ1_M | 24,74 GB | 2,08 | 0,88776 | 63,90% | 6/7 |
| IQ1_S | 21,53 GB | 1,81 | 1,19338 | 58,37% | 6/7 |

Las variantes por debajo de 4,5 bpw se evaluaron con una prueba de respuestas greedy de 7 prompts y una suite de cordura de 5 prompts.

## Capacidades

- Generacion de texto conversacional con plantilla de chat Jinja externa (chat_template.jinja), obligatoria para que las respuestas terminen correctamente.
- Razonamiento con esfuerzo configurable por peticion: `reasoning_effort` admite los valores low, high (por defecto) y max.
- Capacidades multimodales en el modelo base: entrada de texto e imagen, salida de texto.
- Ventana de contexto de 1M tokens para documentos largos y sesiones agenticas extendidas.
- Flujos agenticos y de multiples pasos, con descomposicion explicita de tareas y definicion de herramientas.
- Generacion de codigo, resumen, traduccion y copilotos sobre el modelo base, segun el uso previsto declarado por Mistral.
- Multilingue en aproximadamente 50 idiomas segun la model card del base.
- Compatible con endpoints y con llama.cpp b13439 o superior; las cuantizaciones no incluyen la plantilla de chat en el GGUF.

## Casos de uso

- Atencion al cliente automatizada multi-turno: la ventana de 1M tokens permite conservar historiales extensos y documentos de producto sin truncar, y el MoE con 6,7B activos mantiene bajo el coste por token en volumen alto.
- Generacion y revision de codigo en produccion: con la variante Q3_K_XL o MXFP4_MOE se obtiene fidelidad alta (top-1 del 92,75% y 98,04% frente a referencia) y es viable integrarlo en pipelines de CI/CD con llama-server y plantilla Jinja.
- Analisis de documentos largos: contratos, expedientes o informes de cientos de miles de tokens entran en una sola peticion gracias al contexto de 1M, con el nivel de esfuerzo max para tareas de razonamiento complejo.
- Agentes con herramientas en varios pasos: el modelo base permite descomponer la tarea en pasos explicitos y definir las herramientas invocables; el esfuerzo de razonamiento se ajusta por peticion para equilibrar latencia y precision.
- Despliegue en una sola GPU para entornos de investigacion: las variantes IQ2_XS (32,44 GB) e IQ3_XXS (40,60 GB) caben en GPUs de 48 GB o 80 GB y permiten a grupos academicos ejecutar localmente un modelo de clase fronteriza.
- Procesamiento multimodal de entrada texto-imagen: captions, extraccion de informacion de capturas o pantallas y traduccion de contenido visual cuando se usa el modelo base con su capacidad de vision.
- Traduccion y resumen multilingue: el modelo base declara soporte para alrededor de 50 idiomas y la cuantizacion Q3_K_XL conserva el 92,75% de top-1 respecto a la referencia.
- Inferencia en entornos con restricciones de memoria: con IQ1_S (21,53 GB) se puede ejecutar en una GPU de 24 GB, aceptando una perdida notable de fidelidad (top-1 del 58,37%) para prototipado o generacion asistida no critica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos numericos son la tabla de fidelidad de cuantizaciones frente a la referencia MXFP4 + BF16, con KL media y top-1 sobre `llama-perplexity` (160x512 tokens en WikiText-2, Mistral v15 chat y texto retenido), recogida en el apartado de arquitectura.

## Requisitos de hardware

- El modelo base declara ejecutarse en 1x H100 o 1x H200 en FP8.
- VRAM estimada para inferencia segun la variante GGUF: MXFP4_MOE 53,35 GB; Q3_K_XL 44,20 GB; IQ3_XXS 40,60 GB; IQ2_XS 32,44 GB; IQ2_XXS 28,21 GB; IQ1_M 24,74 GB; IQ1_S 21,53 GB. Hay que anadir el espacio de cache KV para el contexto elegido.
- Caben en GPUs profesionales de 80 GB (H100, H200, A100 80GB) las variantes de Q3_K_XL hacia arriba sin problemas, y las de IQ2_XS o inferiores en tarjetas de 48 GB.
- En GPU de consumo: IQ1_M e IQ1_S (24,74 GB y 21,53 GB) pueden entrar en tarjetas de 24 GB como la RTX 4090, con la perdida de calidad asociada (top-1 del 63,90% y 58,37%).
- Opciones de despliegue: llama.cpp b13439 o superior (`llama-server`), con las flags `--jinja --chat-template-file chat_template.jinja -ngl 99 -fit off -c 8192` segun el ejemplo oficial; tambien `hf download` para obtener las divisiones necesarias.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-GGUF (este) | 95,2B / 6,7B | 1M | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face, llama.cpp |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B / 6,7B | 1M | mistral-5-ecosystem-open-weight-license | Pesos del modelo, entrada multimodal texto e imagen |
| Otros modelos de tamano o tarea equivalente | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base y a su propia version cuantizada, porque la informacion proporcionada no incluye datos de otros modelos de la misma categoria ni sus cifras de rendimiento.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de 4,5 bpw degradan la calidad de forma notable: IQ1_M e IQ1_S pierden mas del 35% de fidelidad top-1 frente a la referencia, por lo que no son adecuadas para tareas con requisitos de precision.
- Riesgo de alucinacion inherente a los modelos generativos; la model card del base advierte de que no esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto impacto sin revision humana.
- Los ficheros GGUF no incluyen plantilla de chat: sin `--jinja` y `--chat-template-file chat_template.jinja` las respuestas no terminan.
- La licencia mistral-5-ecosystem-open-weight-license (etiquetada como `other`) impone terminos especificos; conviene revisar el fichero LICENSE.md antes de uso comercial.
- Los idiomas soportados no se listan en los metadatos del Hub; la cifra de ~50 idiomas procede de la model card del base y no de un desglose verificable.
- El contexto de 1M tokens requiere memoria KV considerable y no se han publicado mediciones de degradacion de calidad a longitudes extremas.
- El modelo se marca como Preview, susceptible de cambios o retirada.
- La evaluacion de cuantizaciones se limita a pruebas de perplexidad y prompt cortos; no sustituye evaluaciones especificas del dominio de produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Ficheros de evaluacion citados en la model card: BENCHMARKS.md y accuracy-by-size.csv (en el repositorio)
- Plantilla de chat: chat_template.jinja (en el repositorio)
- Licencia: LICENSE.md (en el repositorio)
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
