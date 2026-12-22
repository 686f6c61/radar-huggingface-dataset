# YuriyKrasilnikov/GigaAM-v3-E2E-CTC-Word-Timing

## Resumen

GigaAM-v3-E2E-CTC-Word-Timing es una réplica del snapshot original de la rama `e2e_ctc` del modelo `ai-sage/GigaAM-v3`, publicada por YuriyKrasilnikov para preservar el historial de esa rama concreta. Se trata de un modelo de reconocimiento automático del habla (ASR) en ruso basado en un encoder Conformer de 16 bloques con cabeza CTC de 257 clases (incluyendo blank) y tokenizador SentencePiece. El repositorio ocupa 0,4 GB y se distribuye con licencia MIT.

El modelo resuelve la transcripción de voz en ruso con normalización de texto y puntuación, y añade la posibilidad de inspeccionar los intervalos de tiempo que el decodificador CTC asigna a cada palabra. Es relevante porque el repositorio upstream `ai-sage/GigaAM-v3` ha cambiado su rama por defecto, de modo que este snapshot permite reproducir exactamente el comportamiento del modelo original verificando los hashes SHA-256 de los cuatro ficheros que lo componen.

La ruta de transcripción corta está limitada a 400.000 muestras decodificadas (25 segundos a 16 kHz); para grabaciones más largas existe `transcribe_longform`, que requiere dependencias externas de detección de actividad de voz y acceso al modelo de segmentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder de 16 bloques) con cabeza CTC |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (límite de entrada: 400.000 muestras decodificadas, 25 s a 16 kHz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ruso (ru) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), más `config.json`, `modeling_gigaam.py` y `tokenizer.model` |

## Arquitectura y entrenamiento

El modelo emplea un encoder Conformer de 16 bloques que procesa 64 bandas mel y una cabeza CTC de 257 clases (incluida la clase blank). La decodificación se realiza con un tokenizador SentencePiece. La configuración identifica el modelo como `v3_e2e_ctc`. El modelo cachea información posicional y puede usar precisión mixta en CUDA; el dispositivo debe seleccionarse antes del primer forward pass.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El repositorio no incluye un pipeline de entrenamiento, solo los pesos, la configuración, el código del modelo y el tokenizador del snapshot original.

## Capacidades

- Transcripción de voz en ruso con normalización de texto y puntuación mediante `transcribe(path)`.
- Obtención de marcas temporales por palabra (texto, inicio y fin en segundos desde el comienzo del fichero) mediante el decodificador `CTCGreedyDecoding` y las utilidades `compute_frame_shift` y `frames_to_words` del paquete `gigaam`.
- Transcripción de grabaciones largas mediante `transcribe_longform(path)`, que devuelve segmentos que pueden contener varias palabras; requiere dependencias separadas de detección de actividad de voz y acceso al modelo de segmentación.
- Procesamiento de audio mono a 16 kHz (el cargador mezcla canales con FFmpeg).
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Subtitulado de vídeo en ruso: el modelo genera transcripciones con puntuación y, con el decodificador adicional, intervalos por palabra que permiten sincronizar subtítulos con la pista de audio.
- Indexación y búsqueda de archivos de audio: las marcas temporales por palabra permiten construir índices que localizan el instante exacto de una palabra en una grabación, útil para búsqueda por palabras clave en archivos de voz.
- Anotación de corpus de voz para investigación: los intervalos CTC sirven como propuesta inicial para etiquetado temporal, que después se revisa manualmente comparando con marcas independientes de habla.
- Edición de audio basada en transcripción: al disponer de inicio y fin de cada palabra, un editor puede cortar o eliminar segmentos concretos de una grabación a partir de su transcripción.
- Verificación de integridad de modelos en producción: los hashes SHA-256 publicados de los cuatro ficheros permiten comprobar que el modelo cargado coincide con el snapshot original antes de desplegarlo.
- Transcripción de notas de voz cortas: con el límite de 25 segundos por fichero, encaja en mensajes de voz de mensajería que se procesan uno a uno.
- Análisis de llamadas o entrevistas en ruso: mediante `transcribe_longform` y segmentación VAD se pueden procesar grabaciones de mayor duración divididas en segmentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,4 GB, por lo que los pesos en precisión original caben holgadamente en GPUs de consumo.
- GPU recomendadas: el ejemplo de la model card usa CUDA; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- GPU de consumo: por el tamaño del repositorio (0,4 GB) es previsible que quepa en cualquier GPU de consumo con suficiente VRAM para los pesos y las activaciones, aunque no se publican cifras exactas.
- Opciones de despliegue: carga mediante `transformers.AutoModel.from_pretrained` con `trust_remote_code=True` y `local_files_only=True`; el decodificador de marcas temporales requiere el paquete `gigaam` (revisión con el decodificador de word timing, versión 0.2.0) y `torchaudio`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Entorno verificado en la model card: Linux con CUDA y FFmpeg, Python 3.14.4, PyTorch 2.15.0+cu132, torchaudio 2.11.1+cu132, Transformers 4.57.1, huggingface-hub 0.36.2, hydra-core 1.3.8, OmegaConf 2.3.1, SentencePiece 0.2.3, NumPy 2.5.5, SciPy 1.18.1 y `pyannote.core==6.1.0`.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables (parámetros, contexto, rendimiento o disponibilidad) para establecer una comparativa fiable.

## Limitaciones y advertencias

- Solo soporta ruso; no se documentan otros idiomas.
- Las marcas temporales CTC no establecen con precisión cuándo empieza o termina realmente una palabra: una palabra puede comenzar en silencio o extenderse hasta una pausa por efecto de la puntuación. La model card recomienda comprobar el audio antes de hacer un corte.
- Las palabras omitidas, las sustituciones y la pérdida de puntuación pueden hacer que un intervalo parezca más corto de lo que es.
- El límite de 400.000 muestras decodificadas (25 segundos) provoca un `ValueError` en ficheros más largos en la ruta corta.
- `transcribe_longform` queda fuera de la comprobación de ficheros cortos y requiere dependencias separadas de VAD y acceso al modelo de segmentación.
- El decodificador de marcas temporales depende de una revisión concreta del paquete `gigaam` (0.2.0); otras versiones pueden exponer interfaces distintas.
- Es necesario revisar el código Python descargado (`modeling_gigaam.py`) antes de permitir que Transformers lo ejecute con `trust_remote_code=True`, y verificar los hashes SHA-256 antes de cargar el modelo.
- Para comparar puntuaciones entre revisiones hay que mantener fijos las muestras, las características, las longitudes válidas, la precisión y el backend de atención, y comparar también IDs de token, posiciones de frame e intervalos de palabra además del texto.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible.
- Licencia MIT: permite uso comercial, pero conviene conservar el aviso de copyright y la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/YuriyKrasilnikov/GigaAM-v3-E2E-CTC-Word-Timing
- Snapshot original de `ai-sage/GigaAM-v3` (rama `e2e_ctc`): https://huggingface.co/ai-sage/GigaAM-v3/tree/cec030b4c4f35d928e4a9044a3bdb29ebd499fac
- Repositorio GigaAM con el decodificador de word timing: https://github.com/salute-developers/GigaAM/tree/7447938d791c4f3e643386ee22c33777004293a5
