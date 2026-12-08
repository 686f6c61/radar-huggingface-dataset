# omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros con aproximadamente 3.000 millones activos por token, desarrollado por el equipo Qwen (Alibaba). Este repositorio, publicado por omko-ai, no contiene el modelo original sino una coleccion de cuantizaciones GGUF optimizadas para llama.cpp, con el objetivo de hacer viable su ejecucion en hardware de consumo. El modelo base acepta entrada de texto e imagen, lo que lo situa en la categoria de modelos multimodales conversacionales.

La relevancia de esta publicacion radica en su trabajo de cuantizacion: frente a otras builds publicas (bartowski, Unsloth, ISTA), las builds de Omko presentan una divergencia menor respecto al modelo BF16 original, medida en KLD y en coincidencia de siguiente token sobre 854.335 tokens de evaluacion. La build IQ2_S, de 14,02 GB, alcanza un 87,8% de coincidencia de token superior con un KLD medio de 0,171, y segun el autor cabe en una GPU de 16 GB junto con una ventana de contexto de 131.072 tokens y la cabeza MTP de decodificacion especulativa.

El modelo soporta hasta 1.048.576 tokens de contexto segun la documentacion de llama.cpp incluida, e incorpora una cabeza MTP (multi-token prediction) que acelera la generacion mediante decodificacion especulativa. La licencia es OOML (Omko Open Model License), distinta de la del modelo base, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, multimodal texto-imagen |
| Parametros totales | 56.376.690.560 (dato de safetensors del modelo base); 35B nominales segun nomenclatura |
| Parametros activos | 3B por token (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens; el autor indica 131.072 tokens viables en GPU de 16 GB con IQ2_XS/IQ2_S |
| Tipos de cuantizacion | IQ2_XS, IQ2_S, IQ4_XS, Q4_K_M; encoder de vision en F16 |
| Idiomas soportados | no disponible |
| Licencia | OOML (Omko Open Model License); modelo base con licencia propia |
| Formato de pesos | GGUF (llama.cpp), mas mmproj GGUF para vision |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35.000 millones de parametros nominales y unos 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. Incorpora un encoder de vision separado (empaquetado como `mmproj-...-F16-0.9GB.gguf`) que habilita la entrada de imagenes, y una cabeza MTP (multi-token prediction) que permite decodificacion especulativa mediante el flag `--spec-type draft-mtp` de llama.cpp.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La model card de esta publicacion se centra exclusivamente en el proceso de cuantizacion: las builds se evaluaron sobre 854.335 tokens generados a partir de 600 prompts publicos de chat, codigo, uso de herramientas, matematicas y multilingue, sin que esos prompts se emplearan en la creacion de las cuantizaciones. Cada build se compara con el modelo BF16 original midiendo coincidencia de siguiente token y KLD sobre los 1.024 tokens mas probables.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto muy largo (hasta 1.048.576 tokens teoricos).
- Comprension de imagenes junto con texto (pipeline image-text-to-text) mediante el encoder de vision F16.
- Razonamiento, codigo y matematicas, segun la composicion de prompts usada en la evaluacion (chat, coding, tool-use, math).
- Capacidades multilingues presentes en el conjunto de evaluacion, aunque no se detallan los idiomas concretos.
- Decodificacion especulativa mediante cabeza MTP integrada, soportada por llama.cpp.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y uso conversacional.
- No se documenta explicitamente soporte de tool calling ni de agentes multi-paso en la informacion disponible, aunque el conjunto de evaluacion incluye prompts de tool-use.

## Casos de uso

- Asistente conversacional local con contexto largo: la build IQ2_S (14,02 GB) permite mantener conversaciones de hasta 131.072 tokens en una GPU de 16 GB, adecuada para analisis de documentos extensos o historiales largos sin enviar datos a la nube.
- Analisis de documentos con imagenes: el encoder de vision F16 (0,9 GB) permite procesar capturas, diagramas o paginas escaneadas junto con instrucciones de texto, util en flujos de digitalizacion y extraccion de informacion.
- Generacion de codigo en estaciones de trabajo: con la build Q4_K_M (35,2 GB) en una GPU de 24-48 GB se obtiene una fidelidad del 93,5% respecto al BF16, suficiente para autocompletado y refactorizacion en entornos de desarrollo locales.
- Despliegue en hardware de consumo: las builds IQ2_XS e IQ2_S estan pensadas para GPUs de 16 GB, lo que permite ejecutar un MoE de 35B en equipos de gama alta para prototipado e investigacion.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye datos de KLD y coincidencia de token frente a 13 builds publicas, lo que lo convierte en referencia para estudiar el impacto de la cuantizacion en modelos MoE multimodales.
- Procesamiento por lotes en servidores con llama.cpp: el soporte de contexto cache en q8_0 (`-ctk q8_0 -ctv q8_0`) reduce el consumo de memoria y facilita el servicio concurrente de peticiones largas.
- Experimentacion con decodificacion especulativa: la cabeza MTP integrada permite medir ganancias de throughput en llama.cpp sin necesidad de un modelo borrador separado.

## Benchmarks y rendimiento

La model card no incluye benchmarks de tareas (MMLU, HumanEval, GSM8K). Proporciona metricas de fidelidad de cuantizacion frente al modelo BF16 original, medidas sobre 854.335 tokens:

| Build | Tamano (GB) | Coincidencia token superior | KLD medio |
|---|---|---|---|
| bartowski IQ2_XS | 12,05 | 80,3% | 0,421 |
| Omko IQ2_XS | 12,95 | 86,2% | 0,211 |
| Unsloth UD-IQ2_XS | 12,95 | 85,5% | 0,223 |
| bartowski IQ2_S | 13,02 | 81,6% | 0,381 |
| ISTA IQ2_S | 13,38 | 84,8% | 0,274 |
| bartowski IQ2_M | 14,00 | 83,6% | 0,310 |
| Omko IQ2_S | 14,02 | 87,8% | 0,171 |
| Unsloth UD-IQ2_S | 14,02 | 86,8% | 0,185 |
| ISTA Q2_K_XL | 14,45 | 86,8% | 0,212 |
| ISTA IQ3_XXS | 15,53 | 88,5% | 0,164 |
| ISTA IQ3_S | 16,60 | 89,8% | 0,132 |
| Omko IQ4_XS | 20,52 | 92,6% | 0,065 |
| Unsloth UD-IQ4_XS | 20,52 | 92,1% | 0,077 |
| bartowski IQ4_XS | 20,70 | 92,1% | 0,079 |
| bartowski Q4_K_M | 23,23 | 92,6% | 0,069 |
| Omko Q4_K_M | 23,66 | 93,5% | 0,052 |
| Unsloth UD-Q4_K_M | 23,66 | 93,3% | 0,057 |

Los tamanos excluyen la tabla de embeddings n-gram de 11,5 GB que lleva cada build. Los ficheros publicados son de 24,5 GB (IQ2_XS), 25,5 GB (IQ2_S), 32,0 GB (IQ4_XS) y 35,2 GB (Q4_K_M), cifras que incluyen esa tabla. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: IQ2_XS e IQ2_S caben en una GPU de 16 GB con contexto de 131.072 tokens y cabeza MTP; IQ4_XS requiere unos 32 GB; Q4_K_M unos 35 GB.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 5090 para IQ4_XS; A100 40/80 GB o H100 para Q4_K_M con contexto largo; GPUs de 16 GB (RTX 4060 Ti 16 GB, RTX 4070 Ti Super, A4000) para las builds IQ2.
- Cabe en GPU de consumo: si, con las builds IQ2_XS e IQ2_S en tarjetas de 16 GB, e IQ4_XS en tarjetas de 24 GB.
- Opciones de despliegue: llama.cpp build b12969 o superior; el autor recomienda binarios Vulkan (`ubuntu-vulkan-x64`, `win-vulkan-x64`) para GPUs Intel y AMD. Compatible con endpoints.
- Parametros de ejecucion sugeridos: `-ngl 99 -c 131072 -fa on -ctk q8_0 -ctv q8_0 --spec-type draft-mtp --temp 1.0 --top-p 0.95 --top-k 20 --min-p 0`.
- Latencia y throughput: no disponibles. La cabeza MTP y el cache de contexto en q8_0 estan orientados a mejorar el throughput y reducir memoria, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (Omko GGUF) | 35B MoE, 3B activos | hasta 1.048.576 | OOML | GGUF en HF | Multimodal; builds IQ2 a Q4_K_M |
| Qwen4-35B-A3B (base) | 35B MoE, 3B activos | hasta 1.048.576 | licencia del modelo base | safetensors en HF | Referencia BF16 |
| Builds bartowski (Qwen4-35B-A3B) | 35B MoE | idem | segun base | GGUF en HF | Menor fidelidad en IQ2 (80,3% top token) |
| Builds Unsloth UD (Qwen4-35B-A3B) | 35B MoE | idem | segun base | GGUF en HF | Fidelidad intermedia en IQ2 e IQ4 |

La comparativa se limita a variantes de cuantizacion del mismo modelo base, ya que la informacion disponible no incluye modelos de otras familias con los que contrastar. No disponible para alternativas de distinto origen.

## Limitaciones y advertencias

- La licencia OOML es distinta de la del modelo base Qwen4-35B-A3B; es imprescindible revisar el fichero LICENSE antes de cualquier uso comercial.
- Las builds de 2 bits (IQ2_XS, IQ2_S) degradan la fidelidad: incluso la mejor alcanza un 87,8% de coincidencia de token superior y un KLD de 0,171, lo que puede afectar a tareas de razonamiento o codigo sensible.
- No se documentan los idiomas soportados; el rendimiento fuera del ingles y el chino puede ser inferior.
- La ventana de 1.048.576 tokens es teorica; en la practica el autor limita a 131.072 tokens en GPU de 16 GB, y contextos muy largos incrementan el consumo de memoria del cache KV.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base.
- El modelo requiere llama.cpp b12969 o superior; versiones anteriores pueden no soportar la cabeza MTP o el formato de cuantizacion.
- El repositorio ocupa 118,1 GB, por lo que la descarga completa es costosa; conviene descargar solo la build necesaria.
- No se confirma soporte verificado de tool calling ni de agentes multi-paso en la documentacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp (repositorio): https://github.com/ggml-org/llama.cpp
- llama.cpp (releases): https://github.com/ggml-org/llama.cpp/releases
