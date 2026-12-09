# Xylolabs/MiniCPM5-1B-GGUF

## Resumen

MiniCPM5-1B-GGUF es la distribucion en formato GGUF del modelo MiniCPM5-1B, desarrollado originalmente por OpenBMB y empaquetado para llama.cpp por Xylolabs. Se trata de un modelo de lenguaje denso de aproximadamente 1.080 millones de parametros (1,08B), lo que lo situa en la categoria de modelos ultracompactos orientados a ejecucion en hardware de consumo y entornos con memoria limitada. Su relevancia actual radica en que ofrece una ventana de contexto de 32.768 tokens con un peso en disco que va desde los 533 MB (cuantizacion de 3,95 bits por peso) hasta los 2,16 GB en BF16.

El repositorio incluye nueve variantes de cuantizacion con metricas de fidelidad publicadas (KL divergence y top-1 agreement frente a BF16), lo que permite elegir el compromiso entre tamano y calidad con datos objetivos. La licencia Apache 2.0 facilita su adopcion comercial sin restricciones adicionales.

La model card no documenta la arquitectura interna del modelo base ni la composicion de su dataset de entrenamiento; esta ficha se limita a los datos verificables del repositorio y del modelo base referenciado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: openbmb/MiniCPM5-1B) |
| Parametros totales | 1.080.632.832 (1,08B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (32K) |
| Tipos de cuantizacion | BF16, Q8_0, MIX-Q6_K, MIX-Q4_K_M, MIX-IQ4_NL, MIX-IQ4_XS, MIX-Q3_K_M, MIX-Q3_K_S, MIX-IQ3_XS |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (tipo de transformer, atencion, normalizacion o innovaciones como atencion lineal) en la model card proporcionada. El modelo es denso, con 1,08B de parametros totales, y soporta una ventana de contexto de 32K tokens segun la configuracion de ejemplo de llama.cpp (`-c 32768`). Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La contribucion tecnica del repositorio es el proceso de cuantizacion de Xylolabs, que emplea variantes "MIX" (mezcla de tipos de cuantizacion por tensor) y publica una evaluacion de fidelidad frente a BF16 basada en tres splits de texto (Wiki, Chat y Held), con metricas de KL divergence, top-1 agreement, respuestas estrictas y respuestas clave. Los umbrales de aceptacion declarados son: por encima de 4,5 bits por peso se exige retener todos los items correctos en BF16 y superar la comparacion con Q4_K_M estandar; por debajo de 4,5 bits se exige retener al menos el 80% a 3 bits o mas y el 60% por debajo de 3 bits.

## Capacidades

- Generacion de texto conversacional: el repositorio esta etiquetado como `conversational` y `endpoints_compatible`.
- Compatibilidad con llama.cpp: requiere la build b12847 o superior.
- Contexto largo: ventana de 32K tokens configurable en la invocacion.
- Inferencia en CPU y GPU: el formato GGUF permite offload parcial o total de capas (`-ngl`).
- Muestreo configurable: la model card recomienda `--min-p 0` en el ejemplo de ejecucion.
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling o agentes: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistentes conversacionales en local: con cuantizaciones de 0,53 a 0,69 GB, el modelo puede desplegarse en portatiles y mini-PC sin GPU dedicada, gestionando conversaciones multi-turno dentro de la ventana de 32K tokens.
- Clasificacion y etiquetado de texto a gran escala: su tamano reducido permite procesar lotes elevados en CPU con llama.cpp, con un coste por token muy bajo comparado con modelos de mayor tamano.
- Enrutamiento y preprocesado en pipelines RAG: puede actuar como primer filtro para decidir que consultas requieren un modelo mayor, reduciendo el coste del sistema completo.
- Prototipado rapido de aplicaciones LLM: la licencia Apache 2.0 y el formato GGUF permiten integrar el modelo en entornos de desarrollo sin gestion de licencias ni conversion de pesos.
- Despliegue en dispositivos edge: con la variante IQ3_XS (533 MB) cabe en dispositivos con memoria muy limitada, como Raspberry Pi de gama alta o telefonos con suficiente RAM.
- Evaluacion comparativa de cuantizaciones: las metricas de KL y top-1 publicadas por variante permiten seleccionar la cuantizacion optima para un presupuesto de memoria concreto sin necesidad de reentrenar ni revalidar el modelo.
- Generacion de texto en entornos con GPU de consumo: la variante BF16 (2,17 GB) se ejecuta en RTX 4090, RTX 3090 y RTX 5090 con contexto completo de 32K.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estandar (MMLU, HumanEval, GSM8K). Si publica metricas de fidelidad de cuantizacion frente a BF16:

| Cuantizacion | Tamano (bytes) | Bits/peso | KL media | Wiki top-1 | Chat top-1 | Held top-1 | Items BF16 retenidos |
|---|---|---|---|---|---|---|---|
| BF16 | 2.166.553.216 | 16,04 | 0,0000 | 100,000% | 100,000% | 100,000% | 2/2 |
| Q8_0 | 1.153.137.728 | 8,54 | 0,0013 | 97,270% | 98,235% | 97,686% | 2/2 |
| MIX-Q6_K | 891.833.408 | 6,60 | 0,0042 | 95,471% | 96,594% | 96,078% | 2/2 |
| MIX-Q4_K_M | 688.061.504 | 5,09 | 0,0314 | 89,108% | 91,393% | 89,686% | 2/2 |
| MIX-IQ4_NL | 666.133.568 | 4,93 | 0,0425 | 87,735% | 89,680% | 88,343% | 2/2 |
| MIX-IQ4_XS | 638.927.936 | 4,75 | 0,0469 | 86,696% | 89,350% | 87,755% | 2/2 |
| MIX-Q3_K_M | 582.894.400 | 4,32 | 0,1620 | 76,706% | 79,828% | 76,103% | 2/2 |
| MIX-Q3_K_S | 548.073.280 | 4,06 | 0,2695 | 70,431% | 75,515% | 69,865% | 2/2 |
| MIX-IQ3_XS | 533.401.408 | 3,95 | 0,2858 | 70,108% | 74,363% | 69,363% | 2/2 |

No se han publicado resultados de benchmarks de capacidad (razonamiento, codigo, matematicas) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 0,6 GB con IQ3_XS hasta 2,2 GB con BF16, mas el espacio de cache KV para el contexto configurado.
- GPU recomendadas: la model card lista RTX 4090, RTX 3090, RTX 5090, RTX PRO 6000, H100, B200, B300 y DGX Spark, todas con BF16 y contexto de 32K.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas de VRAM; con cuantizaciones de 3-4 bits cabe incluso en iGPU y CPU.
- Opciones de despliegue: llama.cpp (build b12847 o superior), con soporte de offload de capas (`-ngl 99`) y contexto configurable (`-c 32768`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base frente a alternativas de la misma categoria en la informacion proporcionada. Como referencia de formato y tamano:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| MiniCPM5-1B (este repo, GGUF) | 1,08B | 32K | Apache 2.0 | GGUF |
| MiniCPM5-15B-A2.5B (repo hermano) | 15B (2,5B activos, MoE) | no disponible | Apache 2.0 | GGUF |
| Alternativas de ~1B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; al ser un modelo de 1,08B, cabe esperar menor robustez que modelos mayores en tareas de razonamiento complejo.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; en modelos de este tamano el riesgo suele ser elevado en dominios especializados.
- Idiomas soportados: no disponibles; no se puede garantizar calidad fuera del idioma o idiomas de entrenamiento del modelo base.
- La cuantizacion por debajo de 4,5 bits por peso (Q3_K_M, Q3_K_S, IQ3_XS) degrada notablemente la fidelidad: la KL media sube de 0,047 a 0,16-0,29 y el top-1 en Wiki cae por debajo del 77%.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los ficheros LICENSE y NOTICE del repositorio por si incluyen avisos adicionales.
- Requiere llama.cpp b12847 o superior; versiones anteriores pueden no cargar correctamente los ficheros.
- La model card no incluye informacion sobre el pipeline de la tarea ni sobre el proceso de entrenamiento, lo que limita la evaluacion de su idoneidad para dominios especificos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-1B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Repositorio hermano (15B-A2.5B): https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de herramientas de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Papers referenciados en los tags (arXiv): 2506.07900, 2602.09003, 2512.16649, 2604.13016
- Ficheros de evaluacion en el repo: BENCHMARKS.md, accuracy-by-size.csv, accuracy-mean-kl-dark.png, accuracy-top1-dark.png
