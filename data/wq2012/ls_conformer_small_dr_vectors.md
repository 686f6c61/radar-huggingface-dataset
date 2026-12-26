# wq2012/ls_conformer_small_dr_vectors

## Resumen

`ls_conformer_small_dr_vectors` es un modelo de extracción de embeddings de hablante (speaker embeddings) desarrollado por el usuario wq2012 como parte de la biblioteca `FlaxSpeaker`, una reimplementación desde cero en JAX/Flax de algoritmos de reconocimiento de hablante publicados en la literatura académica (GE2E, Dr-Vectors, ATP y PFAS). El modelo emplea una arquitectura Conformer de tamano pequeno con pooling temporal atento (ATP) y una cabeza de puntuacion de verificación derivada de Dr-Vectors con dimensión de salida 192.

Con 2.088.007 parámetros de inferencia (encoder más cabeza de scoring, excluyendo los pesos del clasificador usados solo durante entrenamiento), este checkpoint está disenado para tareas de verificación e identificación de hablante mediante extracción de features de audio a 16 kHz. Su relevancia radica en que es un benchmark reproducible y completamente abierto en JAX, entrenado exclusivamente sobre LibriSpeech (232 hablantes, 5.788 enunciados), lo que permite comparaciones relativas controladas dentro del ecosistema FlaxSpeaker sin depender de datos propietarios ni de infraestructura de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (tamano small) con pooling temporal atento (ATP) |
| Parametros totales | 2.088.007 (encoder + cabeza de scoring; excluye pesos del clasificador de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio variable con recortes U(90, 180) frames en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`) y Flax Msgpack (`flax_model.msgpack`) |
| Dimensión de embedding | 192 |
| Frontend de audio | 80-dim natural-log Mel @ 16000 Hz + VAD por energía a nivel de frame + CMVN |
| Libreria | `flaxspeaker` (JAX/Flax) |
| Pipeline | feature-extraction |
| Datos de entrenamiento | LibriSpeech (232 hablantes, 5.788 enunciados) |
| Pasos de entrenamiento | 2.400 pasos x 32 enunciados (~13.27 epochs), seed 42 |
| Objetivo de entrenamiento | Blended Extended-Set Softmax (0.50 row-softmax + 0.50 extended-set con shift -log N logit) |
| Scorer de verificación | Variante reducida de Dr-Vector (hidden (128, 64) relu + LayerNorm, peso residual fijo 0.25) |

## Arquitectura y entrenamiento

El modelo combina un backbone Conformer de tamano pequeno con una cabeza de pooling temporal atenta (Attentive Temporal Pooling, ATP, adaptada del paper de identificación de idioma en streaming de 2022) que produce un embedding de 192 dimensiones. El objetivo de entrenamiento es un Blended Extended-Set Softmax: una mezcla 0.50/0.50 entre row-softmax y extended-set con un shift de logit -log N, que es una variante de la formulación original del paper (Ec. 2). La puntuacion de verificación usa una variante reducida de Dr-Vectors sin separación base/side-info, con MLP de (128, 64) ReLU más LayerNorm y un peso residual fijo de 0.25.

El entrenamiento se realizo sobre un pool de 232 hablantes y 5.788 enunciados de LibriSpeech, durante 2.400 pasos de gradiente con mini-batches de 32 enunciados (8 hablantes x 4 enunciados), aproximadamente 13.27 epochs, con seed 42 y una estación de trabajo con CPU. Se usaron recortes de longitud variable U(90, 180) frames con máscara de validez exacta. El EER en dominio LibriSpeech evolucionó desde 23,73 % (1 utt) / 21,50 % (3 utt) en el paso 400 hasta 13,20 % (1 utt) / 8,90 % (3 utt) en el paso 2.400, con un codo de convergencia en el paso 2.000 (13,87 % / 8,50 %). Es importante senalar que este es un checkpoint convergido sobre un corpus pequeno de benchmark, no una reproducción a escala completa de los resultados de los papers (que se ejecutaron en infraestructura interna de Google).

## Capacidades

- Extracción de embeddings de hablante de 192 dimensiones a partir de audio a 16 kHz.
- Verificación de hablante (speaker verification) mediante puntuacion con Dr-Vectors y PFAS.
- Identificación de hablante (speaker recognition) en conjuntos cerrados.
- Feature extraction genérica para tareas de audio tanto en modalidad 1-utterance como pooled (3-utterance).
- Frontend integrado con VAD por energía a nivel de frame y CMVN (no es un `AutoFeatureExtractor` de Hugging Face).
- Soporte de code-switching y multilingue no documentado (idiomas no disponibles).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de audio especializado en biometría de voz.

## Casos de uso

- Verificación biométrica de acceso: el modelo genera un embedding de 192 dimensiones que puede compararse por coseno contra un embedding de referencia registrado, usando el scorer Dr-Vector para obtener una puntuacion calibrada en escenarios de control de acceso o autenticación por voz.
- Diarización de reuniones y transcripciones: en un pipeline de segmentación (por ejemplo, con pyannote) el modelo puede generar embeddings por segmento para agrupar turnos de habla por locutor, aprovechando su robustez con audio de 16 kHz mono.
- Control de calidad en centros de atención telefónica: extraer embeddings por llamada para verificar que el agente que atiende es quien dice ser, o para detectar intervenciones de terceras personas en grabaciones almacenadas.
- Evaluación comparativa de investigacion en biometría de voz: el checkpoint esta pensado para comparaciones relativas controladas dentro del benchmark FlaxSpeaker (2.400 pasos, 232 hablantes), útil para reproducir experimentos en JAX/Flax sin depender de VoxCeleb2.
- Prototipado de sistemas de identificación en CPU/GPU modesta: al tener solo 2 millones de parametros y un repo de 0,1 GB, es adecuado para validar pipelines de speaker recognition en entornos de desarrollo antes de escalar a modelos de produccion.
- Deteccion de fraude en reclamaciones de voz: contrastar la voz del solicitante en llamadas sucesivas comparando embeddings con umbrales de EER, aunque con las cautelas de sesgo y alucinación descritas en la seccion de limitaciones.

## Benchmarks y rendimiento

Los datos de EER reportados en la model card son los siguientes:

| Metrica | Paso 400 | Paso 2.000 | Paso 2.400 (final) |
|---|---|---|---|
| LibriSpeech EER 1-utt | 23,73 % | 13,87 % | 13,20 % |
| LibriSpeech EER 3-utt | 21,50 % | 8,50 % | 8,90 % |
| Universal Pooled EER 1-utt | no disponible | no disponible | 21,40 % |
| Universal Pooled EER 3-utt | no disponible | no disponible | 16,93 % |

Notas metodologicas: la desviación estandar entre seeds 0-2 del EER pooled 1-utt es de 0,08–0,41 % absolutos, y el intervalo de confianza bootstrap al 95 % con 8.000 ensayos tiene una semianchura de ~0,8 %. Para orientacion, sistemas ECAPA-TDNN publicados entrenados en VoxCeleb2-dev alcanzan ~0,9 % EER en VoxCeleb1-O (Desplanques et al., 2020) y sistemas de sub-1M parametros ~2 % (Wang et al., EfficientTDNN, 2022); este checkpoint no pretende ser estado del arte, sino un benchmark controlado.

## Requisitos de hardware

- VRAM estimada para inferencia: 2,1M parametros (enceps + scoring) implican un modelo de muy bajo peso; en fp32 ocupa ~8,4 MB y en fp16 ~4,2 MB.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100/H100. Una RTX 3050/4060 o incluso CPU es suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con >1 GB de VRAM (GTX 1050, RTX 2050, RTX 4090, etc.), y tambien en CPU.
- Opciones de despliegue: el modelo usa la libreria `flaxspeaker` (JAX/Flax) y pesos SafeTensors/Msgpack nativos; no hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI (son motores para LLMs, no aplicables aquí).
- Latencia y throughput: no disponibles en la informacion proporcionada; el repositorio pesa 0,1 GB, lo que sugiere tiempos de carga muy bajos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Dataset | EER (VoxCeleb1-O o similar) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `ls_conformer_small_dr_vectors` | 2.088.007 | audio 16 kHz, recortes U(90,180) | LibriSpeech (232 hablantes) | 13,20 % 1-utt / 8,90 % 3-utt (LibriSpeech in-domain) | Apache 2.0 | Hugging Face + PyPI `flaxspeaker` |
| ECAPA-TDNN (Desplanques et al., 2020) | no disponible | audio 16 kHz | VoxCeleb2-dev (5.994 hablantes) | ~0,9 % | no disponible | implementaciones varias |
| EfficientTDNN (Wang et al., 2022) | sub-1M | audio | VoxCeleb2-dev | ~2 % | no disponible | no disponible |

La comparativa es solo orientativa: los EER de los modelos externos son sobre VoxCeleb1-O con entrenamiento a escala miles de hablantes, y los de este checkpoint son sobre LibriSpeech in-domain, por lo que no son directamente comparables.

## Limitaciones y advertencias

- No es un producto oficialmente soportado por Google: es una reimplementación from-scratch en JAX/Flax.
- El checkpoint está entrenado sobre un corpus pequeno (232 hablantes, 5.788 enunciados, <=25 enunciados/hablante) y sus EER absolutos (13,20 % 1-utt) están muy lejos de modelos industriales (sub-1 %).
- Sesgos conocidos: sesgo de dominio hacia LibriSpeech, que es audio de lectura inglesa; el comportamiento fuera de ese dominio no está documentado.
- Riesgo de alucinación: no aplica en el sentido de texto generativo, pero el scorer puede producir puntuaciones espurias cuando los embeddings no provienen del dominio de entrenamiento; los umbrales EER deben recalibrarse en produccion.
- Uso comercial: la licencia Apache 2.0 permite uso comercial con las obligaciones de atribución y aviso de licencia estandar.
- No hay soporte documentado de cuantización (GGUF/int8) ni de integración con motores de servido estándar.
- El frontend no es un `AutoFeatureExtractor` de Hugging Face: cualquier integración debe usar `flaxspeaker.AudioFrontend` para reproducir exactamente el preprocesamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/ls_conformer_small_dr_vectors
- Coleccion FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub del proyecto: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- GE2E: https://arxiv.org/abs/1710.10467
- Dr-Vectors: https://arxiv.org/abs/2104.01989
- ATP (language identification): https://arxiv.org/abs/2202.12163
- PFAS: https://arxiv.org/abs/2203.05642
