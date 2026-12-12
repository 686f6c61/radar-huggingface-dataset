# rohanarun/Super-Vision-Ministral3-8B

## Resumen

Super-Vision-Ministral3-8B es un modelo multimodal de tipo image-text-to-text obtenido mediante el ajuste fino supervisado (SFT con LoRA) del modelo Mistral Ministral-3-8B-Instruct-2512-BF16. Lo desarrolla el usuario rohanarun en el contexto de la competicion WhiteCircle Halo, y su proposito es unificar trece tareas de vision por computador en un unico modelo generativo que emite respuestas estructuradas en JSON con coordenadas normalizadas en el rango [0, 1000]. Frente al modelo base, que practicamente no producia salidas con formato valido (4,6 % de formato correcto), el modelo ajustado alcanza un 93,5 % de formato correcto y multiplica por 2,35 la recompensa macro en el conjunto de evaluacion retenido de 146 ejemplos.

El modelo conserva la torre de vision Pixtral del base (congelada durante el entrenamiento) y anade adaptadores LoRA sobre las proyecciones del modelo de lenguaje, que posteriormente se fusionan en pesos bf16 independientes. Con 8.918.026.240 parametros totales, un contexto de entrenamiento de 6144 tokens y licencia Apache 2.0, se posiciona como una opcion practica para tareas de segmentacion, grounding, pose, OCR y razonamiento visual en produccion, aunque su adopcion es todavia muy limitada (31 descargas y ningun like en el momento de la consulta).

La relevancia actual reside en su enfoque "token-native": en lugar de depender de cabezas especializadas por tarea, el modelo expresa todas las salidas (mascaras, puntos, cajas, keypoints, SQL) como texto JSON con coordenadas enteras, lo que simplifica el despliegue y permite reutilizar infraestructura de inferencia de modelos de lenguaje estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de vision Pixtral + modelo de lenguaje Ministral-3-8B), ajuste LoRA fusionado |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 6144 tokens (max_length de entrenamiento); contexto nativo del base no confirmado en la informacion disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Instruct-2512-BF16, un transformer multimodal con torre de vision Pixtral y un modelo de lenguaje de 8B parametros. El ajuste se realizo en tres rondas secuenciales de SFT con LoRA usando el framework Halo (imagen `whitecircle/halo:hopper-1.3.0`): una primera ronda unificada de las trece tareas, una segunda con sobremuestreo de tareas dificiles y una tercera de pulido dirigido en segmentacion, pose, video, gaze y razonamiento. Los adaptadores se aplicaron con `r=32, alpha=64` sobre las proyecciones del `language_model`, manteniendo congelada la torre de vision, con `max_length=6144` y `packing=false`. Posteriormente se fusionaron mediante `merge_and_unload` en pesos bf16 independientes.

El dataset de entrenamiento es `rohanarun/Super-Vision-13-dataset`, que cubre trece tareas: segmentacion de vocabulario abierto, segmentacion referida, pointing y conteo, keypoints de pose, grounding de GUI, profundidad y 3D, documentos/OCR/diagramas, tracking en video, fisica contrafactual, ausencia significativa, gaze e intencion, peligro causal y SQL sobre pixeles. La innovacion principal es la representacion token-native de todas las salidas como JSON con coordenadas en el rango [0, 1000], lo que unifica tareas heterogeneas bajo un mismo formato generativo. No se documentan fases de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre imagenes.
- Segmentacion de vocabulario abierto y segmentacion referida (referring segmentation) con salida en JSON.
- Pointing y conteo de objetos.
- Estimacion de keypoints de pose.
- Grounding de interfaces graficas (GUI grounding) para localizar elementos en capturas de pantalla.
- Estimacion de profundidad y comprension 3D.
- Procesamiento de documentos, OCR y diagramas.
- Tracking de objetos en video.
- Razonamiento sobre fisica contrafactual.
- Deteccion de ausencia significativa (objetos que deberian estar y no estan).
- Inferencia de gaze e intencion.
- Evaluacion de peligro causal.
- Consultas SQL sobre pixeles (sql_over_pixels).
- Salida estructurada en JSON con coordenadas normalizadas en [0, 1000].
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente.
- Capacidades multilingues: no disponible.

## Casos de uso

- Grounding de GUI para automatizacion de pruebas: el modelo localiza elementos de interfaz con una recompensa de 0,9206 en la tarea `gui_grounding`, lo que permite integrarlo en pipelines de test end-to-end que necesitan identificar botones, campos y menus a partir de capturas de pantalla.
- Digitalizacion de documentos y OCR estructurado: con recompensa 1,0000 en `doc_ocr_diagram`, resulta adecuado para extraer texto, tablas y relaciones de diagramas en flujos de captura documental.
- Analisis de video para vigilancia o deporte: la tarea `video_tracking` (recompensa 0,3354) permite seguir objetos a lo largo de fotogramas, util para conteo de personas o seguimiento de balones, asumiendo que es la tarea con menor rendimiento relativo.
- Segmentacion interactiva en herramientas de edicion: las tareas `open_vocab_seg` (0,4906) y `referring_seg` (0,5330) habilitan seleccion por lenguaje natural ("la taza roja") en aplicaciones de retoque o anotacion.
- Analisis de pose para ergonomia o fitness: con `pose_keypoints` (0,4618) se pueden extraer esqueletos articulares de imagenes para evaluar posturas.
- Deteccion de riesgos en entornos industriales: la tarea `causal_hazard` (0,8782) permite identificar situaciones peligrosas, como objetos en zonas de paso, en imagenes de planta.
- Razonamiento fisico para robotica o simulacion: `counterfactual_physics` (0,8030) y `depth_3d` (0,4845) aportan estimaciones de profundidad y plausibilidad fisica utiles en planificacion de manipulacion.
- Consultas analiticas sobre imagenes de dashboards: `sql_over_pixels` (0,5836) permite traducir preguntas a consultas SQL sobre datos visualizados en graficos.

## Benchmarks y rendimiento

Resultados en el conjunto retenido Full-146 (base frente a la ronda 3 ajustada, `max_new_tokens=1024`, `temperature=0.0`):

| Tarea | n | Recompensa base | Recompensa ajustada | Delta | Formato base % | Formato ajustado % |
|---|---:|---:|---:|---:|---:|---:|
| open_vocab_seg | 12 | 0,3739 | 0,4906 | +0,1167 | 0,0 | 91,7 |
| referring_seg | 12 | 0,3496 | 0,5330 | +0,1834 | 0,0 | 91,7 |
| pointing_count | 12 | 0,3841 | 0,6254 | +0,2413 | 0,0 | 100,0 |
| pose_keypoints | 12 | 0,1935 | 0,4618 | +0,2683 | 0,0 | 91,7 |
| gui_grounding | 12 | 0,2534 | 0,9206 | +0,6673 | 0,0 | 100,0 |
| depth_3d | 12 | 0,1258 | 0,4845 | +0,3588 | 0,0 | 100,0 |
| doc_ocr_diagram | 12 | 0,3062 | 1,0000 | +0,6938 | 0,0 | 100,0 |
| video_tracking | 12 | 0,2838 | 0,3354 | +0,0517 | 0,0 | 50,0 |
| counterfactual_physics | 10 | 0,3124 | 0,8030 | +0,4906 | 0,0 | 100,0 |
| meaningful_absence | 10 | 0,2611 | 0,6999 | +0,4388 | 0,0 | 100,0 |
| sql_over_pixels | 10 | 0,4699 | 0,5836 | +0,1137 | 10,0 | 90,0 |
| gaze_intent | 10 | 0,0681 | 0,4582 | +0,3900 | 0,0 | 100,0 |
| causal_hazard | 10 | 0,1449 | 0,8782 | +0,7333 | 50,0 | 100,0 |
| MACRO (13 tareas) | 146 | 0,2713 | 0,6365 | +0,3652 (2,35x) | 4,6 | 93,5 |

- Pass@0,7 macro: 6,3 % a 44,9 % (+38,59 pp).
- Recompensa micro (N=146): 0,2726 a 0,6332 (+36,05 pp).
- No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 18 GB para los pesos (8,9B parametros a 2 bytes), mas overhead de activaciones y cache KV; se recomienda al menos 24 GB.
- GPU recomendadas: NVIDIA H200 (usada en el entrenamiento, 141 GB), A100 40/80 GB, H100; para inferencia en bf16, una RTX 4090 (24 GB) puede ser suficiente con cuidado en la longitud de contexto.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) o RTX 3090 (24 GB) en bf16; en GPUs de 16 GB requeriria cuantizacion, no documentada oficialmente.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText`), vLLM y TGI no estan confirmados en la informacion disponible; al no publicarse GGUF, llama.cpp y Ollama no son opciones directas sin conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Super-Vision-Ministral3-8B | 8,9B | 6144 (entrenamiento) | Vision unificada 13 tareas, salida JSON | Apache 2.0 | Hugging Face (31 descargas) |
| Mistralai/Ministral-3-8B-Instruct-2512 | ~8B | no disponible | Multimodal generalista | no disponible | Hugging Face |
| Modelos de segmentacion especializados (p. ej. SAM 2) | no disponible | no aplica | Segmentacion pura | no disponible | no disponible |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada; el modelo base Ministral-3-8B-Instruct sirve como referencia directa, ya que los benchmarks presentados comparan ambos.

## Limitaciones y advertencias

- El conjunto de evaluacion es pequeno (146 ejemplos, 10-12 por tarea), por lo que las recompensas tienen alta varianza e intervalos de confianza amplios (macro entre 59,8 % y 67,5 %).
- La tarea `video_tracking` solo alcanza un 50 % de formato valido y una recompensa de 0,3354, lo que la hace poco fiable en produccion.
- La tarea `gaze_intent` parte de una recompensa base muy baja (0,0681) y, aunque mejora, sigue siendo una capacidad debil.
- Riesgo de alucinacion en tareas de razonamiento visual (fisica contrafactual, peligro causal) no cuantificado.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; el modelo base es multilingue, pero el ajuste se realizo sobre un dataset del que no se especifica composicion linguistica.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El modelo se entreno en el contexto de una competicion; no hay evidencia de validacion externa ni de uso en produccion.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware modesto.
- El formato de salida JSON con coordenadas en [0, 1000] exige un parser especifico en el cliente; no es un formato estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rohanarun/Super-Vision-Ministral3-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/rohanarun/Super-Vision-13-dataset
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Framework Halo: https://github.com/whitecircle/halo
- Competicion WhiteCircle Halo: no disponible (no se proporciona URL directa)
