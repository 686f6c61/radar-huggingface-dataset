# onemira/nemo-fastconformer-10eu-114m-onnx

## Resumen

`onemira/nemo-fastconformer-10eu-114m-onnx` es un espejo byte a byte del archivo ONNX int8 del modelo NVIDIA NeMo FastConformer Multilingual 10-EU (114M) empaquetado por el proyecto `k2-fsa/sherpa-onnx`. No se trata de un modelo nuevo ni de un reentrenamiento: el autor (onemira) redistribuye exactamente el mismo archivo `sherpa-onnx-nemo-fast-conformer-transducer-be-de-en-es-fr-hr-it-pl-ru-uk-20k-int8.tar.bz2` (106.546.673 bytes, SHA-256 `06072bad...ccad6`) que se usa en dispositivos Android de gama baja con menos de 5,5 GiB de RAM.

El modelo subyacente es un FastConformer de tipo transducer (RNN-T) para reconocimiento automatico del habla, con unos 114 millones de parametros y un vocabulario de 20.000 tokens (sufijo `20k`). Cubre diez idiomas europeos: aleman, ingles, espanol, frances, croata, italiano, polaco, ruso, ucraniano y bielorruso. Su relevancia practica esta en que ofrece ASR multilingue de calidad razonable en un paquete de unos 100 MB cuantizado a int8, apto para inferencia en el propio dispositivo (on-device) sin GPU.

La licencia de los pesos originales es CC-BY-4.0 (NVIDIA), mientras que el export ONNX y el empaquetado del archivo pertenecen a `k2-fsa/sherpa-onnx` bajo Apache-2.0. El espejo declara explicitamente que ni NVIDIA ni `k2-fsa` respaldan a OneMira.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer transducer (RNN-T), encoder Conformer con atencion submuestreada |
| Parametros totales | 114M (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de inferencia por segmento, no especificada) |
| Tipos de cuantizacion | int8 (unica variante distribuida en este repo) |
| Idiomas soportados | be, de, en, es, fr, hr, it, pl, ru, uk |
| Licencia | cc-by-4.0 (pesos); export ONNX Apache-2.0 |
| Formato de pesos | ONNX dentro de archivo `.tar.bz2` (sherpa-onnx) |

## Arquitectura y entrenamiento

El modelo es un FastConformer, variante del encoder Conformer de NVIDIA NeMo optimizada para reducir coste computacional mediante submuestreo de la secuencia de entrada y atencion de complejidad lineal en algunos bloques. Se combina con un decodificador transducer (RNN-T) para alineamiento secuencial sin necesidad de un modelo de lenguaje externo durante la decodificacion. El vocabulario de 20.000 tokens es compartido entre los diez idiomas, lo que permite decodificacion multilingue con un unico grafo.

No se dispone en la informacion proporcionada de detalles sobre el numero de horas de audio de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino supervisado. La model card del espejo no aporta informacion de entrenamiento; solo documenta el proceso de empaquetado y los hashes de integridad. El export a ONNX int8 lo realiza `k2-fsa/sherpa-onnx`, no el autor del espejo.

## Capacidades

- Reconocimiento automatico del habla (ASR) en streaming y por lotes sobre audio de entrada.
- Transcripcion multilingue en diez idiomas europeos con un unico modelo y vocabulario compartido.
- Inferencia on-device en CPU, sin necesidad de GPU ni aceleradores dedicados.
- Integracion con `sherpa-onnx` para despliegue en Android, iOS, Linux y otros entornos embebidos.
- Deteccion de cambios de idioma dentro de una misma grabacion (multilingue por diseno del vocabulario unificado).
- No soporta tool calling, agentes, vision ni audio generativo: es exclusivamente un modelo de reconocimiento de voz.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripcion de reuniones en dispositivos moviles: el modelo cabe en menos de 5,5 GiB de RAM y se ejecuta en CPU, permitiendo transcribir audio en tiempo real sin enviar datos a la nube.
- Subtitulado automatico multilingue en aplicaciones de video: al cubrir diez idiomas europeos con un solo archivo, se puede generar subtitulos en espanol, aleman, frances, etc. sin cambiar de modelo.
- Asistentes de voz offline para Android: integrado via `sherpa-onnx`, permite dictado y comandos de voz en dispositivos de gama baja sin conexion.
- Atencion al cliente en centros de llamadas: transcripcion por lotes de grabaciones para analisis posterior, con coste de infraestructura minimo al ser un modelo de 114M en int8.
- Accesibilidad para personas con discapacidad auditiva: transcripcion en vivo de conversaciones presenciales en el propio telefono.
- Investigacion en ASR multilingue de bajo recursos: sirve como linea base ligera para experimentos de adaptacion o comparacion con modelos mayores, al ser un espejo reproducible con hash verificado.
- Digitalizacion de archivos de audio historicos en varios idiomas europeos: procesamiento local en lote sin dependencia de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del espejo no incluye metricas de WER, latencia ni throughput; solo documenta el tamano del archivo (106.546.673 bytes) y su SHA-256.

## Requisitos de hardware

- VRAM estimada: no aplica en el caso tipico; el modelo esta pensado para CPU. En GPU, la huella seria inferior a 1 GB en int8 (114M parametros).
- GPU recomendadas: no requiere GPU. Cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutarlo, pero es sobredimensionada para este modelo.
- Cabe en GPU de consumo: si, en cualquier GPU consumer, aunque su uso previsto es CPU.
- RAM en dispositivo: el autor indica que se usa en Android con menos de 5,5 GiB de RAM total del sistema.
- Opciones de despliegue: `sherpa-onnx` (principal), ONNX Runtime, y cualquier runtime compatible con ONNX. No se distribuye en formato GGUF ni para vLLM/TGI (no son aplicables a ASR).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| onemira/nemo-fastconformer-10eu-114m-onnx (este) | 114M | 10 (be, de, en, es, fr, hr, it, pl, ru, uk) | no disponible | CC-BY-4.0 / Apache-2.0 | ONNX int8 |
| Whisper small (OpenAI) | 244M | ~99 | 30 s por ventana | MIT | safetensors, GGUF, ONNX |
| Whisper base (OpenAI) | 74M | ~99 | 30 s por ventana | MIT | safetensors, GGUF, ONNX |
| NeMo FastConformer original (NVIDIA) | 114M | 10 (mismos) | no disponible | CC-BY-4.0 | NeMo `.nemo` |

El modelo se situa entre Whisper base y Whisper small en numero de parametros, con menos idiomas que Whisper pero con un vocabulario unificado de 20.000 tokens y un export ONNX int8 ya empaquetado para `sherpa-onnx`. No se dispone de datos de WER comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un espejo, no un modelo original: cualquier problema de calidad o sesgo proviene de los pesos de NVIDIA NeMo y del export de `k2-fsa/sherpa-onnx`, no del autor del repo.
- Solo se distribuye la variante int8; no hay pesos en fp16/fp32 en este repositorio, lo que limita la precision maxima alcanzable.
- Cobertura limitada a diez idiomas europeos; no soporta arabe, chino, japones ni otras familias linguisticas.
- No hay informacion publicada sobre sesgos acusticos, rendimiento por dialecto ni robustez ante ruido; se desconoce el comportamiento en condiciones adversas.
- Riesgo de alucinacion en ASR: como todo modelo transducer, puede generar transcripciones plausibles en segmentos de silencio o ruido.
- Restricciones de licencia: los pesos son CC-BY-4.0, lo que exige atribucion a NVIDIA; el export ONNX es Apache-2.0. Verificar el cumplimiento de ambas al redistribuir.
- El autor declara explicitamente que ni NVIDIA ni `k2-fsa` respaldan a OneMira; para produccion se recomienda usar el archivo upstream directamente desde `k2-fsa/sherpa-onnx` y verificar el SHA-256.
- Repo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/onemira/nemo-fastconformer-10eu-114m-onnx
- Archivo upstream (sherpa-onnx asr-models): https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-nemo-fast-conformer-transducer-be-de-en-es-fr-hr-it-pl-ru-uk-20k-int8.tar.bz2
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- NVIDIA NeMo: https://github.com/NVIDIA/NeMo
- Provenance del espejo: `SOURCE.json`, `NOTICE.txt`, `LICENSE.html`, `LICENSE.sherpa-onnx` (incluidos en el repo)
