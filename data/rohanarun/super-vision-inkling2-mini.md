# rohanarun/Super-Vision-Inkling2-Mini

## Resumen

Super-Vision-Inkling2-Mini es un adaptador PEFT LoRA publicado por rohanarun sobre el modelo multimodal `thinkingmachines/Inkling-2-Mini`. No es un modelo completo, sino un conjunto de pesos LoRA (r=96, lora_alpha=192) que se combinan matematicamente a partir de tres rondas de ajuste supervisado (SFT) y que dotan al modelo base de una interfaz unificada de vision "token-native" sobre un rango JSON de `[0, 1000]`. El adaptador convierte al modelo base en un sistema capaz de resolver 13 tareas visuales distintas bajo un mismo formato de salida.

El adaptador esta pensado para la competicion WhiteCircle Halo y se entreno con la herramienta Halo (`whitecircle/halo:hopper-1.3.0`) sobre una GPU NVIDIA H200 de 141 GB. El repositorio ocupa 0,2 GB y se distribuye con licencia Apache 2.0. Su relevancia actual reside en que unifica tareas tradicionalmente separadas (segmentacion open-vocab, grounding de GUI, keypoints de pose, OCR de documentos, seguimiento en video, fisica contrafactual o SQL sobre pixeles) en un unico formato de tokens, lo que simplifica pipelines de vision por computador.

El modelo base sobre el que se aplica es `thinkingmachines/Inkling-2-Mini`, del que no se dispone de especificaciones tecnicas detalladas en la informacion proporcionada (parametros, contexto, arquitectura exacta). Por tanto, muchos datos de la ficha se marcan como "no disponible" y se limitan a lo que documenta la model card del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre `thinkingmachines/Inkling-2-Mini` (arquitectura del base no disponible) |
| Parametros totales | No disponible (adaptador LoRA: r=96, lora_alpha=192) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors, base en bfloat16 segun ejemplo de uso) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA) |
| Tamano del repositorio | 0,2 GB |
| Modelo base | `thinkingmachines/Inkling-2-Mini` |
| Pipeline | image-text-to-text |
| Fecha de creacion | 2026-12-04 |
| Ultima actualizacion | 2026-12-10 |

## Arquitectura y entrenamiento

El adaptador se construye mediante tres rondas secuenciales de SFT con LoRA sobre el modelo base. Cada ronda usa `r=32, alpha=64` sobre las proyecciones `self_attn` de la torre de texto, con EP1 y los expertos congelados (lo que sugiere que el modelo base emplea una arquitectura tipo mixture-of-experts, aunque no se detalla). Las tres rondas se combinan matematicamente en un unico adaptador exacto `r=96, lora_alpha=192`, con una diferencia maxima de pesos verificada de `0.00195` (1 ULP en bfloat16).

Las rondas se estructuran asi: la primera cubre las 13 tareas unificadas; la segunda aplica un sobremuestreo de tareas dificiles; la tercera pule segmentacion, profundidad 3D y video. El dataset de entrenamiento es `rohanarun/Super-Vision-13-dataset`. No se especifica el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal es la interfaz "token-native" sobre un rango JSON de `[0, 1000]`, que permite expresar coordenadas, mascaras y estructuras de forma unificada en tokens de texto.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre imagenes y video.
- Segmentacion open-vocabulary (`open_vocab_seg`).
- Segmentacion referida por lenguaje natural (`referring_seg`).
- Pointing y conteo de objetos (`pointing_count`).
- Deteccion de keypoints de pose (`pose_keypoints`).
- Grounding de interfaces graficas (`gui_grounding`), util para agentes que operan GUIs.
- Estimacion de profundidad y estructuras 3D (`depth_3d`).
- OCR de documentos y comprension de diagramas (`doc_ocr_diagram`).
- Seguimiento de objetos en video (`video_tracking`).
- Razonamiento de fisica contrafactual (`counterfactual_physics`).
- Deteccion de ausencia significativa (`meaningful_absence`).
- Inferencia de mirada e intencion (`gaze_intent`).
- Deteccion de riesgos causales (`causal_hazard`).
- Consultas SQL sobre pixeles (`sql_over_pixels`).
- Salida estructurada en JSON con coordenadas normalizadas en `[0, 1000]`.
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Anotacion automatica de datasets de vision: el adaptador puede generar mascaras de segmentacion open-vocab y referida en formato JSON sobre `[0, 1000]`, lo que permite preetiquetar imagenes para entrenamiento humano en pipelines de data labeling.
- Automatizacion de interfaces graficas: con `gui_grounding` (recompensa 0.9874 en el conjunto held-out) el modelo localiza elementos de UI a partir de instrucciones en lenguaje natural, adecuado para agentes RPA o testing de aplicaciones.
- Digitalizacion de documentos: la tarea `doc_ocr_diagram` alcanza 0.9772 de recompensa, lo que lo hace util para extraer texto y estructura de facturas, formularios y diagramas tecnicos.
- Analisis de video para vigilancia o deporte: `video_tracking` y `pose_keypoints` permiten seguir objetos y articular esqueletos en secuencias de video, con aplicacion en analisis deportivo o monitorizacion.
- Analisis de riesgo en entornos industriales: `causal_hazard` y `counterfactual_physics` permiten detectar situaciones peligrosas o evaluar que ocurriria bajo cambios hipoteticos en la escena.
- Analitica visual interactiva: `sql_over_pixels` permite formular consultas tipo SQL sobre contenido de imagen, util para dashboards que responden a preguntas sobre tablas o graficos escaneados.
- Investigacion en percepcion visual unificada: sirve como referencia para estudiar como un unico adaptador LoRA puede cubrir 13 tareas heterogeneas con un formato de salida comun.

## Benchmarks y rendimiento

Resultados del conjunto held-out "Full-146" (base vs. adaptador afinado, `max_new_tokens=1024`, `temperature=0.0`):

| Tarea | n | Recompensa base | Recompensa afinada | Delta | Formato base % | Formato afinado % |
|---|---:|---:|---:|---:|---:|---:|
| open_vocab_seg | 12 | 0.0000 | 0.2805 | +0.2805 | 0.0% | 41.7% |
| referring_seg | 12 | 0.0000 | 0.4632 | +0.4632 | 0.0% | 75.0% |
| pointing_count | 12 | 0.0750 | 0.6435 | +0.5685 | 0.0% | 100.0% |
| pose_keypoints | 12 | 0.0000 | 0.5724 | +0.5724 | 0.0% | 100.0% |
| gui_grounding | 12 | 0.5649 | 0.9874 | +0.4225 | 0.0% | 100.0% |
| depth_3d | 12 | 0.0000 | 0.3357 | +0.3357 | 0.0% | 66.7% |
| doc_ocr_diagram | 12 | 0.0000 | 0.9772 | +0.9772 | 0.0% | 100.0% |
| video_tracking | 12 | 0.0000 | 0.4170 | +0.4170 | 0.0% | 50.0% |
| counterfactual_physics | 10 | 0.0000 | 0.8678 | +0.8678 | 0.0% | 100.0% |
| meaningful_absence | 10 | 0.0900 | 0.7960 | +0.7060 | 0.0% | 100.0% |
| sql_over_pixels | 10 | 0.0900 | 0.6216 | +0.5316 | 0.0% | 80.0% |
| gaze_intent | 10 | 0.0000 | 0.3643 | +0.3643 | 0.0% | 100.0% |
| causal_hazard | 10 | 0.1000 | 0.5861 | +0.4861 | 0.0% | 60.0% |
| **MACRO (13 tareas)** | **146** | **0.0708** | **0.6087** | **+0.5379 (8,60x)** | **0.0%** | **82.6%** |

- Pass@0.7 macro: 6,7% -> 50,1% (+43,46 pp).
- Recompensa micro (N=146): 0,0718 -> 0,6060 (+53,43 pp).
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del modelo base; el adaptador LoRA anade una sobrecarga minima, ~0,2 GB en bfloat16).
- El entrenamiento se realizo en 1x NVIDIA H200 de 141 GB.
- No se especifican GPU recomendadas para inferencia ni si cabe en GPU de consumo.
- Opciones de despliegue: el ejemplo oficial usa `transformers` (`AutoModelForImageTextToText`) y `peft` (`PeftModel`). No se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El adaptador se aplica sobre `thinkingmachines/Inkling-2-Mini`, pero no se detallan sus especificaciones tecnicas (parametros, contexto, benchmarks) ni las de alternativas de la misma categoria. Por tanto, la comparativa se marca como no disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Super-Vision-Inkling2-Mini | No disponible | No disponible | MACRO 0.6087 en Full-146 | Apache 2.0 | Hugging Face |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Al ser un adaptador LoRA, requiere cargar el modelo base `thinkingmachines/Inkling-2-Mini`; no funciona de forma autonoma.
- El conjunto de evaluacion es pequeno (n=10-12 por tarea, 146 en total), por lo que las metricas tienen alta varianza y no deben interpretarse como rendimiento robusto en produccion.
- La recompensa macro de 0.6087 indica margen de mejora amplio; tareas como `open_vocab_seg` (0.2805), `depth_3d` (0.3357), `gaze_intent` (0.3643) y `video_tracking` (0.4170) siguen siendo debiles.
- El formato de salida es critico: en el modelo base el cumplimiento de formato era 0,0% en todas las tareas; el adaptador lo eleva al 82,6% macro, pero un 17,4% de fallos de formato implica riesgo de respuestas no parseables.
- No se documentan sesgos conocidos, pero al ser un modelo visual hereda los sesgos del dataset de entrenamiento (`rohanarun/Super-Vision-13-dataset`), cuya composicion no se detalla.
- Riesgo de alucinacion en tareas de grounding y OCR, especialmente en escenas complejas o documentos de baja calidad.
- No se especifican idiomas soportados; la interfaz es JSON con tokens numericos, pero la comprension linguistica depende del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `thinkingmachines/Inkling-2-Mini`, que no se detalla en la informacion disponible.
- El adaptador se publica en el contexto de una competicion (WhiteCircle Halo) y no se ha validado en entornos de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rohanarun/Super-Vision-Inkling2-Mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/rohanarun/Super-Vision-13-dataset
- Repositorio Halo: https://github.com/whitecircle/halo
- Imagen de Halo usada: `whitecircle/halo:hopper-1.3.0`
