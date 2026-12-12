# rohanarun/Super-Vision

## Resumen

Super-Vision es un modelo multimodal de imagen a texto desarrollado por rohanarun (equipo WhiteCircle) y publicado en Hugging Face. Se trata de un ajuste fino del modelo base google/gemma-4-E4B-it, orientado a unificar trece tareas de visión artificial en un único modelo conversacional: segmentación de vocabulario abierto, segmentación referida, pointing y conteo, keypoints de pose, grounding de interfaces gráficas (GUI), profundidad y 3D, OCR y diagramas, seguimiento en vídeo, física contrafactual, ausencia significativa, mirada e intención, riesgo causal y consultas SQL sobre píxeles.

El modelo se entrenó con la herramienta Halo (whitecircle/halo:hopper-1.3.0) mediante SFT y LoRA sobre Gemma 4 E4B, con los pesos LoRA fusionados en un checkpoint único de aproximadamente 7.940 millones de parámetros (7,94 B) en formato safetensors. El repositorio ocupa 25,9 GB y la licencia es Gemma, heredada del modelo base.

Su relevancia radica en agrupar en un solo modelo tareas que habitualmente requieren pipelines especializados separados (segmentación, pose, OCR, grounding de GUI, razonamiento físico), con una mejora agregada reportada de +0,267 en la recompensa macro respecto al modelo base. Está pensado para entornos de investigación y prototipado de agentes visuales, no como un producto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto a texto), basado en google/gemma-4-E4B-it |
| Parametros totales | 7.941.100.832 (7,94 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; admite cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un transformer multimodal de imagen a texto, y aplica un ajuste fino supervisado (SFT) con LoRA sobre un checkpoint intermedio del propio autor (sv13-gemma4-e4b-sft-34525ad2, correspondiente a un curriculum SFT de ronda 2 y, cuando aplica, a un E4B con SMPO fusionado). El entrenamiento se realizó con Halo VLM SFT, con tasa de aprendizaje 8e-05 y una sola época, sobre el dataset privado rohanarun/Super-Vision-13-dataset. La infraestructura empleada fue Modal con GPUs H200, junto con Hugging Face y Halo.

Los pesos LoRA se fusionaron mediante merge_and_unload, dando lugar a un checkpoint independiente con pesos completos. La innovación principal no es arquitectónica sino de unificación de tareas: un mismo modelo conversacional cubre trece tareas de visión heterogéneas, lo que simplifica el despliegue frente a la alternativa de mantener múltiples modelos especializados. No se documentan detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multimodal a partir de imágenes.
- Segmentación de vocabulario abierto (open-vocab segmentation).
- Segmentación referida (referring segmentation) a partir de descripciones en lenguaje natural.
- Pointing y conteo de objetos en imágenes.
- Estimación de keypoints de pose.
- Grounding de interfaces gráficas (GUI), útil para agentes que operan sobre pantallas.
- Estimación de profundidad y razonamiento 3D.
- OCR, procesamiento de documentos y comprensión de diagramas.
- Seguimiento de objetos en vídeo (video tracking).
- Razonamiento sobre física contrafactual.
- Detección de ausencia significativa (objetos que deberían estar y no están).
- Inferencia de mirada e intención (gaze/intent).
- Razonamiento de riesgo causal (causal hazard).
- Consultas SQL sobre píxeles (sql_over_pixels).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible explícitamente; el grounding de GUI sugiere uso en agentes, pero no se documenta.

## Casos de uso

- Análisis de documentos y OCR: el modelo alcanza una recompensa de 1.000 en doc_ocr_diagram, por lo que puede extraer texto y estructura de documentos escaneados y diagramas en un flujo conversacional único.
- Automatización de interfaces gráficas: con un grounding de GUI de 0,998, puede localizar elementos de pantalla a partir de instrucciones en lenguaje natural, integrándose en agentes que rellenan formularios o navegan aplicaciones.
- Análisis de vídeo con seguimiento de objetos: aunque su rendimiento en video_tracking es moderado (0,339), permite seguimiento básico de entidades en secuencias para tareas de monitorización o anotación asistida.
- Análisis de seguridad y riesgo: la tarea causal_hazard (0,831) permite identificar situaciones de peligro en imágenes, útil en revisión de entornos industriales o domésticos.
- Inspección con detección de ausencias: la tarea meaningful_absence (0,910) sirve para verificar inventario o presencia de componentes en líneas de montaje, señalando lo que falta.
- Segmentación interactiva en herramientas de anotación: con referring_seg (0,624) y open_vocab_seg (0,460), puede preanotar máscaras a partir de descripciones textuales, acelerando el etiquetado de datasets.
- Análisis de pose para ergonomía o deporte: pose_keypoints (0,631) permite extraer esqueletos articulares para evaluar posturas en vídeo o imágenes.
- Consultas estructuradas sobre imágenes tabulares: sql_over_pixels (0,583) permite plantear preguntas tipo SQL sobre contenido visual, útil en análisis de gráficos e informes.

## Benchmarks y rendimiento

Los datos disponibles son recompensas internas del entrenamiento (base frente a ajustado), no benchmarks públicos estandarizados como MMLU o HumanEval. Se presentan tal cual los reporta el autor:

| Tarea | Recompensa base | Recompensa ajustada | Delta | Formato base (%) | Formato ajustado (%) |
|---|---|---|---|---|---|
| open_vocab_seg | 0,042 | 0,460 | +0,418 | 17 | 100 |
| referring_seg | 0,228 | 0,624 | +0,397 | 17 | 100 |
| pointing_count | 0,414 | 0,673 | +0,259 | 17 | 100 |
| pose_keypoints | 0,245 | 0,631 | +0,386 | 0 | 100 |
| gui_grounding | 0,928 | 0,998 | +0,070 | 100 | 100 |
| depth_3d | 0,259 | 0,412 | +0,152 | 0 | 100 |
| doc_ocr_diagram | 0,153 | 1,000 | +0,847 | 0 | 100 |
| video_tracking | 0,354 | 0,339 | -0,016 | 0 | 50 |
| counterfactual_physics | 0,429 | 0,978 | +0,549 | 17 | 100 |
| meaningful_absence | 0,659 | 0,910 | +0,250 | 100 | 100 |
| sql_over_pixels | 0,623 | 0,583 | -0,040 | 67 | 100 |
| gaze_intent | 0,331 | 0,254 | -0,077 | 50 | 100 |
| causal_hazard | 0,552 | 0,831 | +0,278 | 83 | 83 |
| MACRO | 0,401 | 0,669 | +0,267 | 36 | 95 |

No se han publicado resultados de benchmarks públicos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 7,94 B parámetros en bfloat16, se requieren aproximadamente 16 GB de VRAM solo para los pesos, más memoria para el procesador de imagen y el contexto; en la práctica, unos 18-24 GB.
- En cuantización de 8 bits, alrededor de 8-10 GB; en 4 bits, alrededor de 5-7 GB, aunque el autor no documenta cuantizaciones probadas.
- GPU recomendadas: H200 (usada en entrenamiento), A100 40/80 GB, H100; para inferencia ajustada, RTX 4090 (24 GB) es suficiente en bfloat16.
- Cabe en GPU de consumo: sí, en RTX 4090 en bfloat16 y en GPUs de 12-16 GB con cuantización.
- Opciones de despliegue: transformers con AutoModelForImageTextToText y AutoProcessor (documentado por el autor); vLLM, TGI, llama.cpp u Ollama no están documentados para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Super-Vision | 7,94 B | no disponible | 13 tareas de visión unificadas | Gemma | Hugging Face |
| google/gemma-4-E4B-it (base) | no disponible en la información | no disponible | Multimodal generalista | Gemma | Hugging Face |
| Alternativas especializadas (SAM, YOLO-pose, PaddleOCR) | variable | no aplica | Una tarea por modelo | variable | Amplia |

La comparación con el modelo base es la más directa: Super-Vision mejora la recompensa macro de 0,401 a 0,669, pero empeora en video_tracking, sql_over_pixels y gaze_intent. Frente a pipelines de modelos especializados, la ventaja es la unificación; la desventaja, que en tareas concretas un modelo dedicado suele superar a un modelo generalista ajustado.

## Limitaciones y advertencias

- Modelo de investigación: el autor lo presenta como participación en una competición, sin garantías de robustez en producción.
- Rendimiento irregular: tres de las trece tareas empeoran respecto al base (video_tracking -0,016, sql_over_pixels -0,040, gaze_intent -0,077), y el formato de salida en video_tracking solo es correcto el 50 % de las veces.
- Dataset de entrenamiento privado: no es posible auditar la composición ni los sesgos introducidos.
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado.
- Longitud de contexto no documentada.
- Riesgo de alucinación inherente a los modelos generativos multimodales, especialmente en tareas de conteo y OCR sobre imágenes de baja calidad.
- Licencia Gemma: impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos antes de cualquier despliegue comercial.
- Solo 36 descargas y 5 likes en el momento de la consulta: ecosistema de validación muy limitado.
- No se documentan cuantizaciones oficiales ni integración con servidores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rohanarun/Super-Vision
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Halo (herramienta de entrenamiento): https://github.com/whitecircle/halo
- Dataset de entrenamiento (privado): https://huggingface.co/datasets/rohanarun/Super-Vision-13-dataset
