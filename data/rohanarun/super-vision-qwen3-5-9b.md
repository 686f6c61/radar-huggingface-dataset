# rohanarun/Super-Vision-Qwen3.5-9B

## Resumen

Super-Vision-Qwen3.5-9B es un modelo de vision-lenguaje desarrollado por rohanarun, obtenido mediante un fine-tuning con LoRA sobre Qwen/Qwen3.5-9B y posterior fusion de pesos (merge_and_unload). El resultado es un checkpoint autonomo de aproximadamente 9.410 millones de parametros que unifica trece tareas de vision bajo una sola interfaz de image-text-to-text, incluyendo segmentacion de vocabulario abierto, segmentacion referida, pointing y conteo, keypoints de pose, grounding de interfaces graficas, profundidad y 3D, OCR y diagramas, seguimiento en video, fisica contrafactual, deteccion de ausencia significativa, gaze e intencion, riesgo causal y consultas SQL sobre pixeles.

El modelo se entreno con Halo SFT en el marco de la competicion WhiteCircle Halo, usando la plataforma Modal con GPUs H200. Su relevancia radica en que agrupa en un unico modelo tareas que habitualmente requieren pipelines especializados separados (detectores, segmentadores, modelos de pose, OCR, etc.), lo que simplifica el despliegue en entornos donde se necesita percepcion visual heterogenea con un solo endpoint.

La licencia es Apache 2.0 y los pesos se distribuyen en formato safetensors con la libreria transformers. El repositorio ocupa 37,7 GB e incluye los pesos completos en bf16 de la ronda 1; los pesos de la ronda 2 no se subieron a Hugging Face por limites de almacenamiento privado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Qwen3.5-9B con adaptadores LoRA fusionados |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-9B |
| Tamano del repositorio | 37,7 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal de aproximadamente 9.400 millones de parametros, sobre el que se aplico un fine-tuning supervisado (SFT) con LoRA de rango 32 y alpha 64, tasa de aprendizaje 6e-5 y 1,2 epocas. El entrenamiento se realizo en la plataforma Modal sobre GPUs H200 y utilizo el dataset privado rohanarun/Super-Vision-13-dataset. Los adaptadores LoRA se fusionaron posteriormente con merge_and_unload para producir un checkpoint autonomo con pesos completos.

El proceso consta de dos rondas. La ronda 1 partio de un checkpoint intermedio (stage-2 SMPO-merged E4B donde aplicaba) y la ronda 2 (curriculum) ejecuto 1.196 pasos sobre 8.127 filas de entrenamiento, partiendo del checkpoint fusionado de la ronda 1. Los pesos de la ronda 2 en bf16 se almacenaron en el volumen de Modal `halo-gemma4-seg`, mientras que el repositorio de Hugging Face mantiene los pesos de la ronda 1. No se detallan en la informacion disponible la composicion exacta del dataset, el numero de tokens de entrenamiento ni si se aplicaron etapas de RLHF o DPO adicionales.

## Capacidades

- Segmentacion de vocabulario abierto (open-vocab segmentation) con recompensa ajustada de 0,277 frente a 0,000 del modelo base.
- Segmentacion referida (referring segmentation) guiada por lenguaje natural, con recompensa de 0,602.
- Pointing y conteo de objetos, con recompensa de 0,686 y 100 % de formato valido.
- Estimacion de keypoints de pose, con recompensa de 0,681.
- Grounding de interfaces graficas (GUI grounding) para localizar elementos en pantallas, con recompensa de 0,996.
- Analisis de profundidad y 3D, con recompensa de 0,437.
- OCR, procesamiento de documentos y diagramas, con recompensa de 1,000.
- Seguimiento de objetos en video (video tracking), con recompensa de 0,390.
- Razonamiento sobre fisica contrafactual, con recompensa de 0,990.
- Deteccion de ausencia significativa (meaningful absence), con recompensa de 0,967.
- Inferencia de gaze e intencion, con recompensa de 0,709.
- Evaluacion de riesgo causal (causal hazard), con recompensa de 0,956.
- Consultas SQL sobre pixeles (sql_over_pixels), con recompensa de 0,684.
- Capacidad conversacional multimodal (etiqueta conversational) y soporte de endpoints compatibles.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Automatizacion de control de calidad visual en fabricacion: el modelo puede segmentar piezas con vocabulario abierto y detectar ausencias significativas (meaningful_absence, recompensa 0,967) para identificar componentes faltantes en lineas de montaje sin necesidad de un detector entrenado por producto.
- Accesibilidad y analisis de documentos: con OCR y diagramas a recompensa 1,000, puede extraer texto estructurado de facturas, formularios e infografias y responder preguntas sobre su contenido en un unico paso.
- Automatizacion de pruebas de interfaz (UI testing): el GUI grounding con recompensa 0,996 permite localizar botones, campos y menus a partir de descripciones en lenguaje natural, util para generar scripts de test end-to-end sobre capturas de pantalla.
- Analisis de video para vigilancia o deporte: el seguimiento de objetos en video (recompensa 0,390) y la estimacion de pose (0,681) permiten monitorizar trayectorias y posturas, aunque el rendimiento en tracking es el mas bajo de las trece tareas.
- Analisis de riesgo en entornos industriales o de conduccion: la evaluacion de causal hazard (0,956) y la fisica contrafactual (0,990) permiten razonar sobre escenarios peligrosos a partir de una imagen, por ejemplo que ocurriria si un objeto cae o si un operario se aproxima a una zona de riesgo.
- Analisis de atencion e intencion en estudios de usabilidad: gaze_intent (0,709) permite inferir hacia donde mira un usuario y que pretende hacer, util para investigacion de experiencia de usuario sobre grabaciones de pantalla.
- Consultas analiticas sobre capturas de dashboards: sql_over_pixels (0,684) permite formular preguntas tipo SQL sobre graficos e imagenes de paneles, extrayendo valores y relaciones sin un pipeline OCR-tabla separado.

## Benchmarks y rendimiento

Los datos disponibles son recompensas internas por tarea del autor (base frente a ajustado) sobre las trece tareas del curriculum, no benchmarks publicos estandar como MMLU o HumanEval.

| Tarea | Recompensa base | Recompensa ajustada | Delta | Formato base % | Formato ajustado % |
|---|---|---|---|---|---|
| open_vocab_seg | 0,000 | 0,277 | +0,277 | 0 | 33 |
| referring_seg | 0,000 | 0,602 | +0,602 | 0 | 83 |
| pointing_count | 0,000 | 0,686 | +0,686 | 0 | 100 |
| pose_keypoints | 0,107 | 0,681 | +0,574 | 0 | 83 |
| gui_grounding | 0,000 | 0,996 | +0,996 | 0 | 100 |
| depth_3d | 0,355 | 0,437 | +0,082 | 0 | 100 |
| doc_ocr_diagram | 0,000 | 1,000 | +1,000 | 0 | 100 |
| video_tracking | 0,277 | 0,390 | +0,113 | 0 | 50 |
| counterfactual_physics | 0,214 | 0,990 | +0,776 | 0 | 100 |
| meaningful_absence | 0,134 | 0,967 | +0,833 | 0 | 100 |
| sql_over_pixels | 0,250 | 0,684 | +0,434 | 0 | 100 |
| gaze_intent | 0,098 | 0,709 | +0,611 | 0 | 100 |
| causal_hazard | 0,333 | 0,956 | +0,622 | 50 | 100 |
| MACRO | 0,136 | 0,721 | +0,585 | 4 | 88 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 19-20 GB solo para pesos (9.410 millones de parametros a 2 bytes), mas memoria para activaciones y cache KV, lo que situa el minimo practico en 24 GB.
- GPU recomendadas: H200 o H100 para entrenamiento e inferencia de alta concurrencia; A100 40/80 GB para despliegue en servidor; RTX 4090 (24 GB) puede alojar el modelo en bf16 con margen ajustado para imagenes de resolucion moderada.
- Cabe en GPU de consumo: si, en RTX 4090 de 24 GB en bf16 con contexto limitado; en GPUs de 16 GB seria necesario cuantizar, aunque no se documentan pesos GGUF ni cuantizaciones oficiales.
- Opciones de despliegue: transformers con AutoModelForImageTextToText y AutoProcessor (ruta oficial documentada); vLLM, TGI, llama.cpp u Ollama no se mencionan en la informacion disponible, y la ausencia de pesos GGUF limita el uso directo en llama.cpp y Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Super-Vision-Qwen3.5-9B | 9.410 M | no disponible | 13 tareas de vision unificadas | Apache 2.0 | Hugging Face (pesos ronda 1) |
| Qwen/Qwen3.5-9B (base) | 9.400 M aprox. | no disponible | VLM generalista | no disponible en la informacion | Hugging Face |
| Modelos especializados por tarea (detectores, segmentadores, OCR) | variable | no aplica | Una tarea por modelo | variable | variable |

La comparacion cuantitativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada; el unico punto de referencia publicado es el propio modelo base, frente al que el ajuste mejora el MACRO de 0,136 a 0,721.

## Limitaciones y advertencias

- El modelo se ha evaluado con recompensas internas del autor, no con benchmarks publicos independientes, por lo que la comparabilidad con otros modelos es limitada.
- El rendimiento en video_tracking (0,390) y open_vocab_seg (0,277) es notablemente inferior al de otras tareas, con solo 50 % y 33 % de formato valido respectivamente; no es fiable como sistema de seguimiento o segmentacion de produccion sin validacion adicional.
- El dataset de entrenamiento es privado y no se documenta su composicion, lo que impide evaluar sesgos de dominio, geograficos o demograficos.
- No se especifican los idiomas soportados; el comportamiento multilingue no esta garantizado.
- No se documenta la longitud de contexto, lo que impide planificar cargas con muchas imagenes o videos largos.
- Los pesos publicados en Hugging Face corresponden a la ronda 1; los de la ronda 2 (con curriculum adicional) solo estan en el volumen de Modal del autor, de modo que el modelo del repositorio no es el checkpoint final entrenado.
- Riesgo de alucinacion inherente a los modelos de lenguaje: las descripciones de escenas, coordenadas o valores extraidos de documentos pueden ser plausibles pero incorrectas, especialmente en tareas de bajo formato valido.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B puede tener condiciones adicionales que conviene verificar antes de desplegar en produccion.
- El repositorio no tiene descargas ni likes y fue creado en diciembre de 2026, por lo que no existe validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rohanarun/Super-Vision-Qwen3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento (privado): rohanarun/Super-Vision-13-dataset
- Competicion WhiteCircle Halo: no disponible como enlace en la informacion proporcionada
- Entorno de entrenamiento Halo (`whitecircle/halo:hopper-1.3.0`): no disponible como enlace en la informacion proporcionada
