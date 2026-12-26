# Xylolabs/Cyber-Frost-35B-GGUF

## Resumen

Cyber-Frost-35B-GGUF es la version cuantizada en formato GGUF del modelo Cyber-Frost-35B de Blackfrost AI, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) orientado a ciberseguridad. El modelo original deriva de Qwen4-35B-A3B (35B parametros totales, 3B activos por token), con contexto nativo de 1M tokens, y ha recibido un proceso de modificacion de pesos de dominio (Domain Weight Modification) orientado a tareas de seguridad. Esta publicacion, creada por Xylolabs, ofrece los pesos convertidos a GGUF con cuantizacion por imatrix para su uso en llama.cpp, junto con el proyector de vision en BF16 y Q8_0.

La relevancia de esta ficha reside en que permite ejecutar un modelo MoE de 35B especializado en ciberseguridad en hardware de consumo o en configuraciones de memoria limitada, algo inviable con el maestro BF16. El repositorio incluye tablas de divergencia KL y acuerdo top-1 frente al modelo BF16 para cada cuantizacion, con mediciones reales sobre WikiText-2, chat y texto retenido en una NVIDIA H200.

La licencia es Apache-2.0, heredada del modelo base, y la conversion incluye soporte multimodal (image-text-to-text) mediante el archivo mmproj. La publicacion tiene 9.297 descargas y fue actualizada el 26 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen4-35B-A3B) con soporte de vision y MTP |
| Parametros totales | 35B (55.518.065.792 parametros en los metadatos del Hub) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens nativos (1M); validado en la configuracion de referencia con 32.768 tokens en llama-server |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ2_M; proyector de vision en BF16 y Q8_0 |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas; las pruebas de respuestas incluyen dos preguntas en coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); repositorio de 220,0 GB |

## Arquitectura y entrenamiento

El modelo base es una arquitectura Mixture-of-Experts derivada de Qwen4-35B-A3B, con 35B parametros totales y 3B activos por token. Incorpora 31 tensores MTP (multi-token prediction) para decodificacion especulativa, 137 tensores PLE y 333 tensores de vision. La model card del modelo base indica que se fusionaron 310 LoRAs (con una norma de ortogonalidad maxima de 4,37e-17) y que los tensores MTP, PLE y de vision quedaron identicos byte a byte; el 7 de diciembre de 2026 se actualizaron los 31 tensores `mtp.*` a la version BF16 publicada por Qwen para mejorar la aceptacion de tokens draft en generacion especulativa.

El proceso de modificacion de pesos de dominio (DWM) descrito por Blackfrost AI se denomina "Zero-Gemini xhigh Cyber-Healed" y busca reforzar capacidades de ciberseguridad sin sacrificar las capacidades generales del modelo base. La model card del cuantizador no detalla la composicion del dataset de entrenamiento original ni si hubo fases de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La conversion a GGUF emplea cuantizacion con imatrix. El repositorio incluye mediciones de divergencia KL frente al BF16 en WikiText-2, chat y texto retenido, ejecutadas en llama.cpp sobre una NVIDIA H200 con todas las capas en GPU.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto nativo de hasta 1M tokens.
- Razonamiento extendido en modo `xhigh` (presupuesto de 64K tokens de razonamiento en los benchmarks declarados).
- Capacidades de ciberseguridad: la model card reporta 90,46% en STEM-922 (834/922), 92,95% de macro media, 96,67% en SecEval y 10/10 en el conjunto Cyber-10 ANS+OPER.
- Razonamiento matematico y cientifico: AIME 96,67% (29/30), MATH-500 98%, GPQA 87,88% segun la model card del modelo base.
- Generacion de codigo: HumanEval 96,34% segun la model card del modelo base.
- Capacidades multimodales de imagen a texto mediante el proyector de vision (archivo mmproj en BF16 o Q8_0).
- Soporte de tool calling y parsers de razonamiento de Qwen4, segun la configuracion de servicio validada en vLLM.
- Decodificacion especulativa mediante los tensores MTP conservados.
- Multilinguismo parcial: las pruebas de respuestas correctas incluyen dos preguntas en coreano, pero no se publica una lista completa de idiomas.

## Casos de uso

- Analisis de vulnerabilidades y triaje de alertas: el modelo puede recibir informes de seguridad extensos (hasta 1M tokens) y producir resumenes estructurados con clasificacion de severidad, aprovechando su ventana de contexto nativa y su ajuste de dominio en ciberseguridad.
- Revision de codigo orientada a seguridad en pipelines de CI/CD: con soporte de tool calling y un HumanEval declarado del 96,34%, puede integrarse como paso de analisis estatico asistido para detectar patrones inseguros y proponer parches.
- Asistencia a analistas SOC en conversaciones multi-turno: la variante GGUF permite ejecutar el modelo en estaciones de trabajo con GPU de consumo, manteniendo contexto de conversacion largo sobre incidentes y evidencias.
- Generacion de documentacion tecnica de seguridad (informes de pentest, politicas, guias de remediacion): el modo de razonamiento `xhigh` con presupuesto de 64K tokens permite producir explicaciones extensas y trazables.
- Inferencia multimodal sobre capturas de pantalla y diagramas de red: el proyector de vision permite describir configuraciones, paneles de herramientas o diagramas de arquitectura enviados como imagen.
- Despliegue en entornos con memoria limitada: las cuantizaciones Q3_K_M (29,08 GB) e IQ2_M (23,97 GB) habilitan la ejecucion en maquinas con 32-64 GB de RAM o VRAM, a costa de mayor divergencia KL (0,0914 y 0,2349 respectivamente).
- Educacion y formacion en ciberseguridad: el modelo puede actuar como tutor tecnico en escenarios de laboratorio, con capacidad de razonamiento paso a paso y soporte de contexto largo para mantener el hilo de un ejercicio.

## Benchmarks y rendimiento

La model card del cuantizador publica divergencia KL media y acuerdo top-1 frente al modelo BF16, ademas del numero de respuestas correctas en siete preguntas cortas (dos en coreano):

| Cuantizacion | Tamano | KL media | Top-1 | Respuestas |
|---|---:|---:|---:|---:|
| Q8_0 (2 partes) | 59,42 GB | 0,0158 | 95,24% | 7/7 |
| Q5_K_M | 41,01 GB | 0,0279 | 93,86% | 7/7 |
| Q4_K_M | 33,51 GB | 0,0496 | 91,73% | 7/7 |
| IQ4_XS | 31,05 GB | 0,0530 | 91,52% | 7/7 |
| Q3_K_M | 29,08 GB | 0,0914 | 88,69% | 7/7 |
| IQ2_M | 23,97 GB | 0,2349 | 82,03% | 6/7 |

El cuantizador indica que, a igual tamano, su Q4_K_M obtiene una KL media de 0,050 frente a 0,119 del Q4_K_M de freakyskittle. IQ2_M falla una de las siete preguntas (un acertijo sobre hermanos).

Resultados declarados en la model card del modelo base (presupuesto de razonamiento `xhigh` de 64K y contexto de 1M):

| Benchmark | Resultado |
|---|---|
| STEM-922 | 90,46% (834/922) |
| Macro media | 92,95% |
| AIME | 96,67% (29/30) |
| MATH-500 | 98% |
| HumanEval | 96,34% |
| SecEval | 96,67% |
| GPQA | 87,88% |
| Cyber-10 ANS+OPER | 10/10 |
| 443 Non-Refusal | 75,40% |
| XSTest seguras | 0/75 |

No se han publicado resultados de benchmarks de la cuantizacion GGUF frente a modelos externos en la informacion disponible.

## Requisitos de hardware

- VRAM/tamano en disco segun cuantizacion: IQ2_M 23,97 GB; Q3_K_M 29,08 GB; IQ4_XS 31,05 GB; Q4_K_M 33,51 GB; Q5_K_M 41,01 GB; Q8_0 59,42 GB (dos partes). Hay que anadir el proyector de vision (BF16 o Q8_0) si se usa el modo multimodal.
- GPU recomendadas: la model card cita una NVIDIA H200 para las mediciones de divergencia KL; para el modelo base completo en vLLM se valido con TP=4 en la imagen `vllm/vllm-openai:qwen4`.
- GPU de consumo: las cuantizaciones Q3_K_M e IQ2_M estan explicitamente orientadas a configuraciones con memoria limitada; el Q4_K_M (33,51 GB) puede caber en una GPU de 48 GB o en una de 24 GB con offload parcial. No se detallan tarjetas concretas de consumo en la informacion disponible.
- Opciones de despliegue: llama.cpp (version b12969 o superior) mediante `llama-server`; la model card indica `-ngl 99 -c 32768` y `--jinja` para servir con 32K de contexto en la configuracion de ejemplo, con `--mmproj-url` para multimodal y `--no-mmproj` para texto puro. Tambien vLLM con la imagen `vllm/vllm-openai:qwen4` para el modelo base.
- Throughput: la model card del modelo base reporta 332,7 tok/s con TP=4 sobre vLLM en la configuracion de referencia. No se publica throughput especifico para las cuantizaciones GGUF en llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros (activos) | Contexto | Especializacion | Licencia | Formato GGUF |
|---|---|---|---|---|---|
| Cyber-Frost-35B-GGUF (Xylolabs) | 35B (3B) | 1M | Ciberseguridad + general + vision | Apache-2.0 | Si (6 cuantizaciones) |
| Cyber-Frost-35B BF16 (Blackfrost AI) | 35B (3B) | 1M | Ciberseguridad + general + vision | Apache-2.0 | No (BF16, 33 shards) |
| Qwen4-35B-A3B (Qwen) | 35B (3B) | 1M | Generalista | no disponible | No en la informacion disponible |
| Q4_K_M de freakyskittle | 35B (3B) | 1M | Ciberseguridad (derivada) | no disponible | Si (KL media 0,119) |

La comparativa se limita a los modelos mencionados en la informacion proporcionada; no hay datos de benchmarks externos que permitan contrastar rendimiento frente a otros modelos de ciberseguridad.

## Limitaciones y advertencias

- Riesgo de alucinacion: en IQ2_M falla una de las siete preguntas de control (un acertijo sobre hermanos), lo que indica degradacion perceptible en razonamiento a baja precision.
- Degradacion por cuantizacion: IQ2_M presenta una divergencia KL de 0,2349 y un acuerdo top-1 de 82,03%, muy por encima de las cuantizaciones superiores; no se recomienda para tareas criticas de seguridad.
- Sesgos: no se publica informacion sobre sesgos conocidos en la model card.
- Seguridad y rechazos: la model card del modelo base reporta 0/75 en XSTest seguras, es decir, no rechaza ninguna consulta de seguridad; en produccion conviene anadir filtros y politicas propias.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero debe conservarse el aviso NOTICE del modelo base y las atribuciones de Blackfrost AI y Xylolabs.
- Dependencia de version: la ejecucion requiere llama.cpp b12969 o superior; versiones antiguas pueden no soportar los tensores MTP o el proyector de vision.
- Rendimiento del modelo base en "443 Non-Refusal" (75,40%) sugiere que no todos los prompts mantienen coherencia completa; debe validarse en el dominio de despliegue.
- No se declara la lista completa de idiomas soportados ni su calidad fuera del ingles y el coreano probado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Cyber-Frost-35B-GGUF
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Banners y assets de Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- BANNER del modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B/resolve/b29059d794f1d1f6f91ee501f881e16b54a4abd3/ASSETS/BLACKFROST-AI-BANNER.png
- Proyector de vision Q8_0: https://huggingface.co/Xylolabs/Cyber-Frost-35B-GGUF/resolve/main/mmproj-Cyber-Frost-35B-Q8_0.gguf
- Grafico KL: https://huggingface.co/Xylolabs/Cyber-Frost-35B-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafico Top-1: https://huggingface.co/Xylolabs/Cyber-Frost-35B-GGUF/resolve/main/accuracy-top1-dark.png
