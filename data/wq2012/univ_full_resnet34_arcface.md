# wq2012/univ_full_resnet34_arcface

## Resumen
`univ_full_resnet34_arcface` es un extractor de embeddings de voz (huella de hablante) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker, una reimplementación en JAX/Flax de algoritmos clásicos de verificación de locutor (GE2E, Dr-Vectors, ATP y PFAS). Convierte un fragmento de audio de 16 kHz en un vector de 256 dimensiones que representa la identidad del hablante, de modo que dos grabaciones pueden compararse mediante similitud coseno para decidir si pertenecen a la misma persona.

El modelo emplea una arquitectura ResNet de tipo "large" (variante ResNet-34) con agrupamiento temporal de estadísticas (`stats`) y se entrenó con una función de pérdida ArcFace. Cuenta con 24,55 millones de parámetros de inferencia (24,59 millones en los metadatos del Hub) y se entrenó sobre 12.193 hablantes y 464.557 enunciados procedentes de VoxCeleb1/2, CN-Celeb 1+2 y LibriSpeech 960h, con aumento de datos MUSAN, RIR y perturbación de velocidad.

Es relevante porque el proyecto no es un producto oficial de Google y se ha escrito "desde cero" a partir de la literatura publicada, sin código ni datos propietarios. Además, se distribuye en múltiples formatos (safetensors, Flax msgpack, ONNX dinámico y TFLite FP32/INT8) junto con un cohorte de AS-Norm y un calibrador de puntuaciones, lo que facilita el despliegue reproducible tanto en JAX como sin JAX. La longitud de contexto no está expresada en tokens: la inferencia JAX admite secuencias enmascaradas de hasta 3000 fotogramas (30 s).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-34 ("resnet" / "large") para extracción de embeddings; pooling temporal `stats` |
| Parametros totales | 24.589.488 según metadatos del Hub; 24.551.472 parámetros de inferencia (encoder + cabeza de scoring, excluye el clasificador solo de entrenamiento) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No aplica en tokens; secuencia de audio: hasta 3000 fotogramas (30 s) en inferencia JAX enmascarada; 180 fotogramas (1,8 s) fijos en TFLite |
| Tipos de cuantizacion | FP32 e INT8 (exportaciones TFLite y ONNX); JAX admite bfloat16 (usado en entrenamiento TPU) y float32 |
| Idiomas soportados | No disponible (es un modelo de embeddings de voz, no dependiente de idioma en el sentido de generación de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, Flax msgpack, ONNX (opset 17), TFLite (FP32 e INT8) |

## Arquitectura y entrenamiento
El encoder es una ResNet-34 ("large") que opera sobre entradas de 80 bandas Mel con logaritmo natural a 16 kHz, con VAD a nivel de fotograma y CMVN como preprocesado (`flaxspeaker.AudioFrontend`, no es un `AutoFeatureExtractor` de Hugging Face). El pooling temporal es de estadísticas (`stats`) y la dimensión de salida del embedding es 256. Para la clasificación en entrenamiento se usa ArcFace, y para verificación se emplea similitud coseno. La reimplementación sigue los papers GE2E (arXiv:1710.10467), Dr-Vectors (arXiv:2104.01989), ATP (arXiv:2202.12163) y PFAS (arXiv:2203.05642).

El entrenamiento se realizó en 81.000 pasos con warmup de 2500 pasos, tamaño de lote de 512 enunciados y semilla 42 (aproximadamente 85,97 épocas). El pool de datos contiene 12.193 hablantes base y 464.557 enunciados limpios de VoxCeleb2-dev, VoxCeleb1-dev, CN-Celeb 1+2 y LibriSpeech 960h, expandidos con perturbación de velocidad triple y aumento MUSAN/RIR, sin solapamiento de hablantes con los conjuntos de evaluación. El checkpoint se entrenó con recortes de longitud variable U(140, 200) con máscara de validez exacta, y la model card documenta una verificación de reproducibilidad ("fingerprint" de pérdida en el paso 0 de 12,4063 frente a 12,4057 con la configuración actual). Los modelos TFLite exportados con `jax2tf` aplican un recorte central fijo de 180 fotogramas.

## Capacidades
- Generación de embeddings de locutor: producción de vectores de 256 dimensiones a partir de audio de 16 kHz.
- Verificación de locutor: comparación de dos audios mediante similitud coseno y decisión de misma/otra persona.
- Reconocimiento de locutor (identificación cerrada/abierta): comparación de un embedding frente a un conjunto de embeddings de referencia.
- Scoring calibrado: incluye centroides de cohorte de impostores AS-Norm (estrictamente sin VoxCeleb1) y un calibrador QMF en NumPy puro (`model.verify(..., calibrate=True)`).
- Exportación sin JAX: ejecución mediante ONNX de longitud dinámica `(B, T, 80)` con `flaxspeaker.ONNXSpeakerRunner`.
- Ejecución en dispositivos embebidos: modelos TFLite FP32/INT8 con ventana fija de 1,8 s.
- Multi-dominio: entrenado en inglés/corpora anglosajones (VoxCeleb, LibriSpeech) y mandarín (CN-Celeb).
- No contempla tool calling, agentes, razonamiento textual, visión ni generación de texto.

## Casos de uso
- Verificación de acceso por voz en dispositivos locales: el modelo convierte una locución corta en un embedding de 256 dimensiones para compararlo con el perfil registrado gracias a los exports TFLite INT8 de 180 fotogramas, que funcionan sin JAX y con un coste computacional pequeño.
- Autenticación multifactor en banca o servicios digitales: se usa la puntuación coseno con AS-Norm y calibración incluida para convertir similitudes en probabilidades comparables frente a un umbral operativo, lo que aproxime el uso a producción frente a métricas crudas de EER.
- Diarización básica (agrupamiento de locutores): extraer embeddings por ventana de 1,8-30 s y agruparlos con k-means o clustering aglomerativo por similitud coseno para segmentar grabaciones de reuniones.
- Detección de voz sintética o suplantación en pipelines antifraude: usar el margen frente al cohorte AS-Norm como señal de anómalo cuando un audio no se parece a los hablantes registrados.
- Indexación y búsqueda de archivos de audio: procesar corpus de podcasts o llamadas con el ONNX dinámico y guardar embeddings en una base vectorial para búsqueda por hablante.
- Control de acceso a corpus de investigación: validar que las muestras de un dataset pertenecen a los hablantes declarados antes de incorporarlas a conjuntos de evaluación sin fuga de datos.
- Integración en pipelines de validación de datos de audio: comprobar automáticamente la identidad de locutor en lotes usando `eval_results.json` como referencia de EER y minDCF en distintos dominios.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

Única cifra documentada en la model card: EER 1-utt en VoxCeleb1-O oficial (37.611 ensayos, recorte central de 180 fotogramas) de 4,26 % en FP32 y 4,29 % en INT8, con `cos(FP32, INT8)` medio de 0,999603; la inferencia JAX enmascarada a longitud completa obtiene 1,81 %. La model card indica que las métricas detalladas (1-utt y 3-utt EER, minDCF, ROC-AUC, intervalos bootstrap al 95 %) están en `eval_results.json`, pero esos valores no se recogen en la información proporcionada.

## Requisitos de hardware
- VRAM estimada: con 24,55 M de parámetros, FP32 ocupa aproximadamente 100 MB de pesos; INT8, unos 25 MB. La memoria adicional depende de la longitud de audio (3000 fotogramas enmascarados suponen una activación mucho mayor que 180 fotogramas).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; la model card no especifica GPU concretas ni datos de throughput o latencia.
- Consumer GPU: cabe holgadamente en RTX 3060, RTX 4090, RTX 4060 y similares, incluso en FP32; también es viable en CPU.
- Despliegue: JAX/Flax con el paquete `flaxspeaker >= 0.9.0`, ONNX Runtime mediante `flaxspeaker[onnx]`, TensorFlow Lite con `model_fp32.tflite` / `model_int8.tflite`, y Flax msgpack para carga nativa.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares
No se han incluido modelos comparables en la información proporcionada, por lo que no es posible establecer una tabla de comparación con alternativas concretas.

| Modelo | Parametros | Contexto / audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| univ_full_resnet34_arcface | 24,55 M | Hasta 30 s en JAX; 1,8 s en TFLite | EER 1-utt VoxCeleb1-O: 1,81 % (JAX enmascarado); 4,26 % en TFLite FP32 | Apache-2.0 | Hub, ONNX, TFLite, Flax |
| Alternativas de verificación de locutor | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- No es un producto oficial de Google; no debe presentarse como tal.
- El checkpoint es una reimplementación independiente a partir de papers; los datos originales de los autores no se usaron, pero sí datasets públicos (LibriSpeech, VoxCeleb, CN-Celeb) con sesgos propios de cada corpus.
- Discrepancia notable de rendimiento entre la inferencia JAX (EER 1,81 % en VoxCeleb1-O) y los modelos TFLite (4,26 %): los TFLite usan un recorte central fijo de 180 fotogramas, lo que descarta contexto y explica la caída de precisión.
- El TFLite impone una ventana fija de 1,8 s y no aplica máscara de validez; para audios más largos o con silencios, la precisión puede degradarse.
- La evaluación de fidelidad coseno FP32 frente a INT8 solo se midió en entradas de 180 fotogramas, no en longitudes completas.
- Riesgo de error en condiciones no cubiertas por el entrenamiento: ruido extremo, cambio de canal, edades extremas, hablantes no presentes en los corpus, o idiomas distintos de inglés y mandarín.
- La varianza entre semillas se documenta entre 0,08 % y 0,41 % absolutos de EER, mientras que el intervalo bootstrap al 95 % (8.000 ensayos) tiene ~0,8 % de semiancho, lo que implica diferencias pequeñas de EER entre modelos pueden no ser significativas.
- Licencia Apache-2.0, que no impone restricciones comerciales, pero el uso debe cumplir las licencias de los datasets (VoxCeleb, CN-Celeb) y las normativas de privacidad y biometría aplicables (GDPR/RGPD en la UE).
- Al ser un modelo biométrico, puede contener sesgos de rendimiento según acento, género, edad y condiciones de grabación; la información proporcionada no incluye análisis de sesgo por subgrupo.
- No sustituye a una evaluación de antisuplantación (anti-spoofing): es un verificador de similitud, no un detector de voz sintética.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_full_resnet34_arcface
- Colección FlaxSpeaker en Hugging Face: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
