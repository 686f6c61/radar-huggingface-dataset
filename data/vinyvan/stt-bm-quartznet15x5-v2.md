# VinyVan/stt-bm-quartznet15x5-v2

## Resumen

`VinyVan/stt-bm-quartznet15x5-v2` es un modelo de reconocimiento automático del habla (ASR) para bambara (`bm`), un ajuste fino de 62.976 pasos sobre el checkpoint `RobotsMali/stt-bm-quartznet15x5-v0`. Lo publica el usuario VinyVan dentro de la iniciativa comunitaria RobotsMali, orientada a construir tecnología de voz para lenguas de Malí. El modelo resuelve la transcripción de audio a texto en una lengua africana de bajos recursos, un caso en el que los sistemas ASR comerciales rinden de forma muy deficiente por falta de datos de entrenamiento.

La arquitectura es QuartzNet 15x5, una red convolucional de aproximadamente 18 millones de parámetros con convoluciones separables en tiempo y canal (1D time-channel separable), entrenada con pérdida CTC. No es un transformer ni un modelo de lenguaje: es un reconocedor acústico puro que emite caracteres y no genera puntuación ni mayúsculas. Los pesos ocupan unos 0,1 GB en el repositorio, lo que permite inferencia en CPU o en GPU de gama baja.

Su relevancia radica en que publica métricas abiertas y reproducibles (WER de 42,57 % en African Next Voices y 48,97 % en Nyana Eval) junto con los manifiestos de entrenamiento y el código de ajuste fino, algo poco habitual en lenguas de bajos recursos. El modelo se describe explícitamente como un esfuerzo de investigación en curso, con margen de mejora en generalización entre dialectos y condiciones de grabación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | QuartzNet 15x5 (convolucional, convoluciones separables 1D tiempo-canal) con cabeza CTC |
| Parametros totales | ~18 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR convolutional; ventana efectiva dependiente del audio de entrada, no se publica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Bambara (`bm`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | checkpoint de NVIDIA NeMo (`.nemo`), cargable con `nemo_toolkit['asr']`; tamaño del repo 0,1 GB |

## Arquitectura y entrenamiento

QuartzNet 15x5 es una arquitectura convolucional formada por bloques de convoluciones separables en tiempo y canal, con 15 bloques residuales y 5 sub-bloques por bloque según la configuración estándar de la familia. Frente a transformers o modelos híbridos SSM, no mantiene estado autorregresivo ni mecanismo de atención: la secuencia se procesa de forma totalmente convolucional y se decodifica con CTC, lo que da un reconocedor acústico ligero, con coste de inferencia bajo y sin necesidad de un decodificador de lenguaje externo.

El ajuste fino se realizó con NVIDIA NeMo (checkpoint creado con NeMo 2.5.0) durante 62.976 pasos sobre `RobotsMali/stt-bm-quartznet15x5-v0`, usando pérdida CTC. Los datos proceden de un subconjunto de 100 horas de African Next Voices (`RobotsMali/afvoices`), un corpus parcialmente completado; el autor enlaza los manifiestos previos en el repositorio de GitHub del proyecto. No se documenta el uso de RLHF, DPO ni de un modelo de lenguaje externo en la decodificación: las métricas publicadas son de decodificación greedy sin LM externo. La entrada es audio WAV mono a 16 kHz, aunque el preprocesador del modelo remuestrea audios de mayor frecuencia de muestreo.

## Capacidades

- Transcripción de voz a texto en bambara a partir de audio mono a 16 kHz (con remuestreo interno para otras frecuencias).
- Salida a nivel de carácter mediante CTC: emite la cadena de caracteres del conjunto de entrenamiento, sin puntuación ni mayúsculas.
- Reconocimiento de habla en un único idioma, sin detección de idioma ni cambio de código documentado.
- Inferencia por lotes de múltiples ficheros de audio mediante `asr_model.transcribe([...])`.
- Preprocesado de audio incluido en el propio modelo (resampling).
- No dispone de tool calling, capacidad de agentes, razonamiento multi-paso, visión, audio generativo ni modo de razonamiento: es un modelo ASR puro.
- Compatibilidad documentada con NeMo 2.5.0; con versiones más recientes (2.7.x observado) requiere un parche de configuración que se detalla en la model card.

## Casos de uso

- Transcripción de servicios de voz ciudadana en Malí: convertir llamadas y mensajes de voz de ciudadanos en texto para sistemas de atención pública, usando el modelo en lotes con GPU modesta y el formato WAV de entrada.
- Subtitulado y archivado de radio comunitaria en bambara: el bajo coste de inferencia permite transcribir horas de grabación en CPU para construir buscadores de archivo sonoro.
- Generación de corpus de texto etiquetado para entrenar modelos de lenguaje en bambara: aplicar el ASR sobre grabaciones de campo y revisar manualmente las transcripciones para crear datos supervisados.
- Aplicaciones de salud y agricultura con interfaz por voz: integrar el modelo en un pipeline que reciba preguntas habladas y las convierta en texto que alimente un sistema de reglas o una búsqueda por palabras clave.
- Evaluación comparativa de sistemas ASR para lenguas africanas: servir de línea base reproducible con WER y CER calculables sobre los conjuntos de test African Next Voices y Nyana Eval.
- Investigación en adaptación de ASR a bajos recursos: utilizar el checkpoint y los manifiestos enlazados por el autor para reproducir el ajuste fino y medir el efecto de más horas de audio sobre QuartzNet.
- Dictado de formularios administrativos con vocabulario cerrado: aunque el modelo no lleve LM externo, su salida a nivel de carácter admite la comparecencia posterior con un diccionario de términos para corregir errores.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados), decodificación greedy con CTC y sin modelo de lenguaje externo:

| Benchmark | Decodificacion | WER (%) ↓ | CER (%) ↓ |
|---|---|---|---|
| African Next Voices (afvoices), test, bm | CTC | 42.57 | 18.70 |
| Nyana Eval (RobotsMali/nyana-eval), test, bm | CTC | 48.97 | 24.22 |

No se han publicado otros resultados de benchmarks (por ejemplo, comparación con modelos de mayor tamaño o con LM externo) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, dado el tamaño de 18 M de parámetros y pesos de ~0,1 GB; cabe en cualquier GPU con menos de 1 GB de VRAM libre y funciona en CPU.
- GPU recomendadas: ninguna en particular; cualquier GPU NVIDIA con CUDA es suficiente (por ejemplo, T4, L4 o incluso GTX 1650). El modelo también es viable en CPU y, en el caso de VinyVan, en entornos de bajo consumo.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual; el cuello de botella no será el modelo sino el preprocesado de audio y el número de ficheros por lote.
- Opciones de despliegue: NVIDIA NeMo (`nemo_toolkit['asr']`) como librería principal, con posibilidad de exportar a TorchScript o ONNX si se desea servir con Triton u otro servidor. No se documenta soporte para llama.cpp, Ollama ni vLLM, que no están orientados a checkpoints NeMo CTC.
- Latencia y throughput estimados: no disponible; no se publican mediciones de tiempo por segundo de audio procesado.

## Comparativa con modelos similares

No hay, en la información proporcionada, datos de rendimiento de alternativas sobre los mismos conjuntos (African Next Voices con `language=bm` y Nyana Eval) que permitan una comparación cuantitativa. Como contexto estructural, el modelo base `RobotsMali/stt-bm-quartznet15x5-v0` de RobotsMali es el punto de partida directo del ajuste fino, pero no se proporciona el WER de dicha versión.

| Modelo | Parametros | Arquitectura | Contexto | WER (afvoices bm) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| VinyVan/stt-bm-quartznet15x5-v2 | ~18 M | QuartzNet 15x5 + CTC | no disponible | 42.57 | CC-BY-4.0 | Hugging Face |
| RobotsMali/stt-bm-quartznet15x5-v0 | no disponible | QuartzNet 15x5 + CTC | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos ASR en bambara (por ejemplo, Whisper u otros de mayor tamaño) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor advierte de que el modelo puede no generalizar bien entre todas las condiciones de habla y dialectos del bambara; es parte de un esfuerzo de investigación en curso.
- No genera puntuación ni mayúsculas: la salida utiliza el esquema de codificación por caracteres presente en el conjunto de entrenamiento. Cualquier aplicación que requiera texto normalizado debe añadir un postprocesado.
- Riesgo de alucinación y errores de sustitución: con un WER en torno al 42-49 % y CER del 18-24 %, una parte importante de las palabras transcritas serán incorrectas; no debe usarse sin revisión humana en contextos legales, médicos o administrativos sensibles.
- Sesgos desconocidos: no se documenta la distribución de hablantes, sexos, edades o regiones del corpus; el rendimiento puede degradarse notablemente en acentos no representados.
- Limitaciones de idioma y contexto: monolingüe en bambara, sin detección de idioma; las entradas multilingües o el cambio de código pueden producir transcripciones arbitrarias.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; es obligatorio citar el origen y proporcionar el enlace a la licencia en productos derivados.
- Caveat de compatibilidad para producción: el checkpoint se creó con NeMo 2.5.0; las versiones 2.7.x fallan al cargar por el esquema estricto de decodificación (`key_phrase_items_list`). Si se despliega en producción, conviene fijar NeMo 2.5.0 o aplicar el parche de configuración documentado en la model card.
- Metadatos poco fiables: la propia model card utiliza `RobotsMali/stt-bm-quartznet15x5-v2` como nombre de modelo en los ejemplos de carga, no el ID del repositorio `VinyVan/stt-bm-quartznet15x5-v2`. Verifique siempre el ID contra la URL del repositorio.
- Las métricas declaradas están marcadas como no verificadas (`verified: false`) y no se han reproducido de forma independiente en la información disponible.
- Repositorio sin actividad (0 descargas y 0 likes en el momento de la consulta); el soporte y las actualizaciones pueden ser escasos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VinyVan/stt-bm-quartznet15x5-v2
- Modelo base: https://huggingface.co/RobotsMali/stt-bm-quartznet15x5-v0
- Dataset African Next Voices: https://huggingface.co/datasets/RobotsMali/afvoices
- Repositorio de código y manifiestos (RobotsMali-AI/bambara-asr): https://github.com/RobotsMali-AI/bambara-asr/
- Manifiestos previos al entrenamiento: https://github.com/RobotsMali-AI/bambara-asr/tree/main/afvoices/pre-manifests
- Incidencias del proyecto: https://github.com/RobotsMali-AI/bambara-asr/issues
- NVIDIA NeMo: https://github.com/NVIDIA/NeMo
- Documentación de QuartzNet en NeMo: https://docs.nvidia.com/nemo-framework/user-guide/latest/nemotoolkit/asr/models.html#quartznet
- Issue de compatibilidad con NeMo 2.7.x: https://github.com/NVIDIA-NeMo/Speech/issues/15658
