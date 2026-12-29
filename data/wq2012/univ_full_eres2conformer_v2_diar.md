# wq2012/univ_full_eres2conformer_v2_diar

## Resumen
`univ_full_eres2conformer_v2_diar` es un modelo de extracción de embeddings de locutor (speaker embeddings) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker, una reimplementación desde cero en JAX/Flax de algoritmos de reconocimiento de locutor descritos en la literatura académica. La arquitectura es un backbone ERes2Conformer en variante `large` con pooling temporal tipo CATP y entrenamiento con pérdida Sub-Center ArcFace (K=3, scale=32, margin=0.32). No es un producto oficial de Google.

El modelo resuelve dos tareas: verificación/identificación de locutor y diarización conversacional. Genera representaciones de 256 dimensiones a partir de segmentos de audio a 16 kHz, que se comparan por similitud coseno para decidir si dos fragmentos pertenecen al mismo hablante. Su relevancia actual radica en que es un checkpoint de código abierto (Apache 2.0) entrenado con un corpus universal amplio (24.110 locutores, 2,48 millones de enunciados limpios de siete corpus) y con pesos disponibles en SafeTensors, ONNX y TFLite, lo que permite desplegarlo tanto en JAX/TPU como en entornos sin JAX.

El checkpoint tiene 36.324.302 parámetros de inferencia (encoder y cabeza de scoring, excluyendo pesos de clasificación solo de entrenamiento) y un tamaño de repositorio de 0,7 GB. La entrada al encoder es un espectrograma Mel logarítmico de 80 dimensiones a 16 kHz con VAD y CMVN; la salida es un vector de 256 dimensiones, con una ventana de contexto de hasta 3.000 frames (30 s) en inferencia JAX con máscara.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ERes2Conformer (`large`), backbone conformer con pooling temporal CattP ("catp") |
| Parametros totales | 36.324.302 (inferencia: encoder + cabeza de scoring; metadatos Hub: 36.402.318 incluyendo pesos auxiliares) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | hasta 3.000 frames (30 s) en inferencia JAX enmascarada; TFLite usa ventana fija sin máscara de 180 frames (1,8 s); ONNX admite longitud dinámica `(B, T, 80)` |
| Tipos de cuantizacion | FP32 y INT8 (exportaciones TFLite y ONNX); pesos JAX en bfloat16/float32 según samtow/msgpack |
| Idiomas soportados | no disponible a nivel de idioma; el modelo opera sobre habla y los corpus de entrenamiento cubren inglés y chino (VoxCeleb, CN-Celeb, LibriSpeech, Fisher, AMI, ICSI, CallHome) |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.safetensors`, `flax_model.msgpack`, `model_fp32.tflite`, `model_int8.tflite`, `model_fp32.onnx`, `model_int8.onnx` |

Otros datos relevantes de la ficha técnica: dimensión del embedding de salida 256; frontend de audio 80-dim Mel log natural a 16 kHz con VAD por energía por frame y CMVN (`flaxspeaker.AudioFrontend`, no es un `AutoFeatureExtractor` de Hugging Face); función de pérdida Sub-Center ArcFace (K=3, scale=32, margin=0.32); scorer de verificación por similitud coseno; métricas declaradas EER, minDCF y ROC-AUC.

## Arquitectura y entrenamiento
El backbone es un ERes2Conformer en escala `large`, una variante conformer orientada a embeddings de locutor, con pooling temporal CATP (repurposed a partir de un artículo de identificación de idioma, arXiv:2202.12163). El modelo se entrena con la pérdida Sub-Center ArcFace (Deng et al., 2020) con tres subcentros por clase y margen de 0,32, y se compara con similitud coseno en inferencia. Los algoritmos implementados se basan en los artículos GE2E (arXiv:1710.10467), Dr-Vectors (arXiv:2104.01989), ATP (arXiv:2202.12163) y PFAS (arXiv:2203.05642).

El entrenamiento se realizó durante 78.000 pasos de gradiente con batch de 512 enunciados (aproximadamente 15,06 épocas), warmup de 1.500 pasos y semilla 42, sobre 24.110 locutores base y 2.481.542 enunciados limpios extraídos de VoxCeleb1/2, CN-Celeb1/2, LibriSpeech 960h, Fisher, AMI, ICSI y CallHome (turnos conversacionales con solapamiento restado). Los datos se expandieron con perturbación de velocidad en tres vías y aumentación MUSAN/RIR. No hay solapamiento de locutores con los conjuntos de evaluación retenidos. Los recortes de entrenamiento fueron variables entre 80 y 220 frames con máscara de validez exacta (`variable_length_training: true` en la configuración publicada).

El autor documenta una verificación de reproducibilidad: la pérdida en el paso 0 del checkpoint archivado es 14,246; con recortes variables la sonda en CPU float32 queda a 0,0028 de esa cifra, mientras que con recortes fijos de 220 frames la desviación supera 5 veces ese valor. La desviación estándar entre semillas del EER agrupado a 1 enunciado es de 0,08-0,41 puntos porcentuales absolutos, inferior al semiancho del intervalo bootstrap al 95% con 8.000 réplicas (aproximadamente 0,8%).

## Capacidades
- Extracción de embeddings de locutor de 256 dimensiones por segmento de audio a 16 kHz, para verificación (mismo locutor / distinto locutor) e identificación mediante similitud coseno.
- Diarización conversacional: el modelo está entrenado con corpus de reuniones y llamadas (AMI, ICSI, CallHome) con solapamiento restado, lo que indica soporte para segmentación por hablante en conversaciones multi-turno.
- Funcionamiento con segmentos variables: en JAX/ONNX admite secuencias de longitud variable con máscara hasta 30 s; en TFLite el encoder usa una ventana fija de 180 frames (1,8 s).
- Scorer de verificación coseno integrado; el repositorio incluye cohortes de calibración (`cohort_centroids.npz`, `calibration.json`) para ajuste de umbrales.
- Cabezas auxiliares GE2E (w,b), Dr-Vector o PFAS incluidas en los pesos, según la configuración.
- No se documentan capacidades de generación de texto, reconocimiento de habla a transcripción, visión, tool calling ni agentes; la tarea es exclusivamente de feature extraction de audio.

## Casos de uso
- Verificación de identidad biométrica por voz: comparar el embedding de una muestra con la plantilla del usuario mediante similitud coseno; el modelo permite procesar hasta 30 s con máscara en JAX, lo que reduce el ruido por segmentos cortos y mejora la estabilidad del umbral.
- Control de acceso en dispositivos con límite de cómputo: las exportaciones INT8 TFLite y ONNX permiten ejecutar el encoder en CPU o mobile sin dependencias de JAX, manteniendo un pérdida de fidelidad coseno cercana a 0,9995 frente a FP32 según el autor.
- Diarización de reuniones corporativas ("quién habla cuándo"): el entrenamiento sobre AMI e ICSI con turnos conversacionales lo hace adecuado para segmentar audio de reuniones en hablantes y alimentar un pipeline de transcripción con etiquetas de ponente.
- Enriquecimiento de transcripciones de atención telefónica: los embeddings por turno de CallHome permiten agrupar llamadas por agente o cliente y medir métricas de superposición de hablantes en grabaciones de centro de contacto.
- Indexación y búsqueda de contenido aural: generar un embedding de 256 dimensioes por fragmento para búsqueda por similitud de locutor y detección de duplicados o emisiones repetidas en archivos de radio y podcast.
- Análisis de reensamblado de corpus de investigación: los embeddings sirven para separar voces antes de unificar datasets (por ejemplo, al preparar datos de entrenamiento de ASR) y detectar filtración de hablantes entre conjuntos.
- Investigación académica de métodos de locutor con backend JAX/Flax: el repositorio incluye scripts de fingerprint, evaluación por dominio y exportaciones comparables para reproducir experimentos en TPU y GPU sin código propietario.

## Benchmarks y rendimiento
Los datos publicados en la información disponible se refieren a EER de 1 enunciado en VoxCeleb1-O en la ventana fija de 180 frames que ven las exportaciones TFLite. No se ofrecen en el material disponible las tablas completas multi-dominio de `eval_results.json`.

| Prueba | EER 1-utt |
|---|---|
| TFLite FP32 (VoxCeleb1-O oficial, 37.611 trials, recorte central 180 frames) | 1,91 % |
| TFLite INT8 (misma prueba) | 1,96 % |
| JAX FP32, secuencia completa enmascarada (referencia del autor, VoxCeleb1-O) | 0,64 % |

Datos adicionales de fidelidad y variabilidad reportados: similitud coseno media entre FP32 e INT8 = 0,999495; fidelidad coseno TFLite frente a JAX ≥ 0,9999 sobre entradas de 180 frames; desviación estándar entre semillas del EER agrupado a 1 enunciado de 0,08-0,41 puntos porcentuales absolutos; semiancho del intervalo bootstrap al 95% (8.000 trials) aproximadamente 0,8 %. La evaluación se ejecutó en CPU float32 y el entrenamiento en TPU bfloat16.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de texto en la información disponible, al tratarse de un modelo de audio.

## Requisitos de hardware
- Inferencia en JAX/Flax: el modelo en FP32 ocupa aproximadamente 0,15 GB de pesos (36,3 M de parámetros), por lo que cabe en cualquier GPU consumer y en CPU; el archivo `flax_model.msgpack` pesa parte de los 0,7 GB del repositorio.
- Exportaciones TFLite FP32/INT8 y ONNX FP32/INT8: pensadas para CPU, móvil y edge; no requieren JAX ni GPU.
- GPU recomendadas: no se publican requisitos específicos; por tamaño de pesos, cualquier GPU con más de 1 GB de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente para inferencia por lotes con el backbone.
- Entrenamiento: el autor reporta 78.000 pasos con batch de 512 en TPU, lo que indica que el fine-tuning completo requiere hardware de acelerador; no se ofrecen estimaciones de VRAM para entrenamiento.
- Opciones de despliegue: `flaxspeaker.ONNXSpeakerRunner` (`pip install flaxspeaker[onnx]`) con ONNX Runtime; TFLite con intérprete de TensorFlow Lite; JAX/Flax nativo; no se menciona soporte en vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de clamping de audio).
- Latencia y throughput: no disponibles explícitamente; el frontend exige ventanas de 180 frames (1,8 s) en TFLite o hasta 3.000 frames (30 s) en JAX/ONNX, lo que marca la granularidad mínima de procesamiento.

## Comparativa con modelos similares
No se han proporcionado resultados de modelos comparables en la información disponible. Los artículos de referencia que la model card cita (GE2E, Dr-Vectors, ATP, PFAS) describen las técnicas de entrenamiento implementadas, pero no incluyen tablas de comparación con este checkpoint concreto. Tampoco se recogen comparaciones con otros backends públicos de embeddings de locutor.

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `univ_full_eres2conformer_v2_diar` | 36,3 M | hasta 30 s (JAX/ONNX); 1,8 s (TFLite) | EER 0,64 % (JAX) / 1,96 % (TFLite INT8) en VoxCeleb1-O | Apache-2.0 | Hugging Face, PyPI, GitHub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- **No es producto oficial de Google**: el autor advierte explícitamente de que el proyecto es una reimplementación propia en JAX/Flax a partir de los artículos publicados, sin código ni datos propietarios, y no está soportado oficialmente por Google.
- **Cobertura idiomática no documentada**: el campo de idiomas del Hub está vacío; los corpus de entrenamiento son principalmente inglés y mandarín, por lo que el comportamiento con otras lenguas o acentos no está garantizado.
- **Riesgo de sesgo por los corpus**: VoxCeleb y CN-Celeb proceden de fuentes de vídeo y pueden estar sesgados en edad, género y calidad de grabación; los modelos de locutor son sensibles a canal, micrófono y ruido de fondo.
- **Ventana limitada en TFLite**: las exportaciones TFLite usan un recorte fijo de 180 frames (1,8 s) sin máscara, lo que degrada el EER (1,91-1,96 % frente al 0,64 % de la inferencia JAX completa enmascarada); no debe usarse TFLite si se requiere el rendimiento de referencia.
- **Sensibilidad a la calibración**: el scorer por defecto es similitud coseno; los umbrales de decisión deben calibrarse con `cohort_centroids.npz` y `calibration.json` para cada dominio. El intervalo de confianza bootstrap al 95% (±0,8 %) es amplio frente a diferencias entre semillas.
- **Alucinación / falsos positivos**: en verificación biométrica, un umbral mal fijado implica falsos positivos de identidad; el modelo no incluye anti-spoofing ni detección de audio sintético, por lo que no debe usarse como única barrera de seguridad frente a ataques de replay o voz clonada.
- **Dependencia de librería específica**: el frontend de audio es `flaxspeaker.AudioFrontend` (80-dim Mel log natural a 16 kHz, VAD y CMVN) y no un `AutoFeatureExtractor` de Hugging Face; usarlo con otro frontend sin reentrenar produce embeddings inconsistentes.
- **Licencia**: Apache-2.0 permite uso comercial, pero la licencia cubre los pesos y el código; los corpus de entrenamiento (VoxCeleb, CN-Celeb, CallHome, Fisher, etc.) tienen sus propias condiciones que un usuario puede necesitar revisar si redistribuye derivados.
- **Despliegue**: no hay soporte para servidores de inferencia de texto ni para cuantizaciones GGUF; las opciones reales son JAX, ONNX Runtime y TFLite. El contexto máximo de 30 s en JAX impide procesar audios más largos de una sola pasada sin trocear previamente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_full_eres2conformer_v2_diar
- Colección FlaxSpeaker Core Flagships: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub de FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- GE2E (arXiv:1710.10467): https://arxiv.org/abs/1710.10467
- Dr-Vectors (arXiv:2104.01989): https://arxiv.org/abs/2104.01989
- ATP / LID con conformer (arXiv:2202.12163): https://arxiv.org/abs/2202.12163
- PFAS (arXiv:2203.05642): https://arxiv.org/abs/2203.05642
- Datasets citados: librispeech_asr, cnceleb, voxceleb (disponibles en el Hub de Hugging Face)
