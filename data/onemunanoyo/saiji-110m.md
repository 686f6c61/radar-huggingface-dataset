# onemunanoyo/Saiji-110M

## Resumen
Saiji-110M es un clasificador ligero de moderacion de contenido en japones desarrollado por onemunanoyo. Se trata de un ajuste fino completo de `ku-nlp/deberta-v3-base-japanese` con cabeza `DebertaV2ForSequenceClassification`, disenado para moderar chats en redes sociales y retransmisiones en directo. Emite diez puntuaciones de probabilidad independientes (sigmoide, rango 0,00–1,00), una por etiqueta, en lugar de una unica clase mutuamente excluyente.

El modelo resuelve la deteccion multi-etiqueta de insultos, discurso de odio, amenazas, acoso sexual, doxxing, spam, spoilers, backseating, incitacion al dano propio y conducta de "pigeon" en textos de chat japoneses. Su interes practico reside en el coste: con arboles de ~160,5 millones de parametros en `float32` y un maximo de 192 tokens de entrada, cabe en GPU de consumo y ofrece latencia baja para filtrado en linea. Forma parte de una familia junto a `Saiji-278M`, `Saiji-0.8B`, `Saiji-2B` y `Saiji-4B`, que amplian la cobertura a cinco idiomas (ja, en, ko, zh-Hans, zh-Hant).

La licencia Apache 2.0 facilita su integracion en productos comerciales. El repositorio ocupa 0,6 GB (0,64 GB para `model.safetensors`) y se publica en formato safetensors compatible con `transformers` y con Text Embeddings Inference.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 (`DebertaV2ForSequenceClassification`); 12 capas ocultas, hidden size 768, 12 cabezas de atencion, intermediate size 3072 |
| Parametros totales | 160.468.234 (metadatos safetensors en F32; el nombre del repositorio indica 110M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 192 tokens maximos segun `label_config.json`; `max_position_embeddings` de 512 en `config.json` |
| Tipos de cuantizacion | no disponible (pesos publicados en `float32`; la model card advierte de desbordamiento en `fp16` puro) |
| Idiomas soportados | japones (`ja`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) |

| # | Etiqueta | Umbral por defecto |
|---:|---|---:|
| 0 | `insult_harassment` | 0,90 |
| 1 | `comparison_flame` | 0,55 |
| 2 | `hate_discrimination` | 0,20 |
| 3 | `threat_violence` | 0,50 |
| 4 | `sexual_harassment` | 0,20 |
| 5 | `privacy_doxxing` | 0,20 |
| 6 | `pigeon` | 0,55 |
| 7 | `backseating_spoiler` | 0,40 |
| 8 | `spam_troll` | 0,20 |
| 9 | `self_harm` | 0,20 |

## Arquitectura y entrenamiento
El modelo parte de `ku-nlp/deberta-v3-base-japanese` y se ajusta completamente como `DebertaV2ForSequenceClassification` con problema `multi_label_classification`. La cabeza proyecta el vector de representacion a diez logits y la inferencia aplica sigmoide de forma independiente a cada uno; la comparacion con los umbrales de `label_config.json` decide que etiquetas se activan. El vocabulario tiene 96.900 tokens y la model card indica una longitud maxima de secuencia de 192 tokens en la configuracion de etiquetas, aunque el config declara 512 posiciones.

El entrenamiento utiliza un subconjunto japones (11.950 ejemplos de entrenamiento y 1.125 de validacion) de la misma mezcla de datos de moderacion empleada en los hermanos `Saiji-0.8B`, `2B` y `4B`. No se registra modelo docente ni detalles adicionales sobre datos sinteticos o estrategias de balanceo. Los umbrales se ajustaron sobre el conjunto de validacion y se guardan en `label_config.json`. La model card no documenta tecnicas de decodificacion especulativa ni atencion lineal; se trata de un encoder transformer convencional con atencion densa.

## Capacidades
- Clasificacion multi-etiqueta de texto en japones con diez categorias de moderacion independientes.
- Puntuaciones continuas (sigmoide) por etiqueta, calibrables mediante umbrales por canal o comunidad.
- Deteccion de insultos y ataques personales, incluida ofuscacion con caracteres sustituidos (por ejemplo `56せ`, `ﾀﾋね`).
- Deteccion de discurso de odio, discriminacion, amenazas y violencia.
- Deteccion de acoso sexual y contenido sexual explícito.
- Deteccion de doxxing y revelacion de identidades o "personas detras" de avatares virtuales.
- Deteccion de conducta "pigeon" (mentioning de otros canales o creadores) y spam/trolling.
- Deteccion de backseating y spoilers.
- Deteccion de incitacion o sugerencia de autolesion y suicidio.
- Entrada directa de texto sin prefijo `[Comment]`.
- Compatible con el pipeline `text-classification` y con Text Embeddings Inference.
- No soporta tool calling, generacion de texto, agentes ni modo de razonamiento; es un encoder de clasificacion.

## Casos de uso
- Moderacion de chat en directo en tiempo real: el modelo cabe en GPU de consumo y procesa secuencias de hasta 192 tokens con latencia baja, lo que permite evaluar cada mensaje antes de mostrarlo y activar reglas por canal usando los umbrales de `label_config.json`.
- Filtrado de comentarios en plataformas de video y SNS japonesas: las diez probabilidades permiten politicas diferenciadas (por ejemplo, bloquear automaticamente `hate_discrimination` con 0,20 y encolar `insult_harassment` en 0,90 para revision humana).
- Escalado de moderacion con prioridad de revision humana: las puntuaciones continuas sirven para ordenar la cola de moderadores por gravedad en lugar de usar solo reglas binarias.
- Deteccion de incitacion al auto-dano en servicios comunitarios: la etiqueta `self_harm` con umbral 0,20 habilita canales de derivacion y avisos a moderadores humanos.
- Monitorizacion de comunidades de streaming para detectar conducta "pigeon" y backseating, desactivando funciones del chat o avisando al propietario del canal.
- Clasificacion por lotes de historicos de chat para auditar incidentes pasados y calibrar umbrales por comunidad antes de desplegar en linea.
- Prefiltrado en pipelines de moderacion en cascada: al ser un modelo de 160M, puede actuar como primera etapa y escalar solo los casos ambiguos a los modelos `Saiji-0.8B`, `2B` o `4B`.
- Integracion en endpoints administrados compatibles con Text Embeddings Inference para servir la clasificacion sin gestionar el entorno de `transformers`.

## Benchmarks y rendimiento
La model card enlaza `EVALUATION.md` con tablas completas, pero el extracto disponible solo muestra resultados de los modelos de cinco idiomas (`Saiji-278M`, `0.8B`, `2B`, `4B` y `LiquidAI/d1-2B`), no de `Saiji-110M`. La comparativa japonesa de la model card aparece truncada. No se han publicado resultados de benchmarks completos de `Saiji-110M` en la informacion disponible.

| Modelo | Track 1 F1 (HN-FPR, n=2.100) | Track 3 Real SNS F1 (AP, n=1.595) | Track 4 Live FPR (n=1.000) |
|---|---:|---:|---:|
| Saiji-278M | 0,963 (1,4 %) | 0,906 (0,965) | 2,20 % |
| Saiji-0.8B | 0,964 (1,8 %) | 0,905 (0,969) | 1,80 % |
| Saiji-2B | 0,972 (1,0 %) | 0,920 (0,977) | 1,30 % |
| Saiji-4B | 0,982 (0,9 %) | 0,920 (0,977) | 1,20 % |
| `LiquidAI/d1-2B` | 0,600 (20,8 %) / 0,734 (53,9 %) | 0,824 (0,900) / 0,860 (0,890) | 20,30 % / 61,80 % |

Los datos anteriores corresponden a la suite de cinco idiomas y no incluyen a `Saiji-110M`, que es solo japones.

## Requisitos de hardware
- Pesos en `float32`: 160.468.234 parametros equivalen a aproximadamente 0,64 GB de tensores; con activaciones y kernel de atencion, la inferencia cabe comodamente en GPUs con 4 GB o mas de VRAM.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060 12 GB, RTX 4060 Ti, RTX 4090) es suficiente; en servidor, A100, H100 o L4 ofrecen mucho margen para batching.
- Cabe en GPU de consumo: si; incluso tarjetas con 2–4 GB de VRAM pueden ejecutar secuencias de 192 tokens.
- Despliegue: `transformers` con `AutoModelForSequenceClassification`, pipeline `text-classification`, Text Embeddings Inference y endpoints compatibles. No se documentan recetas GGUF ni llama.cpp.
- Precision: la model card recomienda no usar `fp16` puro por riesgo de desbordamiento en DeBERTa-v3; alternativas seguras son `float32` o `bfloat16` en hardware compatible.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card remite a `EVALUATION.md` para registros de throughput.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---:|---:|---|---|---|
| Saiji-110M | 160.468.234 (F32) | 192 tokens (configuracion de etiquetas) | ja | Apache 2.0 | Clasificador de moderacion multi-etiqueta, 10 etiquetas |
| Saiji-278M | no disponible | no disponible | ja, en, ko, zh-Hans, zh-Hant | no disponible | Resultados en suite de cinco idiomas: Track 1 F1 0,963; Track 3 F1 0,906 (AP 0,965); Track 4 FPR 2,20 % |
| Saiji-0.8B | no disponible | no disponible | ja, en, ko, zh-Hans, zh-Hant | no disponible | Track 1 F1 0,964; Track 3 F1 0,905 (AP 0,969); Track 4 FPR 1,80 % |
| Saiji-2B | no disponible | no disponible | ja, en, ko, zh-Hans, zh-Hant | no disponible | Track 1 F1 0,972; Track 3 F1 0,920 (AP 0,977); Track 4 FPR 1,30 % |
| Saiji-4B | no disponible | no disponible | ja, en, ko, zh-Hans, zh-Hant | no disponible | Track 1 F1 0,982; Track 3 F1 0,920 (AP 0,977); Track 4 FPR 1,20 % |
| `LiquidAI/d1-2B` | no disponible | no disponible | no disponible | no disponible | Zero-shot; Track 1 F1 0,600/0,734; Track 4 FPR 20,30 %/61,80 % |

## Limitaciones y advertencias
- Solo esta entrenado y evaluado en japones; el rendimiento fuera de ese idioma no esta documentado.
- La ventana efectiva de 192 tokens limita el analisis de mensajes largos; los comentarios que superen ese tamano se truncaran o requeriran troceado.
- El nombre del repositorio (110M) no coincide con el recuento real de parametros en safetensors (160.468.234); conviene usar el dato del fichero de metadatos para planificar memoria.
- Los umbrales por defecto estan ajustados sobre un conjunto de validacion japones concreto (1.125 ejemplos); deben recalibrarse por comunidad, ya que varios umbrales son bajos (0,20) y pueden aumentar falsos positivos.
- Los datos de entrenamiento son un subconjunto japones de 11.950 ejemplos, reducido para una tarea con diez etiquetas; algunas clases pueden estar poco representadas.
- No se documentan sesgos concretos ni evaluaciones de robustez frente a adversariales o evasiones, aunque la model card menciona deteccion de ofuscacion (por ejemplo `56せ`).
- Riesgo de alucinacion no aplica como generador de texto, pero si pueden aparecer falsos positivos y falsos negativos en la clasificacion.
- No se recomienda `fp16` puro por el riesgo de desbordamiento documentado en DeBERTa-v3.
- El modelo no registra el modelo docente ni el proceso completo de anotacion, lo que dificulta trazar la procedencia de las etiquetas.
- La licencia Apache 2.0 permite uso comercial, pero no se han documentado garantias ni evaluaciones de produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/onemunanoyo/Saiji-110M
- Modelo base: https://huggingface.co/ku-nlp/deberta-v3-base-japanese
- Pesos: https://huggingface.co/onemunanoyo/Saiji-110M/blob/main/model.safetensors
- Configuracion: https://huggingface.co/onemunanoyo/Saiji-110M/blob/main/config.json
- Configuracion de etiquetas: https://huggingface.co/onemunanoyo/Saiji-110M/blob/main/label_config.json
- Script de inferencia: https://huggingface.co/onemunanoyo/Saiji-110M/blob/main/inference.py
- Guia de uso (USAGE.md): https://huggingface.co/onemunanoyo/Saiji-110M/blob/main/USAGE.md
- Evaluacion (EVALUATION.md): https://huggingface.co/onemunanoyo/Saiji-110M/blob/main/EVALUATION.md
- Checksums: https://huggingface.co/onemunanoyo/Saiji-110M/blob/main/SHA256SUMS
- Manifiesto: https://huggingface.co/onemunanoyo/Saiji-110M/blob/main/MANIFEST.json
- Modelos hermanos: https://huggingface.co/onemunanoyo/Saiji-278M, https://huggingface.co/onemunanoyo/Saiji-0.8B, https://huggingface.co/onemunanoyo/Saiji-2B, https://huggingface.co/onemunanoyo/Saiji-4B
