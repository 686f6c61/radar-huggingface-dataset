# wq2012/univ_full_eres2conformer_xl_diar_adapt

## Resumen

`univ_full_eres2conformer_xl_diar_adapt` es un modelo de reconocimiento y verificación de hablante (no un modelo de lenguaje) publicado por el usuario wq2012 dentro del proyecto FlaxSpeaker. Implementa una arquitectura ERes2Conformer en su variante `xl` con pooling temporal CATP y un objetivo de entrenamiento Sub-Center ArcFace (K=3, escala 32, margen 0,32), y produce embeddings de hablante de 256 dimensiones que se comparan mediante similitud coseno. El modelo cuenta con 64.376.300 parámetros de inferencia (64.485.852 según los metadatos del Hub) y no es un modelo oficialmente soportado por Google: se trata de una reimplementación desde cero en JAX/Flax basada únicamente en literatura publicada.

Su relevancia radica en que se presenta como un checkpoint "universal" entrenado sobre siete corpus (VoxCeleb1/2, CN-Celeb 1+2, LibriSpeech 960h, Fisher, AMI, ICSI y CallHome), con 24.110 hablantes y 2.481.542 enunciados limpios, incorporando además turnos conversacionales de diarización con solapamiento restado. El entrenamiento cubre 78.000 pasos con tamaño de lote 512 (unos 15,06 epochs) y semilla 42, lo que lo convierte en una pieza pensada tanto para verificación de hablante como para tareas de diarización en audio conversacional.

El repositorio (1,2 GB) distribuye los pesos en varios formatos (SafeTensors, Msgpack de Flax, TFLite y ONNX en precisión FP32 e INT8), lo que permite desplegar el encoder sin JAX mediante exportaciones dinámicas. En el momento de la consulta acumula 93 descargas y 0 "likes".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ERes2Conformer variante `xl`, con pooling temporal CATP (Attentive Temporal Pooling) |
| Parametros totales | 64.376.300 de inferencia (encoder + cabeza de scoring, excluye el clasificador de entrenamiento); 64.485.852 según metadatos del Hub |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No es un modelo de contexto textual. Ventana de audio: hasta 3000 frames (30 s) en inferencia JAX con máscara; las exportaciones TFLite usan una ventana fija sin máscara de 180 frames (1,8 s); las ONNX admiten longitud dinámica `(B, T, 80)` |
| Tipos de cuantizacion | FP32 e INT8 (exportaciones TFLite y ONNX); pesos nativos en SafeTensors y Msgpack |
| Idiomas soportados | No disponible (modelo de audio; los corpus de entrenamiento incluyen datos en inglés, chino y conversacional multi-fuente, pero no se declara una lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`), Flax Msgpack (`flax_model.msgpack`), TFLite (`model_fp32.tflite`, `model_int8.tflite`) y ONNX (`model_fp32.onnx`, `model_int8.onnx`, opset 17) |

## Arquitectura y entrenamiento

El backbone es ERes2Conformer en configuración `xl`, una arquitectura híbrida de tipo Conformer orientada a extracción de embeddings de hablante. La salida se obtiene mediante pooling temporal CATP (adaptado del artículo de identificación de idioma arXiv:2202.12163) y se proyecta a un vector de 256 dimensiones. El objetivo de entrenamiento es Sub-Center ArcFace (Deng et al. 2020) con K=3 subcentros, escala 32 y margen 0,32; la verificación se realiza con similitud coseno. El frontend de audio es un espectrograma Mel logarítmico natural de 80 dimensiones a 16 kHz, con VAD por energía a nivel de frame y CMVN, implementado en `flaxspeaker.AudioFrontend` (no es un `AutoFeatureExtractor` de Hugging Face).

El entrenamiento se realizó durante 78.000 pasos con lote de 512 enunciados (warmup de 1500 pasos, semilla 42), equivalente a unas 15,06 épocas sobre un conjunto de 24.110 hablantes y 2.481.542 enunciados limpios, expandido con perturbación de velocidad en tres vías y aumentación MUSAN/RIR. Los corpus son VoxCeleb2-dev, VoxCeleb1-dev, CN-Celeb 1+2, LibriSpeech 960h, Fisher, AMI, ICSI y CallHome (turnos conversacionales con solapamiento restado), sin solapamiento de hablantes con los conjuntos de evaluación retenidos. Los recortes de entrenamiento fueron de longitud variable `U(80, 220)` frames con máscara de validez exacta; la model card documenta que la pérdida en el paso 0 reproduce la ejecución archivada en TPU con `bfloat16` dentro de 0,0004 en CPU con `float32`, frente a una desviación superior a 5x si se usan recortes fijos de 220 frames. La desviación estándar entre semillas (0-2) del EER agrupado de 1 enunciado se sitúa entre 0,08 y 0,41 puntos porcentuales absolutos, con una mitad de intervalo de confianza bootstrap al 95 % de unos 0,8 puntos sobre 8.000 ensayos.

## Capacidades

- Extracción de embeddings de hablante de 256 dimensiones a partir de audio de 16 kHz.
- Verificación de hablante (1:1) mediante similitud coseno entre embeddings.
- Identificación de hablante y reconocimiento en conjunto cerrado o abierto mediante la cohorte y calibración incluidas (`cohort_centroids.npz`, `calibration.json`).
- Diarización de hablante en audio conversacional, gracias al ajuste específico con AMI, ICSI y CallHome.
- Procesamiento de audio de formato largo (hasta 30 s) en JAX con máscara de validez por frame.
- Despliegue sin dependencia de JAX mediante exportaciones ONNX de longitud dinámica y TFLite.
- Cuantización INT8 lista para usar con fidelidad coseno reportada de 0,999639 frente a FP32 en entradas de 180 frames.
- No dispone de capacidades de generación de texto, razonamiento lingüístico, visión, tool calling ni agentes: es exclusivamente un modelo de feature extraction de audio.

## Casos de uso

- Verificación biométrica de voz en autenticación telefónica: el modelo genera un embedding de 256 dimensiones por turno de audio y el sistema compara por coseno contra la plantilla del usuario, con umbral calibrado mediante `calibration.json`.
- Diarización de reuniones corporativas: al haberse entrenado con AMI e ICSI, puede segmentar y agrupar intervenciones de varios hablantes en grabaciones de sala, reduciendo el error de asignación de turnos.
- Transcripción de call centers con etiquetado de agente y cliente: la capacidad de trabajar con turnos conversacionales de CallHome permite separar las dos voces antes de pasar el audio a un sistema ASR.
- Indexación de archivos de audio y búsqueda por voz: la cohorte de centroides incluida permite construir un índice vectorial de embeddings y recuperar fragmentos hablados por una persona concreta sin necesidad de un clasificador cerrado.
- Detección de fraude o suplantación en banca telefónica: la verificación 1:1 por coseno con umbral calibrado sirve como capa previa a operaciones sensibles, combinada con la puntuación ROC-AUC reportada en `eval_results.json`.
- Despliegue en dispositivos de borde o móviles: las exportaciones TFLite FP32 e INT8 con ventana fija de 180 frames (1,8 s) permiten ejecutar la extracción de embeddings en un entorno sin JAX y con latencia predecible.
- Evaluación comparativa en investigación de biometría de voz: el repositorio incluye métricas multidominio (EER de 1 y 3 enunciados, minDCF, ROC-AUC, intervalos bootstrap al 95 %) que sirven como línea base reproducible en VoxCeleb1-O y subconjuntos de 10 hablantes.

## Benchmarks y rendimiento

Los resultados publicados en la model card se refieren a EER de verificación de hablante; no se reportan resultados de benchmarks de texto como MMLU, HumanEval ni GSM8K, porque el modelo no cubre esas tareas.

| Metrica | Valor |
|---|---|
| VoxCeleb1-O oficial, 1 enunciado, JAX con secuencia completa y máscara (3000 frames / 30 s) | 0,47 % EER |
| VoxCeleb1-O oficial (37.611 ensayos), TFLite FP32, recorte central de 180 frames | 1,58 % EER |
| VoxCeleb1-O oficial (37.611 ensayos), TFLite INT8, recorte central de 180 frames | 1,57 % EER |
| Fidelidad coseno media FP32 vs INT8 (180 frames) | 0,999639 (resto de fidelidad TFLite vs JAX >= 0,9999 en entradas de 180 frames) |
| Dispersión entre semillas 0-2 del EER agrupado de 1 enunciado | 0,08 a 0,41 puntos porcentuales absolutos |
| Mitad de intervalo bootstrap al 95 % (8.000 ensayos) | ~0,8 puntos porcentuales |
| MinDCF, ROC-AUC y EER multidominio completos | Disponibles en `eval_results.json` del repositorio; no se reproducen los valores numéricos en la información proporcionada |
| VoxCeleb1-O subconjunto de 10 hablantes | Reportado en `eval_results.json`; valores no disponibles en esta ficha |

La model card advierte que todos los EER de las tablas principales proceden de inferencia JAX con máscara y secuencias completas, mientras que los modelos TFLite ven un recorte central y los ONNX admiten longitud dinámica; las comparaciones entre ambos entornos no son equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia: con 64,4 millones de parámetros, los pesos en FP32 ocupan unos 258 MB y en INT8 unos 65 MB; el consumo total depende de la longitud de audio procesada y del batch.
- GPU recomendadas: al tratarse de un modelo pequeño, cualquier GPU moderna sirve; cabe en una GPU de consumo como RTX 4090, RTX 3090 o inferiores, y en aceleradores de servidor como A100 o H100 (sin necesidad de ellos, salvo por volumen de peticiones).
- Despliegue en CPU: la exportación TFLite INT8 y la ONNX permiten ejecución en CPU y dispositivos de borde; la ruta JAX/Flax requiere JAX para CPU, GPU o TPU.
- Opciones de despliegue: `flaxspeaker` (JAX/Flax), `flaxspeaker.ONNXSpeakerRunner` (`pip install flaxspeaker[onnx]`), TFLite mediante `jax2tf`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; el único dato de latencia indirecto es la ventana fija de 1,8 s (180 frames) de las exportaciones TFLite.

## Comparativa con modelos similares

| Modelo | Parametros | Longitud de entrada | Objetivo de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `univ_full_eres2conformer_xl_diar_adapt` (wq2012) | 64,4 M (inferencia) | Hasta 30 s en JAX; 1,8 s fijos en TFLite | Sub-Center ArcFace (K=3, escala 32, margen 0,32) | Apache 2.0 | Hugging Face, GitHub y PyPI (`flaxspeaker`) |
| ERes2Conformer original de referencia (artículos WeSpeaker) | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha |
| GE2E clásico (arXiv:1710.10467) | No disponible en esta ficha | No disponible en esta ficha | GE2E loss | No disponible en esta ficha | No disponible en esta ficha |
| Dr-Vectors (arXiv:2104.01989) | No disponible en esta ficha | No disponible en esta ficha | Decision residual network | No disponible en esta ficha | No disponible en esta ficha |

La información proporcionada únicamente identifica como modelos relacionados los trabajos citados por el autor (GE2E, Dr-Vectors, ATP y PFAS); no incluye parámetros, rendimiento ni licencias de esos modelos, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- No es un producto oficialmente soportado por Google; el proyecto es una reimplementación independiente desde cero en JAX/Flax y no debe esperarse soporte oficial ni estabilidad de API garantizada.
- El modelo es un extractor de embeddings de hablante: no genera texto ni responde preguntas, por lo que no debe usarse como sustituto de un LLM.
- Los TFLite exportados usan una ventana fija y sin máscara de 180 frames (1,8 s), lo que degrada el EER de 0,47 % (JAX con secuencia completa) a ~1,57-1,58 %; para uso con audio más largo conviene usar las exportaciones ONNX dinámicas o la ruta JAX.
- La identidad de los hablantes se decide con umbrales de similitud coseno que dependen del dominio; `calibration.json` y `cohort_centroids.npz` existen precisamente para recalibrar, y no se documenta su comportamiento fuera de los dominios de entrenamiento.
- No se declara una lista de idiomas soportados; aunque el entrenamiento combina corpus en inglés, chino y conversacional, el rendimiento fuera de esas condiciones no está documentado.
- No se documenta estudio de sesgos demográficos (edad, género, acento) ni de robustez frente a ataques de suplantación o audio adversario.
- La precisión INT8 se midió con fidelidad coseno de 0,999639 frente a FP32 sobre 180 frames; fuera de esa longitud de entrada no hay datos publicados de degradación.
- La licencia Apache 2.0 permite uso comercial y modificación, con las obligaciones habituales de atribución y aviso de cambios.
- El intervalo de confianza bootstrap del 95 % es de ~0,8 puntos porcentuales absolutos, superior a la variabilidad entre semillas (0,08-0,41 puntos), por lo que las diferencias pequeñas entre modelos no son concluyentes sin más ensayos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wq2012/univ_full_eres2conformer_xl_diar_adapt
- Colección FlaxSpeaker en Hugging Face: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub de FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI `flaxspeaker`: https://pypi.org/project/flaxspeaker/
- GE2E, Generalized End-to-End Loss for Speaker Verification: https://arxiv.org/abs/1710.10467
- Dr-Vectors, Decision Residual Networks and an Improved Loss for Speaker Recognition: https://arxiv.org/abs/2104.01989
- ATP, Attentive Temporal Pooling for Conformer-based Streaming Language Identification: https://arxiv.org/abs/2202.12163
- PFAS, Parameter-Free Attentive Scoring for Speaker Verification: https://arxiv.org/abs/2203.05642
