# vanshnawander/sapc2-streaming-asr-models

## Resumen

SAPC2 streaming FastConformer es una familia de checkpoints de entrenamiento para reconocimiento automatico del habla (ASR) en modo streaming, desarrollada por el usuario vanshnawander en el contexto de la competicion SAPC2 (Track 2). El modelo parte del checkpoint preentrenado `nvidia/stt_en_fastconformer_hybrid_large_streaming_multi` y se ajusta fino para habla disartrica, un tipo de alteracion del habla de origen neurologico que degrada la articulacion y que los sistemas ASR genericos reconocen con dificultad.

Tecnicamente se trata de un FastConformer hibrido RNN-T/CTC de 114 millones de parametros con atencion cache-aware, lo que permite inferencia de baja latencia sobre flujos de audio continuos sin necesidad de reprocesar toda la ventana. El repositorio aloja exclusivamente los pesos resultantes de las ejecuciones de entrenamiento en el cluster IIIT Ada, organizados por identificador de trabajo (`results/<run>/model.nemo`); no contiene audio ni transcripciones.

Es relevante ahora porque el habla disartrica esta infrarrepresentada en los corpus ASR habituales y porque el modo streaming es un requisito practico para aplicaciones de accesibilidad en tiempo real. El autor remite a tres puntos de operacion publicados por separado (preciso, equilibrado y baja latencia) que si incluyen model cards completas con resultados sobre SAPC Dev por etiologia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer hibrido RNN-T/CTC con atencion cache-aware (streaming) |
| Parametros totales | 114 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio dependiente de la configuracion de chunking) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-4.0 |
| Formato de pesos | `.nemo` (checkpoint NeMo) |
| Libreria | NVIDIA NeMo |
| Modelo base | `nvidia/stt_en_fastconformer_hybrid_large_streaming_multi` |
| Tamano del repositorio | 287,1 GB |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo es un FastConformer, variante del Conformer con atencion de profundidad reducida y submuestreo agresivo de la secuencia de entrada, combinado con una cabeza hibrida que produce simultaneamente salidas RNN-T y CTC. La atencion es cache-aware, es decir, mantiene una cache de estados pasados que permite procesar el audio por bloques con solapamiento limitado, habilitando transcripcion incremental con latencia controlada. El checkpoint base de NVIDIA esta entrenado sobre ingles y es la referencia estandar para streaming ASR en el ecosistema NeMo.

El ajuste fino se realizo sobre el corpus SAPC (speech de habla disartrica) en el cluster IIIT Ada, con multiples ejecuciones identificadas por el job ID del cluster. La model card no detalla el numero de tokens de audio, la composicion exacta del dataset ni si se aplicaron tecnicas de aumento de datos o regularizacion especificas; esa informacion no esta disponible en el repositorio. El autor separa los checkpoints de entrenamiento de los tres puntos de operacion publicados (preciso, equilibrado y baja latencia), que son los recomendados para uso productivo y que incluyen resultados por etiologia en SAPC Dev.

## Capacidades

- Reconocimiento automatico del habla en ingles en modo streaming con atencion cache-aware.
- Transcripcion de habla disartrica, incluyendo distintas etiologias neurologicas segun la evaluacion del autor en SAPC Dev.
- Salidas hibridas RNN-T y CTC en un mismo checkpoint, lo que permite elegir la cabeza de decodificacion segun latencia y precision.
- Operacion en tres regimenes de latencia (preciso, equilibrado y baja latencia) a traves de los puntos de operacion publicados por separado.
- Procesamiento incremental de audio con caches de atencion, apto para flujos continuos.
- No se documentan capacidades de traduccion, diarizacion, deteccion de idioma ni tool calling.

## Casos de uso

- Subtitulado en directo para personas con habla disartrica: el modelo procesa el audio por bloques con atencion cache-aware y emite transcripciones incrementales, lo que permite mostrar texto en pantalla con latencia controlada en funcion del punto de operacion elegido.
- Comunicacion asistida en entornos clinicos: integrado en una aplicacion de AAC (comunicacion aumentativa y alternativa), transcribe la voz del paciente en tiempo real para que el personal sanitario pueda leerla, aprovechando el ajuste fino sobre habla disartrica.
- Videollamadas y telemedicina: el modo streaming evita esperar al final del turno de palabra, lo que mejora la interaccion en consultas remotas con pacientes con alteraciones motoras del habla.
- Investigacion en ASR clinico: los checkpoints de entrenamiento permiten reproducir y analizar las ejecuciones del autor sobre SAPC, util para estudiar el efecto del ajuste fino en habla disartrica por etiologia.
- Evaluacion comparativa de latencia: los tres puntos de operacion publicados permiten medir el compromiso entre latencia y tasa de error en un mismo corpus, util para dimensionar sistemas en produccion.
- Prototipado de accesibilidad en dispositivos: al ser un modelo de 114 M de parametros, es candidato para despliegue en entornos con recursos limitados, aunque la viabilidad depende de la cuantizacion, que no esta documentada.
- Generacion de datos etiquetados: las transcripciones en streaming pueden alimentar pipelines de anotacion asistida de corpus de habla disartrica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados sobre SAPC Dev por etiologia y latencia se encuentran en las model cards de los tres puntos de operacion publicados en la coleccion SAPC2 Track 2, no en este repositorio de checkpoints de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 114 M de parametros en precision completa el peso de los pesos ronda los 0,45 GB, pero el consumo real depende de la implementacion de caches y del tamano de chunk.
- GPU recomendadas: no especificadas por el autor; por tamano, cualquier GPU con al menos unos pocos GB de VRAM libre deberia poder ejecutar el modelo.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del modelo, aunque no hay confirmacion oficial ni requisitos publicados.
- Opciones de despliegue: NVIDIA NeMo (formato `.nemo` nativo); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no estan orientados a ASR.
- Latencia y throughput estimados: no disponibles; dependen del punto de operacion (preciso, equilibrado, baja latencia) y de la configuracion de chunking.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | Licencia | Disponibilidad |
|---|---|---|---|---|
| SAPC2 streaming FastConformer (este) | 114 M | cache-aware streaming | cc-by-4.0 | Hugging Face (checkpoints de entrenamiento) |
| `nvidia/stt_en_fastconformer_hybrid_large_streaming_multi` | no disponible en la informacion | cache-aware streaming, ingles | no disponible en la informacion | Hugging Face (NVIDIA NeMo) |
| Modelos ASR genericos en ingles (p. ej. Whisper) | no disponible en la informacion | no streaming nativo | no disponible en la informacion | Hugging Face |

La comparacion cuantitativa con alternativas no esta disponible: la model card no aporta cifras de WER ni de latencia frente a otros sistemas, y solo referencia los resultados de los tres puntos de operacion publicados en la coleccion del autor.

## Limitaciones y advertencias

- El repositorio contiene unicamente checkpoints de entrenamiento; el autor recomienda explicitamente partir de los tres puntos de operacion publicados (preciso, equilibrado, baja latencia) para uso real.
- Solo soporta ingles; no hay soporte multilingue documentado.
- El ajuste fino esta orientado a habla disartrica, lo que puede degradar el rendimiento en habla tipica respecto al modelo base de NVIDIA.
- No se documentan sesgos, tasas de alucinacion ni comportamiento fuera de dominio.
- La licencia cc-by-4.0 permite uso comercial con atribucion, pero conviene verificar las condiciones del modelo base de NVIDIA, cuyos terminos no se detallan en esta informacion.
- El tamano del repositorio (287,1 GB) refleja multiples ejecuciones de entrenamiento; descargar el repositorio completo no es necesario si solo se busca un checkpoint concreto.
- No hay informacion sobre cuantizacion, por lo que el despliegue en hardware limitado requiere validacion propia.
- Los datos de evaluacion por etiologia solo estan en las model cards de los puntos de operacion, no en este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vanshnawander/sapc2-streaming-asr-models
- Coleccion SAPC2 Track 2 (puntos de operacion publicados): https://huggingface.co/collections/vanshnawander/sapc2-track-2-streaming-asr-for-dysarthric-speech-6ae0b65a2044dff45b0fbcb2
- Modelo base: https://huggingface.co/nvidia/stt_en_fastconformer_hybrid_large_streaming_multi
