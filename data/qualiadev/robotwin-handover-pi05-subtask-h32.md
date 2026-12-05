# qualiadev/robotwin-handover-pi05-subtask-h32

## Resumen

qualiadev/robotwin-handover-pi05-subtask-h32 es un fine-tune del modelo vision-language-action pi0.5 (pi05) de Physical Intelligence, publicado por el usuario qualiadev sobre la libreria openpi. Se trata de una variante jerarquica que primero genera la subtarea del experto y despues las acciones, entrenada sobre 50 demostraciones de la tarea handover_block del simulador RoboTwin 2.0 con el embodiment aloha-agilex.

El modelo resuelve un problema muy acotado: servir como referencia reproducible para evaluar politicas de investigacion (q-research) en RoboTwin, un benchmark de manipulacion bimanual. No es un modelo de proposito general ni un asistente conversacional: es un checkpoint de investigacion para el control de un robot simulado con acciones delta en espacio articular.

El checkpoint final corresponde al paso 9999 del entrenamiento y acepta un conjunto cerrado de 17 prompts en ingles que describen la misma tarea con formulaciones distintas. Su relevancia es limitada fuera del contexto de evaluacion en simulacion, y su licencia "other" exige revisar los terminos del modelo base antes de cualquier uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | vision-language-action (pi0.5, variante jerarquica subtarea-accion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible (prompts de entrenamiento en ingles) |
| Licencia | other |
| Formato de pesos | safetensors |
| Modelo base | lerobot/pi05_base |
| Libreria | openpi |
| Embodiment | aloha_agilex (dos brazos, camaras head y dos wrist) |
| Tipo de acciones | delta en espacio articular (joint-space) |
| Checkpoint | paso 9999 |
| Tamano del repositorio | 122,8 GB |

## Arquitectura y entrenamiento

El modelo parte de pi05_base, la familia pi0.5 de Physical Intelligence, que combina un backbone vision-language con un decodificador de acciones. En esta variante el modelo es jerarquico: primero emite la etapa o subtarea del experto y despues genera la secuencia de acciones. Las acciones se representan como deltas en espacio articular para el robot aloha_agilex, con observaciones de tres camaras (base_0_rgb, left_wrist_0_rgb y right_wrist_0_rgb).

El entrenamiento es un fine-tune sobre el dataset qualiadev/robotwin2-handover-block-clean50-subtasks, compuesto por 50 demostraciones expertas de la tarea handover_block en RoboTwin 2.0, en escenas limpias sin aleatorizacion y en simulacion. Cada frame del dataset va asociado a uno de los 17 prompts en ingles que describen la misma tarea; el servidor de inferencia rechaza cualquier prompt que no sea exactamente uno de esos. No se dispone de informacion sobre numero de tokens, composicion completa del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de acciones de control bimanual en espacio articular para el robot simulado aloha_agilex.
- Descomposicion jerarquica: generacion de la subtarea del experto seguida de la prediccion de acciones.
- Percepcion multimodal con tres camaras (vista frontal y dos munecas).
- Condicionamiento por lenguaje natural limitado a 17 prompts predefinidos en ingles.
- Ejecucion de la tarea handover_block (coger un bloque rojo con el brazo izquierdo, pasarlo al derecho y colocarlo en la almohadilla azul).
- No soporta tool calling, function calling, agentes multi-paso ni conversacion general.

## Casos de uso

- Evaluacion de politicas de investigacion en RoboTwin 2.0: sirve como linea base reproducible para comparar nuevas politicas en la tarea handover_block con el ajuste demo_clean.
- Reproduccion de experimentos: al fijar el checkpoint del paso 9999 y los prompts exactos, permite repetir resultados en el simulador con condiciones controladas.
- Estudio de modelos jerarquicos VLA: permite analizar como la generacion intermedia de subtareas afecta a la calidad de las acciones en una tarea bimanual concreta.
- Analisis de robustez a la formulacion del prompt: los 17 prompts son parafrasis de la misma instruccion, lo que facilita medir la sensibilidad del modelo a la redaccion.
- Desarrollo de pipelines de evaluacion en openpi: el modelo puede integrarse como servidor de inferencia en flujos de evaluacion automatizada dentro del simulador.
- Docencia e investigacion en robotica: ejemplo accesible de fine-tune VLA sobre un dataset pequeno y una tarea unica para estudiar el proceso de adaptacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 122,8 GB, por lo que el almacenamiento necesario es elevado.
- VRAM estimada para inferencia: no disponible; depende del tamano real de pi05_base, no indicado en la informacion.
- GPU recomendadas: no disponible. Por el tamano del checkpoint, es probable que requiera GPU de datacenter (A100, H100) o GPUs de consumo de gama alta con suficiente VRAM, pero no hay datos confirmados.
- Despliegue: libreria openpi con servidor de inferencia propio que valida los prompts; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qualiadev/robotwin-handover-pi05-subtask-h32 | no disponible | no disponible | handover_block en RoboTwin 2.0 | other | Hugging Face |
| lerobot/pi05_base | no disponible | no disponible | VLA generalista (base) | no disponible | Hugging Face |
| Otros fine-tunes de pi0.5 para RoboTwin | no disponible | no disponible | tareas de manipulacion en simulacion | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo simulacion: no ha sido entrenado ni probado en un robot real; el autor advierte explicitamente de que no debe desplegarse en hardware.
- Una unica tarea (handover_block) y un unico embodiment (aloha_agilex).
- Entrenado con 50 demostraciones en escenas limpias sin aleatorizacion, por lo que la generalizacion a escenas ruidosas o variadas es muy limitada.
- El servidor de inferencia solo acepta los 17 prompts exactos documentados; cualquier otra instruccion se rechaza.
- Riesgo de alucinacion y de comportamiento fuera de distribucion ante observaciones no vistas durante el entrenamiento.
- Licencia "other": es necesario revisar los terminos del modelo base lerobot/pi05_base y del dataset antes de cualquier uso, incluido el comercial.
- Sin datos publicados sobre sesgos, contexto maximo ni rendimiento cuantitativo.
- El elevado tamano del repositorio (122,8 GB) complica su descarga y almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualiadev/robotwin-handover-pi05-subtask-h32
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/qualiadev/robotwin2-handover-block-clean50-subtasks
- Libreria openpi: no disponible en la informacion proporcionada
- Simulador RoboTwin 2.0: no disponible en la informacion proporcionada
