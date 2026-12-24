# turkishai/wav2vec2-xls-r-300m-cv8-turkish

## Resumen

`turkishai/wav2vec2-xls-r-300m-cv8-turkish` es un espejo comunitario del modelo `mpoyraz/wav2vec2-xls-r-300m-cv8-turkish`, un sistema de reconocimiento automático del habla (ASR) para turco. Se trata de un ajuste fino del modelo multilingue `facebook/wav2vec2-xls-r-300m` sobre el corpus Common Voice 8.0 en turco. El espejo lo publica la organizacion Turkish AI y solo anade documentacion de atribucion y licencia; los pesos son identicos a los del repositorio original.

El modelo resuelve la transcripcion de audio a texto en turco con un rendimiento declarado de 10,61 % de WER y 2,67 % de CER en el split de test de Common Voice 8 TR. Tiene 300 millones de parametros y una arquitectura convolutional-transformadora propia de la familia wav2vec2 de XLS-R, entrenada por Facebook AI sobre grandes volumenes de audio multilingue y adaptada despues al turco.

Su relevancia practica reside en que ofrece una linea base solida y ligera para ASR en turco con licencia Apache 2.0, integrable en pipelines con Hugging Face Transformers y con soporte de un modelo de lenguaje N-gram (KenLM) entrenado sobre Wikipedia en turco para mejorar la decodificacion. No obstante, su rendimiento cae de forma notable en condiciones acusticas complejas (36,46 % de WER en dev data y 40,91 % en test data del evento Robust Speech).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 XLS-R (extractor convolucional de caracteristicas + transformer codificador) |
| Parametros totales | 300 M (aprox. 300 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; evaluado con `chunk_length_s 5.0` y `stride_length_s 1.0` en el evento Robust Speech) |
| Tipos de cuantizacion | no disponible (repo en PyTorch/safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch / safetensors (repo de 1,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/wav2vec2-xls-r-300m`, un checkpoint preentrenado de forma auto-supervisada sobre audio de mas de 140 idiomas. Sobre esa base se realiza un ajuste fino supervisado para turco con un objetivo CTC, usando todos los splits `validated` de Common Voice 8.0 TR excepto el split `test`. El pipeline de preprocesado y carga de datos se implemento en el repositorio `mpoyraz/wav2vec2-turkish`.

Los hiperparametros del ajuste fino son: `learning_rate` 2,5e-4, 20 epocas, `warmup_steps` 500, congelacion del extractor de caracteristicas (`freeze_feature_extractor`), `mask_time_prob` 0,1, `mask_feature_prob` 0,1, `feat_proj_dropout` 0,05, `attention_dropout` 0,05, `final_dropout` 0,1, `activation_dropout` 0,05, batch de 8 por dispositivo en entrenamiento y evaluacion y `gradient_accumulation_steps` 8. Se entrenó con Transformers 4.17.0.dev0, PyTorch 1.10.1, Datasets 1.17.0 y Tokenizers 0.10.3. No se documenta RLHF ni DPO.

Ademas, se prepara un modelo de lenguaje N-gram entrenado con KenLM sobre articulos de Wikipedia en turco, generado con el repositorio `ngram-lm-wiki` en formato ARPA y convertido a binario. Para el procesado de texto turco en la evaluacion se requiere el paquete `unicode_tr`.

## Capacidades

- Reconocimiento automatico del habla en turco (transcripcion de audio a texto con salida CTC).
- Decodificacion beam search con soporte para modelo de lenguaje N-gram externo (KenLM) entrenado sobre Wikipedia en turco.
- Procesado de audio por segmentos con solapamiento (`chunk_length_s` y `stride_length_s`) para ficheros de duracion arbitraria.
- Integracion con el pipeline `automatic-speech-recognition` de Hugging Face Transformers.
- Compatibilidad con el flujo de evaluacion del Robosity Speech Event (datasets `speech-recognition-community-v2/dev_data` y `eval_data`).
- No soporta tool calling, function calling, agentes, vision, audio multimodal ni modo de razonamiento.

## Casos de uso

- Transcripcion de notas de voz y audio de aplicaciones moviles en turco: el modelo puede recibir audios cortos chilados con solapamiento y devolver texto en miembro de una integracion estandar con Transformers, dado su tamano de 300 M parametros que permite servir desde una sola GPU.
- Subtitulado de video turco: su licencia Apache 2.0 y su huella de recursos moderada lo hacen apto para pipelines de postproduccion en los que se transcribe audio de forma batch y se alinea con el video.
- Atencion al cliente telefonica automatizada: la transcripcion en tiempo cuasi real permite alimentar un sistema de analitica de llamadas o un asistente conversacional posterior (LLM) con el texto obtenido.
- Creacion de corpus y datasets de turco hablado: el modelo puede transcribir grandes volumenes de audio para construir datasets etiquetados o entrenar modelos propios de ASR o TTS.
- Evaluacion y benchmarking de soluciones ASR en turco: con el pipeline de evaluacion oficial y el paquete `unicode_tr`, sirve como linea base reproducible para comparar motores comerciales o modelos propios.
- Busqueda sobre contenido audiovisual en turco: la transcripcion indexada permite hacer busqueda de texto completo sobre archivos de audio y video.
- Sistemas de accesibilidad (subtitulos automaticos y transcripcion para personas con discapacidad auditiva) en entornos con licencia permisiva.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Dataset | WER | CER |
|---|---|---|
| Common Voice 8 TR (test split) | 10,61 | 2,67 |
| Robust Speech Event - Dev Data (tr) | 36,46 | 12,38 |
| Robust Speech Event - Test Data (tr) | no disponible | no disponible (WER 40,91) |

Observaciones: los resultados empeoran notablemente en el conjunto Robust Speech, que incluye condiciones acusticas mas complejas (ruido, acento, solapamiento). No se publican comparativas con otros modelos en el `model-index`.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: en torno a 1,2 GB solo de pesos (300 M parametros × 4 bytes), mas overhead; en FP16/BF16 aproximadamente 0,6 GB de pesos.
- GPU recomendadas para produccion: NVIDIA A100, H100, L4 o T4 para despliegues de alto throughput; cualquier GPU moderna con al menos 4 GB de VRAM permite inferencia en tiempo real.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer con 6 GB o mas (RTX 2060, RTX 3060, RTX 4090, etc.). Tambien es viable en CPU con latencia mayor.
- Opciones de despliegue: Hugging Face Transformers (pipeline `automatic-speech-recognition`), vLLM no aplica de forma nativa a CTC (no es un modelo generativo de texto), TGI no aplica, `speechbrain` o `torchaudio` como alternativas; `onnxruntime` y `ctranslate2` para optimizacion en CPU/GPU; la decodificacion con KenLM se puede hacer con `pyctcdecode` o `kenlm`.
- Latencia y throughput: no disponibles en la informacion proporcionada. En practicas habituales wav2vec2 300 M en GPU moderna suele procesar audio por debajo del tiempo real; se recomienda medir en el entorno objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | WER Common Voice 8 TR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `turkishai/wav2vec2-xls-r-300m-cv8-turkish` (este) | 300 M | no disponible | 10,61 | Apache 2.0 | Hugging Face (espejo comunitario) |
| `mpoyraz/wav2vec2-xls-r-300m-cv8-turkish` | 300 M | no disponible | 10,61 | Apache 2.0 | Hugging Face (original) |
| `facebook/wav2vec2-xls-r-300m` | 300 M | no disponible | no disponible | Apache 2.0 | Hugging Face (modelo base, sin ajuste a turco) |
| Otros ASR en turco (p. ej. Whisper, modelos de la familia XLS-R fine-tuned por terceros) | no disponible | no disponible | no disponible | no disponible | Hugging Face / OpenAI Whisper (MIT) |

Nota: no se han encontrado en la informacion disponible datos cuantitativos verificables de alternativas en turco para comparar WER en las mismas condiciones; la tabla se limita a los datos confirmados.

## Limitaciones y advertencias

- Es un espejo comunitario: los pesos no se han modificado, pero conviene acreditar al autor original (mpoyraz) y citar su trabajo.
- La evaluacion realizada por el autor no esta verificada (`verified: false` en el `model-index`). La metodologia y los scripts de evaluacion dependen de `unicode_tr` y del pipeline de `speech-recognition-community-v2`.
- Rendimiento degradado en condiciones acusticas complejas (WER 36,46 % en dev y 40,91 % en test del Robust Speech Event).
- Solo soporta turco; no es multilingue.
- Es un modelo CTC (no autoregresivo): puede requerir un modelo de lenguaje externo para reducir errores en palabras poco frecuentes y nombres propios.
- Riesgo de alucinacion textual propio de CTC en pasajes de silencio o ruido (repeticiones o inserciones), que conviene mitigar con VAD y postprocesado.
- No se han documentado sesgos especificos, pero al entrenarse sobre Common Voice 8 (voces predominantemente adultas y con condiciones de grabacion controladas) puede presentar sesgo respecto a acentos, dialectos o voces infantiles subrepresentados.
- La longitud de contexto (en segundos de audio) no esta documentada; para audios largos se recomienda el troceado con solapamiento mostrado en la evaluacion oficial (`chunk_length_s 5.0`, `stride_length_s 1.0`).
- Licencia Apache 2.0: permite uso comercial y modificacion con cumplimiento de la atribucion y avisos de licencia.
- El repositorio ocupa 1,8 GB, superior al peso de los pesos en FP32 por incluir multiples ficheros (posibles checkpoints y artefactos de entrenamiento); conviene revisar los ficheros a descargar antes de desplegar.
- Este modelo no dispone de descargas ni likes significativos en el momento de la ficha (0 descargas, 0 likes), lo que reduce la senal de robustez en produccion frente a alternativas consolidadas.

## Enlaces

- Hugging Face (espejo): https://huggingface.co/turkishai/wav2vec2-xls-r-300m-cv8-turkish
- Hugging Face (original): https://huggingface.co/mpoyraz/wav2vec2-xls-r-300m-cv8-turkish
- Repositorio de referencia del autor (commit original): https://huggingface.co/mpoyraz/wav2vec2-xls-r-300m-cv8-turkish/tree/bdd0bb878d8bf59509611631e334eb073ba57773
- Modelo base: https://huggingface.co/facebook/wav2vec2-xls-r-300m
- Dataset Common Voice 8.0 (turco): https://huggingface.co/datasets/mozilla-foundation/common_voice_8_0
- Repositorio de preprocesado/entrenamiento: https://github.com/mpoyraz/wav2vec2-turkish
- Repositorio de generacion del modelo de lenguaje KenLM: https://github.com/mpoyraz/ngram-lm-wiki
- Paquete de utilidades de texto turco: https://pypi.org/project/unicode_tr/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
