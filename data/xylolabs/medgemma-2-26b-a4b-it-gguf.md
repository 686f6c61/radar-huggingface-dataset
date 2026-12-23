# Xylolabs/medgemma-2-26B-A4B-it-GGUF

## Resumen

MedGemma 2 26B-A4B-it-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal MedGemma 2 26B-A4B-it de Google, un modelo de mezcla de expertos (MoE) de 25,2 mil millones de parametros totales con 4 mil millones de parametros activos, disenado para comprension de texto e imagen en el ambito medico. La cuantizacion la firma Xylolabs (Inc.) mediante tecnicas OBS/GPTQ con matrices de importancia (imatrix), e incluye los ficheros `mmproj-BF16.gguf` y `mmproj-Q8_0.gguf` necesarios para el procesamiento de vision en llama.cpp.

El modelo base, `google/medgemma-2-26B-A4B-it`, se apoya en la arquitectura Gemma 4 sin modificaciones estructurales y esta ajustado por instrucciones para tareas clinicas que van desde la respuesta multimodal pasiva hasta el razonamiento en flujos de trabajo reales. Esta version GGUF permite ejecutar el modelo en hardware local o en servidores con llama.cpp y llama-server, algo relevante para desarrolladores que necesitan desplegar modelos medicos en entornos con requisitos de privacidad o sin acceso a infraestructura de nube.

La relevancia actual del modelo radica en que combina una ventana de contexto de hasta 128.000 tokens (segun la documentacion de la familia MedGemma 2), capacidad multimodal y un esquema MoE que reduce los parametros activos a 4B, lo que facilita el despliegue en GPU de consumo con cuantizaciones agresivas (desde 9,92 GB en IQ2_XXS) manteniendo una fidelidad medible frente a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4 base, sin modificaciones estructurales) |
| Parametros totales | 25.233.142.046 (aprox. 25,2B) |
| Parametros activos | 4B (variante A4B) |
| Longitud de contexto | Hasta 128K tokens (segun documentacion de la familia MedGemma 2) |
| Tipos de cuantizacion | IQ2_XXS, IQ2_M, Q2_K_XL, IQ3_XXS, IQ3_S, Q3_K_M, Q3_K_XL, Q4_K_XL, Q5_K_XL, Q6_K_XL, Q8_K_XL; proyeccion multimodal en BF16 y Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations Terms of Use (HAI-DEF), licencia "other" |
| Formato de pesos | GGUF (llama.cpp), con mmproj separado para vision |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos construido sobre la arquitectura Gemma 4, sin cambios en la arquitectura base respecto a Gemma 4. La variante A4B activa 4B de los 25,2B parametros totales por token, lo que reduce el coste computacional de inferencia manteniendo la capacidad representacional de un modelo de mayor tamano. La variante esta ajustada por instrucciones (sufijo `-it`) y es multimodal: procesa texto e imagen mediante un proyector multimodal separado que en esta distribucion GGUF se entrega como ficheros `mmproj-BF16.gguf` y `mmproj-Q8_0.gguf`.

Xylolabs ha aplicado cuantizacion con OBS/GPTQ e imatrix, con reconstrucciones especificas para tensores MoE (Q6_K_XL y Q8_K_XL reconstruidos el 2026-12-07 con MoE OBS/GPTQ; Q8_K_XL reconstruido el 2026-12-08 con atencion densa en BF16 y tensores FFN compartidos). El modelo base fue entrenado por Google para rendimiento en texto medico e interpretacion de imagenes; no se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en dominio medico, con modo de razonamiento (reasoning-capable) segun la documentacion de MedGemma 2.
- Comprension de imagen (pipeline image-text-to-text): interpretacion de imagenes medicas junto con texto.
- Conversacion multi-turno con plantilla de chat (soporte `--jinja` en llama-server).
- Capacidad de razonamiento multi-paso orientada a flujos de trabajo clinicos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas soportados no estan listados.
- Capacidades especiales (vision, audio, thinking mode): vision confirmada por el pipeline y los ficheros mmproj; audio y modo thinking no disponibles en la informacion proporcionada.

## Casos de uso

- Asistencia clinica multimodal en local: el modelo puede recibir una imagen medica y una consulta textual para generar una descripcion o respuesta preliminar, ejecutandose en llama.cpp con `mmproj-Q8_0.gguf` y sin enviar datos a servicios externos, lo que encaja con requisitos de privacidad en entornos sanitarios.
- Triage y resumen de informes: con hasta 128K tokens de contexto, el modelo puede procesar historiales clinicos extensos o varios informes concatenados y generar resumenes estructurados para revision por personal sanitario.
- Soporte a la documentacion clinica: generacion y reescritura de notas clinicas a partir de texto e imagenes adjuntas, integrado en herramientas internas mediante llama-server con la API compatible con OpenAI.
- Despliegue en hardware de consumo: con cuantizaciones Q3_K_M (12,73 GB) o Q4_K_XL (17,01 GB) el modelo cabe en GPU de consumo de gama alta, permitiendo prototipado y demos en estaciones de trabajo sin GPU de centro de datos.
- Investigacion en IA medica: evaluacion de modelos MoE multimodales en tareas de comprension de imagen y texto medico, comparando cuantizaciones mediante las metricas KL y top-1 publicadas por Xylolabs.
- Integracion en pipelines de agentes clinicos: el modelo puede actuar como componente de razonamiento en flujos multi-paso (por ejemplo, extraccion de hallazgos de una imagen y generacion de preguntas de seguimiento), aunque el soporte de tool calling no esta confirmado en la informacion disponible.
- Educacion y formacion medica: generacion de explicaciones y preguntas de practica a partir de casos con imagenes, en entornos docentes con infraestructura local.

## Benchmarks y rendimiento

Xylolabs publica metricas de fidelidad de las cuantizaciones frente a BF16, medidas en NVIDIA H200 con llama.cpp (`-ngl 99`) sobre WikiText-2, chat y texto reservado (held-out). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 | Ans7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs IQ2_XXS | 9,92 GB | 1,010404 | 65,46% | 0,380163 | 0,587043 | 77,18% | 7/7 |
| Xylolabs IQ2_M | 10,01 GB | 0,991370 | 65,79% | 0,371791 | 0,578754 | 77,58% | 7/7 |
| Xylolabs Q2_K_XL | 10,55 GB | 0,875959 | 67,98% | 0,346711 | 0,495832 | 79,08% | 7/7 |
| Xylolabs IQ3_XXS | 11,29 GB | 0,738836 | 71,42% | 0,240049 | 0,387317 | 82,12% | 7/7 |
| Xylolabs IQ3_S | 11,42 GB | 0,716924 | 71,72% | 0,240192 | 0,388511 | 81,94% | 7/7 |
| Xylolabs Q3_K_M | 12,73 GB | 0,583902 | 75,48% | 0,160717 | 0,299577 | 84,78% | 7/7 |
| Xylolabs Q3_K_XL | 12,91 GB | 0,583988 | 75,12% | 0,161485 | 0,291064 | 84,56% | 7/7 |
| Xylolabs Q4_K_XL | 17,01 GB | 0,333959 | 82,21% | 0,085929 | 0,150341 | 89,96% | 7/7 |
| Xylolabs Q5_K_XL | 21,22 GB | 0,268752 | 84,53% | 0,056443 | 0,119820 | 91,43% | 7/7 |
| Xylolabs Q6_K_XL | 23,30 GB | 0,246846 | 84,90% | 0,047523 | 0,108044 | 92,41% | 7/7 |
| Q8_K_XL | 27,47 GB | 0,169647 | 88,87% | 0,028431 | 0,062713 | 94,01% | 7/7 |

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 10 GB con IQ2_XXS/IQ2_M (9,92-10,01 GB de pesos) hasta 27,47 GB con Q8_K_XL; hay que anadir el espacio del contexto KV y el proyector multimodal (`mmproj-Q8_0.gguf` o `mmproj-BF16.gguf`).
- GPU recomendadas: NVIDIA H200 para las mediciones de referencia publicadas por el autor; para produccion, GPU de centro de datos como A100 80GB o H100 permiten ejecutar las cuantizaciones mas altas con contexto amplio.
- GPU de consumo: las cuantizaciones Q3_K_M (12,73 GB) y Q3_K_XL (12,91 GB) caben en GPUs de 16 GB; Q4_K_XL (17,01 GB) requiere 24 GB (por ejemplo, RTX 4090) y Q5_K_XL/Q6_K_XL/Q8_K_XL requieren 24 GB o mas con margen para contexto y mmproj. Las cuantizaciones IQ2/IQ3 (9,92-11,42 GB) pueden caber en GPUs de 12-16 GB.
- Opciones de despliegue: llama.cpp / llama-server (comando de ejemplo: `llama-server -hf Xylolabs/medgemma-2-26B-A4B-it-GGUF:Q4_K_XL --mmproj mmproj-Q8_0.gguf --jinja`). Otras opciones como vLLM, Ollama o TGI no estan confirmadas en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles; el autor solo indica que las mediciones de precision se realizaron en H200 con `-ngl 99`.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de benchmarks estandar ni de modelos comparables en la informacion proporcionada. Como referencia estructural dentro de la misma familia:

| Modelo | Parametros | Contexto | Formato | Licencia |
|---|---|---|---|---|
| MedGemma 2 26B-A4B-it (GGUF, este) | 25,2B totales / 4B activos | Hasta 128K | GGUF | HAI-DEF |
| MedGemma 2 4B (E4B) | ~4B efectivos | Hasta 128K | No disponible | HAI-DEF |
| MedGemma 1.5 | No disponible | No disponible | No disponible | HAI-DEF |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo entrenado para dominio medico, puede presentar sesgos derivados de los datos clinicos de entrenamiento.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; en dominio medico cualquier salida debe ser revisada por personal cualificado y no debe usarse como diagnostico autonomo.
- Limitaciones de contexto o idioma: los idiomas soportados no estan listados en la informacion disponible; la ventana de 128K corresponde a la documentacion de la familia y debe verificarse en el modelo base.
- Restricciones de licencia: los pesos estan sujetos a los Health AI Developer Foundations Terms of Use, con restricciones de uso de la Seccion 3.2 y una Prohibited Use Policy aplicable a cualquiera que use o redistribuya los pesos. Es imprescindible revisar los terminos antes de uso comercial o despliegue en produccion.
- Caveats para produccion: las cuantizaciones de baja precision (IQ2, Q2, IQ3) degradan notablemente la fidelidad frente a BF16 (KL de 1,01 en IQ2_XXS frente a 0,17 en Q8_K_XL); para uso clinico se recomienda Q4_K_XL o superior. La cuantizacion es una modificacion de terceros (Xylolabs Inc.) y no esta respaldada por Google. El repositorio ocupa 169,8 GB en total, por lo que conviene descargar solo el fichero de cuantizacion y el mmproj necesarios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-GGUF
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/medgemma-2-26b-a4b-it-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Terminos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Documentacion MedGemma: https://developers.google.com/health-ai-developer-foundations/medgemma
- Coleccion MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- GitHub de MedGemma: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigacion: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Model Garden (Google Cloud): https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
