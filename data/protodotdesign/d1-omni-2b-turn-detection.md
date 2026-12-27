# protodotdesign/d1-Omni-2B-Turn-Detection

## Resumen

d1-Omni-2B-Turn-Detection es un modelo de clasificacion de audio ajustado (fine-tuned) por el usuario protodotdesign sobre el modelo base LiquidAI/d1-Omni-2B. Su tarea especifica es la deteccion de turnos de conversacion (turn detection) en escenarios full-duplex y streaming, es decir, determinar en tiempo real si el interlocutor ha terminado de hablar o si va a continuar, algo critico para sistemas de voz conversacionales que no deben interrumpir ni quedarse esperando.

El modelo se presenta como extractor de caracteristicas y clasificador de audio (pipeline `audio-classification`) con arquitectura `d1_turn`, pesos en `safetensors` en precision bf16 y un total de 1.844.079.680 parametros segun los metadatos del Hub. El repositorio ocupa 7,4 GB y el acceso esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

Su relevancia actual radica en que habilita deteccion de turnos en tiempo real sobre audio en streaming, una pieza que la mayoria de los pipelines de voz (ASR + LLM + TTS) resuelven con heuristicas fragiles basadas en VAD. Aqui se emplea un modelo neuronal ajustado con datos especificos de conversaciones full-duplex, publicado junto a un paper (arXiv:2608.25218) y varios datasets de otoSpeech.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | d1_turn (modelo base LiquidAI/d1-Omni-2B, transformers con custom_code) |
| Parametros totales | 1.844.079.680 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos publicados en bf16; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | d1-turn-research-1.0 (license: other en el Hub) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/d1-Omni-2B y se ajusta para una tarea de clasificacion/extractor de caracteristicas orientada a deteccion de turnos. La arquitectura declarada en el Hub es `d1_turn`, con `custom_code` en transformers, lo que implica que la carga requiere confiar en codigo remoto del repositorio (`trust_remote_code=True`). Los pesos estan en bf16 y el pipeline asociado es `audio-classification`.

El ajuste se ha realizado sobre cuatro datasets de la familia otoSpeech-full-duplex: task-oriented-20h, processed-141h, task-oriented-v2 y turn-104h. Estos datos cubren conversaciones orientadas a tareas en modalidad full-duplex, con volumen agregado de al menos 265 horas entre los conjuntos listados. No se documenta en la informacion disponible el numero exacto de tokens, la composicion detallada del dataset ni si hubo etapas de RLHF o DPO; el ajuste parece ser supervisado sobre datos etiquetados de turnos. La innovacion principal es doble: el uso de un backbone omni (audio) de 2B ajustado especificamente para decidir fin de turno en streaming, y la publicacion de datasets y paper asociados que permiten reproducir el entrenamiento.

## Capacidades

- Deteccion de turnos de habla (turn detection) sobre audio, indicando si el hablante ha terminado o continuara.
- Procesamiento en modo streaming y full-duplex, apto para audio continuo por fragmentos.
- Clasificacion de audio y extraccion de caracteristicas via pipeline `audio-classification`.
- Integracion con la libreria transformers mediante `custom_code`.
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, matematicas ni vision.
- No se documenta soporte de tool calling ni de agentes.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de voz conversacionales en tiempo real: el modelo decide si el usuario ha terminado de hablar antes de disparar la respuesta del LLM y el TTS, evitando interrupciones prematuras o silencios innecesarios.
- Atencion al cliente automatizada: gestion de turnos en llamadas de larga duracion, donde el clasificador detecta pausas reales frente a pausas de duda del cliente.
- Integracion con pipelines ASR + LLM + TTS: el modelo actua como modulo de end-of-turn previo al ASR o en paralelo, sustituyendo heuristicas de VAD basadas en energia o silencio.
- Sistemas de voz manos libres (automocion, wearables): deteccion robusta de fin de turno en entornos con ruido, donde el VAD tradicional genera falsos positivos.
- Kioscos y asistentes telefonicos: reduccion de latencia percibida al no esperar ventanas fijas de silencio antes de responder.
- Investigacion en dialogo full-duplex: el modelo y los datasets otoSpeech permiten evaluar y comparar estrategias de deteccion de turno con un backbone omni de 2B.
- Entrenamiento y evaluacion de pipelines de voz: uso como componente etiquetador de turnos para generar datos de entrenamiento o validar sistemas existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,7 GB solo para pesos (1.844.079.680 parametros x 2 bytes), mas overhead de activaciones y del codigo custom; en la practica se recomienda reservar 6-8 GB.
- GPU recomendadas: cualquier GPU con >= 8 GB de VRAM para bf16 (RTX 3070/4060 Ti 16 GB, RTX 4080, RTX 4090, A10, L4, A100, H100).
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090 con holgura; en GPUs de 8 GB puede requerir cuantizacion o gestion cuidadosa de memoria.
- Opciones de despliegue: transformers con `trust_remote_code=True` (unica via documentada); vLLM, llama.cpp, Ollama y TGI no estan documentados para este modelo y `custom_code` puede limitar su compatibilidad.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| protodotdesign/d1-Omni-2B-Turn-Detection | 1.844.079.680 | no disponible | Deteccion de turnos (audio streaming) | d1-turn-research-1.0 | Gated en Hugging Face |
| LiquidAI/d1-Omni-2B (base) | no disponible en la ficha | no disponible | Modelo omni multimodal base | no disponible | Hugging Face (base de este ajuste) |
| Modelos VAD clasicos (p. ej. Silero VAD) | no disponible | no aplica | Deteccion de actividad de voz | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento numerico con alternativas de la misma categoria; la comparativa anterior se limita a parametros, licencia y disponibilidad segun la informacion proporcionada.

## Limitaciones y advertencias

- Licencia d1-turn-research-1.0: por su nombre y la etiqueta `license: other`, es previsible que restrinja el uso comercial; es imprescindible revisar el texto completo antes de cualquier despliegue en produccion.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion a la integracion y a la distribucion.
- Codigo remoto (`custom_code`): la carga exige `trust_remote_code=True`, con el riesgo de seguridad y mantenimiento que ello implica.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al ser un clasificador de audio, el riesgo se traduce en falsos positivos o negativos de fin de turno, especialmente en acentos, ruido o idiomas no representados en los datasets otoSpeech.
- Cobertura de idiomas no documentada: los datasets son de conversaciones orientadas a tareas y podrian estar sesgados hacia un idioma o dominio concreto no declarado en el Hub.
- Modelo muy reciente (creado el 2026-12-27) y sin descargas ni likes: no existe evidencia publica de robustez en produccion.
- No hay benchmarks publicados que permitan estimar su ventaja frente a VAD heuristicos o modelos especificos de turn detection.

## Enlaces

- Hugging Face: https://huggingface.co/protodotdesign/d1-Omni-2B-Turn-Detection
- Modelo base: https://huggingface.co/LiquidAI/d1-Omni-2B
- Paper: https://arxiv.org/abs/2608.25218
- Dataset otoSpeech-full-duplex-task-oriented-20h: https://huggingface.co/datasets/otoearth/otoSpeech-full-duplex-task-oriented-20h
- Dataset otoSpeech-full-duplex-processed-141h: https://huggingface.co/datasets/otoearth/otoSpeech-full-duplex-processed-141h
- Dataset otoSpeech-full-duplex-task-oriented-v2: https://huggingface.co/datasets/otoearth/otoSpeech-full-duplex-task-oriented-v2
- Dataset otoSpeech-full-duplex-turn-104h: https://huggingface.co/datasets/otoearth/otoSpeech-full-duplex-turn-104h
