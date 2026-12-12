# wojtke/fastconformer-pl-stream-26m

## Resumen

fastconformer-pl-stream-26m es un sistema de reconocimiento automatico del habla (ASR) en polaco disenado para transcripcion en streaming. Lo desarrolla el usuario wojtke a partir del modelo ingles de NVIDIA stt_en_fastconformer_hybrid_medium_streaming_80ms (CC BY 4.0), adaptandolo al polaco mediante fine-tuning sobre 880,1 horas de habla publica en ese idioma. El modelo se presenta a la Polish ASR Leaderboard V2.

La arquitectura es un encoder FastConformer cache-aware con salida CTC, con 16 bloques de anchura 256 y entrada log-mel de 80 bandas. Genera un frame de salida cada 80 ms y emplea atencion sobre 70 frames a la izquierda y 13 a la derecha, lo que permite decodificacion en tiempo real sin ver audio mas alla de la ventana que esta procesando. El grafo ONNX contiene 26,6 millones de parametros, de los cuales parte de las capas usan pesos de 8 bits.

El sistema se distribuye en dos variantes: un fichero `.nemo` para inferencia offline con CTC greedy y un grafo ONNX en streaming con busqueda prefix beam (beam 32) y un modelo de lenguaje de palabras de 3-gramas. La relevancia actual radica en que ofrece ASR en streaming para polaco con un modelo muy compacto (28,6 MB el grafo ONNX) y licencia CC BY-NC 4.0, lo que lo hace util para investigacion y prototipado, aunque restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer cache-aware con salida CTC (encoder de 16 bloques, anchura 256, entrada log-mel de 80 bandas) |
| Parametros totales | 26,6 M en el grafo ONNX; 26,3 M en el fichero `.nemo` |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de atencion de 70 frames a la izquierda y 13 a la derecha; paso de streaming de 1,12 s (112 frames), ventana de lectura de 121 frames |
| Tipos de cuantizacion | Pesos de 8 bits en parte de las capas del grafo ONNX (`model.mixed.onnx`, 28,6 MB); no se detallan otras cuantizaciones |
| Idiomas soportados | Polaco (pl) |
| Licencia | CC BY-NC 4.0 |
| Formato de pesos | `.nemo` (NeMo), ONNX (`system/model.mixed.onnx`), modelo de lenguaje en `lm.bin` |
| Vocabulario | 512 piezas SentencePiece polacas mas blank; el grafo ONNX lista 1.024 piezas inglesas sin usar que se descartan al decodificar |
| Modelo de lenguaje | 3-gramas de palabras: 692.819 palabras, 3,96 M de probabilidades y pesos de back-off (45,0 MB en total) |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

El encoder es un FastConformer cache-aware de NVIDIA, con 16 bloques de anchura 256 y entrada de 80 bandas log-mel. La atencion abarca 70 frames a la izquierda y 13 a la derecha, y el grafo de streaming avanza 1,12 s (112 frames de caracteristicas) por paso, leyendo una ventana de 121 frames y manteniendo en cache las activaciones de frames anteriores. El modelo original era hibrido (CTC y transducer, 32,4 M); se convirtio a solo CTC porque la rama transducer nunca se entreno para polaco.

El entrenamiento se realizo en tres etapas consecutivas sobre 880,1 horas de habla polaca tras el filtro de longitud del entrenador. La etapa 1 (380,4 h) combino Multilingual LibriSpeech (74,0 h), VoxPopuli (96,4 h), FLEURS train (9,2 h), Common Voice (56,9 h), CLARIN-PL Studio (27,2 h), PWr AZON y otros (12,2 h) y YouTube filtrado (104,4 h). La etapa 2 (588,4 h) sustituyo el YouTube filtrado por las 312,4 h completas. La etapa 3 (880,8 h) anadio SpokesBiz (264,4 h), SpokesMix (9,8 h), DiaBiz (7,8 h) y CLARIN Mobile (10,3 h). Solo en la variante 26m, una ejecucion de 8.000 pasos dentro de la etapa 1 uso 231,9 h de habla inglesa con la perdida inglesa a peso mitad. Se aplicaron controles para excluir las grabaciones de validacion y test de la leaderboard y evitar solapamientos con los conjuntos de evaluacion.

El sistema de streaming anade un modelo de lenguaje de palabras de 3-gramas (692.819 palabras, 3,96 M de probabilidades) con busqueda prefix beam de beam 32. Los ajustes del decodificador son: peso del 3-gramas 0,45, bonus de palabra 1,5, penalizacion por palabra desconocida -6,0. La salida son palabras polacas en minusculas sin puntuacion; no hay normalizacion de numeros (la mayoria se escriben como palabras, aunque pueden aparecer digitos) y el sistema de streaming elimina las muletillas "yyy", "eee" y "mmm".

## Capacidades

- Reconocimiento automatico del habla en polaco, tanto en modo offline (CTC greedy sobre grabaciones completas) como en streaming (grafo ONNX con beam search).
- Decodificacion en tiempo real con latencia controlada gracias al encoder cache-aware y al paso de 1,12 s.
- Integracion de un modelo de lenguaje de 3-gramas de palabras para mejorar la precision del streaming.
- Eliminacion de muletillas ("yyy", "eee", "mmm") en la variante de streaming.
- Salida de texto en minusculas sin puntuacion, sin normalizacion de numeros.
- No soporta tool calling, function calling, agentes, vision, audio mas alla de ASR ni modo de razonamiento.
- Capacidad multilingue limitada al polaco (el modelo base era ingles, pero la adaptacion es solo a polaco).

## Casos de uso

- Subtitulado en directo de reuniones y eventos en polaco: el grafo ONNX procesa audio en streaming con pasos de 1,12 s y mantiene cache de frames anteriores, lo que permite generar subtitulos con un retardo acotado.
- Transcripcion de llamadas de atencion al cliente: el modelo offline (`.nemo` con CTC greedy) transcribe grabaciones completas de forma sencilla y con bajo coste computacional al tener solo 26,3 M de parametros.
- Prototipado de asistentes de voz en polaco: el reducido tamano del grafo ONNX (28,6 MB) permite desplegarlo en dispositivos con recursos limitados para experimentacion.
- Investigacion en ASR de bajos recursos: sirve como punto de partida para fine-tuning sobre otros idiomas eslavos o para comparar estrategias de decodificacion (greedy frente a beam con 3-gramas).
- Indexacion y busqueda de archivos de audio polacos: la transcripcion offline permite generar transcripciones para motores de busqueda sobre archivos de audio historicos o archivisticos.
- Evaluacion comparativa en la Polish ASR Leaderboard V2: el modelo esta disenado y publicado para participar en dicha leaderboard, lo que facilita la reproducibilidad de experimentos academicos.
- Generacion de corpus etiquetados: al ser un modelo pequeno y rapido, puede usarse para pre-etiquetar grandes volumenes de audio polaco antes de una revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el modelo se ha enviado a la Polish ASR Leaderboard V2, pero no incluye cifras de WER, MMLU ni otros conjuntos de evaluacion. Tampoco se detallan latencias ni throughput medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el grafo ONNX ocupa 28,6 MB y el fichero `.nemo` 26,3 M de parametros, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 4090, A100 o H100 no aprovecharian el modelo por su reducido tamano. Es adecuado para CPU y para GPUs de gama baja.
- Cabe en GPU consumer: si, en cualquier GPU consumer actual e incluso en dispositivos embebidos, dado el tamano del grafo ONNX.
- Opciones de despliegue: NVIDIA NeMo para el fichero `.nemo` (clase `EncDecCTCModelBPE`); ONNX Runtime para el grafo de streaming a traves del paquete `pl_stream_asr` (`python -m pl_stream_asr.transcribe`, ver RUNNING.md). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el paso de streaming es de 1,12 s por iteracion, lo que da una idea del retardo minimo del modo streaming.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| fastconformer-pl-stream-26m | 26,6 M (ONNX) / 26,3 M (`.nemo`) | Atencion 70 frames izq. / 13 der.; paso 1,12 s | Polaco | CC BY-NC 4.0 | `.nemo`, ONNX |
| nvidia/stt_en_fastconformer_hybrid_medium_streaming_80ms (modelo base) | 32,4 M (hibrido CTC + transducer) | Streaming, ventana de 80 ms por frame de salida | Ingles | CC BY 4.0 | NeMo |
| Whisper (variantes pequenas) | desde 39 M en adelante | Ventana de 30 s no streaming | Multilingue | MIT | safetensors, GGUF, etc. |

La comparacion con Whisper es orientativa: se trata de un modelo no streaming y multilingue, mientras que fastconformer-pl-stream-26m es especifico de polaco y esta optimizado para streaming. No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial sin autorizacion expresa del autor.
- Solo soporta polaco; no es un modelo multilingue.
- La salida no incluye puntuacion ni normalizacion de numeros; los digitos pueden aparecer de forma inconsistente.
- El grafo ONNX conserva 1.024 piezas inglesas sin usar que se descartan al decodificar; el fichero `.nemo` las tiene cortadas, con salida greedy identica en las 2.535 grabaciones de desarrollo probadas.
- El modelo se entreno sobre datos publicos que pueden contener sesgos de dominio, acento o genero; no se documentan analisis de sesgo.
- Riesgo de alucinacion y errores en condiciones de ruido, audio fuera de dominio o habla no estandar; no se aportan cifras de WER para cuantificarlo.
- El modelo base era hibrido CTC + transducer, pero la rama transducer nunca se entreno para polaco y se descarto; solo esta disponible la salida CTC.
- El fichero `.nemo` conserva rutas de entrenamiento originales de NVIDIA y de la maquina de entrenamiento del autor; NeMo no las usa en inferencia, pero conviene revisarlas antes de reutilizar el checkpoint.
- No hay garantias de rendimiento en produccion ni datos de latencia o throughput publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wojtke/fastconformer-pl-stream-26m
- Modelo base: https://huggingface.co/nvidia/stt_en_fastconformer_hybrid_medium_streaming_80ms
- Polish ASR Leaderboard V2: https://huggingface.co/spaces/michaljunczyk/pl-asr-leaderboard-v2
- Dataset Multilingual LibriSpeech: https://huggingface.co/datasets/facebook/multilingual_librispeech
- Dataset VoxPopuli: https://huggingface.co/datasets/facebook/voxpopuli
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Common Voice scripted speech 26: https://huggingface.co/datasets/Peacockery/common-voice-scripted-speech-26
