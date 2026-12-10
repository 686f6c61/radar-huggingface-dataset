# uctnlp/omniASR-CTC-300M-v2-Zulu-No-Lwazi

## Resumen

omniASR-CTC-300M-v2-Zulu-No-Lwazi es un modelo de reconocimiento automatico del habla (ASR) para isiZulu, desarrollado por el grupo uctnlp (University of Cape Town NLP) a partir del checkpoint fundacional `omniASR_CTC_300M_v2` de Meta (proyecto OmniLingual). Se trata de un ajuste fino del modelo base `facebook/omniASR-CTC-300M` sobre el conjunto de datos de entrenamiento de ASR en isiZulu, excluyendo deliberadamente el corpus Lwazi, y posteriormente convertido del formato fairseq2 al de Hugging Face `transformers`.

El modelo emplea la arquitectura Wav2Vec2 con cabecera CTC y 325.983.920 parametros (aproximadamente 326 M), con 24 capas de encoder, tamano oculto 1024 y 16 cabezas de atencion. La salida son logits CTC sobre un vocabulario SentencePiece de 10.288 tokens. Su relevancia radica en que cubre una lengua de bajos recursos (isiZulu, hablada por mas de 12 millones de personas en Sudafrica) con un modelo compacto, licencia Apache 2.0 y paridad numerica verificada frente al checkpoint original de fairseq2 (atol=1e-4).

La exclusion del corpus Lwazi en el entrenamiento sugiere un diseno orientado a evaluacion limpia sobre ese conjunto, evitando contaminacion de test. El mejor WER de validacion reportado es 19,82 en el paso 80.000. El modelo esta pensado para inferencia offline o en servidor con `transformers`, y su tamano permite despliegue en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 con cabecera CTC (Wav2Vec2ForCTC) |
| Parametros totales | 325.983.920 (~326 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio dependiente de la configuracion del processor; no especificada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | isiZulu (zu) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,3 GB) |
| Capas de encoder | 24 |
| Tamano oculto | 1024 |
| Cabezas de atencion | 16 |
| FFN intermedio | 4096 |
| Vocabulario | 10.288 (SentencePiece) |
| Framework origen | fairseq2 (convertido a transformers) |
| Frecuencia de muestreo | 16.000 Hz |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Wav2Vec2: un encoder convolucional que procesa la forma de onda cruda a 16 kHz y extrae representaciones latentes, seguido de un transformer de 24 capas con 1024 dimensiones ocultas, 16 cabezas de atencion y FFN de 4096. La cabeza de salida es una proyeccion lineal sobre el vocabulario SentencePiece de 10.288 tokens con funcion de perdida CTC, lo que permite alineamiento sin transcripciones a nivel de fotograma y decodificacion greedy o con beam search.

El entrenamiento parte del checkpoint `omniASR_CTC_300M_v2` de Meta (OmniLingual), un modelo multilingue preentrenado sobre un conjunto amplio de lenguas. El ajuste fino se realizo sobre todos los datos de entrenamiento de ASR en isiZulu excepto el corpus Lwazi, con el objetivo declarado de evaluar de forma no contaminada sobre dicho corpus. No se documentan en la model card el numero de tokens de audio, la composicion exacta del dataset ni si se aplicaron tecnicas de aumento de datos o regularizacion. El mejor WER de validacion fue 19,82 en el paso 80.000. La conversion a `transformers` fue verificada numericamente contra el checkpoint fairseq2 original con tolerancia atol=1e-4.

## Capacidades

- Reconocimiento automatico del habla en isiZulu a partir de audio a 16 kHz.
- Salida de logits CTC sobre vocabulario SentencePiece, decodificables con `processor.decode`.
- Inferencia offline con `transformers` (clase `Wav2Vec2ForCTC` y `AutoProcessor`).
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No soporta tool calling ni function calling (es un modelo puramente acustico).
- No soporta agentes ni razonamiento multi-paso.
- No soporta vision ni audio generativo; solo transcripcion.
- Multilingue limitado: unicamente isiZulu segun la model card.
- No dispone de modo thinking ni capacidades de generacion de texto libre.

## Casos de uso

- Transcripcion de reuniones y actas en isiZulu: el modelo convierte audio de reuniones en texto para generar actas o resumenes posteriores, aprovechando su entrenamiento especifico en la lengua y su bajo coste computacional (~326 M de parametros).
- Subtitulado automatico de contenido audiovisual en isiZulu: integrado en un pipeline de extraccion de audio a 16 kHz y decodificacion CTC, permite generar subtitulos para videos educativos o institucionales en Sudafrica.
- Atencion al cliente en centros de llamadas: transcripcion de llamadas en isiZulu para analitica, control de calidad o busqueda de texto, con despliegue en GPU de consumo o CPU con cuantizacion.
- Investigacion linguistica y corpus: generacion de transcripciones a gran escala para estudios de linguistica de corpus en isiZulu, dado que la licencia Apache 2.0 permite uso academico y comercial sin restricciones.
- Evaluacion comparativa de ASR de bajos recursos: al excluir Lwazi del entrenamiento, sirve como referencia limpia para medir el rendimiento de sistemas ASR en isiZulu sobre ese corpus.
- Accesibilidad: transcripcion en tiempo real de audio para personas con discapacidad auditiva en contextos donde se habla isiZulu, con latencia baja gracias al tamano reducido del modelo.
- Integracion en asistentes de voz locales: como modulo de reconocimiento en un pipeline de voz a texto previo a un LLM, sin depender de servicios en la nube.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| WER de validacion | 19,82 | Mejor checkpoint, paso 80.000 |
| Paridad numerica | atol=1e-4 | Frente al checkpoint fairseq2 original |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un modelo ASR y no de un LLM. Tampoco se reportan WER sobre conjuntos de test independientes ni comparaciones con otros sistemas ASR en isiZulu.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,3 GB de pesos mas activaciones; en FP16 aproximadamente 0,7 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1650 en adelante) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` con PyTorch, Hugging Face Inference Endpoints (tag `endpoints_compatible`), ONNX Runtime si se exporta, o `torchaudio` para preprocesado. No se documentan variantes GGUF para llama.cpp ni soporte en Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera inferencia en tiempo real o superior en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| uctnlp/omniASR-CTC-300M-v2-Zulu-No-Lwazi | ~326 M | audio 16 kHz, ventana no especificada | isiZulu | Apache 2.0 | Hugging Face |
| facebook/omniASR-CTC-300M | ~300 M (clase) | audio 16 kHz | multilingue | no disponible en esta ficha | Hugging Face |
| Wav2Vec2-base (facebook) | ~95 M | audio 16 kHz | ingles principalmente | Apache 2.0 | Hugging Face |

No se dispone de datos de WER comparativos entre estos modelos en la informacion proporcionada, por lo que la comparacion se limita a parametros, licencia y cobertura idiomatica.

## Limitaciones y advertencias

- El modelo solo reconoce isiZulu; no es multilingue ni acepta otros idiomas.
- Riesgo de alucinacion en la transcripcion: como todo modelo CTC, puede producir palabras plausibles pero incorrectas en audio ruidoso o con acentos no vistos.
- WER de validacion de 19,82 implica que aproximadamente una de cada cinco palabras puede ser erronea en condiciones de validacion; el rendimiento en produccion puede degradarse con ruido, solapamiento de hablantes o audio telefonico.
- La exclusion del corpus Lwazi del entrenamiento puede reducir el rendimiento sobre ese dominio concreto si difiere del resto de datos de entrenamiento.
- No se documentan sesgos especificos, pero al entrenarse sobre datos de una region concreta puede tener sesgo hacia variedades dialectales sobrerrepresentadas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `facebook/omniASR-CTC-300M` debe verificarse por si tuviera condiciones adicionales.
- No se documentan requisitos de atribucion ni restricciones de uso aceptable en la model card.
- No hay soporte documentado para cuantizacion GGUF ni para despliegue en llama.cpp u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uctnlp/omniASR-CTC-300M-v2-Zulu-No-Lwazi
- Modelo base: https://huggingface.co/facebook/omniASR-CTC-300M
- Repositorio OmniLingual ASR: https://github.com/facebookresearch/omnilingual-asr
