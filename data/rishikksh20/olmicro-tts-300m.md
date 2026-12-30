# rishikksh20/olmicro-tts-300M

## Resumen

OLMicro-TTS-300M es un modelo de sintesis de voz (text-to-speech) en ingles desarrollado por el usuario de Hugging Face rishikksh20. Se trata de un ajuste fino del modelo de lenguaje OLMicro 275M de Ai2 (Allen Institute for AI), adaptado para predecir tokens de audio NeuCodec a partir de texto fonemizado, generando voz a 24 kHz con una frecuencia de 50 tokens por segundo de audio.

El modelo resuelve el problema de la sintesis de voz neuronal ligera: con 359,5 millones de parametros almacenados en FP32, puede adaptarse y ejecutarse en una unica GPU de consumo (el entrenamiento se realizo en una RTX 4080 de 16 GB). Admite generacion de voz a partir de texto solo o condicionada por un clip de referencia y su transcripcion, lo que abre la puerta a la clonacion de voz zero-shot.

Su relevancia actual radica en que demuestra que un modelo de lenguaje pequeno (~300M) puede servir de base para TTS de calidad con recursos muy limitados. No obstante, se trata de un checkpoint de investigacion temprano (80.000 pasos de adaptacion): la inferencia es inconsistente entre distintas prompts y hablantes, y el autor planea extender el entrenamiento a 300.000-500.000 pasos para mejorar la estabilidad y la similitud de hablante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje tipo transformer (OLMicro de Ai2) adaptado a prediccion autorregresiva de tokens de audio NeuCodec; texto fonemizado con eSpeak NG |
| Parametros totales | 359.543.680 (359,5M) tras expansion de vocabulario |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (prompt + audio) durante el entrenamiento |
| Tipos de cuantizacion | no disponible (checkpoint almacenado en FP32) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors; requiere codigo personalizado (`trust_remote_code=True`) en una revision fijada |
| Pipeline | text-to-speech |
| Entrada/salida | Texto (fonemas US English) -> tokens NeuCodec (50 tokens/s) -> WAV mono 24 kHz via decodificador NeuCodec ONNX |
| Muestreo | top-k 50, temperatura 1.0; vocabulario de 65.536 codigos de voz + token de fin de voz (`100355`) |

## Arquitectura y entrenamiento

OLMicro-TTS-300M parte de allenai/olmicro-275m-base, un modelo de lenguaje de 275M de parametros. El autor expandio el vocabulario de salida para incluir los 65.536 codigos de voz de NeuCodec y un token de fin de voz, ampliando el total a 359,5M parametros. En inferencia, eSpeak NG convierte el texto en fonemas de ingles estadounidense con marcas de acentuacion y puntuacion; el modelo predice un token NeuCodec por paso a 50 tokens por segundo de audio, y un decodificador NeuCodec (ONNX) convierte esos tokens en onda de audio. El token EOS de texto del modelo base (`100257`) es independiente del token de fin de voz.

El entrenamiento se realizo sobre el dataset neuphonic/emilia-yodas-english-neucodec, con un total aproximado de 3.837 horas de audio procesadas en dos fases: 1.500 pasos de alineacion para entrenar los embeddings de los nuevos tokens y las filas de salida, seguidos de 80.000 pasos de ajuste fino completo del modelo. El contexto de entrenamiento fue de 2.048 tokens, con un objetivo de 8.192 codigos de voz por paso de optimizador acumulados entre utterances. Todo el proceso corrio en una RTX 4080 de 16 GB durante unos dos dias. Al paso 80.000, la log-verosimilitud negativa de validacion fue de 8,0139 para los codigos de voz y 1,6399 para el token de parada.

## Capacidades

- Sintesis de voz en ingles a 24 kHz a partir de texto plano.
- Condicionamiento de voz (voice conditioning): permite guiar el timbre con un clip de referencia y su transcripcion, codificados como tokens NeuCodec (lista plana de indices 0-65.535).
- Generacion sin condicionamiento de voz, unicamente desde texto.
- Salida configurable: archivo WAV mono (requiere acceso al decodificador NeuCodec ONNX) o codigos de voz sin decodificar (formato `.npy`) para quienes no tengan acceso al decodificador.
- Generacion controlada por semilla (`--seed`) para reproducibilidad y variacion de lectura.
- Fonemizacion con eSpeak NG, lo que aporta puntuacion y acentuacion al texto.
- Ejecucion en CUDA con fallback a CPU.
- No dispone de tool calling, soporte de agentes, vision, audio de entrada ni capacidad multilingue (solo ingles).

## Casos de uso

- Prototipado de asistentes de voz en ingles: el modelo permite generar locuciones de prueba para validar pipelines conversacionales sin depender de APIs de terceros, ejecutando en una GPU de consumo con 16 GB o menos.
- Investigacion en clonacion de voz zero-shot: la opcion de referencia con transcripcion y codigos NeuCodec permite experimentar con similitud de hablante y estudiar la estabilidad del condicionamiento antes de escalar a modelos mayores.
- Generacion de audiolibros y contenido narrado en ingles: con una ventana de 2.048 tokens y generacion a 50 tokens/s, es adecuado para fragmentos cortos en produccion de prueba, aunque la sintesis de formato largo aun es inestable.
- Datos sinteticos para entrenamiento de ASR: al poder emitir codigos de voz y audio WAV con semillas reproducibles, sirve para ampliar corpus de reconocimiento de voz en ingles con voces variadas.
- Educacion e investigacion academica: al ser un modelo pequeno (359,5M) y entrenable en una sola RTX 4080, es una plataforma didactica para estudiar adaptacion de LLM a modalidad de audio y decodificacion de tokens discretos.
- Pruebas de accesibilidad y locucion de interfaz: permite generar avisos y mensajes hablados en ingles para maquetas de aplicaciones, con la ventaja de que el modelo puede correr en local sin enviar texto a servicios externos.
- Benchmarking interno de decodificadores de audio: los codigos de voz `.npy` generados pueden alimentar distintos decodificadores NeuCodec para comparar calidad de reconstruccion sin depender del decodificador oficial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, WER, MOS) en la informacion disponible. El autor unicamente reporta metricas de entrenamiento: log-verosimilitud negativa de validacion al paso 80.000 de 8,0139 para los codigos de voz y 1,6399 para el token de parada, medidas de prediccion de siguiente token que no equivalen a calidad perceptual. El autor indica explicitamente que la naturalidad y la similitud de hablante deben evaluarse escuchando el audio generado.

## Requisitos de hardware

- VRAM estimada para inferencia: con 359,5M parametros en FP32, el checkpoint ocupa aproximadamente 1,5 GB; en FP16/BF16 rondaria los 0,7-0,8 GB, mas el decodificador NeuCodec ONNX (tamano exacto no disponible). El autor entreno el modelo en una RTX 4080 de 16 GB.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente para inferencia segun el formato de pesos; el autor uso una RTX 4080 para el entrenamiento completo.
- Cabe en GPU de consumo: si, en tarjetas de gama media y alta (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090) y presumiblemente en modelos con 8 GB o menos.
- Fallback a CPU: el script `infer.py` ejecuta OLMicro en CUDA cuando esta disponible y cae a CPU en caso contrario, aunque la latencia en CPU no esta documentada.
- Opciones de despliegue: el modelo se publica como codigo personalizado de transformers con `trust_remote_code=True` en una revision fijada; el autor proporciona `infer.py` como script de inferencia. No se documentan integraciones con vLLM, TGI, llama.cpp u Ollama, ni formatos GGUF.
- Latencia y throughput: no disponibles. El modelo genera a 50 tokens de audio por segundo de audio, pero no se reportan tiempos de reloj ni factores de tiempo real.
- Requisitos adicionales: Python 3.11 o 3.12, PyTorch, `transformers==5.15.1`, `phonemizer==3.6.0`, `espeakng-loader==0.2.4`, `onnxruntime`, `soundfile` y `numpy`. El decodificador NeuCodec ONNX requiere aceptar condiciones de acceso y un token de lectura de Hugging Face de la misma cuenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OLMicro-TTS-300M (este modelo) | 359,5M | 2.048 tokens | TTS ingles, condicionamiento de voz | no disponible | Hugging Face, codigo personalizado |
| Base: allenai/olmicro-275m-base | 275M | no disponible | LLM de texto | no disponible | Hugging Face |
| NeuTTS (referencia citada por el autor para el formato de prompt) | no disponible | no disponible | TTS | no disponible | Repositorio GitHub citado en la model card (enlace incompleto) |

No se dispone de datos suficientes en la informacion proporcionada para comparar rendimiento (WER, MOS, similitud de hablante) con alternativas como XTTS, Kokoro o Bark. Cualquier comparacion cuantitativa requeriria evaluaciones no publicadas.

## Limitaciones y advertencias

- Checkpoint de investigacion temprano: tras 80.000 pasos, el propio autor advierte de que la inferencia es inconsistente entre distintas prompts y hablantes.
- Solo ingles: no soporta otros idiomas, y la fonemizacion depende de eSpeak NG en variante US English.
- Ventana de contexto limitada a 2.048 tokens (prompt + audio), lo que restringe la sintesis de formato largo; el autor planea extender el entrenamiento a 300.000-500.000 pasos para mejorar la coherencia en textos largos.
- Clonacion de voz zero-shot aun no afinada: la similitud de hablante, la precision de pronunciacion, el WER y el alineamiento texto-voz son objetivos declarados de post-entrenamiento, no caracteristicas consolidadas.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe consultarse con el autor antes de cualquier despliegue en produccion.
- Dependencia de codigo personalizado: la carga exige `trust_remote_code=True` sobre una revision fijada, lo que implica revisar el codigo remoto por motivos de seguridad.
- Dependencia del decodificador NeuCodec ONNX con condiciones de acceso: sin acceso al decodificador solo se obtienen codigos de voz sin audio.
- Riesgo de alucinacion prosodica y errores de pronunciacion en palabras poco frecuentes o nombres propios, dado el caracter autorregresivo del modelo y el estado temprano del checkpoint.
- Sin datos publicados de sesgos; al entrenarse sobre Emilia-YODAS en ingles, es previsible que herede la distribucion de voces y acentos del corpus (no documentada en la ficha).
- Requiere usar solo clips de referencia con permiso explicito del hablante; el modelo no incorpora mecanismos tecnicos de consentimiento ni marcas de agua.

## Enlaces

- Hugging Face: https://huggingface.co/rishikksh20/olmicro-tts-300M
- Modelo base: https://huggingface.co/allenai/olmicro-275m-base
- Dataset de entrenamiento: https://huggingface.co/datasets/neuphonic/emilia-yodas-english-neucodec
- Decodificador NeuCodec ONNX: https://huggingface.co/neuphonic/neucodec-onnx-decoder
- Codificador NeuCodec: https://huggingface.co/neuphonic/neucodec
- Codigo personalizado del modelo: https://huggingface.co/rishikksh20/olmicro-tts-300M/tree/f281fa6d8aa3572a0209590c1c86f143045413b1
- Configuracion de voz: https://huggingface.co/rishikksh20/olmicro-tts-300M/blob/main/speech_config.json
- Muestras de audio: https://huggingface.co/rishikksh20/olmicro-tts-300M/resolve/main/samples/line01.wav (y line02.wav, line03.wav, line04.wav)
- Repositorio NeuTTS (referencia del formato de prompt; enlace incompleto en la model card): no disponible
