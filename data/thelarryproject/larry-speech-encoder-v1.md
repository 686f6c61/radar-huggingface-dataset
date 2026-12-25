# thelarryproject/larry-speech-encoder-v1

## Resumen

`larry-speech-encoder-v1` es el primer modelo publicado por thelarryproject dentro de su fase 1. Se trata de un codificador de unidades discretas de habla (speech unit ID encoder) con una cabeza CTC auxiliar, disenado para extraer representaciones cuantizadas que un decodificador aguas abajo pueda usar para reconstruir voz con clonacion de hablante. Es, por tanto, un componente de una arquitectura tipo tokenizer de audio al estilo de CosyVoice2, no un modelo de reconocimiento de voz listo para produccion.

El modelo tiene 163.618.694 parametros (los metadatos del Hub reportan 163.639.199) y procesa audio en ingles a traves de un frontend log-mel a 100 Hz, un subsampling convolucional a 25 Hz y dos stacks de seis capas de transformer con attention no causal. Entre ambos stacks se situa una capa FSQ (Finite Scalar Quantization) con un codebook de 15.360 codigos, cuyos IDs discretos son el producto principal del modelo.

Su relevancia es doble. Por un lado, tecnicamente, combina atencion FSMN con atencion multi-cabeza estandar y un esquema de cuantizacion de alta cardinalidad. Por otro, su propuesta de valor es de procedencia: el autor afirma que todos los datos de entrenamiento y evaluacion son de dominio publico, CC0 o CC-BY, sin componentes ND, NC ni SA, lo que lo posiciona como una alternativa verificablemente permisiva frente a tokenizers entrenados sobre corpus con licencias mas restrictivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de dos stacks (6 + 6 capas, no causal), SAN-M con FSMN en el primer stack y MHA tradicional en el segundo, con capa FSQ intermedia y cabeza CTC |
| Parametros totales | 163.618.694 (163.639.199 segun metadatos del Hub) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de codificacion de audio, sin ventana de contexto declarada) |
| Tipos de cuantizacion | FSQ (Finite Scalar Quantization) con codebook de 15.360 codigos; no se documentan formatos de cuantizacion de pesos (GGUF, GPTQ, etc.) |
| Idiomas soportados | Ingles (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |
| Frecuencia de entrada | Log-mel a 100 Hz, submuestreado a 25 Hz y posteriormente a 12,5 Hz |
| Libreria | larry (propia del proyecto) |
| Tamano del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

El pipeline del modelo es secuencial. Primero aplica un frontend log-mel; despues un subsampling convolucional que reduce las caracteristicas de 100 Hz a 25 Hz (factor 4). El primer stack consta de seis capas de transformer no causal con atencion SAN-M, que sustituye el MHA tradicional por capas de atencion FSMN combinadas con una ruta de memoria convolucional (kernel 31 antes del merge y 15 despues) y un segundo subsampling hasta 12,5 Hz tras la capa 3. A continuacion, la capa FSQ cuantiza las representaciones en un conjunto fijo de 15.360 codigos. Finalmente, el segundo stack aplica seis capas de transformer con MHA tradicional, y una cabeza CTC sobre el vocabulario del tokenizer SentencePiece empaquetado (mas el token blank) completa el modelo.

El entrenamiento se realizo sobre 9 conjuntos de datos, con 40.252,8 horas de entrenamiento y 206,7 horas de validacion, y un total de 3.658.563.934 tokens (aproximadamente 3,7B) del vocabulario CTC de SentencePiece. El grueso de los datos proviene de Libriheavy-large (37.000 h), seguido de Common Voice 27.0 (1.800 h) y thelarryproject/scotus (1.100 h); el resto se reparte entre HiFi-TTS v1, VCTK, LJSpeech y Librispeech. Common Voice, SCOTUS, VCTK y Librispeech estan disjuntos por hablante respecto a sus splits de entrenamiento, mientras que Libriheavy y HiFi-TTS comparten hablantes entre train y validacion. El codigo es una aproximacion propia del usado en CosyVoice2 para entrenar un tokenizer similar, sin copia directa, y no se documenta uso de RLHF ni DPO.

## Capacidades

- Codificacion de habla en unidades discretas (unit IDs) mediante FSQ con 15.360 codigos, pensado como entrada de un decodificador de reconstruccion de voz.
- Extraccion de caracteristicas de habla para clonacion de altavoz en combinacion con representacion de hablante y condicionamiento de F0/armonicos (fuera del ambito de este modelo).
- Reconocimiento de voz como tarea auxiliar (cabeza CTC), con un WER normalizado ponderado de aproximadamente 5,52 % en validacion; el autor indica explicitamente que no es el uso previsto.
- Soporte de audio en ingles unicamente.
- Capacidad de condicionamiento mediante secuencias antepuestas (segun la descripcion del decodificador aguas abajo; no disponible como interfaz documentada en el modelo).
- Tool calling, function calling, agentes y razonamiento multi-paso: no disponibles; el modelo no es un LLM.

## Casos de uso

- Tokenizacion de audio para sistemas TTS: el modelo genera IDs discretos que un decodificador aguas abajo puede convertir en voz; encaja en arquitecturas de sintesis del estilo CosyVoice2 donde se necesita un vocabulario de unidades de alta cardinalidad (15.360 codigos) y cobertura casi total (0,999 de uso del codebook).
- Clonacion de voz en pipelines de investigacion: combinando los unit IDs con embeddings de hablante y condicionamiento de F0 se puede reconstruir habla con timbre del hablante de referencia, lo que resulta adecuado para proyectos academicos que necesiten un tokenizer con procedencia limpia.
- Cadenas TTS con datos permisivos: al entrenarse solo con datos PD, CC0 y CC-BY, se puede usar como pieza en productos donde se requiere trazabilidad legal estricta del corpus de entrenamiento.
- Extraccion de caracteristicas para modelos de habla aguas abajo: el segundo stack produce representaciones de 12,5 Hz utiles como entrada de clasificadores de emocion, deteccion de hablante o modelos de audio en ingles.
- Punto de partida para fine-tuning: por su tamano contenido (163,6M parametros) y licencia CC-BY-4.0, sirve como base para experimentos de investigacion con GPU de gama media.
- Evaluacion de provencion de datos: el modelo funciona como referencia para estudiar el impacto de entrenar tokenizers solo con datos permisivos respecto a alternativas entrenadas con corpus NC/SA.
- No es adecuado como sistema de ASR en produccion: el autor limita explicitamente su uso a una tarea proxy, y la cuantizacion FSQ penaliza el rendimiento del CTC.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a este modelo. El autor proporciona unicamente metricas de su tarea proxy CTC (WER normalizado al estilo Whisper, decodificacion greedy):

| Metrica | Resultado |
|---|---|
| WER normalizado ponderado (todos los datasets de validacion) | ~5,52 % |
| WER normalizado / common voice 27 | ~13,4 % |
| WER normalizado / HiFi-TTS | ~0,510 % |
| WER normalizado / libriheavy-test-clean-large | ~3,39 % |
| WER normalizado / libriheavy-test-other-large | ~6,56 % |
| WER normalizado / librispeech-asr | ~5,00 % |
| WER normalizado / scotus | ~4,33 % |
| WER normalizado / vctk | ~1,27 % |
| Perplejidad del codebook FSQ | 5827 (de un maximo de 15360) |
| Uso del codebook | 0,999 (99,9 % de codigos vistos) |

## Requisitos de hardware

- VRAM estimada para inferencia: con 163,6M parametros y pesos en safetensors (repo de 0,7 GB en fp32), la inferencia en fp32 requiere aproximadamente 1 GB; en fp16/bf16 alrededor de 0,4-0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM, incluidas RTX 3060, RTX 4090, A100 y H100; el modelo cabe tambien en GPUs de portatil recientes.
- Inferencia en CPU: viable dado el tamano del modelo y la naturaleza del codificador; no se han publicado cifras de latencia.
- Opciones de despliegue: la libreria propietaria `larry` del proyecto; no se documentan soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|
| thelarryproject/larry-speech-encoder-v1 | 163,6M | No disponible | WER proxy ~5,52 % | CC-BY-4.0 |
| Tokenizer de CosyVoice2 (referencia tecnica) | No disponible | No disponible | No disponible | Apache-2.0 (codigo) |
| Otros tokenizers de habla en Hugging Face | No disponible | No disponible | No disponible | No disponible |

La comparativa directa no esta disponible: el autor indica que su codigo es una aproximacion del usado en CosyVoice2, pero no publica una comparacion de metricas. No se dispone de informacion suficiente para comparar con alternativas del mismo tamano o tarea.

## Limitaciones y advertencias

- No es un modelo de ASR ni de alineacion CTC: el autor indica explicitamente que el CTC es solo una tarea proxy y que no se ha estudiado el impacto de la capa FSQ en su rendimiento para esos usos.
- Solo soporta ingles.
- El WER de ~13,4 % en Common Voice 27 sugiere peor rendimiento en habla espontanea y variada frente a corpus leidos.
- Riesgo de alucinacion: no aplica como en un LLM, pero el CTC puede generar transcripciones incorrectas; su uso como salida textual no esta soportado.
- Licencia CC-BY-4.0: el uso comercial esta permitido con atribucion; no se anaden restricciones ND o NC.
- Procedencia: el autor reconoce que no obtuvo consentimiento explicito para entrenar con IA de los titulares de licencias y que asume PD/CC0/CC-BY como consentimiento.
- La libreria `larry` es propia y no cuenta con un ecosistema amplio de herramientas de despliegue.
- No se documentan interfaces de cuantizacion de pesos para reducir aun mas la huella de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/thelarryproject/larry-speech-encoder-v1
- Repositorio del proyecto: https://github.com/Mekadrom/larry
- CosyVoice (referencia tecnica de la arquitectura): https://github.com/QwenAudio/CosyVoice
- Paper referenciado (arXiv 2407.05407): https://arxiv.org/abs/2407.05407
- Paper referenciado (arXiv 2412.10117): https://arxiv.org/abs/2412.10117
- Paper referenciado (arXiv 2505.17589): https://arxiv.org/abs/2505.17589
- Datasets de entrenamiento: thelarryproject/scotus-index-asr, thelarryproject/vctk-normalized-asr, thelarryproject/librispeech-asr-index-asr-validation, thelarryproject/libriheavy-large-index-asr, thelarryproject/libriheavy-test-clean-large-normalized-asr, thelarryproject/libriheavy-test-other-large-normalized-asr, thelarryproject/hifi-tts-all-normalized-asr, thelarryproject/lj-speech-normalized-asr, thelarryproject/common-voice-27-index-asr
