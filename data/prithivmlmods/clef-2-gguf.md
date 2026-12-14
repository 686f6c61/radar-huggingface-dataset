# prithivMLmods/clef-2-GGUF

## Resumen

Clef-2 es un modelo de decisión multimodal de código abierto publicado por Cloudflare en diciembre de 2026. Se trata de un modelo de 56.000 millones de parámetros obtenido mediante post-entrenamiento a partir de Qwen/Qwen4-35B-A3B (incluyendo su codificador visual) y equipado con una cabeza transformadora específica de esquema conjunto de 218 MB (`joint_head.safetensors`). En lugar de generar texto libre que después hay que parsear, Clef-2 ingiere un estado (texto, JSON estructurado o hasta 32 imágenes o fotogramas de vídeo) junto con un esquema de hasta 64 preguntas tipadas (`choice`, `score` o booleana `noul`) y calcula logits calibrados para todas ellas en una única pasada hacia delante.

La propuesta es relevante porque elimina la necesidad de postprocesar salidas de lenguaje natural en tareas de enrutamiento, clasificación y scoring estructurado, con una latencia típica de unos 100 ms y hasta 2,7 veces más rápido que el Clef original en entradas largas. Es compatible con el protocolo Jev / SystemOne (`POST /v1/systemone`) y, según la model card, encabeza 9 de las 12 pruebas del Decision Index. Esta ficha cubre la variante GGUF publicada por prithivMLmods, pensada para ejecutarse con llama.cpp mediante `llama-server`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con cabeza de esquema conjunto dedicada (derivada de Qwen/Qwen4-35B-A3B, incluyendo codificador visual) |
| Parametros totales | 55.627.241.604 (56B) |
| Parametros activos | no disponible (el modelo base se etiqueta como A3B, pero la model card no detalla el recuento activo tras el post-entrenamiento) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q3_K_L, Q4_K_M, Q5_K_M, Q6_K; proyección multimodal mmproj-bf16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo base en Safetensors BF16 de 33 shards) |

## Arquitectura y entrenamiento

Clef-2 parte de Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos con codificador visual, y se post-entrena con una cabeza transformadora adicional de 218 MB (`joint_head.safetensors`) que transforma el estado de entrada y el esquema de preguntas en logits por opción para cada pregunta tipada. El modelo no produce texto libre: la salida es directamente un conjunto de distribuciones calibradas sobre opciones (`choice`), valores continuos escalares (`score`) o probabilidades booleanas (`noul`). La model card menciona el uso de `joint_schema_model.py` con utilidades personalizadas y la opción `offload_ngram_to_cpu=True` para reducir el consumo de VRAM.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card sí indica que el modelo se distribuye como checkpoint BF16 Safetensors de 33 shards, con soporte de `Transformers` y SGLang anunciado como próximo. La variante GGUF aquí descrita añade soporte para el endpoint `v1/systemone` de llama.cpp.

## Capacidades

- Clasificación y enrutamiento estructurado: preguntas de tipo `choice` con probabilidades calibradas por opción.
- Scoring continuo: preguntas de tipo `score` con leyenda de niveles y probabilidades asociadas.
- Preguntas booleanas: tipo `noul` con probabilidad de verdad.
- Procesamiento multimodal: ingesta de hasta 32 imágenes o fotogramas de vídeo junto con texto o JSON estructurado.
- Salida tipada sin parseo: el modelo devuelve directamente estructuras JSON con probabilidades y confianza.
- Compatibilidad con el protocolo Jev / SystemOne (`POST /v1/systemone`) y con el endpoint `v1/systemone` de llama.cpp.
- Ejecución en una única pasada hacia delante para todas las preguntas del esquema (hasta 64 preguntas).
- Capacidades de razonamiento y conocimiento evaluadas en benchmarks como MMLU, MMLU-Pro y GPQA Diamond.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos del modelo.

## Casos de uso

- Enrutamiento de tickets de atención al cliente: el modelo recibe el mensaje del usuario y un esquema con preguntas `choice` para asignar el equipo (facturación, envíos, técnico) y `score` para medir urgencia, devolviendo probabilidades calibradas sin necesidad de parsear texto.
- Procesamiento de facturas: con hasta 32 imágenes por petición, Clef-2 puede extraer campos tipados de documentos escaneados y responder preguntas `choice` o `score` sobre categorías contables y niveles de riesgo.
- Detección de phishing: la model card reporta un 99,8% en PhishNChips, lo que lo hace adecuado para clasificar correos o páginas sospechosas como maliciosas o benignas mediante preguntas booleanas `noul`.
- Observabilidad de trazas de agentes: las evaluaciones Typesafe incluyen trazas de agentes; el modelo puede clasificar incidentes de seguridad y determinar si una traza contiene comportamiento anómalo.
- Moderación de contenido multimodal: al aceptar imágenes y texto conjuntamente, puede evaluar publicaciones con adjuntos y responder preguntas tipadas sobre categorías de riesgo.
- Clasificación de intenciones en asistentes de voz o chat: con 99,0% en CLINC150+OOS, es adecuado para decidir la intención del usuario y si queda fuera de dominio en una sola pasada.
- Evaluación de calidad en pipelines de datos: preguntas `score` permiten puntuar documentos o respuestas generadas de forma consistente y calibrada.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| BFCL | 99,4% |
| PhishNChips | 99,8% |
| CLINC150+OOS | 99,0% |
| FinEntity | 98,3% |
| MMLU | 97,6% |
| MMLU-Pro | 91,0% |
| GPQA Diamond | 71,9% |

La model card indica que Clef-2 encabeza 9 de las 12 pruebas del Decision Index y lidera tres de las cuatro evaluaciones Typesafe (procesamiento de facturas, incidentes de seguridad y observabilidad de trazas de agentes). No se proporcionan resultados comparativos con modelos concretos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: BF16 ~111 GB; Q6_K ~50,7 GB; Q5_K_M ~40,5 GB; Q4_K_M ~35,6 GB; Q3_K_L ~30 GB; más ~903 MB del proyector multimodal `mmproj-bf16.gguf`.
- GPU recomendadas: para BF16, configuraciones multi-GPU con A100 80 GB o H100; para Q4_K_M y Q5_K_M, una A100 80 GB o H100 80 GB individual, o dos GPUs de 24 GB en paralelo; para Q3_K_L, dos RTX 4090 de 24 GB.
- No cabe en una GPU de consumo individual de 24 GB en ninguna cuantización (el archivo más pequeño, Q3_K_L, ocupa 30 GB).
- Opciones de despliegue: llama.cpp (`llama-server` con `-ngl 99` y endpoint `v1/systemone`), `llama-cli`; en el repo base, `Transformers` con `joint_schema_model.py` y SGLang anunciado como próximo.
- Latencia: ~100 ms típicos por pasada hacia delante según la model card; hasta 2,7 veces más rápido que el Clef original en entradas largas.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clef-2 (este) | 56B | no disponible | Decisión multimodal con esquema tipado | Apache 2.0 | GGUF y Safetensors en HF; Workers AI |
| Clef original | no disponible | no disponible | Decisión estructurada | no disponible | no disponible |
| Qwen/Qwen4-35B-A3B | 35B (MoE, A3B) | no disponible | Generación multimodal de texto libre | no disponible | HF |

La model card menciona que Clef-2 es hasta 2,7 veces más rápido que el Clef original en entradas largas, pero no se ofrecen cifras detalladas del Clef original ni comparativas con modelos de decisión alternativos en la información disponible.

## Limitaciones y advertencias

- El modelo solo soporta inglés según los metadatos; no hay evidencia de capacidades multilingües.
- Al ser un modelo de decisión, no genera texto libre: no es adecuado para tareas generativas abiertas.
- El límite de 64 preguntas por esquema y 32 imágenes o fotogramas por petición restringe el tamaño de las consultas.
- No se detalla la longitud de contexto máxima; hay que verificarla antes de desplegar en producción con entradas largas.
- Los benchmarks reportados provienen de la model card del autor y no se han verificado de forma independiente.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener condiciones adicionales que conviene revisar.
- El repo GGUF ocupa 268,9 GB en total, lo que exige espacio de almacenamiento considerable si se descargan varias cuantizaciones.
- Riesgo de alucinación y sesgos conocidos: no disponible en la información proporcionada.
- La cuantización Q3_K_L puede degradar la calibración de las probabilidades, algo crítico en un modelo cuyo valor depende de logits calibrados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/clef-2-GGUF
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Archivo BF16: https://huggingface.co/prithivMLmods/clef-2-GGUF/blob/main/clef-2.BF16.gguf
- Archivo Q3_K_L: https://huggingface.co/prithivMLmods/clef-2-GGUF/blob/main/clef-2.Q3_K_L.gguf
- Archivo Q4_K_M: https://huggingface.co/prithivMLmods/clef-2-GGUF/blob/main/clef-2.Q4_K_M.gguf
- Archivo Q5_K_M: https://huggingface.co/prithivMLmods/clef-2-GGUF/blob/main/clef-2.Q5_K_M.gguf
- Archivo Q6_K: https://huggingface.co/prithivMLmods/clef-2-GGUF/blob/main/clef-2.Q6_K.gguf
- Proyector multimodal: https://huggingface.co/prithivMLmods/clef-2-GGUF/blob/main/clef-2.mmproj-bf16.gguf
