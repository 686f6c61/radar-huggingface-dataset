# rohanarun/Super-Vision-Inkling2-Mini

## Resumen

Super-Vision-Inkling2-Mini es un adaptador PEFT LoRA publicado por rohanarun sobre el modelo base multimodal thinkingmachines/Inkling-2-Mini. No se trata de un modelo entrenado desde cero, sino de un ajuste fino orientado a unificar trece tareas de vision en un unico checkpoint conversacional de tipo image-text-to-text. El adaptador se distribuye en formato safetensors con la libreria peft y licencia Apache 2.0, y esta pensado para cargarse sobre los pesos base mediante PeftModel.

El interes del artefacto reside en su enfoque de curriculum en dos rondas: una primera ronda de SFT multimodal con las trece tareas unificadas y una segunda ronda dirigida a las tareas mas dificiles. Segun la model card, el adaptador combina ambas rondas con rango r=64 y lora_alpha=128, y reporta mejoras sustanciales frente al modelo base en tareas como doc_ocr_diagram, counterfactual_physics, gaze_intent y meaningful_absence, con un MACRO de recompensa que pasa de 0,105 a 0,556.

Es relevante ahora porque ejemplifica el patron de especializacion barata sobre modelos multimodales pequenos: un unico adaptador que cubre segmentacion, grounding, pose, profundidad, OCR, tracking de video, fisica contrafactual y SQL sobre pixeles, con un coste de entrenamiento acotado y despliegue sobre el modelo base. El repo ocupa aproximadamente 0,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre transformer multimodal image-text-to-text (modelo base thinkingmachines/Inkling-2-Mini) |
| Parametros totales | no disponible (el adaptador LoRA tiene r=64, lora_alpha=128; el recuento total depende del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de tipo PEFT sobre el checkpoint base thinkingmachines/Inkling-2-Mini, un modelo multimodal de entrada imagen-texto y salida de texto. El adaptador final combina las dos rondas de entrenamiento con r=64 y lora_alpha=128. La segunda ronda se entreno con LoRA de r=32 y alpha=64, tasa de aprendizaje 8e-05, 1,2 epocas y un dataset de curriculum dirigido denominado super_vision_13_r2/train.jsonl. El entrenamiento se realizo con Halo VLM SFT (whitecircle/halo:hopper-1.3.0) sobre plataformas Modal (GPU H200), Hugging Face y Halo, en el contexto de la competicion WhiteCircle Halo.

La innovacion principal no esta en la arquitectura del transformer subyacente, sino en la unificacion de trece tareas de vision bajo un unico adaptador conversacional y en el uso de un curriculum en dos rondas que primero cubre el espectro completo de tareas y despues refuerza las mas dificiles. Las tareas cubiertas incluyen segmentacion de vocabulario abierto, segmentacion referida, pointing y conteo, keypoints de pose, grounding de interfaces GUI, profundidad y 3D, documentos/OCR/diagramas, tracking de video, fisica contrafactual, ausencia significativa, mirada e intencion, riesgo causal y SQL sobre pixeles. No se detalla en la informacion disponible la composicion exacta del dataset, el numero de tokens de entrenamiento ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multimodal a partir de imagenes, heredada del modelo base image-text-to-text.
- Segmentacion de vocabulario abierto (open_vocab_seg) con recompensa ajustada de 0,208 y formato valido en el 33 % de los casos.
- Segmentacion referida (referring_seg) con recompensa de 0,179 y formato valido del 33 %.
- Pointing y conteo de objetos (pointing_count) con recompensa de 0,589 y formato valido del 100 %.
- Deteccion de keypoints de pose (pose_keypoints) con recompensa de 0,522 y formato valido del 83 %.
- Grounding de interfaces GUI (gui_grounding) con recompensa de 0,988 y formato valido del 100 %.
- Estimacion de profundidad y estructura 3D (depth_3d) con recompensa de 0,105 y formato valido del 17 %.
- Documentos, OCR y diagramas (doc_ocr_diagram) con recompensa de 0,986 y formato valido del 100 %.
- Tracking de video (video_tracking) con recompensa de 0,212 y formato valido del 17 %.
- Razonamiento sobre fisica contrafactual (counterfactual_physics) con recompensa de 0,741 y formato valido del 100 %.
- Deteccion de ausencia significativa (meaningful_absence) con recompensa de 0,790 y formato valido del 100 %.
- Inferencia de mirada e intencion (gaze_intent) con recompensa de 0,672 y formato valido del 100 %.
- Evaluacion de riesgo causal (causal_hazard) con recompensa de 0,627 y formato valido del 67 %.
- Consultas SQL sobre pixeles (sql_over_pixels) con recompensa de 0,611 y formato valido del 83 %.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de interfaces graficas: el adaptador alcanza 0,988 de recompensa y 100 % de formato valido en gui_grounding, por lo que puede localizar botones, campos y elementos de una pantalla para agentes de navegacion o RPA que operan sobre capturas de UI.
- Digitalizacion de documentos y diagramas: con 0,986 de recompensa y 100 % de formato valido en doc_ocr_diagram, es adecuado para extraer texto, tablas y relaciones de esquemas en facturas, informes o planos tecnicos.
- Analisis de escenas con fisica contrafactual: la recompensa de 0,741 en counterfactual_physics permite plantear preguntas del tipo "que pasaria si" sobre una imagen, util en simulacion, formacion o evaluacion de riesgos.
- Deteccion de ausencia significativa: con 0,790 en meaningful_absence, puede emplearse en inspeccion visual para senalar lo que falta en una escena, como un componente ausente en una linea de montaje o un articulo que no aparece en un inventario fotografiado.
- Analisis de mirada e intencion: la recompensa de 0,672 en gaze_intent lo hace util en estudios de usabilidad, analisis de atencion en retail o evaluacion de material formativo a partir de imagenes de personas.
- Evaluacion de riesgos causales: con 0,627 en causal_hazard, puede apoyar la revision de imagenes de seguridad laboral o vial para identificar situaciones potencialmente peligrosas y su causa probable.
- Consultas SQL sobre pixeles: con 0,611 de recompensa y 83 % de formato valido en sql_over_pixels, permite interrogar el contenido visual de una imagen mediante consultas estructuradas, util en analitica de paneles y capturas de dashboards.
- Conteo y localizacion de objetos: con 0,589 y formato valido del 100 % en pointing_count, sirve para inventarios visuales, control de stock por imagen o recuento de elementos en escenas controladas.
- Estimacion de pose: con 0,522 en pose_keypoints, puede emplearse en analisis ergonomico, deporte o animacion a partir de imagenes fijas.
- Segmentacion de vocabulario abierto y referida: aunque con recompensas mas bajas (0,208 y 0,179), permite prototipar mascaras y regiones de interes en flujos de anotacion asistida.

## Benchmarks y rendimiento

Los datos disponibles son recompensas de evaluacion del propio pipeline Halo, no benchmarks academicos estandar. Se presentan tal como los publica la model card, comparando el modelo base con el adaptador afinado en la segunda ronda para trece tareas.

| Tarea | Recompensa base | Recompensa afinada | Delta | Formato valido base (%) | Formato valido afinado (%) |
|---|---|---|---|---|---|
| open_vocab_seg | 0,000 | 0,208 | +0,208 | 0 | 33 |
| referring_seg | 0,000 | 0,179 | +0,179 | 0 | 33 |
| pointing_count | 0,150 | 0,589 | +0,439 | 0 | 100 |
| pose_keypoints | 0,000 | 0,522 | +0,522 | 0 | 83 |
| gui_grounding | 0,754 | 0,988 | +0,233 | 0 | 100 |
| depth_3d | 0,000 | 0,105 | +0,105 | 0 | 17 |
| doc_ocr_diagram | 0,000 | 0,986 | +0,986 | 0 | 100 |
| video_tracking | 0,000 | 0,212 | +0,212 | 0 | 17 |
| counterfactual_physics | 0,000 | 0,741 | +0,741 | 0 | 100 |
| meaningful_absence | 0,150 | 0,790 | +0,640 | 0 | 100 |
| sql_over_pixels | 0,150 | 0,611 | +0,461 | 0 | 83 |
| gaze_intent | 0,000 | 0,672 | +0,672 | 0 | 100 |
| causal_hazard | 0,167 | 0,627 | +0,460 | 0 | 67 |
| MACRO | 0,105 | 0,556 | +0,451 | 0 | 72 |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; depende del modelo base thinkingmachines/Inkling-2-Mini y de la precision elegida (bfloat16 en el ejemplo de uso). El adaptador en si ocupa aproximadamente 0,1 GB en safetensors.
- GPU recomendadas: no disponible en la informacion proporcionada. El entrenamiento se realizo en GPU H200 segun la model card, lo que no implica que la inferencia requiera ese hardware.
- Compatibilidad con GPU de consumo: no disponible; no se especifica el tamano del modelo base ni si cabe en tarjetas como RTX 4090 o RTX 3090.
- Opciones de despliegue: el ejemplo oficial usa transformers con AutoModelForImageTextToText, AutoProcessor y PeftModel. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El adaptador se evalua contra su propio modelo base (thinkingmachines/Inkling-2-Mini), cuyos parametros, contexto y rendimiento no se detallan. No se han encontrado en la informacion disponible alternativas de la misma categoria con las que establecer una comparacion fiable de parametros, contexto, rendimiento, licencia y disponibilidad.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Super-Vision-Inkling2-Mini | no disponible (adaptador LoRA) | no disponible | MACRO 0,556 en 13 tareas Halo | apache-2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | MACRO 0,105 en 13 tareas Halo | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El artefacto es un adaptador LoRA, no un modelo autonomo: requiere cargar el modelo base thinkingmachines/Inkling-2-Mini y la version de transformers y peft compatibles con el ejemplo de uso.
- Las recompensas son bajas en varias tareas: depth_3d (0,105) y video_tracking (0,212) estan lejos de un rendimiento fiable, y open_vocab_seg (0,208) y referring_seg (0,179) presentan formato valido en solo el 33 % de los casos.
- El formato valido no es del 100 % en varias tareas (pose_keypoints 83 %, sql_over_pixels 83 %, causal_hazard 67 %, open_vocab_seg y referring_seg 33 %, depth_3d y video_tracking 17 %), lo que implica salidas mal formadas en produccion y necesidad de validacion y reintentos.
- No se documentan sesgos conocidos, composicion del dataset de entrenamiento ni evaluaciones de robustez; el riesgo de alucinacion no esta cuantificado en la informacion disponible.
- No se especifican los idiomas soportados ni la longitud de contexto, por lo que no se puede garantizar cobertura multilingue ni conversaciones de contexto largo.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de un modelo base conviene verificar la licencia y condiciones de thinkingmachines/Inkling-2-Mini antes de desplegar en produccion.
- El repo tiene 0 descargas y 0 likes, y fue creado y actualizado en diciembre de 2026 segun los metadatos; se trata de un artefacto de competicion sin validacion externa conocida.
- El modelo se entreno en el marco de la competicion WhiteCircle Halo, por lo que su evaluacion esta ligada a las metricas y al formato de dicho pipeline y puede no transferir directamente a otros entornos.

## Enlaces

- Hugging Face: https://huggingface.co/rohanarun/Super-Vision-Inkling2-Mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Halo (whitecircle/halo:hopper-1.3.0): no disponible como URL en la informacion proporcionada
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada
