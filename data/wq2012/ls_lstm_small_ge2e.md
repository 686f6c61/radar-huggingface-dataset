# wq2012/ls_lstm_small_ge2e

## Resumen
`ls_lstm_small_ge2e` es un modelo de reconocimiento de hablante (no un modelo de lenguaje) que produce embeddings de voz de 192 dimensiones para tareas de verificación e identificación de hablantes. Lo desarrolla wq2012 como parte de la biblioteca `FlaxSpeaker`, una reimplementación en JAX/Flax, escrita desde cero a partir de artículos publicados, de técnicas clásicas de speaker verification (GE2E, Dr-Vectors, ATP y PFAS). El proyecto no es un producto oficial de Google.

El modelo resuelve un problema concreto: extraer una representación vectorial invariante al contenido léxico y sensible a la identidad del hablante, de modo que dos locuciones del mismo hablante queden cerca en el espacio cosmético y dos de hablantes distintos queden lejos. Es relevante ahora por su transparencia metodológica (código abierto, pesos en SafeTensors y exportes TFLite con `jax2tf`) y porque sirve como punto de referencia reproductible en un benchmark pequeño (232 hablantes) entrenado íntegramente en CPU.

El diseño es mínimo: backbone LSTM «small» con pooling temporal `asp` y función de pérdida GE2E softmax, con 1.710.914 parámetros de inferencia. No es un modelo de chat ni multilingüe; su idioma de entrenamiento es inglés LibriSpeech.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM (`small`) con pooling temporal `asp` (attentive statistical pooling) y cabeza GE2E softmax |
| Parametros totales | 1.710.914 (encoder + cabeza de scoring; excluye pesos de clasificador solo de entrenamiento; metadatos Hub: 1.710.912) |
| Parametros activos | no es MoE |
| Longitud de contexto | Ventana de entrada fija en los exportes TFLite: 180 frames (~1,8 s) a 16 kHz; entrenamiento con cultivos variables `U(90, 180)` frames |
| Tipos de cuantizacion | FP32 y INT8 (exportes `model_fp32.tflite` y `model_int8.tflite` del encoder) |
| Idiomas soportados | no disponibles (entrenado sobre LibriSpeech, inglés; la tarea es independiente del idioma salvo por el frontend acústico) |
| Licencia | Apache-2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`), Flax Msgpack (`flax_model.msgpack`), TFLite (`model_fp32.tflite`, `model_int8.tflite`) |

Frontend acústico: 80 coeficientes Mel en escala logarítmica natural a 16 kHz, con VAD a nivel de frame por energía y CMVN (`flaxspeaker.AudioFrontend`), que no es un `AutoFeatureExtractor` de Hugging Face.

## Arquitectura y entrenamiento
La arquitectura es un encoder recurrente LSTM de tamaño «small» que procesa secuencias de frames Mel y application de pooling temporal `asp` para colapsar la secuencia en un único vector de 192 dimensiones. La función de pérdida es GE2E softmax (Wan et al. 2018, ecuación 6) con centroides exactos «leave-one-out»; la verificación se realiza con similitud coseno. El diseño recupera las ideas de cuatro artículos: GE2E (arXiv:1710.10467), Dr-Vectors (arXiv:2104.01989), ATP para pooling temporal (arXiv:2202.12163) y PFAS para scoring sin parámetros (arXiv:2203.05642). Todos los componentes se reimplementaron en JAX/Flax a partir de las publicaciones, sin código ni datos propietarios.

El entrenamiento se realizó únicamente con LibriSpeech: 232 hablantes, 5.788 locuciones, mini-batches de 32 locuciones (8 hablantes por 4 locuciones cada uno), 2.400 pasos, aproximadamente 13,27 épocas, con `S_safe = X + 2` épocas de margen de seguridad y warmup de 240 pasos, semilla 42, en una estación de trabajo con CPU. La pérdida de entrenamiento y el EER de validación alcanzan la meseta de convergencia en este corpus, pero el techo absoluto está limitado por la diversidad de hablantes (232) frente a corpus industriales. Se registra que la evaluación con el código actual reproduce las métricas archivadas en `eval_results.json`, y que la desviación estándar entre semillas 0-2 del EER 1-utt pooled es de 0,08-0,41 % absoluto, con un intervalo de confianza bootstrap del 95 % (8.000 ensayos) de unos 0,8 % de semianchura.

## Capacidades
- Extracción de embeddings de hablante de 192 dimensiones por locución.
- Verificación de hablante (1:1) por similitud coseno entre embeddings.
- Identificación de hablante (1:N) si se dispone de una galería de embeddings.
- Scoring en dos modos de evaluación: 1-utt y 3-utt (agregación de tres locuciones).
- VAD a nivel de frame por energía y normalización CMVN integradas en el frontend.
- Soporte de exportes TFLite (FP32 e INT8) para despliegue en entornos sin JAX.
- No dispone de tool calling, generación de texto, capacidades multimodales ni razonamiento en varios pasos: es un extractor de características de audio.

## Casos de uso
- Verificación de identidad por voz en aplicaciones de autenticación: comparar el embedding de una locución nueva con el del hablante registrado mediante similitud coseno, con un umbral ajustado a partir de las métricas de `eval_results.json`.
- Control de acceso telefónico o en centralita: usar el frontend con VAD por energía para recortar silencios y procesar audioconferencias de calidad moderada a 16 kHz.
- Detección de duplicidad o suplantación en catálogos de audio: agrupar locuciones por hablante en una biblioteca y detectar que una supuesta cara distinta pertenece al mismo hablante.
- Diarización ligera de grabaciones cortas: segmentar una locución por VAD y asignar cada segmento al hablante más probable dentro de una galería conocida.
- Despliegue en dispositivos con `model_int8.tflite`: con 1,7 millones de parámetros y encoder cuantizado, el modelo cabe en un móvil o en un sistema embebido y ejecuta inferencias sobre ventanas fijas de 180 frames.
- Referencia académica y línea base: usar el checkpoint como punto de comparación reproducible en experimentos con JAX/Flax, dado que el código y los pesos están abiertos y el proceso de entrenamiento está documentado paso a paso.
- Filtrado de contenido de audio en pipelines de datos: etiquetar locuciones por hablante para evitar fugas entre particiones de entrenamiento y evaluación.

## Benchmarks y rendimiento

Resultados publicados en la model card (LibriSpeech, dominio interno, división de 232 hablantes):

| Punto del entrenamiento | EER 1-utt (pooled) | EER 3-utt (pooled) |
|---|---|---|
| Paso 400 | 20,00 % | 16,40 % |
| Paso 2000 (rodilla) | 14,67 % | 10,80 % |
| Paso 2400 (final) | 14,00 % | 10,20 % |
| Universidad pooled final | 21,73 % | 18,27 % |

Las métricas completas (EER 1-utt y 3-utt, minDCF, ROC-AUC, intervalos bootstrap al 95 % y subconjunto de 10 hablantes de VoxCeleb1-O) están en `eval_results.json`. Para orientación, la model card cita sistemas ECAPA-TDNN publicados entrenados con VoxCeleb2-dev con alrededor de 0,9 % EER en VoxCeleb1-O (Desplanques et al., 2020) y sistemas de menos de 1 millón de parámetros con alrededor del 2 % (Wang et al., EfficientTDNN, 2022). Esos valores no son comparables directamente: proceden de corpus de miles de hablantes, no de los 232 usados aquí.

## Requisitos de hardware
- VRAM estimada: el modelo ocupa decenas de megabytes en FP32 y menos en INT8; con 1,7 millones de parámetros, la inferencia cabe holgadamente en cualquier GPU de consumo, incluso en la primera RTX 3060, y no requiere GPU.
- GPU recomendadas: cualquiera con soporte CUDA o ROCm para JAX/Flax; no es necesario acelerador para uso en producción, dado el tamaño.
- Cabe en GPU de consumo: sí, en toda la gama, y también en CPU.
- Opciones de despliegue: `flaxspeaker` (JAX/Flax), TensorFlow Lite mediante los exportes `jax2tf`, y cualquier entorno capaz de ejecutar SafeTensors en JAX. No hay soporte para vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento completo se realizó en CPU, lo que sugiere un coste de inferencia muy bajo, pero no se han publicado cifras de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ls_lstm_small_ge2e` (este) | 1,71 M | 180 frames (~1,8 s) en exportes TFLite | 14,00 % EER 1-utt / 10,20 % EER 3-utt (LibriSpeech, 232 hablantes) | Apache-2.0 | Hugging Face, PyPI, GitHub |
| ECAPA-TDNN (modelos publicados de referencia) | no disponible | no disponible | ~0,9 % EER en VoxCeleb1-O (Desplanques et al., 2020) | no disponible | no disponible |
| Sistemas sub-1M tipo EfficientTDNN | < 1 M | no disponible | ~2 % EER (Wang et al., 2022) | no disponible | no disponible |
| Otros checkpoints de FlaxSpeaker (misma colección) | no disponible | no disponible | no disponible | Apache-2.0 | Colección FlaxSpeaker en Hugging Face |

La comparación con los sistemas industriales no es directa: ese entrenamiento usa VoxCeleb2-dev (5.994 hablantes, ~1,1 M de locuciones), mientras que este checkpoint usó 5.788 locuciones de 232 hablantes. Las cifras absolutas de EER están condicionadas por esa diferencia de corpus.

## Limitaciones y advertencias
- El modelo está entrenado exclusivamente con LibriSpeech en inglés y 232 hablantes; no hay datos sobre su comportamiento en otros idiomas, acentos o condiciones de grabación distintas a las de LibriSpeech.
- No es una reproducción a gran escala de los artículos originales, que se ejecutaron en infraestructura y datos internos de Google. El autor lo indica explícitamente.
- La model card advierte de que el proyecto «no es un producto oficialmente soportado de Google».
- El frontend acústico (`flaxspeaker.AudioFrontend`) no es un `AutoFeatureExtractor` de Hugging Face; los pipelines estándar de `transformers` no lo usarán directamente.
- Los exportes TFLite solo incluyen el encoder con entrada fija sin máscara de 180 frames (`[1, 180, 80]`), lo que limita el procesamiento de locuciones más largas o de duración variable sin un paso de segmentación previo.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; en verificación, el riesgo es asignar falsamente la misma identidad a hablantes distintos, muy relevante con el EER de 14,00 % en modo 1-utt.
- Los umbrales de decisión no vienen fijados en la model card; deberán calibrarse con los datos propios a partir de las métricas de `eval_results.json` y de las curvas ROC-AUC y minDCF publicadas.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las licencias de los datasets de origen (LibriSpeech, CN-Celeb, VoxCeleb) si se usa con fines específicos de evaluación comparativa.
- El tamaño del repositorio es de 0,1 GB; las descargas son bajas (149) y no hay «likes», por lo que el soporte comunitario y la validación independiente son escasos.

## Enlaces
- Hugging Face: https://huggingface.co/wq2012/ls_lstm_small_ge2e
- Colección FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- GitHub: https://github.com/wq2012/FlaxSpeaker
- PyPI: https://pypi.org/project/flaxspeaker/
- GE2E, «Generalized End-to-End Loss for Speaker Verification»: https://arxiv.org/abs/1710.10467
- Dr-Vectors, «Decision Residual Networks and an Improved Loss for Speaker Recognition»: https://arxiv.org/abs/2104.01989
- ATP, «Attentive Temporal Pooling for Conformer-based Streaming Language Identification in Long-form Speech»: https://arxiv.org/abs/2202.12163
- PFAS, «Parameter-Free Attentive Scoring for Speaker Verification»: https://arxiv.org/abs/2203.05642
