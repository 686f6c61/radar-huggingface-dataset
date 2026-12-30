# protodotdesign/d1-Omni-2B-Turn-Detection-C-INT8

## Resumen

d1-Omni-2B-Turn-Detection-C-INT8 es un modelo de deteccion de turnos (turn detection) para conversacion full-duplex en streaming, desarrollado por protodotdesign como un ajuste fino del modelo base LiquidAI/d1-Omni-2B. Su tarea es identificar en tiempo real cuando el hablante ha terminado su turno, una senal critica en sistemas de voz conversacional que necesitan decidir si tomar la palabra o seguir escuchando sin cortar al usuario.

El modelo se presenta en formato de clasificacion de audio con etiquetas de transformers y safetensors, e incorpora cuantizacion INT8, lo que reduce el peso del repositorio a 3,8 GB frente a los 1.858 millones de parametros completos del checkpoint original. Pertenece a la familia d1_turn y esta orientado a pipelines de feature extraction y clasificacion de audio en entornos de streaming, con licencia propia d1-turn-research-1.0 y acceso restringido (gated) en Hugging Face.

Su relevancia actual radica en que la deteccion de fin de turno es uno de los cuellos de botella de la conversacion por voz de baja latencia. Un clasificador dedicado entrenado sobre corpus full-duplex permite sustituir heuristicas basadas en silencio o VAD por un modelo supervisado especificamente para esta tarea, lo que se traduce en menos interrupciones y respuestas mas naturales en asistentes y agentes de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de arquitectura personalizada `custom_code`; modelo base LiquidAI/d1-Omni-2B) |
| Parametros totales | 1.858.483.008 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (8-bit) |
| Idiomas soportados | no disponible |
| Licencia | d1-turn-research-1.0 (licencia personalizada, acceso restringido) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura interna en la documentacion disponible. El modelo declara la etiqueta `d1_turn`, un tipo de modelo personalizado con código propio (`custom_code`) que requiere cargar el repositorio con `trust_remote_code=True`. El checkpoint es un ajuste fino del modelo LiquidAI/d1-Omni-2B, del que hereda el pipeline de procesamiento de audio, reducido a precision INT8.

El entrenamiento se realizo sobre cuatro datasets de otoearth especializados en dialogo full-duplex: `otoSpeech-full-duplex-task-oriented-20h`, `otoSpeech-full-duplex-processed-141h`, `otoSpeech-full-duplex-task-oriented-v2` y `otoSpeech-full-duplex-turn-104h`. No se especifican en la informacion disponible el numero total de tokens, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO. Existe una referencia a un articulo arXiv (2608.25218) asociada al modelo, que se incluye en la seccion de enlaces.

## Capacidades

- Deteccion de turno de habla (turn detection) en tiempo real sobre audio en streaming.
- Clasificacion de audio: el pipeline declarado en el Hub es `audio-classification`.
- Feature extraction, segun las etiquetas del modelo.
- Operacion en modo full-duplex, disenado para conversaciones bidireccionales simultaneas.
- Cuantizacion INT8 para reducir el consumo de memoria en inferencia.
- No se documentan en la informacion disponible capacidades de generacion de texto, tool calling, agentes, vision, audio generativo ni razonamiento multi-paso.

## Casos de uso

- Deteccion de fin de turno en asistentes de voz: el modelo clasifica el audio entrante y determina cuando el usuario ha terminado de hablar, evitando que el asistente responda antes de tiempo o interrumpa. Es el uso principal para el que fue entrenado.
- Sistemas de atencion al cliente automatizados: en llamadas telefonicas o chats de voz multi-turno, integrar el clasificador en el pipeline de ASR y LLM permite bajar la latencia percibida eliminando ventanas de silencio fijas.
- Agentes de voz en tiempo real: en entornos con restricciones de latencia estricta, un clasificador dedicado de 1,858 millones de parametros en INT8 puede ejecutarse de forma continua sobre el flujo de audio y liberar al LLM principal de la tarea de segmentacion.
- Analisis offline de conversaciones grabadas: para segmentar grabaciones de reuniones o llamadas en turnos de habla antes de pasar por un sistema de transcripcion y diarizacion.
- Evaluacion de corpus full-duplex: como herramienta para etiquetar o validar los propios datasets de otoearth con los que fue entrenado, en un pipeline de control de calidad.
- Investigacion en interaccion conversacional: para medir la tasa de interrupciones y latencia de respuesta en estudios de sistemas full-duplex frente a basados en VAD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1.858 millones de parametros en INT8, el peso de los parametros ocupa aproximadamente 1,9 GB; con activaciones y buffers de audio, es razonable esperar un pico entre 2,5 y 3,5 GB, aunque no se proporciona una cifra oficial.
- El tamano total del repositorio en el Hub es de 3,8 GB.
- GPU recomendadas: no disponible; por tamano, cabe en GPUs de consumo modernas con 6-8 GB de VRAM, si bien no hay datos oficiales de compatibilidad.
- Cabe en GPU de consumo: previsiblemente si (RTX 3060, RTX 4070, RTX 4090), condicionado a la ejecucion de codigo personalizado del repositorio.
- Opciones de despliegue: biblioteca transformers con `trust_remote_code=True`; el modelo usa un tipo `d1_turn` personalizado, por lo que no se garantiza el soporte directo en vLLM, llama.cpp, Ollama o TGI. No hay informacion sobre conversiones a GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| protodotdesign/d1-Omni-2B-Turn-Detection-C-INT8 | 1.858 M en INT8 | no disponible | Turn detection / audio classification | d1-turn-research-1.0 | Gated en Hugging Face |
| LiquidAI/d1-Omni-2B (modelo base) | 2 B | no disponible | Modelo omni (base del ajuste) | no disponible | Segun el repositorio de LiquidAI |
| Modelos de turn detection basados en VAD o LLM | no disponible | no disponible | Deteccion de turno | Diversas | Diversas |

No se dispone en la informacion proporcionada de datos comparativos de rendimiento frente a alternativas concretas.

## Limitaciones y advertencias

- Licencia personalizada d1-turn-research-1.0: el nombre sugiere un uso restringido a investigacion; es necesario revisar los terminos completos antes de cualquier despliegue comercial. El modelo esta marcado como gated en el Hub, por lo que hay que aceptar las condiciones de acceso.
- Dependencia de codigo personalizado (`custom_code`): la carga requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor del repositorio; conviene auditar ese codigo antes de usarlo en produccion.
- Ambito de tarea muy especifico: es un clasificador de deteccion de turno, no un modelo generativo; no debe emplearse para tareas generales de lenguaje.
- Idiomas soportados no disponibles: no hay documentacion sobre cobertura linguistica, por lo que el rendimiento fuera del dominio de los datasets de entrenamiento (conversacion full-duplex en ingles no confirmado) es incierto.
- Riesgo de alucinacion: como clasificador, el riesgo se manifiesta como falsos positivos y falsos negativos en la deteccion de fin de turno; no hay datos publicados de tasas de error.
- Sin benchmarks publicados: no es posible verificar el rendimiento frente a lineas base como VAD.
- Popularidad nula en el momento de la ficha (0 descargas, 0 likes, creado el 2026-12-29): modelo muy reciente y sin validacion comunitaria visible.
- El checkpoint INT8 puede presentar degradacion de precision frente al modelo base en float; no se publican evaluaciones comparativas.

## Enlaces

- Hugging Face: https://huggingface.co/protodotdesign/d1-Omni-2B-Turn-Detection-C-INT8
- Articulo arXiv referenciado: https://arxiv.org/abs/2608.25218
- Modelo base: LiquidAI/d1-Omni-2B (referenciado en los metadatos del Hub)
- Datasets de entrenamiento (referenciados en los metadatos del Hub): otoearth/otoSpeech-full-duplex-task-oriented-20h, otoearth/otoSpeech-full-duplex-processed-141h, otoearth/otoSpeech-full-duplex-task-oriented-v2, otoearth/otoSpeech-full-duplex-turn-104h
