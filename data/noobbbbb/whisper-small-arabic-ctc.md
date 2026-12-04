# Noobbbbb/whisper-small-arabic-ctc

## Resumen

Whisper-Small Arabic CTC es un modelo de reconocimiento automatico del habla (ASR) para arabe desarrollado por el usuario Noobbbbb, construido a partir del encoder de Omar10lfc/whisper-small-arabic. La innovacion principal es la eliminacion del decoder de Whisper y su sustitucion por una cabeza CTC (Connectionist Temporal Classification) de 14,2 millones de parametros, lo que da lugar a un modelo de un solo paso, sin decoder autorregresivo, con 102,4 millones de parametros totales y 205 MB en fp16.

El modelo resuelve el problema de la transcripcion rapida de arabe en entornos donde el tamano y la latencia importan mas que la precision maxima: dispositivos edge, CPU, pipelines por lotes y despliegues con recursos limitados. Frente al Whisper-small completo, reduce el numero de parametros un 57,7 % y acelera la inferencia hasta 14,25 veces en GPU, a costa de un incremento de WER de aproximadamente 14 puntos en el benchmark MASC-Arabic.

Es relevante ahora porque demuestra que la reutilizacion del encoder de Whisper con una cabeza CTC ligera es una via viable para ASR de bajo coste en idiomas con recursos limitados como el arabe, y porque su licencia Apache-2.0 permite uso comercial sin restricciones adicionales. El modelo es un modulo PyTorch personalizado, no un modelo estandar de transformers, y esta pensado exclusivamente para arabe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de Whisper + cabeza CTC transformer |
| Parametros totales | 102,4 M (88,2 M encoder congelado + 14,2 M cabeza CTC) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio Whisper de 30 s por segmento) |
| Tipos de cuantizacion | fp16 en pesos; carga en fp32 con autocast fp16 en CUDA |
| Idiomas soportados | arabe (ar) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors / PyTorch (modulo personalizado, no transformers) |

## Arquitectura y entrenamiento

El modelo conserva el encoder de Whisper-small (12 capas, ancho 768, 12 cabezas de atencion, 88,2 M de parametros) congelado y elimina por completo el decoder autorregresivo. Sobre la salida del encoder se anade una cabeza CTC compuesta por una capa de normalizacion, dos capas transformer de ancho 768 con 8 cabezas, FFN de 3072, activacion GELU, pre-norm y dropout 0,1. La salida es un vocabulario de 37 simbolos: el blank de CTC, el espacio y 35 letras arabes.

La entrada es audio mono a 16 kHz convertido a espectrograma log-mel de 80 bins. La decodificacion es CTC voraz: se toma el simbolo mas probable por frame, se fusionan repeticiones y se eliminan los blanks. El entrenamiento se realizo sobre el dataset MohamedRashad/common-voice-18-arabic, segun los metadatos del modelo, aunque la model card no detalla el numero de tokens, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables en ASR). La innovacion tecnica destacable es la eliminacion del decoder, que convierte la inferencia en un unico paso forward y reduce drasticamente el coste computacional frente al modelo completo.

## Capacidades

- Transcripcion de voz a texto en arabe, con salida de caracteres arabes sin diacriticos.
- Decodificacion CTC de un solo paso, sin generacion autorregresiva.
- Inferencia en GPU, CPU y dispositivos edge gracias a su tamano reducido (205 MB en fp16).
- Procesamiento por lotes de audio para pipelines de transcripcion masiva.
- Ejecucion autonoma: el encoder y la cabeza estan incluidos, no requiere el modelo base en inferencia.
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo puramente ASR).
- No soporta vision, audio mas alla de ASR ni otros idiomas distintos del arabe.
- No proporciona timestamps a nivel de palabra ni diarizacion de hablantes.

## Casos de uso

- Transcripcion de audio en dispositivos edge: el modelo cabe en 205 MB en fp16 y puede ejecutarse en CPU con 4 hilos, lo que lo hace adecuado para moviles, Raspberry Pi o dispositivos IoT que necesiten transcribir arabe sin conexion.
- Pipelines de transcripcion masiva por lotes: con un RTF de 0,0105 en Common Voice y 0,0059 en FLEURS, puede procesar horas de audio en minutos en GPU, ideal para indexar archivos de audio o generar subtitulos a gran escala donde la velocidad prima sobre la precision perfecta.
- Investigacion en ASR sin decoder: sirve como referencia para estudiar la reutilizacion de encoders de Whisper con cabezas CTC y comparar el equilibrio precision/velocidad en arabe.
- Prototipado rapido de aplicaciones de voz en arabe: al ser un modulo PyTorch ligero y autonomo, permite integrar transcripcion en demos y MVP sin infraestructura pesada.
- Transcripcion de reuniones o notas de voz en arabe en entornos con GPU modesta (por ejemplo, RTX 2000 Ada Laptop de 8 GB), donde el Whisper completo no alcanza velocidad en tiempo real.
- Filtrado y busqueda de contenido en audio arabe: transcripcion rapida para generar indices de texto searchable en archivos de audio, aceptando un WER mayor a cambio de throughput.
- Preprocesamiento para otros sistemas NLP en arabe: generar transcripciones aproximadas que alimenten clasificadores, resumidores o sistemas de analisis de sentimiento, donde pequenos errores de transcripcion no son criticos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en la model card:

| Dataset | Modelo | WER | CER | RTF | Velocidad |
|---|---|---:|---:|---:|---:|
| MASC-Arabic test (GPU, 200 clips) | Encoder + CTC | 54,96 % | 17,25 % | 0,0169 | 59,2x tiempo real |
| MASC-Arabic test (GPU, 200 clips) | Whisper completo | 40,69 % | 14,51 % | 0,2405 | 4,2x tiempo real |
| MASC-Arabic test (CPU, 50 clips) | Encoder + CTC | 51,58 % | 15,41 % | 1,1287 | 0,89x tiempo real |
| MASC-Arabic test (CPU, 50 clips) | Whisper completo | 35,07 % | 12,70 % | 1,8427 | 0,54x tiempo real |
| Common Voice 18 Arabic val | Encoder + CTC | 18,57 % | 4,16 % | 0,0105 | 4,23x |
| Common Voice 18 Arabic val | Whisper completo | 19,24 % | 4,32 % | 0,0444 | 1,00x |
| FLEURS ar_eg test | Encoder + CTC | 50,47 % | 14,51 % | 0,0059 | 7,24x |
| FLEURS ar_eg test | Whisper completo | 43,79 % | 12,25 % | 0,0427 | 1,00x |

En MASC-Arabic el modelo CTC es 14,25x mas rapido en GPU con un coste de +14,27 WER y +2,74 CER; en CPU es 1,63x mas rapido con +16,52 WER y +2,71 CER. En Common Voice 18 el modelo CTC supera ligeramente al Whisper completo en WER (18,57 % frente a 19,24 %) siendo 4,23x mas rapido. En FLEURS ar_eg el modelo completo es mas preciso pero el CTC es 7,24x mas rapido. La normalizacion de texto elimina diacriticos, tatweel, variantes de alef, puntuacion y caracteres latinos, por lo que los WER no son directamente comparables con otras model cards que usen otra normalizacion.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,2 GB en fp16 para los pesos; con activaciones y lotes pequenos, menos de 1 GB en la mayoria de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor reporta resultados en una NVIDIA RTX 2000 Ada Laptop GPU de 8 GB. Funciona en A100, H100, RTX 4090 y GPUs consumer modestas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1650, RTX 3050, RTX 4090) e incluso en CPU.
- Opciones de despliegue: al ser un modulo PyTorch personalizado (no transformers), requiere cargar el codigo del repositorio; no es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin adaptacion. Se puede servir con TorchServe, FastAPI o scripts PyTorch propios.
- Latencia y throughput: RTF de 0,0169 en GPU (59,2x tiempo real) y 1,1287 en CPU con 4 hilos (0,89x tiempo real) en MASC-Arabic; RTF de 0,0059 en FLEURS (7,24x mas rapido que el modelo completo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (CV18 ar) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper-Small Arabic CTC (este) | 102,4 M | ventana 30 s | 18,57 % | Apache-2.0 | Hugging Face |
| Omar10lfc/whisper-small-arabic (base) | ~242 M (encoder + decoder) | ventana 30 s | 19,24 % | no disponible | Hugging Face |
| Whisper-small original (OpenAI) | 244 M | ventana 30 s | no disponible para arabe especifico | MIT | Hugging Face |

El modelo CTC ofrece un 57,7 % menos de parametros que el Whisper-small completo y una velocidad hasta 14,25x superior en GPU, con una precision ligeramente superior en Common Voice 18 pero inferior en MASC-Arabic y FLEURS. Frente al Whisper-small original de OpenAI, este modelo esta especializado en arabe y es mucho mas ligero, aunque no se dispone de comparacion directa de WER en la informacion proporcionada.

## Limitaciones y advertencias

- Precision limitada en dominios alejados del entrenamiento: WER de 54,96 % en MASC-Arabic y 50,47 % en FLEURS ar_eg, muy por encima de lo aceptable para transcripcion de alta calidad.
- No apto para uso de alto riesgo (medico, legal) sin revision humana, segun la propia model card.
- Solo soporta arabe; no transcribe otros idiomas ni realiza traduccion de voz.
- No proporciona timestamps a nivel de palabra ni diarizacion de hablantes.
- Es un modulo PyTorch personalizado, no un modelo transformers estandar, lo que complica su integracion con ecosistemas como vLLM, TGI o pipelines de Hugging Face.
- Los resultados de benchmarks son declarados por el autor y no estan verificados; la normalizacion de texto propia impide comparaciones directas con otras model cards.
- Riesgo de alucinacion y errores en audio con ruido, acentos no vistos o habla espontanea, dado el WER elevado en benchmarks neutrales.
- Sesgos potenciales derivados del dataset Common Voice 18, que puede no representar toda la diversidad dialectal del arabe.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Noobbbbb/whisper-small-arabic-ctc
- Modelo base: https://huggingface.co/Omar10lfc/whisper-small-arabic
- Dataset Common Voice 18 Arabic: https://huggingface.co/datasets/MohamedRashad/common-voice-18-arabic
- Dataset MASC-Arabic: https://huggingface.co/datasets/MohamedRashad/MASC-Arabic
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Paper Whisper (arXiv 2212.04356): https://arxiv.org/abs/2212.04356
- Paper CTC (arXiv 2205.12446): https://arxiv.org/abs/2205.12446
