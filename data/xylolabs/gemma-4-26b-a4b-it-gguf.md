# Xylolabs/gemma-4-26B-A4B-it-GGUF

## Resumen

Gemma 4 26B-A4B-it es un modelo de lenguaje multimodal desarrollado por Google DeepMind, publicado en abierto bajo licencia Apache 2.0. Este repositorio concreto, mantenido por Xylolabs, contiene una recuantización en formato GGUF del modelo original, optimizada para su ejecución con llama.cpp. El modelo base combina una arquitectura Mixture of Experts (MoE) con aproximadamente 25.230 millones de parámetros totales y una ventana de contexto de hasta 256.000 tokens, lo que lo sitúa en la categoria de modelos capaces de procesar documentos extensos y conversaciones de multiples turnos.

La version -it (instruction-tuned) esta ajustada para seguir instrucciones y mantener conversaciones, e incorpora capacidades multimodales de entrada de texto e imagen en el modelo original. Sin embargo, esta recuantizacion GGUF omite explicitamente la torre de vision, por lo que solo conserva el procesamiento de texto. Esto la convierte en una opcion practica para despliegues en hardware de consumo y estaciones de trabajo donde el objetivo es la generacion de texto pura con un modelo de calidad alta y contexto largo.

La relevancia de esta ficha radica en que ofrece pesos cuantizados con una matriz de importancia (imatrix) y una tabla de fidelidad detallada frente al modelo BF16 original, cubriendo desde Q8_0 hasta Q2_K. Esto permite elegir el compromiso entre tamano, calidad y requisitos de memoria con datos concretos de divergencia KL y acuerdo top-1, algo poco habitual en recuantizaciones de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer, multimodal en el modelo base (vision omitida en esta recuantizacion) |
| Parametros totales | 25.233.142.046 (aproximadamente 25,2 mil millones) |
| Parametros activos | 4B (indicado por el sufijo A4B del nombre; no se detalla el reparto exacto por experto) |
| Longitud de contexto | Hasta 256K tokens en el modelo base; el autor recomienda 32K en los ejemplos de despliegue |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K (con imatrix) |
| Idiomas soportados | Mas de 140 idiomas segun la model card del modelo base |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors/BF16 |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Mixture of Experts con aproximadamente 25.230 millones de parametros totales y alrededor de 4.000 millones de parametros activos por token, segun la convencion de nombres A4B. La familia Gemma 4 es multimodal: acepta entrada de texto e imagen (y audio en las variantes E2B, E4B y 12B) y genera salida de texto. Esta recuantizacion GGUF elimina la torre de vision, de modo que el artefacto resultante es exclusivamente de texto.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de RLHF, DPO u otras tecnicas de alineacion en el modelo base. La model card del recuantizador se centra en el proceso de cuantizacion: emplea una matriz de importancia (imatrix) generada para mejorar la fidelidad de las cuantizaciones de baja precision, y publica metricas de divergencia KL y acuerdo top-1 frente al modelo BF16 en varios conjuntos de evaluacion (chat-template, WikiText-2, raw chat y held-out). El proceso requiere llama.cpp en el commit `caea914e9d05153aa32b96a846dca543e7cb16be` o posterior.

## Capacidades

- Generacion de texto conversacional e instruccional en mas de 140 idiomas.
- Razonamiento multi-paso y respuesta a instrucciones complejas (variante instruction-tuned).
- Procesamiento de contexto largo, hasta 256K tokens en el modelo base.
- Capacidades de codigo y matematicas propias de la familia Gemma 4 (no cuantificadas de forma especifica en la informacion disponible).
- Entrada de imagen en el modelo base; omitida en esta recuantizacion GGUF.
- Soporte de plantilla de chat mediante `--jinja` en llama.cpp.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Tool calling y function calling: no confirmado de forma explicita en la informacion proporcionada.

## Casos de uso

- Asistencia conversacional de contexto largo: el modelo puede mantener dialogos multi-turno con historiales extensos gracias a su ventana de hasta 256K tokens, adecuado para soporte tecnico o tutoria.
- Analisis de documentos extensos: resumen y extraccion de informacion de contratos, informes o articulos largos en una sola pasada, aprovechando el contexto amplio.
- Generacion de codigo en local: con la cuantizacion Q4_K_M (17,7 GB) puede ejecutarse en una RTX 4090 o 3090 de 24 GB, integrable en flujos de desarrollo sin conexion.
- Procesamiento multilingue: traduccion y generacion en mas de 140 idiomas, util para productos con audiencias internacionales.
- Despliegue en estaciones de trabajo y Mac: las variantes Q8_0 caben en Mac Studio con memoria unificada de 128 GB o superior, permitiendo inferencia local de alta fidelidad.
- Prototipado e investigacion: la tabla de fidelidad por cuantizacion permite estudiar el impacto de la precision en la calidad, util para experimentos de compresion.
- Servicio de inferencia autoalojado: con llama-server y `--jinja` se puede exponer una API compatible para aplicaciones internas.

## Benchmarks y rendimiento

La model card del recuantizador publica metricas de fidelidad frente al modelo BF16 (no benchmarks de capacidad como MMLU o HumanEval):

| Cuantizacion | Tamano | KL chat-template | Top-1 chat | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 26,86 GB | 0,007752 | 96,991% | 0,734945 | 74,824% | 0,959860 | 72,059% |
| Q6_K | 23,17 GB | 0,008201 | 97,065% | 0,761321 | 74,304% | 1,044788 | 70,902% |
| Q5_K_M | 19,88 GB | 0,012776 | 96,673% | 0,894163 | 72,637% | 1,189361 | 68,922% |
| Q4_K_M | 17,73 GB | 0,020625 | 95,572% | 0,995949 | 70,216% | 1,197674 | 67,745% |
| Q4_K_S | 16,44 GB | 0,021641 | 95,377% | 1,025057 | 70,010% | 1,276607 | 67,078% |
| IQ4_XS | 14,97 GB | 0,030095 | 94,154% | 1,213326 | 67,284% | 1,475098 | 63,824% |
| Q3_K_M | 14,39 GB | 0,061478 | 92,490% | 1,425497 | 63,765% | 1,786277 | 60,373% |
| Q2_K | 11,87 GB | 0,169775 | 86,840% | 2,265193 | 53,529% | 2,955757 | 48,333% |

Todas las cuantizaciones superan la comprobacion de respuesta (7/7). No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde 11,9 GB (Q2_K) hasta 26,9 GB (Q8_0) solo para pesos; anadir memoria para el contexto KV.
- RTX 4090 / RTX 3090 (24 GB): Q4_K_M (17,7 GB) con contexto de 32K.
- RTX 5090 (32 GB): Q6_K (23,2 GB) con contexto de 32K.
- RTX 6000 Ada o 2 x 24 GB (48 GB): Q8_0 (26,9 GB) con contexto de 32K.
- H100 (80 GB), H200 (141 GB), B200 (192 GB), B300 (288 GB): Q8_0 con contexto de 32K.
- RTX PRO 6000 Blackwell (96 GB), DGX Spark (128 GB unificada), Mac Studio M5 Max (128 GB), Mac Studio M5 Ultra (256/512 GB): Q8_0.
- Despliegue: llama.cpp (llama-server) en el commit indicado o posterior; compatible con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables (por ejemplo, otras variantes de Gemma 4, modelos MoE de tamano similar o recuantizaciones alternativas) mas alla de las referencias a "rivals" en el archivo BENCHMARKS.md no incluido. Por tanto, la comparativa cuantitativa se considera no disponible. Como referencia cualitativa, el modelo base Gemma 4 26B-A4B-it compite en la categoria de MoE de ~25B totales y ~4B activos con contexto de 256K y licencia Apache 2.0.

## Limitaciones y advertencias

- Esta recuantizacion omite la torre de vision: no procesa imagenes aunque el modelo base sea multimodal.
- Las cuantizaciones bajas (Q3_K_M y Q2_K) muestran degradacion notable: KL de 0,06 y 0,17 en chat-template y top-1 de 92,5% y 86,8%, respectivamente.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Sesgos conocidos del modelo base: no detallados en la informacion disponible.
- Idiomas: se declaran mas de 140, pero no se especifica la calidad relativa por idioma.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo NOTICE y la licencia del modelo base.
- Requiere una version concreta de llama.cpp (`caea914e9d05153aa32b96a846dca543e7cb16be` o posterior); versiones anteriores pueden no cargar correctamente.
- El contexto practico recomendado en los ejemplos es de 32K, inferior al maximo de 256K del modelo base, por limitaciones de memoria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Model card del modelo base (commit referenciado): https://huggingface.co/google/gemma-4-26B-A4B-it/blob/4d7ae4984b7db7de8f8457170b3f1a419ee76d52/README.md
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
