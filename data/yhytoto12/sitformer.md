# yhytoto12/Sitformer

## Resumen

Sitformer es un modelo de diarización de hablantes con percepción binaural desarrollado por yhytoto12 (proyecto SitCom, con paper previsto en NeurIPS 2026). Predice la actividad vocal de cuatro espacios de hablante, la identidad del usuario que lleva el dispositivo (quien lleva el wearer) y la dirección del habla a partir de audio estéreo binaural. Es un fine-tuning del backbone NVIDIA NeMo `diar_streaming_sortformer_4spk-v2.1` y se distribuye en formato safetensors con la librería NeMo.

El modelo resuelve un problema específico de la transcripción situada: en grabaciones de conversaciones multipartitas realizadas con auriculares o micrófonos binaurales, distinguir quién habla, si el hablante es el usuario propio y de qué dirección llega la voz. Es relevante porque combina estas tres señales en una única salida con tasa nominal de 12,5 Hz (actividad T×4, logits de identidad T×4 y logits de dirección T×8 sobre ocho bins de azimut), lo que permite alimentar pipelines de transcripción rica (RST) con el hablante identificado como `ego`.

Tiene 118.125.092 parámetros totales, el repositorio ocupa 0,5 GB y el único idioma declarado es inglés. El modelo se usa como componente de un sistema mayor junto con un ASR multitrusted (Parakeet) y un Responder basado en Qwen3.5-4B, ambos descargas separadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceiver para diarización binaural sobre backbone sortformer compatible con NeMo |
| Parametros totales | 118.125.092 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio por chunks; tasa nominal de salida 12,5 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | sitcom-research-use-only (componentes SitCom); backbone bajo NVIDIA Open Model License |
| Formato de pesos | safetensors (NeMo checkpoint) |
| Entrada | audio estéreo a 16 kHz, orden izquierda/derecha |
| Salidas | `activity` T×4, `self_logits` T×4, `doa_logits` T×8 |
| Modelo base | nvidia/diar_streaming_sortformer_4spk-v2.1 |
| Librería | nemo (loader `sitformer`, no `AutoModel`) |

## Arquitectura y entrenamiento

Sitformer es un fine-tuning del modelo de diarización streaming de NVIDIA (`diar_streaming_sortformer_4spk-v2.1`), adaptado a audio binaural mediante un componente denominado Perceiver. La arquitectura subyacente es la de SortFormer, orientada a diarización streaming con salida de actividad por espacios de hablante; aquí se le añaden cabeceras que producen, por cada fotograma, probabilidades de actividad vocal para cuatro espacios de hablante (nombres locales a cada grabación), logits de identificación del wearer (`self_logits`) y logits de dirección del habla sobre ocho bins de azimut (`doa_logits`). Los logits de dirección son por fotograma, no por hablante.

El modelo no genera texto por sí solo: es un componente de un pipeline. Para la transcripción rica (Rich Situated Transcription, RST) se combina con un ASR multitrusted Parakeet inicializado desde el checkpoint NeMo original, y las preguntas se responden con un modelo Responder basado en Qwen3.5-4B. No se detalla en la información disponible el número de tokens de audio, la composición del dataset de entrenamiento ni si hubo etapas de RLHF/DPO. El proyecto de referencia es SitCom, con paper previsto en NeurIPS 2026.

## Capacidades

- Diarización de hablantes con hasta cuatro espacios de hablante por grabación (identificadores locales).
- Detección de actividad vocal (probabilidades por hablante y fotograma).
- Identificación del usuario que lleva el dispositivo (`self_logits`, wearer identity).
- Estimación de dirección del habla (direction of arrival) sobre ocho bins de azimut.
- Procesamiento de audio estéreo binaural a 16 kHz con tasa nominal de salida de 12,5 Hz.
- Integración con ASR multitrusted Parakeet para transcripción rica con hablantes etiquetados (`ego` para el wearer).
- Componente de respuesta a preguntas sobre la transcripción vía el Responder (Qwen3.5-4B, descarga separada).
- Único idioma declarado: inglés.

## Casos de uso

- Transcripción de reuniones multipartitas grabadas con auriculares binaurales: el modelo separa hasta cuatro hablantes y marca al usuario propio como `ego`, facilitando la creación de actas atribuidas.
- Asistentes de comunicación situada para entornos con ruido: al estimar la dirección del habla y la actividad de cada hablante, el sistema puede priorizar visualmente o en audio al interlocutor hacia el que se mira o se habla.
- Atención al cliente presencial con dispositivo wearable: permite registrar y transcribir la conversación cliente-agente y distinguir quién ha dicho cada intervención.
- Análisis de grabaciones de campo (periodismo, etnografía): el modelo entrega la estructura de quién habla cuándo y desde qué dirección, útil para etiquetado posterior y búsqueda.
- Accesibilidad auditiva: con `self_logits` y `doa_logits` se puede resaltar la voz del interlocutor principal y su dirección, apoyando a personas con hipoacusia.
- Investigación en diálogo multimodal: el dataset SitCom-Bench y el pipeline RST permiten entrenar/evaluar sistemas de asistencia conversacional situada que combinan diarización binaural y preguntas en lenguaje natural.
- Integración en pipelines de datos para modelos de lenguaje: la salida (actividad, identidad, dirección) sirve de señal auxiliar para segmentación y etiquetado de corpus de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 118 millones de parámetros y pesos en safetensors (repo de 0,5 GB), la inferencia cabe holgadamente en GPU de consumo y en CPU.
- El ejemplo de la model card ejecuta el Perceiver en `device="cpu"` para un audio de 30 segundos.
- Para el pipeline completo de transcripción RST se requiere NVIDIA GPU (`--device cuda`) según las instrucciones del repositorio; el ASR Parakeet y el Responder Qwen3.5-4B son descargas separadas y añaden requisitos propios (el Responder, al tener 4B parámetros, necesita GPU).
- GPU recomendadas: no disponibles; cualquier GPU NVIDIA con CUDA es suficiente para el pipeline, y el modelo Perceiver por sí solo funciona en CPU.
- Opciones de despliegue: librería NeMo con el loader propio `sitformer` (no `AutoModel` de Transformers) y el CLI `sitformer-infer` del repositorio HS-YN/SitCom. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este modelo de diarización).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tarea | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Sitformer (este) | 118.125.092 | Diarización binaural + wearer + DOA, salida 12,5 Hz | en | sitcom-research-use-only (SitCom) + NVIDIA Open Model License (backbone) | Fine-tuning de `nvidia/diar_streaming_sortformer_4spk-v2.1` |
| nvidia/diar_streaming_sortformer_4spk-v2.1 | no disponible | Diarización streaming hasta 4 hablantes | no disponible | NVIDIA Open Model License | Backbone base; no incorpora salida binaural ni identificación de wearer ni DOA |
| no disponible | no disponible | no disponible | no disponible | no disponible | No se han identificado en la información disponible otros modelos comparables con diarización binaural + DOA + identificación de wearer |

## Limitaciones y advertencias

- Dataset de audio limitado a 16 kHz estéreo en orden izquierda/derecha; entradas monocanal o con otra tasa requieren preprocesado.
- Los espacios de hablante son locales a cada grabación: no hay identidad persistente entre sesiones.
- Más de cuatro hablantes, solapamientos de voz y acústicas desconocidas pueden causar errores.
- La API procesa las grabaciones por chunks, no como stream de micrófono en vivo.
- Para consultas en tiempo real, debe usarse solo el audio hasta el instante de la pregunta (advertencia explícita de la model card).
- Único idioma declarado: inglés; el rendimiento en otros idiomas no está respaldado.
- Licencia `sitcom-research-use-only` para las contribuciones de SitCom: restringe el uso a investigación; el backbone NVIDIA mantiene la NVIDIA Open Model License. Verificar términos exactos en `LICENSE.md` y `Notice.txt` antes de cualquier uso comercial.
- Riesgo de alucinación: al ser un componente de diarización, el riesgo no es de generación de texto, sino de falsos positivos/negativos en actividad vocal, identificación de wearer y estimación de dirección, que se propagan al pipeline RST.
- Requisito de consentimiento: la model card indica obtener consentimiento antes de grabar y proteger tanto el audio como las transcripciones.
- El modelo se carga con el loader propio del proyecto (`sitformer`), no con `AutoModel` de Transformers; usar el loader incorrecto provoca fallos.
- El pipeline completo depende de descargas y repositorios externos (Parakeet vía NeMo, Responder Qwen3.5-4B, repositorio HS-YN/SitCom), lo que añade complejidad operativa y riesgos de versionado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yhytoto12/Sitformer
- Proyecto SitCom: https://hs-yn.github.io/SitCom/
- Repositorio GitHub: https://github.com/HS-YN/SitCom
- Instrucciones de instalación Audio → RST: https://github.com/HS-YN/SitCom/blob/main/sitformer/README.md#installation
- Instrucciones del Responder: https://github.com/HS-YN/SitCom/tree/main/sitformer
- Dataset SitCom-Bench: https://huggingface.co/datasets/yhytoto12/SitCom-Bench
- Audio de ejemplo: https://huggingface.co/datasets/yhytoto12/SitCom-Bench/blob/main/examples/original.wav
- Modelo base: https://huggingface.co/nvidia/diar_streaming_sortformer_4spk-v2.1
- Licencia SitCom: https://huggingface.co/yhytoto12/Sitformer/blob/main/LICENSE.md
- NVIDIA Open Model License: https://huggingface.co/yhytoto12/Sitformer/blob/main/NVIDIA-Open-Model-License.pdf
- Notice: https://huggingface.co/yhytoto12/Sitformer/blob/main/Notice.txt
- Paper (NeurIPS 2026): Yun et al., "SitCom: Scaling Egocentric Multi-Party Spoken Dialogue for Situated Communication Assistance" (referencia bibliográfica en la model card, sin URL directa).
