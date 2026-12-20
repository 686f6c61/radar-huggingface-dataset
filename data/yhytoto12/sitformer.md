# yhytoto12/Sitformer

## Resumen

Sitformer es un modelo de audio perceptual (Perceiver) para diarizacion de hablantes en audio binaural estereo, desarrollado por yhytoto12 como parte del proyecto SitCom (NeurIPS 2026). No es un modelo de lenguaje ni un sistema ASR autonomo: es un backbone de diarizacion streaming (Streaming Sortformer) afinado con un adaptador binaural y dos cabezas auxiliares que predicen actividad de voz por hablante, identificacion del portador (wearer) y direccion de llegada del habla (DOA). Su proposito es construir transcripciones situadas ricas (Rich Situated Transcription, RST) para asistencia de comunicacion en escenarios con multiples interlocutores.

El checkpoint deriva de nvidia/diar_streaming_sortformer_4spk-v2.1 y se entrena sobre los datasets sintetico y real SitCom-Syn y SitCom-Real, con 4.593 actualizaciones de optimizador en una epoca. La entrada es audio estereo a 16 kHz y la salida nominal es de 12,5 Hz por frame, con cuatro slots de hablante locales a cada grabacion. Su relevancia reside en combinar diarizacion, identificacion del usuario portador y localizacion espacial en un unico modulo, algo poco comun en modelos open source de diarizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceiver de audio con backbone Streaming Sortformer (fine-tuned) y adaptador binaural |
| Parametros totales | 118.125.092 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio en chunks; salida nominal a 12,5 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | sitcom-research-use-only (uso solo para investigacion); backbone bajo NVIDIA Open Model License |
| Formato de pesos | safetensors (libreria NeMo; 1.004 entradas de estado, sin conversion de dtype) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint nvidia/diar_streaming_sortformer_4spk-v2.1, un sistema de diarizacion streaming para hasta cuatro hablantes, y le anade un adaptador binaural y dos cabezas auxiliares: una para identificacion del portador (self_logits) y otra para direccion de llegada (doa_logits). La entrada es audio estereo a 16 kHz en orden izquierda/derecha. El modelo procesa grabaciones en chunks, no sesiones continuas de microfono, y produce tres salidas: `activity` (T × 4, probabilidades de actividad de voz por slot), `self_logits` (T × 4, logits de identificacion del portador) y `doa_logits` (T × 8, logits de direccion sobre ocho bins de azimut por frame, no por hablante).

El entrenamiento se realizo durante una epoca sobre la mezcla sintetica y real de SitCom, con 4.593 actualizaciones de optimizador y pesos de perdida de 0,1 tanto para DOA como para SELF. No se especifica en la informacion disponible si hubo RLHF, DPO u otras tecnicas de alineacion. El checkpoint exportado contiene unicamente tensores del modelo y conserva las 1.004 entradas de estado sin conversion de tipo.

## Capacidades

- Diarizacion de hablantes en streaming para hasta cuatro slots por grabacion, con slots locales a cada audio.
- Identificacion del portador (wearer) mediante logits `self_logits`, que distinguen la voz del usuario que lleva el dispositivo.
- Estimacion de direccion de llegada del habla (DOA) sobre ocho bins de azimut por frame a partir de audio binaural estereo.
- Deteccion de actividad de voz por hablante (`activity`).
- Integracion con un modelo ASR multi-hablante (Parakeet) para producir transcripciones situadas ricas (RST) con turnos de hablante temporizados y etiqueta `ego` para el portador.
- Integracion posterior con Qwen3.5-4B (Responder) para responder preguntas sobre la transcripcion; ninguno de estos dos modelos esta incluido en este checkpoint.
- Capacidad multilingue: no disponible; el modelo esta etiquetado solo para ingles.
- Soporte de tool calling, agentes y vision: no disponible (no es un modelo de lenguaje).

## Casos de uso

- Asistencia a personas con discapacidad auditiva en conversaciones grupales: el modelo identifica quien habla, cual es la voz del propio usuario y desde que direccion llega el habla, lo que permite renderizar la conversacion en un dispositivo portatil con indicaciones espaciales.
- Transcripcion de reuniones en entornos presenciales: combinado con Parakeet, genera un `rst.json` con turnos temporizados y atribucion de hablante, util para actas automaticas donde importa saber quien dijo que.
- Investigacion en diarizacion egocentrica: sirve como modulo base para experimentos sobre comunicacion situada, con evaluacion mediante el benchmark SitCom-Bench y las metricas Spatial EMD, Wearer F1, DER y cpWER.
- Sistemas de captura de audio en primera persona (wearables, gafas inteligentes): el modelo procesa audio estereo de 16 kHz en chunks y distingue al portador de los interlocutores, lo que facilita filtrar la voz propia en grabaciones.
- Analisis de escenas conversacionales con localizacion espacial: la salida DOA por frame permite asociar el habla a posiciones fisicas aproximadas en ocho direcciones, aplicable a estudios de interaccion social o robos de atencion.
- Evaluacion comparativa de modelos de diarizacion: al estar afinado sobre un backbone publico de NVIDIA, permite medir la ganancia de anadir adaptacion binaural y cabezas auxiliares frente al modelo base en condiciones controladas.

## Benchmarks y rendimiento

Resultados del sistema completo Sitformer publicados en la Tabla 3(a) del paper (conjunto "All"):

| Metrica | Resultado |
|---|---:|
| Spatial EMD (menor es mejor) | 39,32° |
| Wearer F1 (mayor es mejor) | 84,57% |
| Diarization error rate (menor es mejor) | 25,17% |
| cpWER con Parakeet (menor es mejor) | 60,87% |

Estos resultados corresponden al sistema completo descrito en el paper, no al ejemplo de inferencia incluido en la model card. No se han publicado en la informacion disponible comparativas numericas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 118 millones de parametros en precision completa (fp32) el peso ronda los 0,47 GB, y el tamano del repositorio es de 0,5 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no se especifican en la informacion disponible; el ejemplo de la model card ejecuta en CPU (`device="cpu"`), y el flujo de transcripcion con Parakeet requiere una GPU NVIDIA (`--device cuda`).
- Cabe en GPU de consumo: si, dado el tamano de 118 millones de parametros; no se indican modelos concretos.
- Opciones de despliegue: libreria NeMo y el loader propio del proyecto (`sitformer.Sitformer.from_pretrained`), no Transformers AutoModel; la transcripcion se lanza con el comando `sitformer-infer` del repositorio HS-YN/SitCom.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tarea | Capacidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sitformer (yhytoto12) | 118.125.092 | Diarizacion streaming, audio estereo 16 kHz, salida a 12,5 Hz | Diarizacion 4 hablantes, identificacion de portador, DOA binaural | sitcom-research-use-only | Hugging Face, libreria NeMo |
| nvidia/diar_streaming_sortformer_4spk-v2.1 | no disponible | Diarizacion streaming 4 hablantes | Diarizacion (sin binaural ni DOA) | NVIDIA Open Model License | Hugging Face, NeMo |
| Parakeet (multi-talker) | no disponible | ASR multi-hablante | Transcripcion | no disponible en la informacion | Requerido aparte para RST |
| Qwen3.5-4B (Responder) | no disponible | Responder preguntas sobre la transcripcion | Razonamiento sobre texto | no disponible en la informacion | Requerido aparte para preguntas |

La comparativa se limita a los modelos mencionados en la model card; no se dispone de datos de otros sistemas de diarizacion binaural comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo de ASR ni de chat: requiere Parakeet para transcribir y Qwen3.5-4B para responder preguntas; ninguno se incluye en el checkpoint.
- Licencia restrictiva: `sitcom-research-use-only` para las contribuciones SitCom, lo que impide uso comercial sin autorizacion; el backbone NVIDIA mantiene su propia licencia (NVIDIA Open Model License).
- Mas de cuatro hablantes, solapamiento de voces y desajustes acusticos pueden provocar errores.
- La API procesa grabaciones en chunks, no sesiones continuas de microfono.
- La salida DOA se calcula por frame y no por hablante, por lo que no atribuye direccion a cada interlocutor individual.
- Los slots de hablante son locales a cada grabacion; no hay identificacion persistente entre audios.
- Solo soporta ingles segun las etiquetas del modelo.
- Riesgo de alucinacion: no aplica como modelo generativo, pero las metricas de diarizacion (DER 25,17%) y transcripcion (cpWER 60,87%) indican errores sustanciales en condiciones reales.
- Advertencia de privacidad: obtener consentimiento antes de grabar y proteger el audio y las transcripciones.
- Los resultados de benchmarks provienen del paper y no de los ejemplos de inferencia de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/yhytoto12/Sitformer
- Proyecto SitCom: https://hs-yn.github.io/SitCom/
- Repositorio GitHub: https://github.com/HS-YN/SitCom
- Instrucciones Sitformer: https://github.com/HS-YN/SitCom/blob/main/sitformer/README.md
- Instrucciones Responder: https://github.com/HS-YN/SitCom/tree/main/sitformer
- Dataset SitCom-Bench: https://huggingface.co/datasets/yhytoto12/SitCom-Bench
- Dataset SitCom-Syn: https://huggingface.co/datasets/yhytoto12/SitCom-Syn
- Dataset SitCom-Real: https://huggingface.co/datasets/yhytoto12/SitCom-Real
- Ejemplo de audio: https://huggingface.co/datasets/yhytoto12/SitCom-Bench/blob/main/examples/original.wav
- Modelo base: https://huggingface.co/nvidia/diar_streaming_sortformer_4spk-v2.1
