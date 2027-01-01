# Xylolabs/medgemma-2-26B-A4B-it-GGUF

## Resumen

MedGemma 2 26B A4B IT es la variante Mixture-of-Experts instruction-tuned de la coleccion MedGemma 2 de Google, una familia de modelos Gemma especializados en comprension de texto e imagen de ambito medico. El modelo base (`google/medgemma-2-26B-A4B-it`) tiene 25.233.142.046 parametros totales con aproximadamente 4B activos por token (de ahi la denominacion A4B) y esta construido sobre la arquitectura Gemma 4 sin modificaciones estructurales. Su pipeline es `image-text-to-text`, por lo que acepta entradas multimodales (texto e imagen) y esta orientado a flujos clinicos reales, pasando del mero question answering multimodal a modelos con capacidad de razonamiento.

Esta ficha corresponde a la cuantizacion GGUF publicada por Xylolabs (`Xylolabs/medgemma-2-26B-A4B-it-GGUF`), que incluye proyecciones multimodales (`mmproj-BF16.gguf` y `mmproj-Q8_0.gguf`) para su uso con llama.cpp. El repositorio ocupa 169,8 GB y ofrece un rango amplio de cuantizaciones (desde IQ2_XXS de 9,92 GB hasta Q8_K_XL de 27,47 GB), con metricas de divergencia KL y acuerdo top-1 frente al modelo BF16 publicadas por el cuantizador. Con 43.193 descargas, es actualmente una de las vias practicas para ejecutar localmente un modelo medico multimodal de 26B en GPU de consumo y estaciones de trabajo.

La relevancia de esta publicacion radica en que permite desplegar un MoE medico multimodal de gran tamano en hardware modesto: las cuantizaciones de 11-17 GB caben en GPU de 16-24 GB manteniendo contextos de 64K-128K tokens, algo inedito en esta categoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en Gemma 4, multimodal image-text-to-text |
| Parametros totales | 25.233.142.046 (~26B) |
| Parametros activos | ~4B (variante A4B) |
| Longitud de contexto | Hasta 128K tokens (segun model card del modelo base); contextos recomendados por cuantizacion: 64K-128K |
| Tipos de cuantizacion | IQ2_XXS, IQ2_M, Q2_K_XL, IQ3_XXS, IQ3_S, Q3_K_M, Q3_K_XL, Q4_K_XL, Q5_K_XL, Q6_K_XL, Q8_K_XL (con imatrix); mmproj en BF16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Health AI Developer Foundations Terms of Use (health-ai-developer-foundations) |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors en el Hub |

## Arquitectura y entrenamiento

El modelo base es `google/medgemma-2-26B-A4B-it`, un MoE instruction-tuned construido sobre Gemma 4 sin modificaciones en la arquitectura base. La model card indica que MedGemma 2 se apoya en la familia Gemma de Google y que el entrenamiento esta orientado a comprension de texto e imagen de ambito medico, pero no desglosa en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO.

La cuantizacion de Xylolabs emplea cuantizacion con imatrix (tensores calibrados con la matriz de importancia) y revisa en el changelog (2026-12-08) que Q8_K_XL se reconstruyo con atencion densa en BF16 y tensores FFN compartidos. Se distribuyen dos proyecciones multimodales (BF16 y Q8_0) para habilitar la entrada de imagen en llama.cpp.

## Capacidades

- Generacion de texto y razonamiento multimodal (texto e imagen) en el dominio medico.
- Comprension de imagenes medicas: el pipeline es `image-text-to-text` y se incluyen proyecciones `mmproj` compatibles con llama.cpp.
- Razonamiento en modo thinking: la model card menciona "reasoning-capable models", lo que implica soporte de cadenas de razonamiento; el GGUF usa etiquetas think al ejecutarse con `--jinja`.
- Conversacion multi-turno (tag `conversational`).
- Compatibilidad con endpoints y llama-server (`endpoints_compatible`).
- Capacidad de ejecucion local en edge y portatil gracias a la cuantizacion.
- Tool calling / function calling y agentes: no disponible de forma explicita en la informacion proporcionada.
- Idiomas: no disponible.

## Casos de uso

- Triage de radiologia en puesto de trabajo local: con Q4_K_XL (17,0 GB) y contexto de 128K, un radiólogo puede cargar series de imagenes junto a informes previos y obtener un borrador de hallazgos en una GPU de 24 GB sin enviar datos a la nube.
- Asistente clinico en tablet o dispositivo edge: IQ3_S (11,4 GB) con 64K de contexto permite ejecutar el modelo en equipos con 16 GB de memoria, util para resumen de historias clinicas en entorno ambulatorio.
- Analisis de informes multimodales (texto + imagen de microscopia o dermatologia): la combinacion de `mmproj` y ventana de 128K permite adjuntar varias imagenes y el historial textual en una misma peticion.
- Generacion y estructura de notas clinicas: el modelo sirve para convertir transcripciones o notas libres en resumenes estructurados, siempre con revision profesional.
- Investigacion en IA medica con modelos abiertos: permite experimentar con prompting multimodal y razonamiento clinico sin depender de APIs cerradas, con vLLM/llama.cpp y trazabilidad de pesos.
- Educacion y simulacion: generacion de preguntas y explicaciones sobre casos con imagenes, a traves de `llama-server -hf ... --jinja`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card de la cuantizacion si publica metricas de fidelidad frente al modelo BF16 en WikiText-2, chat y texto held-out, medidas en NVIDIA H200 con `llama.cpp -ngl 99`:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|
| IQ2_XXS | 9,92 GB | 1,010404 | 65,46% | 0,380163 | 0,587043 | 77,18% |
| IQ2_M | 10,01 GB | 0,991370 | 65,79% | 0,371791 | 0,578754 | 77,58% |
| Q2_K_XL | 10,55 GB | 0,875959 | 67,98% | 0,346711 | 0,495832 | 79,08% |
| IQ3_XXS | 11,29 GB | 0,738836 | 71,42% | 0,240049 | 0,387317 | 82,12% |
| IQ3_S | 11,42 GB | 0,716924 | 71,72% | 0,240192 | 0,388511 | 81,94% |
| Q3_K_M | 12,73 GB | 0,583902 | 75,48% | 0,160717 | 0,299577 | 84,78% |
| Q3_K_XL | 12,91 GB | 0,583988 | 75,12% | 0,161485 | 0,291064 | 84,56% |
| Q4_K_XL | 17,01 GB | 0,333959 | 82,21% | 0,085929 | 0,150341 | 89,96% |
| Q5_K_XL | 21,22 GB | 0,268752 | 84,53% | 0,056443 | 0,119820 | 91,43% |
| Q6_K_XL | 23,30 GB | 0,246846 | 84,90% | 0,047523 | 0,108044 | 92,41% |
| Q8_K_XL | 27,47 GB | 0,169647 | 88,87% | 0,028431 | 0,062713 | 94,01% |

No constan cifras de latencia ni throughput en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: de 9,92 GB (IQ2_XXS) a 27,47 GB (Q8_K_XL) solo para pesos; hay que anadir el KV cache, el proyector multimodal y aproximadamente 1 GB de buffers.
- Guia de la model card: con 16 GB de memoria, usar IQ3_S (11,4 GB) y contexto de 64K; con 24 GB, Q4_K_XL (17,0 GB) y contexto de 128K; con 32 GB o mas, Q8_K_XL (27,5 GB) y contexto de 64K.
- GPU recomendadas: la cuantizacion se evalua en NVIDIA H200 con `-ngl 99`; por tamano, RTX 4090 (24 GB) admite Q4_K_XL con 128K de contexto; GPUs de 16 GB (RTX 4060 Ti, RTX 4080 en configuraciones ajustadas) admiten IQ3_S con 64K.
- Despliegue: llama.cpp (llama-server), compatible con endpoints y `--jinja`; el repositorio apunta tambien a su Model Zoo. vLLM y TGI no aparecen mencionados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma 2 26B A4B IT (GGUF, Xylolabs) | 25,2B totales / ~4B activos | hasta 128K | Sin benchmarks publicados; fidelidad frente a BF16 publicada por cuantizacion | HAI-DEF Terms of Use | GGUF en Hugging Face |
| MedGemma 2 4B (E4B) | 4B efectivos | hasta 128K | No disponible | HAI-DEF Terms of Use | Checkpoint multimodal de Google |
| MedGemma 1.5 | No disponible en la informacion | No disponible | No disponible | HAI-DEF Terms of Use | Model card v1.5 en Google |
| MedGemma 1 | No disponible en la informacion | No disponible | No disponible | HAI-DEF Terms of Use | Model card v1 en Google |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; la model card no detalla sesgos.
- Riesgo de alucinacion: la model card no aporta datos especificos sobre tasas de alucinacion; en aplicaciones clinicas es imprescindible supervision humana.
- Limitaciones de idioma: la lista de idiomas soportados no esta disponible.
- Restricciones de licencia: los pesos estan bajo Health AI Developer Foundations Terms of Use; las restricciones de uso de la seccion 3.2 y la Prohibited Use Policy aplican a todo uso o redistribucion. No es una licencia de uso libre sin condiciones para aplicaciones clinicas.
- La cuantizacion de baja precision (IQ2/IQ3) degrada notablemente la fidelidad frente a BF16 (KL de ~0,7-1,0 en WikiText-2); para uso clinico se recomienda Q4_K_XL o superior.
- Caveat de produccion: verificar en el entorno destino el comportamiento de la entrada de imagen (mmproj) y el modo thinking (etiquetas think) al usar `--jinja`.
- Cambios de cuantizacion en diciembre de 2026 (rebuild de Q8_K_XL) pueden alterar resultados respecto a versiones previas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-GGUF
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/medgemma-2-26b-a4b-it-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Terminos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Documentacion MedGemma: https://developers.google.com/health-ai-developer-foundations/medgemma
- GitHub del proyecto: https://github.com/google-health/medgemma
- Coleccion MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigacion: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Repositorio Xylolabs (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
