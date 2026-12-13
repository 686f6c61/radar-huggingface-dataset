# Tayhill1/whisper-tiny-minds14

## Resumen

Whisper Tiny MINDS-14 es un ajuste fino del modelo de reconocimiento automatico del habla (ASR) Whisper Tiny de OpenAI, publicado por el usuario Tayhill1 en Hugging Face. El modelo parte de los pesos originales de Whisper Tiny y se entrena especificamente sobre el subconjunto de ingles estadounidense (en-US) del dataset MINDS-14, un corpus de grabaciones telefonicas de dominio publico orientado a intenciones bancarias. El objetivo es mejorar la transcripcion de audio telefonico corto en ingles frente al modelo base, que rinde peor en ese tipo de grabaciones de 8 kHz.

El modelo tiene 37,76 millones de parametros, una arquitectura transformer encoder-decoder propia de la familia Whisper, y una ventana de audio de 30 segundos por clip. Es un modelo de proposito educativo, generado en el contexto del laboratorio de la Unidad 5 del curso de audio de Hugging Face. Su relevancia es limitada: no es un modelo de produccion, sino un ejemplo de ajuste fino especializado en un dominio concreto con metricas declaradas por el autor.

La licencia no esta declarada de forma explicita en los metadatos del Hub, aunque la model card menciona los terminos Apache 2.0 del checkpoint y el aviso MIT original de OpenAI Whisper. El modelo se publica como material de curso no comercial y no debe usarse para autorizar acciones a partir del texto transcrito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (familia Whisper) |
| Parametros totales | 37.760.640 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | audio de hasta 30 segundos por clip; salida limitada a 225 tokens |
| Tipos de cuantizacion | no disponible (pesos en float32 para inferencia greedy) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible en metadatos; la model card cita Apache 2.0 y el aviso MIT de OpenAI Whisper |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Whisper Tiny, un transformer encoder-decoder con 37,76 millones de parametros. La entrada de audio se convierte a 16 kHz mono y se procesa con el extractor de caracteristicas de 80 bins del modelo original. La decodificacion se realiza en modo greedy, en float32 y con un limite de 225 tokens, usando el tokenizer y los ajustes de generacion que acompanan a los pesos.

El entrenamiento usa el subconjunto en-US de MINDS-14. El autor fija el orden de origen: las primeras 450 filas se reservan para entrenamiento y el resto para evaluacion. El preprocesado convierte las llamadas de 8 kHz a 16 kHz y calcula las caracteristicas de 80 bins con `num_proc=1`. Cinco clips superaban los 30 segundos y en tres de ellos se acortaron las pausas y se ajusto el tempo; ninguna grabacion de evaluacion se modifico. Se realizaron cinco epocas con batch de 12, lo que produjo 190 actualizaciones, con una tasa de aprendizaje maxima de 0,00001 tras 15 pasos de calentamiento y decaimiento lineal. El autor declara comprobaciones de solapamiento de audio y un unico transcript repetido. El repositorio incluye metricas agregadas y hashes, pero no el audio ni las transcripciones de entrenamiento.

## Capacidades

- Transcripcion de voz a texto en ingles para grabaciones telefonicas cortas (hasta 30 segundos por clip).
- Reconocimiento de habla en audio de 8 kHz remuestreado a 16 kHz.
- Generacion de transcripciones con puntuacion y mayusculas (la metrica `wer_ortho` sugiere que el modelo preserva formato ortografico).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo thinking, vision ni audio mas alla de la transcripcion.
- Capacidad multilingue: solo ingles (en).
- No se declaran capacidades de diarizacion, timestamps por palabra ni deteccion de idioma.

## Casos de uso

- Transcripcion de llamadas telefonicas de atencion al cliente en ingles: el modelo esta ajustado sobre MINDS-14, un corpus de intenciones bancarias telefonicas, por lo que es adecuado para prototipos de transcripcion de llamadas cortas de dominio financiero.
- Laboratorios educativos de ASR: sirve como ejemplo practico de ajuste fino de Whisper en el curso de audio de Hugging Face, con un script `transcribe.py` incluido para inferencia local.
- Procesamiento por lotes de grabaciones sinteticas o publicas de hasta 30 segundos: util para validar pipelines de ASR en entornos de investigacion sin datos sensibles.
- Prototipado de asistentes de voz de bajo coste: al tener solo 37,76 millones de parametros, puede ejecutarse en CPU o GPU de gama baja para demos.
- Evaluacion comparativa de tecnicas de normalizacion de texto: el modelo publica metricas con y sin normalizacion (`wer` y `wer_ortho`), lo que permite estudiar el impacto del preprocesado en la evaluacion.
- Generacion de subtitulos para clips cortos de audio en ingles en entornos controlados, siempre con revision humana dado el WER elevado.
- No se recomienda para transcripcion de audio medico, legal o financiero real, ni para autorizar acciones a partir del texto generado.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Modelo base | Modelo ajustado |
|---|---:|---:|
| WER normalizado (MINDS-14 en-US, 113 llamadas) | 0,40378 | 0,30047 |
| WER ortografico (MINDS-14 en-US) | 0,54534 | 0,29735 |
| Sustituciones | 166 | 159 |
| Deleciones | 30 | 62 |
| Inserciones | 488 | 288 |
| Transcripciones normalizadas exactas | 38 | 45 |

El autor reporta ademas una comprobacion separada sobre 70 clips publicos de LibriSpeech de hasta 15 segundos, donde el error normalizado **empeoro** de 0,1303 a 0,1626, lo que confirma que el checkpoint esta especializado en audio telefonico y no generaliza a otras condiciones de grabacion. La mejora en MINDS-14 proviene principalmente de la reduccion de inserciones (de 488 a 288), aunque las deleciones aumentaron de 30 a 62. Las 1.694 palabras de referencia normalizadas requirieron 509 ediciones tras el entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 dado el tamano del modelo (37,76 millones de parametros, repositorio de 0,2 GB).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien funciona en CPU para clips cortos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: transformers (libreria declarada), con soporte de endpoints compatibles segun los tags del Hub. No se declara soporte explicito de vLLM, llama.cpp, Ollama o TGI, aunque al ser un modelo transformers estandar es probable que funcione en la mayoria de frameworks de inferencia, sin garantia del autor.
- Latencia y throughput estimados: no disponibles. El modelo procesa un clip de hasta 30 segundos por llamada y limita la salida a 225 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Whisper Tiny MINDS-14 (este modelo) | 37,76 M | 30 s | en | no disponible (cita Apache 2.0 y MIT) | Hugging Face, 0 descargas |
| openai/whisper-tiny | 37,76 M | 30 s | multilingue | MIT | Hugging Face, ampliamente usado |
| openai/whisper-base | 74,4 M | 30 s | multilingue | MIT | Hugging Face, ampliamente usado |
| openai/whisper-small | 244 M | 30 s | multilingue | MIT | Hugging Face, ampliamente usado |

Frente a Whisper Tiny original, este ajuste mejora el WER en MINDS-14 en-US (0,30 frente a 0,40) pero empeora en LibriSpeech (0,16 frente a 0,13). Whisper Base y Small ofrecen mayor precision general y soporte multilingue, a cambio de mas parametros y VRAM. No se dispone de comparativas con otros ajustes finos de Whisper Tiny sobre MINDS-14 en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de proposito educativo y no comercial segun la model card; verificar los terminos antes de cualquier uso en produccion.
- WER de 0,30 en el dominio objetivo: demasiado alto para transcripcion automatica sin revision humana.
- Especializado en audio telefonico de 8 kHz; empeora en otras condiciones (LibriSpeech: 0,13 a 0,16).
- Solo ingles; no soporta otros idiomas ni deteccion de idioma.
- Aumento de deleciones tras el ajuste (de 30 a 62), lo que implica mayor riesgo de omitir palabras.
- Riesgo de alucinacion y de errores en nombres, cantidades y negaciones; el autor advierte explicitamente de no usar el texto para autorizar acciones.
- No debe usarse con grabaciones privadas segun la model card.
- Ventana de audio limitada a 30 segundos por clip; clips mas largos requieren segmentacion externa.
- Licencia no declarada de forma clara en los metadatos del Hub; la model card cita Apache 2.0 y el aviso MIT de OpenAI, pero la ausencia de un campo de licencia explicito es un riesgo legal.
- Sin descargas ni likes en el momento de la consulta; sin validacion independiente de las metricas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tayhill1/whisper-tiny-minds14
- Modelo base OpenAI Whisper Tiny: https://huggingface.co/openai/whisper-tiny
- Revision concreta del modelo base citada: https://huggingface.co/openai/whisper-tiny/tree/169d4a4341b33bc18d8881c4b69c2e104e1cc0af
- Dataset MINDS-14: https://huggingface.co/datasets/PolyAI/minds14
- Revision del dataset citada: https://huggingface.co/datasets/PolyAI/minds14/tree/40ce77cb32a384e4d50a568e1ec39ac804019d33
- Laboratorio del curso de audio (Unidad 5): https://huggingface.co/learn/audio-course/chapter5/hands_on
- Fixtures de LibriSpeech usados en la comprobacion: https://huggingface.co/datasets/hf-internal-testing/librispeech_asr_dummy
- Licencia CC BY 4.0 del dataset: https://creativecommons.org/licenses/by/4.0/
