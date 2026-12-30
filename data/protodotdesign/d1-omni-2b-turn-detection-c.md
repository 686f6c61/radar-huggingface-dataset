# protodotdesign/d1-Omni-2B-Turn-Detection-C

## Resumen

d1-Omni-2B-Turn-Detection-C es un modelo de deteccion de turnos (turn detection) en audio para conversaciones full-duplex, desarrollado por el usuario protodotdesign y derivado mediante ajuste fino del modelo base LiquidAI/d1-Omni-2B. Resuelve un problema especifico de los sistemas de voz conversacionales: decidir en tiempo real si el usuario ha terminado de hablar, esta pausando o es interrumpido, lo que permite gestionar el streaming bidireccional sin cortes artificiales ni solapamientos.

El modelo se presenta como audio-classification con pipeline de feature extraction en la libreria transformers, en precision bf16 y con codigo personalizado (custom_code), lo que implica que requiere cargar el codigo del repositorio para la inferencia. Cuenta con 1.844.079.680 parametros y un tamano de repositorio de 7,4 GB, coherente con el modelo base de 2B. Su licencia es especifica (d1-turn-research-1.0) y el acceso esta restringido: es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

La relevancia actual radica en el auge de los asistentes de voz con interaccion full-duplex (interrupciones, barge-in y turnos solapados), donde la deteccion de fin de turno es un cuello de botella critico. El modelo se entrena sobre datasets especificos de otoSpeech full-duplex (entre 20h y 141h segun el subconjunto), orientados a tareas task-oriented.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/d1-Omni-2B, con custom_code) |
| Parametros totales | 1.844.079.680 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | d1-turn-research-1.0 (acceso restringido, gated) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone en la informacion proporcionada de detalles sobre la arquitectura interna del modelo (tipo de transformer, mecanismos de atencion, modulo de audio o fusion multimodal). Se conoce que deriva del checkpoint LiquidAI/d1-Omni-2B mediante ajuste fino (base_model:finetune) y que emplea codigo personalizado (custom_code), por lo que la configuracion de arquitectura debe consultarse en el repositorio y en la model card del modelo base.

Respecto a los datos de entrenamiento, la informacion disponible indica el uso de cuatro conjuntos de datos: otoearth/otoSpeech-full-duplex-task-oriented-20h, otoearth/otoSpeech-full-duplex-processed-141h, otoearth/otoSpeech-full-duplex-task-oriented-v2 y otoearth/otoSpeech-full-duplex-turn-104h. Se desconoce el numero total de tokens, la composicion exacta, el uso de tecnicas de alineacion como RLHF o DPO, y cualquier innovacion tecnica en decodificacion o atencion. El articulo asociado es arxiv:2608.25218, cuyo contenido no esta detallado en la informacion suministrada.

## Capacidades

- Deteccion de turnos en audio: clasificacion de los puntos de cambio de turno en conversaciones full-duplex.
- Extraccion de caracteristicas de audio (pipeline feature-extraction declarado en el Hub).
- Procesamiento en streaming: la etiqueta "streaming" indica capacidad de operar sobre audio en flujo continuo, adecuada para deteccion en tiempo real.
- Gestion de interrupciones y barge-in en sistemas de voz.
- Operacion sobre conversaciones orientadas a tareas (task-oriented), segun los datasets de entrenamiento.
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Modo thinking / razonamiento explicito: no disponible.
- Generacion de texto abierta, vision o audio generativo: no disponible (el pipeline declarado es de clasificacion de audio).

## Casos de uso

- Deteccion de fin de turno en asistentes de voz (VAD + endpointing): el modelo permite identificar cuando el usuario ha terminado de hablar en un flujo de audio continuo, evitando timeout fijos y mejorando la gestion de pausas naturales en conversaciones multi-turno.
- Sistemas full-duplex con interrupcion (barge-in): permite detectar solapamientos entre la voz del asistente y el usuario para interrumpir la reproduccion de forma oportuna, escenario clave en agentes de voz en tiempo real.
- Atencion al cliente automatizada: en un pipeline de IVR o call center, la deteccion precisa de turnos reduce silencios artificiales y cortes prematuros en llamadas, mejorando la percepcion de fluidez del bot.
- Agentes conversacionales en televenta o soporte por voz: la orientacion a tareas de los datasets de entrenamiento lo hace adecuado para dialogos acotados con preguntas y respuestas estructuradas.
- Integracion en pipelines de ASR: como componente previo a un modelo de reconocimiento de voz, segmenta el audio en turnos limpios y reduce errores de transcripcion por cortes o solapes.
- Prototipado de interfaces de voz de baja latencia: mediante el pipeline de audio-classification de transformers, puede integrarse en demos de asistentes conversacionales con inferencia en GPU para streaming.
- Investigacion en dialogos full-duplex: uso como modulo de referencia en experimentos academicos sobre mecanismos de turn-taking y modelos de voz conversacionales.
- Sistemas de transcripcion de reuniones: la deteccion de cambios de hablante/turno ayuda a segmentar y anotar conversaciones de forma automatica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,84B parametros en bf16, el modelo requiere aproximadamente 3,7 GB solo para pesos; contando activaciones y buffers de audio, se estima un rango operativo de 6 a 10 GB de VRAM, aunque no se han publicado cifras oficiales.
- GPU recomendadas: no disponible. Por tamano, seria esperable su ejecucion en GPUs de gama alta para streaming en tiempo real (A100, H100) y en consumer GPUs de gama alta (RTX 4090, RTX 3090) si la latencia exigida no es estricta.
- Cabe en consumer GPU: probablemente si, en GPUs con 8-12 GB de VRAM o superiores, aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: no disponible. Al ser un modelo de transformers con custom_code y safetensors, la via principal es la propia libreria transformers; no se indica soporte en vLLM, llama.cpp, Ollama ni TGI (no hay pesos GGUF declarados).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Acceso | Datos en esta ficha |
|---|---|---|---|---|---|---|
| d1-Omni-2B-Turn-Detection-C | 1,84B | no disponible | Turn detection en audio full-duplex | d1-turn-research-1.0 | Restringido (gated) | Si |
| LiquidAI/d1-Omni-2B (modelo base) | 2B (segun nombre) | no disponible | Omni multimodal | no disponible | no disponible | Parcial (solo como base) |
| Alternativas de turn detection (p. ej. detectores VAD basados en energia o modelos de ASR con endpointing) | Variable | no disponible | VAD / endpointing | Variable | no disponible | No disponible |

No se dispone de datos publicados de rendimiento de esta variante ni de comparativas objetivas con otros modelos de deteccion de turnos audio, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- Acceso restringido: el modelo es gated y exige aceptar condiciones en Hugging Face, lo que condiciona su descarga y automatizacion en CI/CD.
- Licencia d1-turn-research-1.0: la denominacion "research" sugiere posibles restricciones para uso comercial; deben revisarse los terminos antes de cualquier despliegue en produccion.
- Sesgos conocidos: no disponible. Al entrenarse sobre datasets de otoSpeech en dominios task-oriented, puede generalizar peor fuera de ese dominio.
- Riesgo de alucinacion: no aplica en el sentido clasico (es un clasificador), pero puede producir falsos positivos o falsos negativos en la deteccion de fronteras de turno, especialmente con ruido o solapamientos.
- Cobertura de idiomas no declarada: no disponible, lo que limita su uso multilingue sin evaluacion previa.
- Requiere custom_code: no se puede cargar unicamente con codigo generico de transformers; hay que confiar en el codigo remoto del repositorio (trust_remote_code), lo que introduce riesgos de seguridad y mantenimiento.
- Despliegue: no se ofrecen pesos cuantizados ni GGUF, por lo que no esta listo para llama.cpp u Ollama.
- Sin benchmarks publicados: cualquier decision de produccion deberia basarse en una evaluacion propia sobre datos reales del dominio.
- Modelo recien creado (diciembre de 2026) con 0 descargas y 0 likes: ecosistema y soporte comunitario muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/protodotdesign/d1-Omni-2B-Turn-Detection-C
- Articulo (referenciado en tags): arxiv:2608.25218
- Modelo base: LiquidAI/d1-Omni-2B
- Datasets:
  - https://huggingface.co/datasets/otoearth/otoSpeech-full-duplex-task-oriented-20h
  - https://huggingface.co/datasets/otoearth/otoSpeech-full-duplex-processed-141h
  - https://huggingface.co/datasets/otoearth/otoSpeech-full-duplex-task-oriented-v2
  - https://huggingface.co/datasets/otoearth/otoSpeech-full-duplex-turn-104h
