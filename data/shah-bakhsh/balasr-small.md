# shah-bakhsh/BalASR-Small

## Resumen

BalASR-Small es un adaptador LoRA (PEFT) para reconocimiento automatico del habla (ASR) en balochi, construido sobre el modelo base openai/whisper-small. Lo desarrolla el autor shah-bakhsh bajo el paraguas del proyecto BalVoice, y se publica como adaptador experimental, no como modelo completo. Su proposito es cubrir una lengua de bajos recursos (balochi, codigo ISO `bal`) para la que los modelos multilingues genericos rinden muy por debajo de lo aceptable: segun la model card, el modelo base fijo obtiene un WER de 0,958 y un CER de 0,485 en el conjunto de prueba, mientras que el adaptador baja a un WER de 0,617 y un CER de 0,251.

La relevancia del proyecto es doble. Por un lado, demuestra que un adaptador ligero sobre un Whisper-small (unos 244 millones de parametros en el modelo base) puede mejorar de forma sustancial una lengua no cubierta por el entrenamiento original. Por otro, documenta de forma transparente sus limites: el autor declara explicitamente que no es un sistema certificado para produccion, que no se ha validado con hablantes nativos independientes y que la salida validada es unicamente en escritura arabe, no en alfabeto latino.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, con un tamano de 0,0 GB (solo pesos del adaptador en safetensors). Se trata, por tanto, de una publicacion de investigacion temprana orientada a quien quiera reproducir o continuar el trabajo, no a un despliegue comercial inmediato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer encoder-decoder Whisper-small |
| Parametros totales | No disponible (el adaptador es un subconjunto de bajo rango; el base openai/whisper-small tiene unos 244 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entradas de audio limitadas a 30 segundos y 25 MiB, sin truncado silencioso |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Balochi (`bal`); salida validada en escritura arabe |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador); el base oficial se carga con el loader restringido de Torch para los `.bin` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado con PEFT sobre openai/whisper-small, un transformer encoder-decoder con atencion estandar (no hay atencion lineal ni decodificacion especulativa en la informacion disponible). El adaptador modifica los pesos del base sin reentrenarlo por completo, lo que explica el reducido tamano del repositorio. La carga requiere las revisiones exactas del base y la configuracion de runtime documentadas en `release.json`; el autor insiste en fijar el commit exacto del repositorio y en no sustituir entornos Torch compartidos a la ligera.

El entrenamiento se realizo sobre 11.397 grabaciones en la particion de entrenamiento, con parada temprana segun un esquema de validacion predefinido tras 2.000 actualizaciones del optimizador. El mejor checkpoint fue `step_0001200`. La evaluacion se hizo sobre 479 grabaciones de test, con CER 0,2505 y WER 0,6165, frente a CER 0,4854 y WER 0,9583 del base fijo. El autor senala que dos generaciones truncadas por limite siguen puntuadas y que el texto latino no emparejado no proporciono supervision de habla en alfabeto latino, por lo que solo el perfil en escritura arabe esta validado. No se documentan detalles sobre composicion del dataset, uso de RLHF/DPO ni numero de tokens de audio.

## Capacidades

- Transcripcion de audio a texto en balochi, con salida en escritura arabe como perfil validado.
- Reconocimiento sobre clips de hasta 30 segundos y 25 MiB, sin truncado silencioso.
- Inferencia en CPU: el autor indica que no se requiere GPU, aunque con latencia sustancial.
- Carga como adaptador PEFT sobre el base oficial fijado por revision.
- No soporta tool calling ni function calling (no es un LLM conversacional).
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio generativo mas alla del TTS mencionado como componente del proyecto (salida acotada a unos 15 segundos).
- Multilingue limitado: unicamente balochi; no se documenta transferencia a otras lenguas.

## Casos de uso

- Transcripcion de entrevistas y testimonios en balochi: el adaptador permite convertir grabaciones de hasta 30 segundos en texto en escritura arabe, con un CER de 0,25 que, aunque lejos de produccion, es util para indexacion y busqueda aproximada.
- Investigacion linguistica de bajos recursos: sirve como punto de partida reproducible para estudiar el efecto de LoRA sobre Whisper en lenguas sin cobertura, comparando con el base fijo documentado en la model card.
- Archivado y catalogacion de audio historico: la transcripcion automatica facilita metadatos y busqueda sobre fondos sonoros en balochi que hoy carecen de texto asociado.
- Prototipos de subtitulado: para clips cortos, el modelo puede generar subtitulos preliminares que un hablante nativo revise despues, dado el WER de 0,62 que exige correccion humana.
- Docencia y preservacion del idioma: permite generar material textual a partir de audio para cursos o corpus, siempre con revision humana.
- Base para fine-tuning posterior: al ser un adaptador PEFT, otro equipo puede continuar el entrenamiento con mas datos o ajustar el perfil de salida sin reentrenar Whisper-small completo.
- Evaluacion comparativa de ASR de bajos recursos: el repositorio incluye `evaluation.json`, `training.json` y `verification.json`, lo que lo hace util como referencia metodologica en experimentos academicos.

## Benchmarks y rendimiento

| Metrica | Base fijo (whisper-small) | BalASR-Small |
|---|---|---|
| CER (test, 479 grabaciones) | 0,4854 | 0,2505 |
| WER (test, 479 grabaciones) | 0,9583 | 0,6165 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un modelo ASR y no de un LLM.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el autor indica que la inferencia se probo en CPU con Torch 2.14.1+cu126 y que no se requiere GPU.
- GPU recomendadas: no disponibles; al ser un adaptador sobre whisper-small, cualquier GPU consumer moderna deberia poder ejecutarlo, pero no se documenta.
- Cabe en GPU consumer: previsiblemente si, al tratarse de whisper-small mas un adaptador LoRA, aunque el autor no lo confirma.
- Opciones de despliegue: script `inference.py` incluido en el repositorio, con `requirements.txt` y FFmpeg; descarga via `huggingface_hub.snapshot_download` fijando el commit exacto. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor advierte de "latencia sustancial en CPU"; no se proporcionan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Licencia | Enfoque |
|---|---|---|---|---|
| BalASR-Small | Adaptador LoRA sobre whisper-small (~244 M base) | 30 s | Apache-2.0 | ASR balochi, escritura arabe |
| openai/whisper-small | ~244 M | 30 s | Apache-2.0 | ASR multilingue generico, sin balochi validado |
| openai/whisper-large-v3 | ~1.550 M | 30 s | Apache-2.0 | ASR multilingue de mayor calidad, sin balochi especifico |

No se dispone de datos de otros adaptadores ASR para balochi en la informacion proporcionada, por lo que la comparativa con alternativas especificas de la misma lengua queda como no disponible.

## Limitaciones y advertencias

- El propio autor declara que no es un reconocimiento perfecto ni certificado para produccion.
- El WER de 0,62 implica que mas de la mitad de las palabras requieren correccion; no es apto para transcripcion sin supervision humana.
- Solo esta validada la salida en escritura arabe; el texto latino no recibio supervision de habla y no debe considerarse fiable.
- Sesgos conocidos: no disponibles; no se documenta analisis de sesgo por dialecto, genero o edad.
- Riesgo de alucinacion: no evaluado en la model card; en ASR, el riesgo se traduce en sustituciones y omisiones de palabras.
- Las etiquetas de hablante no estan verificadas como identidades reales.
- No se incluyen grabaciones originales ni transcripciones; los permisos de las fuentes son autoatribuidos por el usuario.
- La licencia Apache-2.0 cubre el adaptador, pero los bases upstream conservan su atribucion y el release no otorga derechos nuevos sobre las grabaciones originales.
- Requiere fijar revisiones exactas del base y del repositorio; cargar revisiones distintas puede romper la reproducibilidad.
- No es un LLM conversacional: no debe usarse para dialogo, agentes ni tool calling.
- El TTS mencionado en el proyecto tiene salida acotada a unos 15 segundos y el autor advierte que una forma de onda valida no garantiza inteligibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/shah-bakhsh/BalASR-Small
- Modelo base: https://huggingface.co/openai/whisper-small
- Referencia de Whisper (paper): https://arxiv.org/abs/2212.04356
- Referencia de SpeechT5 (mencionado en la citacion): https://arxiv.org/abs/2110.07205
- Repositorio del proyecto BalVoice: no disponible en la informacion proporcionada
- Demo o espacio asociado: no disponible en la informacion proporcionada
