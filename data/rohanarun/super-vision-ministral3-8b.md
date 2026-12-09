# rohanarun/Super-Vision-Ministral3-8B

## Resumen

Super-Vision-Ministral3-8B es un modelo multimodal de tipo image-text-to-text desarrollado por el usuario rohanarun, obtenido mediante el ajuste fino (SFT con LoRA) del modelo Mistral Ministral-3-8B-Instruct-2512-BF16. El modelo amplía las capacidades del modelo base con trece tareas de visión por computador unificadas en un único modelo: segmentación de vocabulario abierto, segmentación referida, pointing y conteo, keypoints de pose, grounding de interfaces gráficas (GUI), profundidad y 3D, OCR y diagramas, seguimiento en vídeo, física contrafactual, ausencia significativa, mirada e intención, riesgo causal y consultas SQL sobre píxeles.

El modelo se entrenó en dos rondas de ajuste supervisado (Halo VLM SFT): una primera ronda unificada de las trece tareas y una segunda ronda con un currículo dirigido a las tareas más difíciles. Los pesos publicados son el resultado de fusionar ambos adaptadores LoRA con `merge_and_unload`, dando lugar a un único conjunto de pesos completos de aproximadamente 8.900 millones de parámetros.

Es relevante porque condensa en un solo modelo de 8B una batería de tareas de percepción y razonamiento visual que normalmente requieren modelos especializados independientes, con una mejora agregada (MACRO) del 0,278 al 0,637 en la recompensa evaluada por el autor. La licencia Apache 2.0 y su compatibilidad con `transformers` facilitan su integración en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Ministral-3-8B-Instruct |
| Parametros totales | 8.918.026.240 (~8,9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |
| Tamano del repositorio | 35,7 GB |
| Modelo base | mistralai/Ministral-3-8B-Instruct-2512-BF16 |
| Pipeline | image-text-to-text |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Instruct-2512-BF16, un transformer multimodal de Mistral orientado a instrucciones con entrada de imagen y texto. Sobre esta base se aplicó un ajuste fino supervisado con LoRA en dos rondas. La primera ronda cubrió las trece tareas de visión de forma unificada; la segunda ronda utilizó un currículo dirigido a las tareas difíciles con `r=32`, `alpha=64`, `lr=8e-05` y `epochs=1.2` sobre el conjunto `super_vision_13_r2/train.jsonl`. Los adaptadores de ambas rondas se fusionaron con `merge_and_unload` para producir los pesos completos publicados.

Las tareas cubiertas incluyen segmentación de vocabulario abierto y referida, pointing y conteo, keypoints de pose, grounding de GUI, profundidad y 3D, OCR y diagramas, seguimiento en vídeo, física contrafactual, ausencia significativa, mirada e intención, riesgo causal y SQL sobre píxeles. El entrenamiento se realizó con la herramienta Halo (`whitecircle/halo:hopper-1.3.0`) sobre GPUs H200 en Modal. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición completa del dataset, ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto e instrucciones conversacionales heredadas del modelo base Ministral-3-8B-Instruct.
- Segmentación de vocabulario abierto y segmentación referida (referring segmentation) sobre imágenes.
- Pointing y conteo de objetos en imágenes.
- Detección de keypoints de pose.
- Grounding de interfaces gráficas (GUI grounding) para localización de elementos en pantallas.
- Estimación de profundidad y razonamiento 3D.
- OCR, comprensión de documentos y diagramas.
- Seguimiento de objetos en vídeo (video tracking).
- Razonamiento sobre física contrafactual.
- Detección de ausencia significativa (objetos que deberían estar y no están).
- Inferencia de mirada e intención (gaze/intent).
- Evaluación de riesgo causal en escenas.
- Consultas SQL sobre píxeles (sql_over_pixels).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Automatización de control de calidad visual en líneas de producción: el modelo puede realizar segmentación de vocabulario abierto y detección de ausencia significativa para verificar que todos los componentes esperados están presentes en una imagen capturada.
- Grounding de interfaces gráficas para agentes de automatización de escritorio: la tarea de GUI grounding (recompensa 0,972) permite localizar botones y campos en capturas de pantalla para pilotar aplicaciones mediante RPA.
- Análisis de documentos y digitalización: la tarea de OCR y diagramas alcanza recompensa 1,000, lo que lo hace adecuado para extraer información estructurada de facturas, formularios y esquemas técnicos.
- Monitorización de seguridad en vídeo: el seguimiento en vídeo y la evaluación de riesgo causal permiten identificar situaciones peligrosas en secuencias de vigilancia.
- Análisis de mirada e intención en estudios de usabilidad: la tarea gaze_intent (recompensa 0,479) permite inferir hacia dónde atiende un usuario en una interfaz o escena.
- Robótica y manipulación asistida: la estimación de profundidad 3D y los keypoints de pose proporcionan la información espacial necesaria para tareas de agarre y planificación de movimiento.
- Consultas analíticas sobre capturas de datos: la tarea sql_over_pixels permite extraer y consultar información tabular representada visualmente en imágenes, útil para análisis de paneles e informes escaneados.

## Benchmarks y rendimiento

Los datos disponibles son las recompensas (reward) y el porcentaje de formato válido (fmt%) medidos por el autor sobre las trece tareas, comparando el modelo base con el modelo ajustado en la ronda 2.

| Tarea | Recompensa base | Recompensa ajustada | Delta | fmt% base | fmt% ajustada |
|---|---|---|---|---|---|
| open_vocab_seg | 0,365 | 0,352 | -0,014 | 0 | 67 |
| referring_seg | 0,331 | 0,474 | +0,143 | 0 | 100 |
| pointing_count | 0,378 | 0,660 | +0,282 | 0 | 100 |
| pose_keypoints | 0,222 | 0,480 | +0,258 | 0 | 83 |
| gui_grounding | 0,191 | 0,972 | +0,781 | 0 | 100 |
| depth_3d | 0,077 | 0,475 | +0,398 | 0 | 100 |
| doc_ocr_diagram | 0,310 | 1,000 | +0,690 | 0 | 100 |
| video_tracking | 0,378 | 0,323 | -0,055 | 0 | 50 |
| counterfactual_physics | 0,263 | 0,764 | +0,500 | 0 | 100 |
| meaningful_absence | 0,386 | 0,841 | +0,456 | 0 | 100 |
| sql_over_pixels | 0,500 | 0,617 | +0,117 | 17 | 100 |
| gaze_intent | 0,100 | 0,479 | +0,379 | 0 | 100 |
| causal_hazard | 0,108 | 0,839 | +0,731 | 50 | 100 |
| **MACRO** | 0,278 | 0,637 | +0,359 | 5 | 92 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para los pesos (8,9B parámetros × 2 bytes), más el overhead de activaciones y del procesador de visión; se recomienda un mínimo de 24 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 9-10 GB; en 4 bits, en torno a 5-6 GB (estimaciones teóricas, no verificadas por el autor).
- GPU recomendadas: H100 o H200 para entrenamiento e inferencia de alta concurrencia; A100 80 GB para despliegues de producción; RTX 4090 (24 GB) para inferencia en BF16 de un solo usuario.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más en BF16, y en tarjetas de 8-12 GB con cuantización de 4 u 8 bits.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` y `AutoProcessor`; compatible con endpoints. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tareas de vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Super-Vision-Ministral3-8B | ~8,9B | no disponible | 13 tareas unificadas | Apache 2.0 | Hugging Face |
| Ministral-3-8B-Instruct-2512 (base) | ~8,9B | no disponible | Vision general, sin tareas especializadas | no disponible en la informacion | Hugging Face (Mistral) |
| Qwen2.5-VL-7B | ~7B | no disponible en la informacion | Vision general, grounding, OCR | Apache 2.0 | Hugging Face |
| InternVL2.5-8B | ~8B | no disponible en la informacion | Vision general, OCR, grounding | no disponible en la informacion | Hugging Face |

La comparación con alternativas se limita a categorías y licencias; no se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo registra descensos en dos tareas respecto al base: open_vocab_seg (-0,014) y video_tracking (-0,055), con un formato válido de solo el 50 % en video_tracking, lo que indica inestabilidad en esa tarea.
- El porcentaje de formato válido en pose_keypoints es del 83 %, por debajo del 100 % del resto de tareas ajustadas, lo que puede provocar salidas mal formadas en esa tarea.
- Los benchmarks presentados son recompensas internas del autor, no métricas estándar de la comunidad; no son directamente comparables con MMLU, HumanEval u otros.
- Riesgo de alucinación inherente a los modelos de lenguaje y visión; no se han documentado evaluaciones específicas de sesgo.
- No se dispone de información sobre idiomas soportados ni sobre el comportamiento multilingüe.
- No se dispone de información sobre la longitud de contexto efectiva.
- Aunque la licencia es Apache 2.0, el modelo base Ministral-3-8B-Instruct puede tener sus propias condiciones; conviene verificar la licencia del modelo base antes de un uso comercial.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validación de la comunidad.
- El repositorio ocupa 35,7 GB, lo que requiere espacio de almacenamiento considerable y ancho de banda para su descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rohanarun/Super-Vision-Ministral3-8B
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Herramienta Halo: `whitecircle/halo:hopper-1.3.0` (referenciada en la model card; no se proporciona URL directa)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
