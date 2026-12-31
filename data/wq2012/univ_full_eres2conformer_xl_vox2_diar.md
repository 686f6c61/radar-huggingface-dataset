# wq2012/univ_full_eres2conformer_xl_vox2_diar

## Resumen
`univ_full_eres2conformer_xl_vox2_diar` es un modelo de extracción de embeddings de locutor (speaker embeddings) entrenado para verificación, reconocimiento e diarización de hablantes. Lo publica el usuario wq2012 dentro del proyecto FlaxSpeaker, una reimplementación desde cero en JAX/Flax de algoritmos de reconocimiento de locutor descritos en la literatura pública (GE2E, Dr-Vectors, ATP y PFAS). El checkpoint cuenta con 64,4 millones de parámetros de inferencia (64.485.852 según los metadatos del Hub) y produce representaciones de 256 dimensiones comparables mediante similitud coseno.

El modelo emplea un backbone Eres2Conformer en variante `xl` con pooling temporal atencional (`catp`) y una cabeza Sub-Center ArcFace (K=3, escala 32, margen 0,32). Se entrenó sobre 22.929 locutores y 2.345.502 utterances limpias procedentes de siete corpus (VoxCeleb2-dev, CN-Celeb 1 y 2, LibriSpeech 960h, Fisher, AMI, ICSI y CallHome), con exclusión estricta de todos los locutores de VoxCeleb1 para permitir evaluación zero-shot en VoxCeleb1-O, E y H.

Su relevancia actual reside en que ofrece una alternativa de código abierto (Apache 2.0) a los reconocedores de locutor propietarios, con artefactos exportados a múltiples formatos (safetensors, Flax Msgpack, TFLite y ONNX) y métricas de evaluación detalladas (EER, minDCF, ROC-AUC con intervalos de confianza bootstrap). No es un producto oficialmente soportado por Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Eres2Conformer (`xl`) con pooling temporal atencional CATP |
| Parametros totales | 64.485.852 (metadatos del Hub); 64.376.300 de inferencia (encoder + cabeza de scoring, excluye clasificador de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de entrada de 180 frames (1,8 s) en los exports TFLite; inferencia JAX con máscara sobre secuencias de hasta 3000 frames (30 s) |
| Tipos de cuantizacion | FP32 e INT8 (exports TFLite); pesos principales en safetensors y Flax Msgpack |
| Idiomas soportados | No disponible (modelo agnóstico de idioma basado en características acústicas; los corpus de entrenamiento incluyen inglés y chino, entre otros) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors, Flax Msgpack, TFLite (FP32 e INT8) y ONNX |

Especificaciones adicionales relevantes:

| Parametro | Valor |
|---|---|
| Dimension de salida | 256 |
| Funcion de perdida | Sub-Center ArcFace (K=3, scale=32, margin=0.32) |
| Scorer de verificacion | Similitud coseno |
| Frontend de audio | Mel de 80 dimensiones en logaritmo natural a 16 kHz, VAD por energía a nivel de frame y CMVN (`flaxspeaker.AudioFrontend`) |
| Pasos de entrenamiento | 162.000 pasos con batch de 512 utterances (~33,40 épocas), semilla 42 |
| Tamano del repositorio | 1,2 GB |
| Descargas / likes | 94 / 0 |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura Conformer (combinación de bloques de auto-atención y convolución) en configuración `xl`, denominada `eres2conformer`, orientada a extraer embebidos de locutor a partir de log-Mel de 80 bins a 16 kHz. La extracción de características se realiza con un frontend propio de FlaxSpeaker que aplica VAD por energía y normalización CMVN por frame. Sobre la sequencia del encoder se aplica un pooling temporal atencional (`catp`, adaptado del trabajo de identificación de idioma ATP, arXiv:2202.12163) que agrega la información temporal en un vector de 256 dimensiones. La verificación entre dos audios se resuelve con similitud coseno, siguiendo el esquema PFAS (arXiv:2203.05642), y el entrenamiento emplea la pérdida Sub-Center ArcFace (Deng et al. 2020) con K=3 subcentros, escala 32 y margen 0,32.

El entrenamiento se llevó a cabo durante 162.000 pasos con batch de 512, calentamiento de 3000 pasos y semilla 42, sobre un pool de siete corpus estrictamente libre de locutores de VoxCeleb1: VoxCeleb2-dev, CN-Celeb 1 y 2, LibriSpeech 960h, Fisher, AMI, ICSI y CallHome (turnos conversacionales con solapamiento eliminado). El total son 22.929 locutores base y 2.345.502 utterances limpias, expandidas mediante perturbación de velocidad en tres vías, MUSAN y RIR. El checkpoint se entrenó con recortes de longitud variable U(80, 220) frames y máscara de validez exacta; el fingerprint de pérdida en el paso 0 (12,2425 con recortes variables frente a 12,4263 con recortes fijos de 220 frames) confirma que los pesos publicados corresponden a la configuración de longitud variable. La desviación estándar entre semillas del EER pooled por utterance a 1-utt se sitúa entre 0,08 y 0,41 % absolutos, mientras que el intervalo de confianza bootstrap del 95 % con 8000 ensayos tiene una semi-anchura de ~0,8 %.

## Capacidades
- Extracción de embeddings de locutor de 256 dimensiones para verificación (misma/diferente persona) y reconocimiento de hablante.
- Diarización de hablantes a partir de los embeddings y similitud coseno (el sufijo `diar` del identificador indica entrenamiento con datos conversacionales).
- Procesamiento de audio de hasta 30 segundos en inferencia JAX con máscara de validez.
- Robustez a solapamiento de habla en los datos de entrenamiento (CallHome y turnos AMI/ICSI con solapamiento eliminado).
- Scoring por similitud coseno, compatible con las cabezas GE2E (w,b), Dr-Vector y PFAS incluidas en los pesos.
- Exportación a TFLite (FP32 e INT8) y ONNX para despliegue en dispositivos y entornos no-JAX.
- No soporta tool calling, razonamiento multi-paso ni otras capacidades de modelos de lenguaje: es un modelo de características de audio.

## Casos de uso
- Verificación biométrica de voz en flujos de acceso telefónico: el modelo compara el embedding de 256 dimensiones de la voz entrante con el del locutor registrado mediante similitud coseno, con EER zero-shot de ~0,87 % en VoxCeleb1-O usando inferencia JAX de secuencia completa.
- Diarización de reuniones y transcripciones: los embeddings permiten clusterizar quién habla en cada turno en grabaciones de AMI, ICSI o CallHome, escenario para el que fue entrenado con datos conversacionales.
- Detección de fraude y suplantación de identidad por voz en banca telefónica: comparar la voz de una llamada contra el perfil del cliente permite marcar segmentos sospechosos antes de autorizar operaciones.
- Indexación y búsqueda por hablante en archivos de audio: extraer embeddings de horas de grabación y buscar coincidencias por similitud coseno en un vector store, útil en periodismo, archivos广播 o compliance.
- Moderación de contenido y verificación de sellos de autenticidad en aplicaciones de mensajería: comprobar si un clip pertenece a un locutor conocido mediante el scorer coseno y los pesos ArcFace.
- Preprocesado para modelos ASR: separar hablantes en un audio largo antes de transcribir, mejorando la asignación de turnos en transcripciones de reuniones.
- Despliegue en dispositivos embebidos: los exports TFLite INT8 con ventana fija de 180 frames (1,8 s) permiten verificación en móviles o hardware con acelerador NPU/EdgeTPU, con EER de 2,16 % en VoxCeleb1-O (187.611 ensayos, recorte central) y fidelidad coseno media de 0,999269 frente a FP32.

## Benchmarks y rendimiento

| Benchmark | EER 1-utt | EER 3-utt | minDCF | ROC-AUC |
|---|---|---|---|---|
| VoxCeleb1-O (JAX secuencia completa, zero-shot) | ~0,87 % | No disponible en el texto | No disponible en el texto | No disponible en el texto |
| VoxCeleb1-O (TFLite FP32, 180 frames, 187.611 ensayos) | 2,20 % | No disponible | No disponible | No disponible |
| VoxCeleb1-O (TFLite INT8, 180 frames, 187.611 ensayos) | 2,16 % | No disponible | No disponible | No disponible |
| VoxCeleb1-E, VoxCeleb1-H, CN-Celeb y otros dominios | Los resultados completos están en `eval_results.json` del repositorio; no se detallan numéricamente en la información disponible | — | — | — |

Notas de medida: el EER de ~0,87 % en VoxCeleb1-O corresponde a inferencia JAX con máscara de secuencia completa (hasta 3000 frames); los modelos TFLite usan un recorte central fijo de 180 frames y son artefactos derivados. Las cifras de la tabla completa (1-utt y 3-utt, minDCF, ROC-AUC, intervalos bootstrap del 95 %) se publican en `eval_results.json` pero no se reproducen en el extracto disponible.

## Requisitos de hardware
- VRAM estimada: el checkpoint completo ocupa 1,2 GB en el repositorio; con pesos safetensors FP32 de ~64,4 M parámetros la inferencia requiere aproximadamente 0,3-0,5 GB de VRAM para el modelo más overhead de activaciones JAX, y menos aún con las variantes INT8.
- GPU recomendadas: cualquier GPU con >= 4 GB de VRAM para JAX/Flax, incluidas RTX 3060, RTX 4090, A100 o H100; el modelo cabe con holgura en GPU de consumo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna (incluso integradas con >= 4 GB de memoria compartida para las variantes TFLite INT8).
- Opciones de despliegue: JAX/Flax nativo con la librería `flaxspeaker` (PyPI), y los exports `model_fp32.tflite` / `model_int8.tflite` (con ventana fija de 180 frames) y `model_fp32.onnx` / `model_int8.onnx` para entornos TensorFlow Lite y ONNX Runtime respectivamente.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la ventana fija TFLite de 180 frames (1,8 s) sugiere uso orientado a streaming por segmentos, pero no se publican cifras de latencia.
- CLI y scripts: el repositorio GitHub de FlaxSpeaker incluye scripts de evaluación (`scripts/fingerprint_released_checkpoints.py`) y resultados de referencia en `pretrained_models/`.

## Comparativa con modelos similares

| Modelo | Referencia | Parametros | Ventana/contexto | Licencia | Evaluacion zero-shot VoxCeleb1-O |
|---|---|---|---|---|---|
| `wq2012/univ_full_eres2conformer_xl_vox2_diar` | Este modelo (FlaxSpeaker) | 64,4 M | Hasta 30 s en JAX; 1,8 s en TFLite | Apache 2.0 | ~0,87 % EER (JAX full-sequence) |
| Eres2Net / CAM++ (ModelScope, open source) | No disponible | No disponible en la información proporcionada | No disponible | No disponible | No disponible |
| WavLM-based speaker models (Microsoft) | No disponible | No disponible | No disponible | No disponible | No disponible |
| ECAPA-TDNN (SpeechBrain) | No disponible | No disponible | No disponible | Apache 2.0 | No disponible |

No se dispone de resultados de benchmarks paralelos de modelos comparables en la información proporcionada; la comparación cuantitativa debe realizarse con los datos publicados en `eval_results.json` y en las fichas de los modelos alternativos que el lector consulte.

## Limitaciones y advertencias
- No es un producto oficialmente soportado por Google; es una reimplementación comunitaria de investigación y el uso en producción corre por cuenta del integrador.
- EER de ~0,87 % (JAX) solo aplicable a audio limpio y habla sin solapamiento en el segmento evaluado; la pérdida de precisión con los candidatos TFLite es sustancial (2,16-2,20 % EER con recorte central de 180 frames), por lo que el despliegue en dispositivos debe asumir ese intervalo de calidad.
- La ventana TFLite es fija y sin máscara (1,8 s); no aprovecha audio más largo y puede descartar información de los extremos del segmento.
- El modelo está entrenado sobre corpus con predominio de inglés y chino (VoxCeleb2, CN-Celeb, LibriSpeech); el comportamiento en otras lenguas no está documentado.
- Riesgo de sesgo acústico según canal, micrófono, ruido de fondo y características del hablante; el entrenamiento usa MUSAN y RIR, pero no se publican análisis de sesgo demográfico.
- Riesgo de falsos positivos/negativos en verificación: la EER por sí sola no basta para decidir umbrales en producción; deben calibrarse minDCF y curvas ROC con datos propios.
- El uso de embeddings biométricos conlleva obligaciones legales (GDPR/Reglamento de IA en la UE) y de consentimiento; la licencia Apache 2.0 no exime de esas obligaciones.
- El frontend de audio es una implementación propia (`flaxspeaker.AudioFrontend`) incompatible con `AutoFeatureExtractor` de Hugging Face; los pipelines estándar de HF no reproducirán las métricas sin usarlo.
- El repositorio pesa 1,2 GB por incluir múltiples formatos, incluidos safetensors, Msgpack, TFLite y ONNX; es necesario descargar solo el formato requerido.
- No incluye capacidades de transcripción, diarización end-to-end ni clasificación de hablante; los umbrales y la agrupación deben implementarse externamente con similitud coseno.

## Enlaces
- Hugging Face: https://huggingface.co/wq2012/univ_full_eres2conformer_xl_vox2_diar
- Colección FlaxSpeaker Core Flagships: https://huggingface.co/collections/wq2012/flaxspeaker
- GitHub FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- GE2E: https://arxiv.org/abs/1710.10467
- Dr-Vectors: https://arxiv.org/abs/2104.01989
- ATP (pooling atencional): https://arxiv.org/abs/2202.12163
- PFAS: https://arxiv.org/abs/2203.05642
- Paper adicional citado en tags: https://arxiv.org/abs/2612.45261 (no verificado en la información disponible)
