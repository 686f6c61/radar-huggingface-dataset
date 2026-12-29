# sensenova/SenseNova-Decision-4B

## Resumen

SenseNova-Decision-4B es un modelo multimodal de 4B parametros desarrollado por SenseTime (OpenSenseNova) que no genera texto libre, sino **decisiones estructuradas tipadas**: probabilidades sobre opciones de respuesta multiple, probabilidades de verdadero/falso, puntuaciones ordinales, cajas delimitadoras y marcas temporales de eventos en video. Deriva de Qwen/Qwen3.5-4B mediante ajuste fino y admite entradas de texto, imagen y video con una ventana de contexto de hasta 256K tokens.

El modelo unifica en un unico checkpoint tres tareas que habitualmente requieren modelos separados: prediccion estructurada (clasificacion y enrutamiento), grounding espacial y grounding temporal en video. Su salida siempre es JSON con probabilidades calibradas, lo que lo hace directamente consumible por pipelines de agentes y sistemas de enrutamiento sin post-procesado fragil de texto libre.

Es relevante ahora porque los agentes multimodales necesitan componentes de decision ligeros y deterministas: enrutar herramientas, seleccionar evidencia, verificar afirmaciones o localizar un evento en un video. Con 4B parametros y licencia Apache-2.0, se ejecuta en una sola GPU consumer y se publica tambien en GGUF (Q8 y Q4), ademas de pesos BF16 en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen/Qwen3.5-4B (encoder de vision + proyector multimodal + LLM); detalles internos no disponibles |
| Parametros totales | 4.547.151.364 (segun metadatos del Hub) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 256K tokens (configurable a la baja con `SENSENOVA_DECISION_MAX_CTX`) |
| Tipos de cuantizacion | BF16 (safetensors); GGUF Q8_0 y Q4_K_M; proyector de vision compartido en F16 |
| Idiomas soportados | Chino (zh) e ingles (en) como idiomas principales |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF (Q8_0, Q4_K_M) y mmproj F16 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y anade un proyector multimodal (distribuido como `mmproj-SenseNova-Decision-4B-F16.gguf`, 0,672 GB) que permite procesar imagenes y un video por peticion. La salida no es texto generativo libre, sino un objeto JSON con campos tipados: distribucion de probabilidad sobre hasta 255 candidatos (`choice`), probabilidad en [0,1] de una afirmacion (`noul`), probabilidades sobre 1-10 niveles ordenados y puntuacion esperada (`score`), coordenadas normalizadas `x1, y1, x2, y2` (`bbox`), e instante de inicio y fin en segundos con calidad de localizacion (`temporal_grounding`).

La model card describe el proceso como ajuste fino (finetune) sobre el modelo base, pero no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se especifica la arquitectura interna del encoder de vision ni si hay innovaciones como decodificacion especulativa o atencion lineal. Los cinco ficheros del directorio `native/` (procesador) provienen de una revision fijada de Qwen3.5-4B.

## Capacidades

- Prediccion estructurada con opciones multiples sobre texto, imagen o video, con distribucion de probabilidad sobre entre 1 y 255 candidatos.
- Verificacion de afirmaciones (verdadero/falso) devolviendo una probabilidad continua en [0,1].
- Puntuacion ordinal con hasta 10 niveles ordenados y puntuacion esperada calculada.
- Localizacion de objetos en imagen mediante cajas delimitadoras normalizadas a partir de una descripcion en lenguaje natural.
- Grounding temporal en video: deteccion de inicio y fin de un evento en segundos, con estimacion de la calidad de localizacion.
- Comprension de video y respuesta a preguntas sobre video (tags `video-understanding`, `video-question-answering`).
- Clasificacion de imagen y grounding de imagen (tags `image-classification`, `image-grounding`).
- Tareas de enrutamiento: clasificacion de intencion, seleccion de evidencia y enrutamiento de peticiones a herramientas.
- Multilinguee limitado a chino e ingles.
- No consta soporte de function calling generativo, modo de razonamiento con etiquetas think, audio ni agentes multi-paso; el modelo esta disenado como componente de decision, no como generador conversacional.

## Casos de uso

- Filtrado antiphishing de correo: el ejemplo oficial del repositorio clasifica un correo en la categoria `phishing` mediante una peticion `choice`; la probabilidad devuelta permite fijar umbrales de cuarentena con trazabilidad numerica.
- Enrutamiento de peticiones a herramientas en un agente: dada una lista de hasta 255 herramientas candidatas, el modelo devuelve la probabilidad de cada una, lo que permite decidir la herramienta y la confianza antes de invocarla.
- Verificacion de hechos y control de calidad: con una afirmacion y evidencia opcional (texto o imagen), la tarea `noul` devuelve la probabilidad de que la afirmacion sea cierta, util para descartar salidas de otros modelos generativos.
- Analisis de video de vigilancia o deporte: la tarea `temporal_grounding` devuelve el intervalo en segundos de un evento descrito en lenguaje natural, permitiendo indexar clips sin recorrer el video completo.
- Gestion de bibliotecas de imagenes y comercio electronico: la tarea `bbox` localiza un objeto descrito en texto y devuelve coordenadas normalizadas, adecuado para recortes, etiquetado y catalogacion masiva.
- Evaluacion automatizada con escalas ordinales: la tarea `score` con hasta 10 niveles sirve para rúbricas de calidad, riesgo o satisfaccion, devolviendo la puntuacion esperada en lugar de una etiqueta suelta.
- Atencion al cliente multimodal: al aceptar contexto de hasta 256K tokens con imagen o video, puede clasificar intenciones y prioridades a partir de capturas de pantalla o grabaciones adjuntas.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las puntuaciones del indice de Decision:

| Benchmark | Resultado | Nota |
|---|---|---|
| Decision Index — Vision Public | 79,02 | Primer puesto entre modelos de escala 4B segun el autor |
| Decision Index — Text Public | 75,80 | Segun el autor |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, Video-MME u otros) en la informacion disponible.

## Requisitos de hardware

- Pesos BF16: 4.547 millones de parametros, unos 9,1 GB en safetensors; el repo completo ocupa 9,1 GB.
- GGUF Q8_0: 4,502 GB, mas el proyector de vision F16 de 0,672 GB (necesario tambien en peticiones solo de texto).
- GGUF Q4_K_M: 2,763 GB, mas el mismo proyector de 0,672 GB.
- Cabe en GPU consumer: Q4_K_M (~3,5 GB con el proyector) entra en GPUs de 6-8 GB de VRAM; Q8_0 (~5,2 GB) requiere 8 GB o mas; BF16 requiere aproximadamente 10-12 GB de VRAM para el modelo, mas el espacio de activaciones, que depende de la longitud de contexto y de la resolucion de imagen.
- GPU recomendadas: RTX 4090 para BF16 y contextos largos; GPUs de 8-16 GB para las versiones GGUF; A100/H100 solo necesarias si se explota el contexto de 256K tokens o el procesamiento de video extenso.
- Opciones de despliegue: script `inference.py` en safetensors con Python 3.12 y `uv.lock`; runtime GGUF propio del proyecto (CLI que recibe las rutas del modelo y del proyector); no se documenta soporte de vLLM, TGI, Ollama ni llama.cpp en la informacion disponible.
- Latencia y throughput: no disponibles. Si hay problemas de memoria, la documentacion recomienda reducir la longitud de la entrada o las dimensiones de imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-Decision-4B | 4,55B | 256K | Clasificacion, verdadero/falso, ordinal, bbox, grounding temporal | Apache-2.0 | safetensors, GGUF Q8/Q4, ModelScope |
| Qwen/Qwen3.5-4B (base) | 4B (aprox.) | no disponible | Generacion multimodal generalista | no disponible | Hugging Face |
| Alternativas especializadas de grounding de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de modelos directamente comparables en la misma categoria (modelos de decision estructurada multimodal de escala 4B) con datos de rendimiento verificables.

## Limitaciones y advertencias

- El modelo no es un generador de texto: solo emite decisiones estructuradas en JSON, por lo que no puede usarse para respuestas abiertas ni conversacion libre.
- Idiomas principales limitados a chino e ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- La puntuacion de 79,02 en Vision Public como primer puesto en escala 4B es una afirmacion del autor y se refiere a un indice propio (Decision Index), no a benchmarks estandar de terceros.
- Riesgo de alucinacion en probabilidades y en localizaciones: las probabilidades `choice` y `noul` deben calibrarse contra datos propios antes de fijar umbrales en produccion.
- El grounding temporal y las cajas delimitadoras pueden degradarse en videos con movimiento rapido, oclusiones o imagenes de baja resolucion; el propio autor sugiere reducir dimensiones si hay problemas de memoria, lo que puede afectar la precision.
- La ventana de 256K tokens por defecto puede provocar OOM: se recomienda fijar `SENSENOVA_DECISION_MAX_CTX` segun el hardware.
- El runtime GGUF exige pasar la ruta del proyector de vision incluso para peticiones solo de texto; olvidarlo provoca fallo de carga.
- Licencia Apache-2.0: permite uso comercial, modificacion y redistribucion con las obligaciones habituales de atribucion y aviso de cambios; aun asi conviene revisar el fichero LICENSE del repositorio y, si se distribuye el modelo, mostrar los avisos de copyright.
- No se documenta soporte oficial en vLLM, TGI u Ollama, lo que puede complicar el despliegue en infraestructura estandarizada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sensenova/SenseNova-Decision-4B
- Model card en chino: https://huggingface.co/sensenova/SenseNova-Decision-4B/blob/main/README_CN.md
- Version GGUF Q8: https://huggingface.co/sensenova/SenseNova-Decision-4B-GGUF-Q8
- Version GGUF Q4: https://huggingface.co/sensenova/SenseNova-Decision-4B-GGUF-Q4
- Proyector de vision F16: https://huggingface.co/sensenova/SenseNova-Decision-4B-GGUF-Q8/resolve/main/mmproj-SenseNova-Decision-4B-F16.gguf
- Repositorio en GitHub: https://github.com/OpenSenseNova/SenseNova-Decision
- Documentacion de evaluacion (Decision Index): https://github.com/OpenSenseNova/SenseNova-Decision/blob/main/README.md#evaluation
- Commit del codigo de inferencia: https://github.com/OpenSenseNova/SenseNova-Decision/tree/75f0116bf24149a894968a941315b83af2250254
- Licencia: https://huggingface.co/sensenova/SenseNova-Decision-4B/blob/main/LICENSE
- ModelScope: https://modelscope.cn/models/sensenova/SenseNova-Decision-4B
