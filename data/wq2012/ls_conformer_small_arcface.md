# wq2012/ls_conformer_small_arcface

## Resumen
`ls_conformer_small_arcface` es un modelo de extracción de embeddings de voz (speaker verification/recognition) desarrollado por el usuario wq2012 dentro de la librería FlaxSpeaker, una reimplementación desde cero en JAX/Flax de algoritmos publicados de reconocimiento de hablante. Se trata de un checkpoint de ablación ("Tier 1 Controlled Zoo") entrenado sobre un subconjunto controlado de LibriSpeech (232 hablantes, 5.788 enunciados) con el objetivo de servir de referencia para comparaciones relativas dentro del benchmark del proyecto, no como un modelo de producción a gran escala.

El modelo emplea una arquitectura Conformer de tamaño pequeño con pooling temporal atento (ATP) y un objetivo de entrenamiento ArcFace, y produce embeddings de 192 dimensiones que se comparan mediante similitud coseno para verificar o identificar hablantes. Es relevante ahora como ejemplo reproducible y ligero (2,03 millones de parámetros en inferencia) de pipelines de speaker recognition entrenados en CPU, útil para investigadores que quieran validar infraestructura JAX/Flax y metodologías de evaluación (EER, minDCF, ROC-AUC) antes de pasar a corpus de miles de hablantes.

Conviene destacar desde el principio que el propio autor advierte de que no es un producto oficial de Google, que no reproduce los resultados a gran escala de los papers de referencia y que está entrenado únicamente con LibriSpeech en un presupuesto computacional reducido (2.400 pasos, ~26,54 épocas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (tamaño small) con pooling temporal atento (ATP) |
| Parametros totales | 2.029.892 (encoder + cabeza de scoring; excluye pesos del clasificador de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No aplica como contexto de texto; ventana de entrada de audio variable en entrenamiento U(90, 180) frames; longitud máxima en inferencia no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors en precisión nativa de Flax) |
| Idiomas soportados | no disponibles (datos de entrenamiento en inglés: LibriSpeech ASR) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors); librería flaxspeaker (JAX/Flax) |

Datos adicionales del modelo: dimensión del embedding de salida 192, objetivo de entrenamiento arcface, scoring por similitud coseno, frontend de audio de 80 Mel logarítmicos naturales a 16.000 Hz con VAD por energía y CMVN (no es un `AutoFeatureExtractor` de Hugging Face).

## Arquitectura y entrenamiento
El backbone es un Conformer small (bloques que combinan atención y convoluciones, típico en tareas de audio) seguido de una cabeza de pooling temporal atento (ATP, adaptada de un paper de identificación de idioma, arXiv:2202.12163). Sobre esos embeddings se aplica una cabeza de clasificación con función de pérdida ArcFace durante el entrenamiento; en inferencia esos pesos de clasificador se descartan y el modelo emite directamente un vector de 192 dimensiones que se compara con similitud coseno. El frontend extrae 80 canales Mel en escala de logaritmo natural a 16 kHz y aplica VAD basado en energía y normalización media-varianza (CMVN) antes de la red.

El entrenamiento se realizó con JAX/Flax sobre sólo LibriSpeech: 232 hablantes y 5.788 enunciados, con mini-batches de 64 (8 hablantes x 4 enunciados), 2.400 pasos de gradiente (unas 26,54 épocas) y seed 42, en una estación de trabajo CPU. El margen angular de ArcFace tiene un warmup lineal de 300 pasos y hay un warmup general de 240 pasos. En entrenamiento se usan recortes variables U(90, 180) frames con máscara de validez exacta; el checkpoint liberado coincide con esa configuración (fingerprint step-0 de 8,9878). La convergencia se alcanzó en un pequeño corpus, con EER en LibriSpeech bajando de 24,47% (1-utt) / 20,20% (3-utt) en el paso 400 hasta 8,13% / 4,20% en el paso 2.400 (Universal Pooled: 16,23% / 12,40%). La desviación estándar entre seeds 0-2 es de 0,08-0,41% absoluto, y el intervalo bootstrap al 95% sobre 8.000 trials tiene una semi-amplitud de ~0,8%.

## Capacidades
- Extracción de embeddings de voz de 192 dimensiones para verificación e identificación de hablantes (pipeline `feature-extraction`).
- Comparación mediante similitud coseno con umbrales calibrables.
- Funciona con audio de 16 kHz y recortes variables mediante máscara de validez.
- Detección de actividad de voz basada en energía en el pipeline de frontend.
- Soporte de evaluación con métricas EER, minDCF y ROC-AUC.
- Inferencia en CPU o GPU vía JAX/Flax (pesos safetensors).
- No es un modelo de generación de texto ni de lenguaje natural; no dispone de tool calling, agentes, visión, audio generativo ni razonamiento simbólico.

## Casos de uso
- Verificación biométrica de locutor en banca telefónica o soporte: se compara el embedding de la llamada con el template del usuario y se decide por umbral de similitud coseno; adecuado por su huella de 2 M de parámetros y baja latencia en CPU.
- Autenticación de voz en dispositivos edge: por su reducido tamaño, puede ejecutarse en portátiles o incluso teléfonos con JAX, integrando un paso de verificación local antes de operaciones sensibles.
- Diarización de reuniones como componente auxiliar: los embeddings sirven para agrupar segmentos por hablante en pipelines con clustering (k-means o agglomerative) tras pasar el VAD.
- Validación de metodologías de speaker recognition: es un checkpoint controlado de ablación útil para reproducir tablas de EER/minDCF en entornos de investigación sin depender de corpus de miles de hablantes.
- Pruebas de integración de la librería FlaxSpeaker y de pipelines JAX/Flax: permite verificar frontend de audio, carga de safetensors y evaluación de métricas en un entorno reproducible (seed 42, fingerprint definido).
- Generación de embeddings para indexación de voz en archivos históricos o podcasts (búsqueda por hablante) a pequeña escala, combinando similitud coseno con un motor vectorial.
- Filtrado previo de datasets de audio: clasificación rápida de segmentos como mismos/diferentes hablantes antes de procesos de transcripción o anotación manual.

## Benchmarks y rendimiento
Los datos de benchmark reportados en la model card se centran en LibriSpeech (in-domain):

| Metrica | Valor reportado |
|---|---|
| EER 1-utt (LibriSpeech, paso 400) | 24,47% |
| EER 3-utt (LibriSpeech, paso 400) | 20,20% |
| EER 1-utt (LibriSpeech, paso 2000) | 8,33% |
| EER 3-utt (LibriSpeech, paso 2000) | 4,40% |
| EER 1-utt (LibriSpeech, paso 2400, final) | 8,13% |
| EER 3-utt (LibriSpeech, paso 2400, final) | 4,20% |
| EER Universal Pooled 1-utt (final) | 16,23% |
| EER Universal Pooled 3-utt (final) | 12,40% |

Referencias orientativas citadas por el autor: ECAPA-TDNN entrenado en VoxCeleb2-dev ~0,9% EER en VoxCeleb1-O; sistemas sub-1M ~2% (EfficientTDNN, 2022). No se publican resultados detallados en VoxCeleb1 ni CN-Celeb para este checkpoint concreto en la información disponible.

## Requisitos de hardware
- VRAM estimada: puesto que el modelo tiene 2.029.892 parámetros en inferencia, el peso en fp32 ocupa ~8,1 MB y en fp16/bf16 ~4,1 MB; la memoria total de inferencia vendrá dominada por los buffers de activación y la longitud del audio, no por los pesos.
- GPU recomendadas: cualquier GPU moderna (RTX 3060/4060 en adelante) es sobredimensionada para este modelo; el autor lo entrenó y evaluó en CPU, por lo que GPU no es indispensable.
- Cabe holgadamente en cualquier consumer GPU e incluso en CPU, Raspberry Pi de gama alta o móviles con soporte JAX.
- Opciones de despliegue: la vía natural es la librería `flaxspeaker` (JAX/Flax); vLLM, llama.cpp, Ollama y TGI no aplican porque no es un modelo de lenguaje. Se puede servir como servicio HTTP propio con FastAPI o similar.
- Latencia y throughput: no disponibles en la información proporcionada; para audio estándar de unos segundos en CPU se espera una latencia muy baja por el reducido tamaño, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento (EER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ls_conformer_small_arcface | 2,03 M | audio 16 kHz; entrenamiento U(90,180) frames | LibriSpeech in-domain: 8,13% (1-utt) / 4,20% (3-utt) | Apache-2.0 | Hugging Face (183 descargas), librería flaxspeaker en PyPI |
| ECAPA-TDNN (referencia, VoxCeleb2-dev) | ~20 M | VoxCeleb, utterances variables | ~0,9% en VoxCeleb1-O | no disponible en la información proporcionada | Papers/implementaciones públicas |
| EfficientTDNN (Wang et al., 2022) | <1 M | utt-level audio | ~2% en VoxCeleb1 | no disponible en la información proporcionada | publicación académica |
| Modelos de la colección FlaxSpeaker full-data (6 flagships) | no disponible | no disponible | no disponible en la información proporcionada | Apache-2.0 (colección del proyecto) | Hugging Face, colección del proyecto |

Conviene reiterar que las cifras de ECAPA-TDNN y EfficientTDNN son referencias orientativas que el propio autor menciona para contextualizar, y no evaluaciones directas del checkpoint.

## Limitaciones y advertencias
- Este checkpoint es un "Tier 1 Controlled Zoo": entrenado sobre un subconjunto reducido (232 hablantes, 5.788 enunciados), destinado a tablas de ablación; no debe considerarse un sistema de producción ni un modelo de estado del arte.
- El propio autor recomienda los seis flagship de la colección FlaxSpeaker para uso productivo.
- La diversidad de hablantes es limitada: EER absolutos quedan acotados por los 232 hablantes de LibriSpeech, muy lejos de los ~5.994 hablantes de VoxCeleb2-dev.
- Sesgo demográfico y de acento probable: los datos son de lectura en inglés (LibriSpeech), lo que limita la generalización a otros idiomas, acentos, ruido o canales telefónicos.
- No es un producto oficial de Google; se implementó desde cero a partir de papers publicados, sin código ni datos propietarios.
- El frontend no es un `AutoFeatureExtractor` de Hugging Face: hay que usar `flaxspeaker.AudioFrontend`, no `transformers`.
- Aunque la licencia es Apache-2.0 y permite uso comercial, la precisión limitada del modelo hace recomendable no usarlo en verificación biométrica crítica sin una validación exhaustiva en el dominio objetivo.
- Riesgo de falsos positivos y negativos por el pequeño tamaño de la red y la necesidad de calibrar el umbral de similitud coseno en cada dominio.
- No se han publicado cifras detalladas de ROC-AUC ni minDCF en la información disponible; solo se listan como métricas de evaluación del proyecto.

## Enlaces
- Hugging Face: https://huggingface.co/wq2012/ls_conformer_small_arcface
- Colección FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Colección FlaxSpeaker (flagships): https://huggingface.co/collections/wq2012/flaxspeaker
- GitHub: https://github.com/wq2012/FlaxSpeaker
- PyPI: https://pypi.org/project/flaxspeaker/
- GE2E (arXiv:1710.10467): https://arxiv.org/abs/1710.10467
- Dr-Vectors (arXiv:2104.01989): https://arxiv.org/abs/2104.01989
- ATP (arXiv:2202.12163): https://arxiv.org/abs/2202.12163
- PFAS (arXiv:2203.05642): https://arxiv.org/abs/2203.05642
