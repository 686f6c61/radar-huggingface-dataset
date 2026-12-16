# Xylolabs/ZAYA1.5-8B-Diffusion-GGUF

## Resumen

ZAYA1.5-8B-Diffusion-GGUF es la version cuantizada en formato GGUF del modelo Zyphra/ZAYA1.5-8B-Diffusion, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer de tipo Mixture of Experts (MoE) con aproximadamente 8.840 millones de parametros totales, disenado originalmente con cabeceras de difusion ("draft heads") que permiten decodificacion especulativa, aunque dichas cabeceras se omiten en esta conversion porque llama.cpp solo realiza inferencia autorregresiva.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo MoE de 8B en hardware de consumo, con cuantizaciones que van desde Q8_0 (9.527 GB) hasta Q3_K_S (4.168 GB), acompanadas de metricas de degradacion (KL divergence frente a BF16) medidas en NVIDIA H200. El repositorio ocupa 59.3 GB e incluye multiples variantes de cuantizacion, lo que permite elegir el equilibrio entre calidad y huella de memoria segun el hardware disponible.

La licencia Apache 2.0, heredada del modelo base, facilita el uso comercial y la integracion en productos, siempre que se respeten las obligaciones de atribucion y aviso de la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), con cabeceras de difusion en el modelo base (omitidas en GGUF) |
| Parametros totales | 8.840.069.624 (aproximadamente 8.84B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las pruebas de precision se realizaron con contexto 512) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S (Q2_K retenido, no publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base usa safetensors |

## Arquitectura y entrenamiento

El modelo base Zyphra/ZAYA1.5-8B-Diffusion emplea una arquitectura MoE (Mixture of Experts) con 8.840 millones de parametros totales. La variante "Diffusion" del nombre hace referencia a la incorporacion de cabeceras de difusion (draft heads) en el modelo original, que habilitan un esquema de decodificacion especulativa o generacion por difusion. Sin embargo, en esta conversion a GGUF dichas cabeceras (`draft-heads.safetensors`) se omiten porque llama.cpp no las utiliza y solo ejecuta inferencia autorregresiva estandar.

La cuantizacion se realizo con tecnicas OBS/GPTQ (quantization-aware calibration) para llama.cpp, e incluye el uso de matrices de importancia (imatrix), lo que mejora la precision de las cuantizaciones de baja profundidad (Q3, IQ4). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational` en el Hub).
- Razonamiento y respuesta a preguntas, evaluado con pruebas de "answer check" (19/33 + 5/7 en Q8_0).
- Inferencia autorregresiva en llama.cpp; las capacidades de difusion del modelo base no estan disponibles en esta version GGUF.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidades multilingues: no disponibles (el Hub no declara idiomas).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo "thinking": no disponible en la informacion proporcionada.

## Casos de uso

- Ejecucion local en estaciones de trabajo con GPU de consumo: con Q4_K_M (5.612 GB) o Q4_K_S (5.307 GB) el modelo cabe en GPUs de 8 GB de VRAM, permitiendo asistentes conversacionales locales sin depender de la nube.
- Prototipado de aplicaciones conversacionales: la etiqueta `conversational` y la compatibilidad con llama.cpp permiten integrar el modelo en chatbots de desarrollo mediante `llama-cli` o `llama-server` con una sola linea de comando.
- Evaluacion de calidad frente a tamano: el repositorio incluye curvas de KL divergence por cuantizacion, lo que permite a investigadores seleccionar el nivel de compresion optimo para su presupuesto de memoria y requisitos de fidelidad.
- Despliegue en entornos con memoria limitada: las variantes Q3_K_M (4.553 GB) y Q3_K_S (4.168 GB) permiten ejecutar el modelo en GPUs de 6 GB o en CPU con RAM moderada, a costa de una degradacion notable (Mean KL 0.7978 y 0.9399 respectivamente).
- Investigacion sobre cuantizacion de modelos MoE: el repositorio publica metricas detalladas (WikiText-2 KL, Chat KL, Held-out KL, Mean top-1) que sirven como referencia para estudiar el impacto de OBS/GPTQ en arquitecturas MoE.
- Integracion en pipelines de generacion de texto por lotes: al ser compatible con llama.cpp y endpoints, puede desplegarse en servidores con GPU H200 o A100 para tareas de generacion masiva con contexto moderado (las pruebas se hicieron a 512 tokens).
- Comparacion de formatos de cuantizacion: la disponibilidad de una version hermana en NVFP4 permite comparar el rendimiento de GGUF frente a NVFP4 en el mismo modelo base.

## Benchmarks y rendimiento

Los datos de precision se midieron en NVIDIA H200 con llama.cpp (commit `a96a04d`, `-ngl 99`, contexto 512) frente a BF16 en WikiText-2, chat y texto retenido.

| Cuantizacion | Tamano | BPW | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Mean top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 9.527 GB | 8.62 | 0.0583 | 0.0492 | 0.0335 | 0.0470 | 91.00% | 19/33 + 5/7 |
| Q6_K | 7.389 GB | 6.69 | 0.0793 | 0.0534 | 0.0500 | 0.0609 | 88.78% | 19/33 + 5/7 |
| Q5_K_M | 6.470 GB | 5.85 | 0.1411 | 0.1037 | 0.0829 | 0.1093 | 84.13% | 19/33 + 6/7 |
| Q5_K_S | 6.289 GB | 5.69 | 0.1815 | 0.1474 | 0.0926 | 0.1405 | 82.44% | 19/33 + 6/7 |
| Q4_K_M | 5.612 GB | 5.08 | 0.2996 | 0.1517 | 0.1998 | 0.2170 | 79.11% | 18/33 + 5/7 |
| Q4_K_S | 5.307 GB | 4.80 | 0.5491 | 0.1915 | 0.2033 | 0.3146 | 76.93% | 18/33 + 7/7 |
| IQ4_XS | 5.055 GB | 4.57 | 0.8537 | 0.2889 | 0.2377 | 0.4601 | 74.34% | 19/33 + 5/7 |
| Q3_K_L | 4.877 GB | 4.41 | 0.8848 | 0.3114 | 0.2440 | 0.4801 | 73.27% | 19/33 + 6/7 |
| Q3_K_M | 4.553 GB | 4.12 | 1.0430 | 0.7276 | 0.6228 | 0.7978 | 68.35% | 21/33 + 7/7 |
| Q3_K_S | 4.168 GB | 3.77 | 1.1063 | 1.0650 | 0.6485 | 0.9399 | 63.85% | 20/33 + 6/7 |

Las cuantizaciones por debajo de 4.5 bpw se evaluaron tambien contra la linea base de respuestas BF16 (19/33 + 6/7). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 4.2 GB (Q3_K_S) y 9.6 GB (Q8_0) solo para los pesos; hay que anadir la memoria del contexto KV cache, que depende de la longitud de contexto configurada.
- GPU recomendadas: NVIDIA H200 (usada para las mediciones de precision), A100, H100 para produccion; RTX 4090 (24 GB) para Q8_0 con contexto amplio.
- Cabe en GPU de consumo: si, en GPUs de 8 GB para Q4_K_M/Q4_K_S; en GPUs de 6 GB para Q3_K_M/Q3_K_S; en GPUs de 12 GB o superiores para Q6_K/Q8_0.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (formato GGUF), y cualquier runtime compatible con GGUF. La version hermana NVFP4 esta disponible para GPUs Blackwell.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ZAYA1.5-8B-Diffusion-GGUF (este) | 8.84B (MoE) | no disponible | Apache 2.0 | GGUF | Cuantizaciones Q3-Q8 con metricas KL publicadas |
| Zyphra/ZAYA1.5-8B-Diffusion (base) | 8.84B (MoE) | no disponible | Apache 2.0 | safetensors | Incluye cabeceras de difusion; BF16 de referencia |
| Xylolabs/ZAYA1.5-8B-Diffusion-NVFP4 | 8.84B (MoE) | no disponible | Apache 2.0 | NVFP4 | Version hermana para GPUs Blackwell |

No se dispone de datos de benchmarks estandar para comparar el rendimiento frente a otros modelos de la misma categoria (por ejemplo, otros MoE de 8B). La comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Las cabeceras de difusion del modelo base no estan disponibles en esta version GGUF; solo se soporta inferencia autorregresiva.
- La degradacion de calidad es notable por debajo de 4.5 bpw: Q3_K_S alcanza un Mean KL de 0.9399 y un Mean top-1 de 63.85%, frente a 91.00% en Q8_0.
- El contexto de evaluacion fue de 512 tokens; no hay datos sobre el rendimiento con contextos largos.
- No se declaran idiomas soportados en el Hub; el comportamiento multilingue no esta verificado.
- No hay informacion sobre sesgos, riesgo de alucinacion ni datos de entrenamiento del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero exige incluir el aviso de licencia y atribucion; consultar LICENSE y NOTICE del repositorio.
- El repositorio ocupa 59.3 GB, por lo que descargar todas las variantes requiere espacio considerable; se recomienda descargar solo la cuantizacion necesaria.
- La cuantizacion Q2_K se menciona como "withheld" (retenida) y no esta publicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/ZAYA1.5-8B-Diffusion-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Version hermana NVFP4: https://huggingface.co/Xylolabs/ZAYA1.5-8B-Diffusion-NVFP4
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de benchmarks (relativa al repo): BENCHMARKS.md, accuracy-by-size.csv, MANIFEST
