# uctnlp/omniASR-CTC-300m-Zulu-ORIG-with-ENG

## Resumen

omniASR-CTC-300m-Zulu-ORIG-with-ENG es un modelo de reconocimiento automatico del habla (ASR) basado en la arquitectura Wav2Vec2 con cabecera CTC, publicado por el grupo uctnlp en Hugging Face. Se trata de una conversion del checkpoint original `omniASR_CTC_300M_v2` del proyecto OmniLingual de Meta (facebookresearch), originalmente entrenado en el framework fairseq2 y reempaquetado en formato transformers para su uso directo con la clase `Wav2Vec2ForCTC`. El modelo cuenta con 325.983.920 parametros y un repositorio de 1,3 GB en safetensors.

El modelo emite logits CTC sobre un vocabulario SentencePiece de 10.288 tokens y, segun la model card, puede transcribir voz en multiples idiomas, aunque el nombre del checkpoint sugiere un enfasis en zulu con presencia de ingles. La verificacion de paridad numerica frente al checkpoint fairseq2 original esta confirmada con una tolerancia de `atol=1e-4` sobre una muestra de audio reservada, lo que garantiza que la conversion no degrada las salidas del modelo original.

Su relevancia radica en dos factores: por un lado, facilita el acceso a los modelos OmniLingual de Meta desde el ecosistema transformers sin necesidad de fairseq2; por otro, ofrece una via de bajo coste computacional (300 millones de parametros) para ASR multilingue en produccion. No obstante, la informacion publicada es muy limitada: no se detallan los datos de entrenamiento, los idiomas exactos soportados ni los resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 con cabecera CTC (transformer encoder) |
| Parametros totales | 325.983.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio dependiente de la tasa de frames; no se especifica) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers, pero no documentada) |
| Idiomas soportados | no disponible (la model card indica "multiples idiomas"; el nombre sugiere zulu e ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Wav2Vec2 para ASR: un extractor de caracteristicas convolucional que procesa la forma de onda a 16 kHz, seguido de un encoder transformer de 24 capas con tamano oculto de 1024, 16 cabezas de atencion y una capa feed-forward intermedia de 4096 dimensiones. Sobre la salida del encoder se aplica una cabecera lineal de proyeccion a un vocabulario SentencePiece de 10.288 tokens, entrenada con la funcion de perdida CTC (Connectionist Temporal Classification).

El checkpoint deriva del modelo `omniASR_CTC_300M_v2` del proyecto OmniLingual de Meta, entrenado originalmente en fairseq2. La model card no proporciona detalles sobre el volumen de datos de entrenamiento, la composicion del corpus, el uso de tecnicas de aumento de datos ni si hubo etapas de ajuste fino supervisado adicionales. La unica innovacion tecnica documentada es la conversion a transformers con verificacion de paridad numerica frente al checkpoint original (`atol=1e-4`), lo que permite reproducir las salidas del modelo de referencia dentro del ecosistema Hugging Face.

## Capacidades

- Reconocimiento automatico del habla (ASR) con salida de transcripcion via decodificacion CTC greedy.
- Procesamiento de audio a 16 kHz con normalizacion y remuestreo previo.
- Transcripcion multilingue segun la model card, con enfasis probable en zulu e ingles por el nombre del checkpoint.
- Salida de logits CTC por frame, lo que permite aplicar decodificacion con modelos de lenguaje externos (beam search, shallow fusion) si se desea.
- Compatible con el pipeline `automatic-speech-recognition` de transformers y con endpoints compatibles.
- No soporta tool calling, function calling, agentes, vision ni audio generativo; es un modelo puramente discriminativo de voz a texto.

## Casos de uso

- Transcripcion de reuniones y notas de voz en zulu e ingles: el modelo convierte audio a texto con un coste computacional bajo (300M parametros), adecuado para procesar lotes de grabaciones en servidores modestos.
- Subtitulado automatico de contenido audiovisual: integrado en un pipeline que extrae audio, lo remuestrea a 16 kHz y aplica el modelo para generar subtitulos en los idiomas cubiertos.
- Sistemas de atencion al cliente por voz: transcripcion de llamadas para su analisis posterior o para alimentar un modulo de comprension del lenguaje, gracias a su reducido tamano que permite despliegue en CPU o GPU de gama media.
- Investigacion en ASR de bajos recursos: como punto de partida para fine-tuning en lenguas africanas, dado que deriva de OmniLingual y cubre un vocabulario SentencePiece amplio.
- Indexacion y busqueda de archivos de audio: transcripcion masiva de archivos para construir indices de texto buscables en archivos de medios.
- Prototipado rapido de aplicaciones de voz: su integracion directa con `Wav2Vec2ForCTC` y `AutoProcessor` permite montar un servicio de transcripcion en pocas lineas de codigo.
- Evaluacion comparativa de modelos OmniLingual: al mantener paridad numerica con el checkpoint fairseq2, sirve como referencia para validar conversiones y reproducir resultados experimentales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,3 GB solo para pesos, mas activaciones; en la practica cabe en GPUs con 4 GB o mas.
- En fp16/bf16: alrededor de 0,7 GB de pesos, con margen amplio para lotes pequenos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en GPU de datacenter (A100, H100) para procesamiento por lotes a gran escala.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas; tambien es viable en CPU para transcripciones no criticas en latencia.
- Opciones de despliegue: transformers con `Wav2Vec2ForCTC`, pipeline `automatic-speech-recognition`, endpoints de Hugging Face Inference, y servidores compatibles con la API de transformers (por ejemplo, TGI no soporta Wav2Vec2 de forma nativa; vLLM no esta orientado a ASR; para CPU puede usarse ONNX Runtime tras exportacion).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| omniASR-CTC-300m-Zulu-ORIG-with-ENG | 326 M | no disponible | no disponible (multilingue) | no disponible | Hugging Face (uctnlp) |
| facebook/wav2vec2-large-960h | 317 M | no disponible | Ingles | Apache 2.0 | Hugging Face |
| facebook/mms-300m | 300 M | no disponible | Multilingue (1000+) | CC-BY-NC 4.0 | Hugging Face |
| openai/whisper-small | 244 M | 30 s de audio | Multilingue (99) | Apache 2.0 | Hugging Face |

La comparativa se limita a datos publicos de cada modelo; no se dispone de resultados de benchmarks del modelo uctnlp para establecer comparaciones de rendimiento cuantitativas.

## Limitaciones y advertencias

- La licencia no esta especificada en la model card ni en los metadatos de Hugging Face, lo que impide confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de usarlo en produccion.
- No se documentan los idiomas exactos soportados ni su cobertura; el nombre sugiere zulu e ingles, pero la model card solo indica "multiples idiomas".
- No se detallan los datos de entrenamiento, por lo que se desconocen los sesgos de dominio, acento o genero que pueda arrastrar el modelo.
- Riesgo de alucinacion y errores de transcripcion: como todo modelo CTC, puede producir salidas incorrectas en audio con ruido, solapamiento de hablantes o acentos no representados en el corpus de entrenamiento.
- La decodificacion greedy CTC puede generar repeticiones o caracteres espurios; se recomienda decodificacion con beam search o modelo de lenguaje para produccion.
- El modelo no incluye deteccion de actividad de voz ni segmentacion de hablantes; es necesario preprocesar el audio externamente.
- Rendimiento no verificado en benchmarks publicos; no hay evidencia cuantitativa de su calidad frente a alternativas como Whisper o MMS.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uctnlp/omniASR-CTC-300m-Zulu-ORIG-with-ENG
- Repositorio OmniLingual de Meta: https://github.com/facebookresearch/omnilingual-asr
- Documentacion de Wav2Vec2 en transformers: https://huggingface.co/docs/transformers/model_doc/wav2vec2
- Pipeline de reconocimiento automatico del habla: https://huggingface.co/docs/transformers/main_classes/pipelines#transformers.AutomaticSpeechRecognitionPipeline
