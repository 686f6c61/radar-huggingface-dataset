# Soulfate24/DR-Tulu2-4B-MTP-Paretrix-GGUF

## Resumen

DR-Tulu2-4B-MTP-Paretrix-GGUF es una coleccion de cuantizaciones GGUF del modelo allenai/DR-Tulu2-4B, un modelo de lenguaje de 4.205.751.296 parametros (aproximadamente 4,2 mil millones) desarrollado por el Allen Institute for AI (Ai2) y orientado a tareas de investigacion profunda (deep research), uso de herramientas de busqueda, razonamiento y comportamiento agentico. Esta publicacion concreta la mantiene el usuario Soulfate24 y no es un modelo nuevo, sino una redistribucion cuantizada del modelo base, con licencia Apache 2.0.

El aporte principal de esta ficha es la denominada Paretrix Quantization Suite, un metodo empirico de cuantizacion hibrida que planifica cada nivel de compresion (rung) moviendo clases de tensores individuales y midiendo el impacto contra los logits en BF16, en lugar de aplicar una unica familia de bitwidth a toda la red. El resultado son variantes con tamanos que van desde 4275 MiB (Q8_0) hasta 1794 MiB (Femto-21pc), con metricas de perplejidad, divergencia KL y RMS de probabilidad reportadas para cada una.

El repositorio incluye ademas una version MTP (multi-token prediction) con decodificacion especulativa y un modulo draft lite de 32K tokens, pensado para acelerar la inferencia en llama.cpp. Es relevante para desarrolladores que quieran desplegar un agente de investigacion de 4B en hardware de consumo con un equilibrio controlado entre calidad y huella de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base DR-Tulu2-4B; detalles internos no disponibles) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la version MTP recomienda KV cache q5_1 para maximizar la ventana) |
| Tipos de cuantizacion | GGUF: Q8_0, Fidelity-48pc, Precision-42pc, Q6_K-imx, Q5_K_M-imx, Quality-36pc, Compact-33pc, Mini-30pc, IQ4_XS-imx, Nano-27pc, IQ3_M-imx, Pico-24pc, Femto-21pc, mas draft BF16 y Balanced |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base allenai/DR-Tulu2-4B es un transformer de aproximadamente 4,2 mil millones de parametros especializado en investigacion profunda, segun los tags del repositorio (deep-research, agent, search, tool-use, reasoning). Los datasets asociados en la model card son allenai/dr-tulu2-web, allenai/dr-tulu2-science y allenai/dr-tulu2-finance, lo que sugiere un entrenamiento orientado a dominios de busqueda web, ciencia y finanzas. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion exacta del dataset ni uso de RLHF/DPO.

La innovacion tecnica destacable de esta publicacion es el metodo Paretrix: alrededor de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure), cada clase de tensor se desplaza de forma aislada a cada tipo de cuantizacion y se mide contra los logits en BF16; despues, un problema de mochila (knapsack) exacto planifica cada nivel y un duelo en el regimen de veredicto (contexto 4096, segun los badges) decide si el plan sustituye al campeon. Adicionalmente, la version MTP incorpora decodificacion especulativa con un modulo draft lite de 32K tokens (tabla d2t, PR #29143 de llama.cpp, build b13009+) que reduce las filas de la cabeza de vocabulario leidas en cada paso de draft de 248K a 32K.

## Capacidades

- Generacion de texto y razonamiento orientado a investigacion profunda.
- Uso de herramientas de busqueda (search) y tool-use / function calling, segun los tags del repositorio.
- Comportamiento agentico y razonamiento multi-paso.
- Capacidades de vision declaradas en los tags (vision), aunque no se detalla su alcance.
- Modo de razonamiento (reasoning) y etiquetas think segun los tags.
- Decodificacion especulativa mediante MTP para acelerar la generacion.
- Soporte de cuantizacion hibrida con niveles ajustables de fidelidad y tamano.
- Idioma principal: ingles.

## Casos de uso

- Agente de investigacion web automatizada: el modelo puede encadenar busquedas, leer resultados y sintetizar respuestas multi-paso, apoyandose en su entrenamiento sobre dr-tulu2-web y en el soporte de tool calling para invocar APIs de busqueda.
- Asistente de analisis cientifico: con datos de entrenamiento especificos de ciencia (dr-tulu2-science), puede resumir literatura, extraer hallazgos y responder preguntas tecnicas con trazabilidad de fuentes.
- Analisis financiero asistido: el dataset dr-tulu2-finance sugiere utilidad para consultas sobre informes, comparativas de empresas o extraccion de metricas, integrado en un pipeline con herramientas de datos.
- Despliegue en hardware de consumo: las variantes Nano-27pc (2251 MiB) o Pico-24pc (2024 MiB) permiten ejecutar un agente de 4B en GPUs de 8 GB como la RTX 4060, segun los datos de rendimiento reportados.
- Servidor de inferencia de baja latencia: con la version MTP y el draft lite32K se alcanzan 126,5 t/s (x2,08 de speedup) en una RTX 4060 8 GB, adecuado para aplicaciones interactivas.
- Prototipado de agentes en llama.cpp/Ollama: la disponibilidad de multiples niveles de cuantizacion permite ajustar el equilibrio calidad/memoria segun el entorno de desarrollo o produccion.
- Evaluacion comparativa de tecnicas de cuantizacion: investigadores pueden usar las metricas PPL, KLD y RMS reportadas para estudiar el impacto de la cuantizacion hibrida frente a la uniforme.

## Benchmarks y rendimiento

La model card reporta metricas de calidad de cuantizacion (no benchmarks de tareas como MMLU o HumanEval). Se presenta la tabla tal cual:

| Modelo | MiB | PPL | Delta PPL | KLD | RMS Delta p | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 4275 | 8,6499 | +0,0544 | 0,0030 | 1,56% | 98,5% |
| Fidelity-48pc | 3838 | 8,6709 | +0,0755 | 0,0035 | 1,71% | 97,9% |
| Precision-42pc | 3371 | 8,6292 | +0,0337 | 0,0057 | 2,35% | 97,5% |
| Q6_K-imx (stock) | 3304 | 8,5905 | -0,0050 | 0,0065 | 2,37% | 97,3% |
| Q5_K_M-imx (stock) | 2948 | 8,7110 | +0,1155 | 0,0124 | 3,08% | 95,9% |
| Quality-36pc | 2940 | 8,6083 | +0,0129 | 0,0105 | 2,97% | 96,2% |
| Compact-33pc | 2710 | 8,7221 | +0,1267 | 0,0159 | 3,30% | 94,9% |
| Mini-30pc | 2482 | 8,7548 | +0,1593 | 0,0242 | 4,17% | 93,5% |
| IQ4_XS-imx (stock) | 2435 | 8,8269 | +0,2315 | 0,0356 | 5,21% | 92,2% |
| Nano-27pc | 2251 | 8,8218 | +0,2264 | 0,0363 | 5,16% | 91,7% |
| IQ3_M-imx (stock) | 2095 | 9,1926 | +0,5971 | 0,1019 | 8,91% | 86,7% |
| Pico-24pc | 2024 | 9,0038 | +0,4083 | 0,0697 | 7,18% | 88,5% |
| Femto-21pc | 1794 | 9,3516 | +0,7562 | 0,1182 | 9,49% | 84,5% |

Rendimiento de decodificacion especulativa reportado (RTX 4060 8 GB, contexto de 16000 tokens, n_max entre 2 y 5):

| Objetivo | MTP | Modulo | n_max | KV q8_0 |
|---|---|---|---:|---:|
| DR-Tulu2-4B Quality-36pc | fused head (mtp/) | 90 MiB | 5 | 97,8 t/s (x1,61) |
| DR-Tulu2-4B Quality-36pc | mtp-lite32K | 654 MiB | 5 | 126,5 t/s (x2,08) |

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 1,8 GB (Femto-21pc, 1794 MiB) hasta aproximadamente 4,2 GB (Q8_0, 4275 MiB) solo para los pesos.
- GPU recomendadas: RTX 4060 8 GB validada en la model card; para las variantes mayores, GPUs de 8-12 GB son suficientes; A100/H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, practicamente todas las variantes caben en GPUs de 8 GB; las mas pequenas (Pico-24pc, Femto-21pc) caben incluso en 4 GB.
- Opciones de despliegue: llama.cpp (build b13009+ para el draft lite32K; build 13024 usado en las pruebas), llama-server con `--spec-type draft-mtp`; compatible con endpoints.
- Latencia y throughput: 126,5 t/s con MTP lite32K en RTX 4060 8 GB (x2,08 sobre el modelo solo); 97,8 t/s con la cabeza MTP fusionada (x1,61). El draft lite ocupa unos 155 MiB de VRAM (su embedding de 497 MiB queda en memoria host).
- Configuracion recomendada para MTP: KV cache q5_1 y draft cache q8_0.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la informacion proporcionada. La model card solo compara las variantes de cuantizacion entre si y frente a las cuantizaciones estandar de llama.cpp (Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx). No se han publicado comparaciones con modelos alternativos de 4B en la informacion disponible.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion inherente a modelos de 4B, especialmente en tareas de investigacion donde debe citar fuentes.
- No se dispone de informacion sobre sesgos del modelo base.
- La longitud de contexto no esta documentada en la informacion proporcionada; la version MTP solo indica que la configuracion de KV cache q5_1 maximiza la ventana.
- El draft lite32K requiere llama.cpp b13009 o superior; builds anteriores rechazan su cabeza de 32K.
- La version MTP no debe ejecutarse junto con un draft DFlash o DSpark al mismo tiempo.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base allenai/DR-Tulu2-4B.
- Las metricas de calidad reportadas son de cuantizacion (PPL, KLD), no de tareas; no deben interpretarse como rendimiento en benchmarks.
- El repositorio es una redistribucion de un tercero (Soulfate24), no una publicacion oficial de Ai2.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/DR-Tulu2-4B-MTP-Paretrix-GGUF
- Modelo base: https://huggingface.co/allenai/DR-Tulu2-4B
- Paretrix Quantization Suite: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset allenai/dr-tulu2-web: https://huggingface.co/datasets/allenai/dr-tulu2-web
- Dataset allenai/dr-tulu2-science: https://huggingface.co/datasets/allenai/dr-tulu2-science
- Dataset allenai/dr-tulu2-finance: https://huggingface.co/datasets/allenai/dr-tulu2-finance
