# rohanarun/Super-Vision-Qwen3.5-9B

## Resumen

Super-Vision-Qwen3.5-9B es un modelo multimodal de tipo image-text-to-text desarrollado por rohanarun (equipo de la competicion WhiteCircle Halo) mediante fine-tuning supervisado (SFT) con LoRA sobre el modelo base Qwen/Qwen3.5-9B. El resultado es un modelo unificado de vision que cubre 13 tareas distintas, desde segmentacion de vocabulario abierto y segmentacion referida hasta grounding de interfaces graficas (GUI), estimacion de pose, profundidad y 3D, OCR de documentos, seguimiento de video, fisica contrafactual, deteccion de ausencias significativas, intencion de mirada, evaluacion causal de riesgos y consultas SQL sobre pixeles.

El modelo se post-entreno con la herramienta Halo (whitecircle/halo:hopper-1.3.0) sobre una infraestructura que combina Modal (GPU H200), Hugging Face y la propia plataforma Halo. Los pesos publicados en este repositorio corresponden a la ronda 1 del curriculum (LoRA fusionado via merge_and_unload en bf16); la ronda 2 se menciona en la model card pero sus pesos completos no estan alojados aqui por limitaciones de almacenamiento privado en Hugging Face.

Con 9.409.813.744 parametros y licencia Apache 2.0, el modelo es relevante porque condensa en un unico checkpoint un conjunto amplio de capacidades perceptivas y de razonamiento visual que normalmente requeririan varios modelos especializados, y porque publica una tabla comparativa base vs. tuned con metricas de recompensa y formato por tarea que permite evaluar de forma objetiva la ganancia del post-entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivada de Qwen3.5-9B; no se detalla la arquitectura interna del vision encoder ni del projector en la informacion disponible |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos publicados estan en bf16; no se listan GGUF, AWQ, GPTQ ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal de 9.4 mil millones de parametros, y se obtiene mediante SFT con LoRA (rango r=32, alpha=64) seguido de fusion de los adaptadores con merge_and_unload, generando pesos completos standalone en bf16. El entrenamiento se realizo con Halo VLM SFT sobre el dataset privado rohanarun/Super-Vision-13-dataset, con learning rate de 6e-05 y 1.2 epochs. La ronda 2 del curriculum se ejecuto durante 1.196 pasos sobre 8.127 filas de entrenamiento (super_vision_13_r2/train.jsonl), partiendo del checkpoint fusionado de la ronda 1 (sv13-qwen35-9b-sft-a8b15eaf).

La innovacion principal no esta en la arquitectura sino en la estrategia de post-entrenamiento: un unico modelo se entrena para 13 tareas de vision heterogeneas (segmentacion, grounding, pose, profundidad, OCR, video, fisica contrafactual, SQL sobre pixeles, etc.) bajo un mismo objetivo de SFT, con metricas de recompensa y de formato evaluadas por tarea. No se documentan en la informacion disponible detalles sobre el numero total de tokens de entrenamiento, la composicion del dataset, ni el uso de RLHF o DPO mas alla del SFT con LoRA.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre imagenes y video.
- Segmentacion de vocabulario abierto (open-vocab segmentation).
- Segmentacion referida (referring segmentation) a partir de descripciones en lenguaje natural.
- Pointing y counting: localizacion de objetos y conteo.
- Estimacion de keypoints de pose.
- Grounding de interfaces graficas (GUI grounding) para localizar elementos en pantallas.
- Estimacion de profundidad y comprension 3D.
- OCR de documentos, diagramas y comprension de documentos estructurados.
- Seguimiento de objetos en video (video tracking).
- Razonamiento sobre fisica contrafactual (counterfactual physics).
- Deteccion de ausencias significativas (meaningful absence): identificar lo que falta en una escena.
- Inferencia de intencion de mirada (gaze intent).
- Evaluacion causal de riesgos (causal hazard).
- Consultas SQL sobre pixeles (sql_over_pixels): responder preguntas tipo SQL sobre contenido visual.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking explicito: no disponible (la model card no menciona etiquetas think).

## Casos de uso

- Grounding de interfaces graficas para automatizacion de tests y agentes de navegacion: el modelo obtiene una recompensa de 0.996 en gui_grounding con 100% de formato correcto, lo que lo hace adecuado para localizar botones, campos y elementos de UI a partir de instrucciones en lenguaje natural en pipelines de QA automatizado.
- Segmentacion referida en edicion de imagen y video: con 0.602 de recompensa en referring_seg y 83% de formato, puede usarse para generar mascaras a partir de descripciones ("la taza roja sobre la mesa") en herramientas de retoque, composicion o rotoscopia.
- OCR y comprension de documentos: con 1.000 de recompensa y 100% de formato en doc_ocr_diagram, es util para extraer texto y estructura de facturas, formularios, diagramas tecnicos y capturas de pantalla en pipelines de digitalizacion.
- Deteccion de riesgos en entornos industriales o de seguridad: la tarea causal_hazard (0.956 de recompensa, 100% de formato) permite identificar situaciones potencialmente peligrosas en imagenes de obra, almacen o via publica.
- Analisis de video para seguimiento de objetos: con video_tracking a 0.390 de recompensa y 50% de formato, sirve para prototipos de conteo de personas, seguimiento de vehiculos o monitorizacion de lineas de produccion, asumiendo que la tasa de formato correcto es menor que en otras tareas.
- Verificacion de presencia/ausencia de elementos en inventario o control de calidad: meaningful_absence alcanza 0.967 de recompensa, lo que permite comprobar si falta un componente, una etiqueta o un producto en una imagen de estanteria o linea de montaje.
- Consultas analiticas sobre imagenes con SQL-over-pixels: con 0.684 de recompensa, se puede integrar en cuadros de mando que respondan preguntas agregadas ("cuantas cajas hay por color") directamente sobre pixeles sin pipeline de vision separado.
- Analisis de atencion e intencion en estudios de UX o retail: gaze_intent (0.709) permite inferir hacia donde mira un usuario en una captura o fotograma, util para analitica de interaccion.

## Benchmarks y rendimiento

La model card publica una comparacion base vs. tuned por tarea (recompensa y porcentaje de formato correcto). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Tarea | Recompensa base | Recompensa tuned | Delta | Formato base % | Formato tuned % |
|---|---|---|---|---|---|
| open_vocab_seg | 0.000 | 0.277 | +0.277 | 0 | 33 |
| referring_seg | 0.000 | 0.602 | +0.602 | 0 | 83 |
| pointing_count | 0.000 | 0.686 | +0.686 | 0 | 100 |
| pose_keypoints | 0.107 | 0.681 | +0.574 | 0 | 83 |
| gui_grounding | 0.000 | 0.996 | +0.996 | 0 | 100 |
| depth_3d | 0.355 | 0.437 | +0.082 | 0 | 100 |
| doc_ocr_diagram | 0.000 | 1.000 | +1.000 | 0 | 100 |
| video_tracking | 0.277 | 0.390 | +0.113 | 0 | 50 |
| counterfactual_physics | 0.214 | 0.990 | +0.776 | 0 | 100 |
| meaningful_absence | 0.134 | 0.967 | +0.833 | 0 | 100 |
| sql_over_pixels | 0.250 | 0.684 | +0.434 | 0 | 100 |
| gaze_intent | 0.098 | 0.709 | +0.611 | 0 | 100 |
| causal_hazard | 0.333 | 0.956 | +0.622 | 50 | 100 |
| MACRO | 0.136 | 0.721 | +0.585 | 4 | 88 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 18-19 GB solo para pesos (9.4B parametros x 2 bytes), mas overhead de activaciones y del vision encoder; en la practica se recomienda reservar 24 GB o mas.
- GPU recomendadas: H200 (usada en el entrenamiento), A100 40/80 GB, H100; en consumer, RTX 4090 (24 GB) puede alojar el modelo en bf16 con margen ajustado, y RTX 3090 (24 GB) de forma similar.
- Cabe en consumer GPU de 24 GB en bf16; para GPUs de 16 GB o menos seria necesario cuantizar, pero no se publican variantes GGUF/AWQ/GPTQ en la informacion disponible.
- Opciones de despliegue: transformers con AutoModelForImageTextToText y AutoProcessor (soporte oficial); vLLM, llama.cpp, Ollama y TGI no se mencionan en la informacion disponible, aunque el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar ni de comparativas directas con otros modelos en la informacion proporcionada. La model card solo compara el propio modelo base Qwen/Qwen3.5-9B con la version tuned.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Super-Vision-Qwen3.5-9B | 9.409.813.744 | no disponible | apache-2.0 | Vision unificada 13 tareas |
| Qwen/Qwen3.5-9B (base) | no disponible | no disponible | no disponible | Modelo base multimodal |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio contiene unicamente los pesos de la ronda 1; la ronda 2 del curriculum no esta publicada por limite de almacenamiento, por lo que el rendimiento real puede diferir del reportado en la model card.
- La tarea con peor recompensa es open_vocab_seg (0.277) y la de peor formato es video_tracking (50%), lo que indica que estas capacidades son menos fiables en produccion.
- No se documentan sesgos conocidos, composicion del dataset de entrenamiento ni evaluaciones de robustez; el dataset es privado, lo que dificulta la auditoria.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de 9B con SFT sobre tareas perceptivas, es esperable que en tareas abiertas de razonamiento visual pueda generar descripciones incorrectas.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue mas alla del que herede del modelo base.
- Longitud de contexto no documentada, lo que impide planificar su uso en documentos largos o videos extensos.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen3.5-9B antes de un uso comercial, ya que la informacion disponible no detalla la licencia del base.
- Modelo con muy pocas descargas (26) y sin likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rohanarun/Super-Vision-Qwen3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de Halo: https://github.com/whitecircle/halo
- Dataset de entrenamiento (privado): rohanarun/Super-Vision-13-dataset
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
