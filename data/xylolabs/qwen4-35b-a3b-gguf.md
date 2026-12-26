# Xylolabs/Qwen4-35B-A3B-GGUF

## Resumen
Xylolabs/Qwen4-35B-A3B-GGUF es la publicacion de cuantizaciones GGUF del modelo Qwen4-35B-A3B, desarrollado originalmente por Qwen, para su ejecucion en llama.cpp. El modelo base emplea una arquitectura MoE dispersa con 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token (denotado A3B), disenada para inferencia eficiente en entornos locales y autoalojados. Este repositorio cuantiza el modelo con 20.480.458.752 parametros de pesos completos segun metadatos del Hub y un tamano de repo de 820,4 GB, con un pipeline image-text-to-text que indica capacidades multimodales.

La relevancia de esta entrega radica en que ofrece 23 variantes GGUF (desde Q8_0 hasta IQ1_S) con metricas de fidelidad frente a BF16 medidas en H200 en WikiText-2, chat y texto reservado. Incluye ademas una cabeza MTP (multi-token prediction) nativa embebida en `blk.40.*` en todos los GGUF principales, lo que habilita decodificacion especulativa con flags `--spec-type draft-mtp` y `--spec-draft-n-max 3`. Esta es una de las razones por las que el repositorio acumula 268.322 descargas.

El modelo base Qwen4 introduce una arquitectura hibrida de atencion lineal y atencion dispersa con ventana de contexto nativa de 1.000.000 de tokens, reduciendo drásticamente la huella de cache y mejorando la eficiencia en secuencias largas. Los archivos estan publicados bajo licencia Apache-2.0 y requieren llama.cpp b12969 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida de atencion lineal y atencion dispersa, con arquitectura MoE (indicada por el sufijo A3B) |
| Parametros totales | 35 mil millones (modelo base; 20.480.458.752 segun metadatos de pesos completos del Hub) |
| Parametros activos | Aproximadamente 3 mil millones por token (segun denominacion A3B) |
| Longitud de contexto | 1.000.000 tokens nativos (modelo base Qwen4) |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S; sidecars PLE en IQ4_NL y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp); el modelo base esta en formato Hugging Face Transformers |

## Arquitectura y entrenamiento
Qwen4 es una arquitectura hibrida que combina atencion lineal con atencion dispersa, orientada a reducir la huella de memoria de la cache KV y acelerar la inferencia en secuencias largas, lo que permite una ventana nativa de 1.000.000 de tokens. Ademas integra n-gram embeddings para mejorar la calidad del modelo sin incrementar el coste de computo ni la memoria del acelerador. Se trata de una arquitectura MoE, como indica la denominacion A3B, en la que solo una fraccion pequena de los parametros se activa por token.

La distribucion cuantizada anade una cabeza MTP (multi-token prediction) nativa embebida en el bloque `blk.40.*` de todos los GGUF principales, actualizada el 2026-12-20 a partir del commit `e45bb9529f` del modelo base. Las cuantizaciones emplean cuantizacion basada en GPTQ/BFP segun la documentacion de Tensix de Xylolabs. La informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) no esta disponible en la documentacion proporcionada. El repositorio detalla el procedimiento de cuantizacion y la fidelidad medida frente a BF16 en H200, con KL divergence y top-1 en WikiText-2, chat y texto reservado.

## Capacidades
- Generacion de texto y razonamiento multimodal: el pipeline es image-text-to-text, por lo que procesa imagenes junto con texto.
- Razonamiento de largo horizonte y flujos agenticos: segun la documentacion del modelo base, Qwen4 esta optimizado para aplicaciones agenticas de largo horizonte con eficiencia de coste.
- Soporte de tool calling y function calling: la documentacion de Qwen Cloud menciona herramientas integradas oficiales, y el uso con llama.cpp mediante `--jinja` sugiere plantillas de chat compatibles.
- Contexto extenso: 1.000.000 de tokens nativos, adecuado para documentos largos y conversaciones multidocumento.
- Decodificacion especulativa nativa mediante la cabeza MTP embebida, que acelera la generacion con `--spec-type draft-mtp`.
- Multilinguismo: no disponible en la informacion proporcionada.
- Cuantizaciones desde casi calidad BF16 (Q8_0) hasta pesos extremadamente reducidos (IQ1_S) para distintos presupuestos de memoria.

## Casos de uso
- Despliegue local en equipos con GPU unica: las cuantizaciones Q4_K_M (35,76 GB) o IQ4_XS (32,54 GB) permiten ejecutar un modelo de 35 mil millones de parametros con calidad cercana a BF16 (91,85% y 91,17% de top-1 respectivamente) en GPU de 40-48 GB o en configuraciones con descarga parcial a RAM.
- Atencion al cliente automatizada: la ventana de 1.000.000 de tokens permite gestionar conversaciones multi-turno e hilos muy largos sin truncamiento; la arquitectura hibrida mantiene reducida la cache KV en secuencias extensas.
- Analisis de documentos extensos y multimodal: con el pipeline image-text-to-text, el modelo puede recibir imagenes y texto para tareas de extraccion, resumen o respuesta sobre documentos escaneados.
- Agentes de codigo y automatizacion: el soporte de tool calling y el contexto largo permiten agentes multi-paso que consultan herramientas, editan archivos y mantienen estado durante tareas prolongadas.
- Servidor de inferencia con llama.cpp: mediante `llama-server -m Qwen4-35B-A3B-Q4_K_M.gguf -ngl 99 --spec-type draft-mtp --spec-draft-n-max 3` se obtiene un endpoint local con decodificacion especulativa para reducir latencia.
- Prototipado e investigacion en entornos con VRAM limitada: las cuantizaciones IQ3_S, IQ2_M o inferiores (30,36 GB a 21,86 GB) permiten experimentar con el modelo en GPUs de 24-32 GB aceptando penalizacion de calidad (top-1 del 89,48% en IQ3_S hasta 77,12% en IQ1_S).
- Evaluacion comparativa de cuantizaciones: los ficheros CSV y grafos incluidos (KL divergence, top-1, accuracy-by-size.csv) sirven para seleccionar la cuantizacion optima segun el presupuesto de memoria y tolerancia a perdida de calidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card publica metricas de fidelidad de cuantizacion frente a BF16 medidas en NVIDIA H200 con llama.cpp (`-ngl 99`) sobre WikiText-2, chat y texto reservado:

| Cuantizacion | Tamano | Wiki KL | Chat KL | Held KL | top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 (2 partes) | 60,82 GB | 0,028744 | 0,013705 | 0,030294 | 94,05% |
| Q6_K (2 partes) | 52,68 GB | 0,031585 | 0,013721 | 0,032931 | 93,73% |
| Q5_K_M | 42,96 GB | 0,034533 | 0,018050 | 0,039316 | 93,39% |
| Q4_K_M | 35,76 GB | 0,045978 | 0,024647 | 0,058253 | 91,85% |
| Q4_K_S | 34,59 GB | 0,051783 | 0,025724 | 0,063460 | 91,49% |
| IQ4_NL | 33,55 GB | 0,053540 | 0,027098 | 0,066892 | 91,07% |
| IQ4_XS | 32,54 GB | 0,060692 | 0,032506 | 0,075309 | 91,17% |
| Q3_K_M | 31,44 GB | 0,068516 | 0,033526 | 0,082097 | 90,22% |
| IQ3_S | 30,36 GB | 0,080187 | 0,038845 | 0,097043 | 89,48% |
| IQ3_XXS | 29,28 GB | 0,094902 | 0,041497 | 0,111441 | 89,01% |
| Q2_K | 28,24 GB | 0,117958 | 0,053734 | 0,139842 | 87,29% |
| IQ2_M | 27,17 GB | 0,134092 | 0,064952 | 0,161943 | 86,28% |
| IQ2_S | 26,10 GB | 0,160142 | 0,076956 | 0,186577 | 85,14% |
| IQ2_XS | 25,04 GB | 0,198857 | 0,092359 | 0,219902 | 83,70% |
| IQ2_XXS | 23,99 GB | 0,244090 | 0,117616 | 0,279945 | 81,63% |
| IQ1_M | 22,91 GB | 0,298541 | 0,151069 | 0,350763 | 79,54% |
| IQ1_S | 21,86 GB | 0,372381 | 0,189064 | 0,413606 | 77,12% |

Las cuantizaciones por debajo de 4,5 bits por peso (marcadas con asterisco en la model card) presentan una degradacion notable: el top-1 cae por debajo del 90% y el KL divergence sobre WikiText-2 supera 0,06. El top-1 se mide sobre texto reservado.

## Requisitos de hardware
- VRAM estimada para inferencia (solo pesos): desde 21,86 GB (IQ1_S) hasta 60,82 GB (Q8_0 en dos partes). Las cuantizaciones intermedias mas comunes son Q4_K_M (35,76 GB), IQ4_XS (32,54 GB) y Q5_K_M (42,96 GB). La cache KV adicional depende de la longitud de contexto efectiva, aunque la arquitectura hibrida reduce su huella.
- GPU recomendadas: NVIDIA H200 para la medicion de referencia; GPUs con 48-80 GB (A100 80GB, H100) para cuantizaciones Q6_K/Q8_0; GPUs de 40-48 GB (A6000, L40S) para Q4_K_M/IQ4_XS; GPUs de 24-32 GB (RTX 4090, A5000) solo con cuantizaciones IQ3_S o inferiores o con descarga parcial a RAM.
- Cabe en consumer GPU: si, con caveats. En RTX 4090 (24 GB) solo caben IQ2/IQ1 (21,86-23,99 GB), con degradacion significativa (top-1 77-81%). Para calidad aceptable se necesita al menos IQ3 (30-31 GB), fuera del rango de 24 GB.
- Opciones de despliegue: llama.cpp (requiere b12969 o superior), llama-server con flags `-ngl 99 --spec-type draft-mtp --spec-draft-n-max 3`; el modelo base soporta Transformers, vLLM, SGLang y TokenSpeed en su formato original. Ollama y TGI no aparecen mencionados en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion especulativa MTP nativa esta pensada para reducir latencia con `--spec-draft-n-max 3` en llama-server.

## Comparativa con modelos similares
No se dispone de datos concretos de modelos comparables en la informacion proporcionada; las referencias del modelo base (Qwen4-Max, Qwen3.8-Flash-Next) aparecen mencionadas en la documentacion pero sin especificaciones detalladas para comparar. La comparativa se limita a variantes internas del mismo modelo:

| Modelo / variante | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---:|---|---|
| Xylolabs/Qwen4-35B-A3B-GGUF | 35B totales, ~3B activos | 1.000.000 tokens | Apache-2.0 | Hugging Face, GGUF para llama.cpp |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos | 1.000.000 tokens | Apache-2.0 | Hugging Face, formato Transformers |
| Qwen4-Max | no disponible | no disponible | no disponible (API) | Qwen Cloud |
| Qwen Cloud (qwen4-35b-a3b) | 35B totales, ~3B activos | no disponible | no disponible (servicio gestionado) | API oficial |

## Limitaciones y advertencias
- Las cuantizaciones por debajo de 4,5 bits por peso presentan degradacion notable de calidad: IQ1_S cae a 77,12% de top-1 y KL sobre WikiText-2 de 0,372381, por lo que no son recomendables para aplicaciones sensibles.
- La informacion sobre idiomas soportados no esta disponible; no se puede asumir cobertura multilingue sin validacion propia.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) en la documentacion disponible; las unicas cifras oficiales son la fidelidad de cuantizacion.
- El repositorio ocupa 820,4 GB en total y contiene 23 GGUFs principales mas sidecars PLE; requiere planificar el espacio en disco y la descarga, pudiendo seleccionar un unico fichero.
- La ejecucion requiere llama.cpp b12969 o superior; versiones anteriores pueden no soportar la cabeza MTP embebida o el formato actualizado.
- Los archivos Q8_0 y Q6_K estan partidos en dos partes, lo que anade pasos al despliegue.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la documentacion proporcionada; se aplican las advertencias estandar de modelos de lenguaje.
- Licencia Apache-2.0: permite uso comercial y modificaciones con atribucion; no se detallan restricciones adicionales en la informacion proporcionada.
- La cabeza MTP y la decodificacion especulativa son dependientes del backend llama.cpp; en otros backends el comportamiento puede diferir.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen4-35b-a3b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Tensix/BFP-GPTQ de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Ficha del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
