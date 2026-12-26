# stealth-model/Qwen4

## Resumen

Qwen4 es el primer modelo de la familia Qwen 4 con pesos abiertos segun la informacion disponible, publicado por Alibaba (etiquetado como Qwen4-35B-A3B) y redistribuido en formato GGUF por Stealth Models para su ejecucion local con llama.cpp. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parametros totales de los que solo 3.000 millones se activan por token, lo que permite ejecutarlo en hardware de consumo como una GPU de 8 GB con 32 GB de RAM del sistema.

El modelo destaca por su ventana de contexto nativa de 1 millon de tokens, soporte multimodal de imagen y video mediante ficheros mmproj, y cuatro niveles de razonamiento configurables (xhigh, high, low y off). Ademas incluye una tabla de n-gramas de 20.000 millones de parametros (11,5 GB en cuantizacion por defecto, 21,8 GB en Q8_K_XL) que llama.cpp lee bajo demanda desde el SSD sin ocupar VRAM.

La relevancia inmediata esta en la disponibilidad de cuantizaciones optimizadas (IQ3_XXS, IQ4_XS, Q4_K_XL, Q5_K_XL y Q8_K_XL) documentadas con su degradacion medida en divergencia KL respecto a BF16, junto con el soporte anadido a llama.cpp el 3 de diciembre de 2026 mediante el PR #33626. El repositorio acumula 40.815 descargas a fecha de 23 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer con componente multimodal |
| Parametros totales | 35B (176.943.899.520 en metadatos completos del Hub) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.000.000 tokens nativos |
| Tipos de cuantizacion | IQ3_XXS, IQ4_XS, Q4_K_XL, Q5_K_XL, Q8_K_XL, Q2_K_XL, IQ1_S (referencia) |
| Idiomas soportados | no disponible |
| Licencia | Los GGUF se distribuyen bajo qwen-community-1.0 (license: other); el modelo base Qwen4-35B-A3B se publico bajo Apache 2.0 segun la model card |
| Formato de pesos | GGUF (compatible con llama.cpp) |
| Modelo base | Qwen/Qwen4-35B-A3B, Qwen/Qwen3.8-Flash-Next |
| Fecha de creacion | 2026-10-31 |
| Ultima actualizacion | 2026-12-23 |
| Tamano del repositorio | 668,9 GB |
| Descargas | 40.815 |
| Likes | 14 |

## Arquitectura y entrenamiento

La arquitectura es un Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activados por token, pensada para que la mayor parte del modelo permanezca en RAM del sistema sin penalizar excesivamente el rendimiento. El componente multimodal se sirve mediante ficheros separados `mmproj` (de 0,46 GB en Q4_K hasta 0,90 GB en F16) que permiten procesar imagen y video. Ademas, el modelo incorpora una tabla de n-gramas de 20.000 millones de entradas que llama.cpp consulta lectura mediante: ocupa 11,5 GB en cuantizacion base o 21,8 GB en Q8_K_XL, pero no consume VRAM ni apenas RAM porque solo se cargan las filas necesarias desde el SSD.

La model card indica que Qwen4-35B-A3B se publico el 4 de diciembre de 2026 bajo Apache 2.0 y que el modelo base Qwen3.8-Flash-Next es un preview anterior de la arquitectura Qwen 4. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion fue calibrada mediante imatrix (etiqueta `imatrix`) y Stealth Models selecciono los cinco niveles principales a partir de mediciones de Unsloth sobre divergencia KL media respecto a BF16 en 11 conjuntos de texto: IQ3_XXS 0,076; IQ4_XS 0,053; Q4_K_XL 0,038; Q5_K_XL 0,028; Q8_K_XL 0,017. Por debajo de IQ3_XXS la perdida se dispara (Q2_K_XL 0,096; IQ1_S 0,301).

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento con cuatro niveles seleccionables: xhigh, high, low y off.
- Procesamiento de imagen y video mediante los ficheros `mmproj` (Q4_K, Q5_K, Q6_K, Q8_0 y F16).
- Contexto largo de hasta 1.000.000 tokens nativos.
- Ejecucion local en hardware de consumo mediante llama.cpp con offloading parcial de expertos a CPU (`--n-cpu-moe`).
- Etiquetas think (mencionadas en la model card como modo de razonamiento configurable).
- Compatible con endpoints estandar (etiqueta `endpoints_compatible`).
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni uso como agente multi-paso.

## Casos de uso

- Analisis de documentos extensos: con 1.000.000 de tokens de contexto se pueden procesar libros completos, expedientes o repositorios enteros en una sola pasada sin troceado, manteniendo coherencia entre secciones.
- Revision de codigo y documentacion tecnica a escala de repositorio: la ventana de 1M tokens permite cargar el arbol completo de un proyecto junto con sus discusiones e issues para responder consultas cruzadas.
- Asistencia multimodal en local: los ficheros mmproj permiten analizar capturas de pantalla, diagramas tecnicas o fotogramas de video sin salida a servicios en la nube, util en entornos con requisitos de privacidad.
- Despliegue en portatiles o estaciones de trabajo con GPU de 8 GB: la combinacion de 3B parametros activos y tabla de n-gramas bajo demanda hace viable la inferencia local en un portatil con 32 GB de RAM.
- Prototipado de aplicaciones de razonamiento con coste controlado: los cuatro niveles (xhigh a off) permiten ajustar la profundidad de razonamiento al presupuesto de latencia de cada consulta.
- Servicios de transcripcion y analisis de video: los ficheros mmproj Q8_0 ofrecen entrada de video casi sin perdida para tareas de extraccion de eventos o resumenes automaticos.
- Evaluacion comparativa de cuantizaciones: util para equipos de infraestructura que necesitan decidir que fichero desplegar segun VRAM disponible, apoyandose en las curvas de divergencia KL publicadas.

## Benchmarks y rendimiento

| Benchmark | Qwen4-35B-A3B | Qwen3.6-35B-A3B | Qwen3.8-27B |
|---|---|---|---|
| StealthMark (v1.10.4) | 46,9 | 17,6 | 47,2 |
| StealthMark General Intelligence | 43,5 | no disponible | no disponible |
| StealthMark Visual Intelligence | 55,2 | no disponible | no disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks estandar en la informacion disponible. Los datos de StealthMark estan marcados como propiedades del autor del repositorio y las cifras se muestran como marcadores dinamicos (`<!--sm ...-->`) en la model card original.

## Requisitos de hardware

- VRAM y memoria segun fichero (datos de la model card):

| Maquina | Fichero | Memoria en uso | Tamano de descarga |
|---|---|---|---|
| GPU 8-16 GB + 32 GB RAM | Q4_K_XL | 24,7 GB | 36,2 GB |
| GPU 24 GB (RTX 3090, 4090, RX 7900 XTX) | IQ4_XS | 20,5 GB | 32,0 GB |
| GPU 32 GB (RTX 5090) | Q5_K_XL | 27,8 GB | 43,2 GB |
| 48 GB VRAM o mas | Q8_K_XL | 40,5 GB | 62,3 GB |
| Mac 24 GB | IQ3_XXS | 17,2 GB | 28,7 GB |
| Mac 32-36 GB | IQ4_XS | 20,5 GB | 32,0 GB |
| Mac 48 GB | Q5_K_XL | 27,8 GB | 43,2 GB |
| Mac 64 GB+, AMD Strix Halo, NVIDIA DGX Spark | Q8_K_XL | 40,5 GB | 62,3 GB |

- Proyector multimodal: de 0,46 GB (Q4_K) a 0,90 GB (F16).
- Tabla de n-gramas: 11,5 GB (por defecto) o 21,8 GB en Q8_K_XL; se lee bajo demanda desde SSD y apenas consume RAM ni VRAM.
- Cabe en GPU de consumo: si, desde 8 GB de VRAM con 32 GB de RAM del sistema.
- Despliegue: llama.cpp (soporte anadido en PR #33626 del 3 de diciembre de 2026), llama-server; no se documenta compatibilidad con vLLM, TGI ni Ollama en la informacion disponible.
- Flags recomendadas para GPU de 16 GB con 32 GB de RAM y 128k de contexto: `-ngl all --n-cpu-moe 23 --load-mode mmap --lazy-mode on -ot per_layer_token_embd=CPU -fa on -ctk q8_0 -ctv q8_0 -c 131072 --jinja`.
- Muestreo recomendado: `--temp 1.0 --top-p 0.95 --top-k 20 --min-p 0`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | StealthMark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B totales / 3B activos | 1.000.000 tokens | 46,9 | Apache 2.0 (base) | Pesos abiertos, GGUF en este repo |
| Qwen3.6-35B-A3B | 35B totales / 3B activos (segun nomenclatura) | no disponible | 17,6 | no disponible | no disponible en la informacion |
| Qwen3.8-27B | 27B | no disponible | 47,2 | no disponible | no disponible en la informacion |

Qwen4-35B-A3B mejora en +29,3 puntos a Qwen3.6-35B-A3B en StealthMark pero queda 0,3 puntos por debajo de Qwen3.8-27B (47,2 frente a 46,9), con la ventaja del contexto de 1M tokens y el desglose visual (55,2). No se dispone de datos de comparacion con otros modelos MoE de tamano similar (MixTrons, DeepSeek u otros) en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia del repositorio GGUF es qwen-community-1.0 (license: other), no Apache 2.0; hay que revisar el fichero LICENSE vinculado antes de uso comercial. El modelo base Qwen4-35B-A3B si se publico bajo Apache 2.0 segun la model card.
- Los idiomas soportados no estan documentados; no hay garantia de rendimiento multilingue sin evaluacion previa.
- La cuantizacion afecta de forma desigual: Q4_K_XL mantiene el razonamiento pero pierde detalle visual, y la perdida en divergencia KL se dispara por debajo de IQ3_XXS (Q2_K_XL 0,096, IQ1_S 0,301). IQ3_XXS referenciado en la model card es la version de ISTA-DASLab, distinta de la de Unsloth.
- Requiere builds de llama.cpp con Qwen 4 (PR #33626, 3 de diciembre de 2026 o posterior); las versiones anteriores no cargaran el modelo.
- Aunque los pesos activos son 3B, la memoria total en uso es de 17,2 a 40,5 GB segun cuantizacion: no cabe en una GPU de consumo pura sin RAM suficiente.
- No se documenta soporte de tool calling ni funcionamiento agente; si la aplicacion lo exige, debe validarse empiricamente.
- No hay datos de sesgos, datos de entrenamiento ni tasa de alucinacion; aplicar las cautelas habituales en produccion.
- Los resultados de StealthMark proceden del propio autor del repositorio (Stealth Models) y pueden no ser comparables con benchmarks independientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stealth-model/Qwen4
- Licencia: https://huggingface.co/stealth-model/Qwen4/blob/main/Qwen3.8-Flash-Next/LICENSE
- Pagina de benchmarks de Qwen4-35B-A3B: https://stealthmodels.com/benchmarks/models/qwen4-35b-a3b
- Comparativa Qwen3.8-27B vs Qwen4-35B-A3B: https://stealthmodels.com/compare/qwen3.8-27b-vs-qwen4-35b-a3b
- Analisis de cuantizaciones: https://stealthmodels.com/quantized/qwen4-35b-a3b
- StealthMark: https://stealthmark.ai/
- Stealth Models: https://stealthmodels.com
- PR de llama.cpp para Qwen 4: https://github.com/ggml-org/llama.cpp/pull/33626
- Cuantizacion IQ3_XXS de referencia (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
