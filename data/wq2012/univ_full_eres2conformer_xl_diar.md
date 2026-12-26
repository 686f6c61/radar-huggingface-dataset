# wq2012/univ_full_eres2conformer_xl_diar

## Resumen

`univ_full_eres2conformer_xl_diar` es un modelo de extracción de características de voz (embeddings de hablante) publicado por el usuario `wq2012` bajo la librería `flaxspeaker`. Implementa en JAX/Flax, desde cero y a partir únicamente de papers públicos, la arquitectura `eres2conformer` en variante `xl` con pooling temporal `catp` y objetivo de entrenamiento Sub-Center ArcFace. Con 64.485.852 parámetros totales y una salida de embedding de 256 dimensiones, su propósito es la verificación e identificación de hablante y la diarización de conversaciones multi-hablante.

El checkpoint es un modelo "flagship universal" entrenado sobre 24.110 hablantes y 2.481.542 enunciados limpios procedentes de siete corpus (VoxCeleb1/2, CN-Celeb1/2, LibriSpeech 960h, Fisher, AMI, ICSI y CallHome), con aumento de datos por MUSAN, RIR y perturbación de velocidad en tres vías. El entrenamiento comprende 162.000 pasos de gradiente con batch de 512, semilla 42. Su relevancia radica en ser una reimplementación abierta y reproducible de algoritmos de reconocimiento de hablante que originalmente se ejecutaron sobre infraestructura y datos internos de Google, publicada con pesos en SafeTensors, Flax Msgpack y exportaciones TFLite (FP32 e INT8).

La licencia es Apache 2.0 y el repo ocupa 0.8 GB. No se declaran idiomas concretos ni resultados de benchmarks generales de NLP: las métricas publicadas son específicas de reconocimiento de hablante (EER, minDCF, ROC-AUC).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | eres2conformer (variante xl) con pooling temporal C-ATP (catp) |
| Parametros totales | 64.485.852 (metadatos del Hub); 64.376.300 parámetros de inferencia (encoder + cabeza de scoring, excluye clasificador de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 3000 frames (~30 s) en inferencia JAX con máscara; ventana fija sin máscara de 180 frames (1,8 s) en los modelos TFLite |
| Tipos de cuantizacion | FP32 y INT8 (exportaciones TFLite); pesos originales en FP32/BF16 (entrenamiento en TPU bfloat16) |
| Idiomas soportados | no disponible (modelo de hablante, no de idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`), Flax Msgpack (`flax_model.msgpack`), TFLite (`model_fp32.tflite`, `model_int8.tflite`) |

## Arquitectura y entrenamiento

El modelo emplea un backbone `eres2conformer` con pooling temporal `catp`, una cabeza de pooling atencional repurposing del paper ATP (*Attentive Temporal Pooling for Conformer-based Streaming Language Identification in Long-form Speech*, arXiv:2202.12163). El frontend de audio es un extractor Mel logarítmico natural de 80 dimensiones a 16 kHz, con VAD por energía a nivel de frame y CMVN (`flaxspeaker.AudioFrontend`, que no es un `AutoFeatureExtractor` de Hugging Face). La función de pérdida es Sub-Center ArcFace (Deng et al. 2020) con K=3 subcentros, escala 32 y margen 0.32, y el scorer de verificación es coseno sobre embeddings de 256 dimensiones. La biblioteca referencia además GE2E (arXiv:1710.10467), Dr-Vectors (arXiv:2104.01989) y PFAS (arXiv:2203.05642).

El entrenamiento cubre 24.110 hablantes y 2.481.542 enunciados limpios con 162.000 pasos, warmup de 3000 pasos, batch de 512 (~32,19 épocas) y semilla 42. Los datos combinan VoxCeleb2-dev, VoxCeleb1-dev, CN-Celeb 1+2, LibriSpeech 960h, Fisher, AMI, ICSI y CallHome (turnos conversacionales con solapamiento restado), con aumento MUSAN/RIR y perturbación de velocidad en 3 vías, y sin solapamiento de hablantes frente a los conjuntos de evaluación retenidos. El entrenamiento usó crops de longitud variable `U(80, 220)` frames con máscara de validez exacta (`variable_length_training: true`). Se documentan huellas de pérdida en paso 0 para verificar reproducibilidad (12,4283 archivado; 12,4294 con crops variables; 12,5042 con crops fijos de 220 frames).

## Capacidades

- Extracción de embeddings de hablante (feature-extraction) de 256 dimensiones.
- Verificación de hablante (1:1) con scorer coseno y calibración opcional (`model.verify(..., calibrate=True)`) mediante calibrador QMF en NumPy puro y centroides de cohorte multi-dominio AS-Norm incluidos.
- Identificación de hablante (1:N) sobre conjuntos de enrolamiento.
- Diarización de conversaciones con múltiples hablantes, gracias al entrenamiento en corpus conversacionales (AMI, ICSI, CallHome).
- Evaluación multi-dominio con métricas 1-utt y 3-utt EER, minDCF, ROC-AUC e intervalos de confianza bootstrap al 95 % (`eval_results.json`).
- Exportación TFLite (FP32 e INT8) del encoder con ventana fija de 180 frames para despliegue ligero.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni audio-a-texto.

## Casos de uso

- Verificación de identidad por voz en aplicaciones bancarias o de acceso: el modelo compara el embedding de una locución de prueba con el enrolado usando similitud coseno calibrada (QMF + AS-Norm), admitiendo audios de hasta 30 s mediante inferencia JAX con máscara.
- Diarización de reuniones grabadas: entrenado con AMI, ICSI y CallHome, el modelo genera embeddings por segmento que se agrupan para separar quién habla en cada turno.
- Transcripción etiquetada por hablante: alimentar segmentos desde un sistema ASR y usar el modelo para asignar identidad de hablante a cada frase en grabaciones de atención al cliente.
- Detección de fraude o suplantación telefónica: calcular la similitud coseno entre la voz de una llamada entrante y la referencia del titular; el calibrador incluido proporciona puntuaciones calibradas fuera de la caja.
- Despliegue en dispositivos móviles o edge: las exportaciones `model_fp32.tflite` e `model_int8.tflite` aceptan entradas `[1, 180, 80]` (1,8 s) y producen un vector de 256 dimensiones con fidelidad coseno >= 0,9999 frente a JAX; el EER 1-utt medido en VoxCeleb1-O con recorte centrado de 180 frames es 1,61 % (FP32) y 1,62 % (INT8).
- Investigación reproducible en reconocimiento de hablante: la implementación JAX/Flax permite reproducir entrenamiento y evaluación con las huellas de paso 0 documentadas y los centroides de cohorte libres de VoxCeleb1 incluidos.
- Indexación de archivos de audio por locutor: calcular embeddings para un corpus amplio y agrupar o buscar locutores previamente registrados mediante búsqueda vectorial por coseno.

## Benchmarks y rendimiento

Los datos publicados en la información disponible son métricas de reconocimiento de hablante:

| Metrica | Valor |
|---|---|
| EER 1-utt, VoxCeleb1-O oficial (37.611 trials), inferencia JAX de secuencia completa con máscara | 0,57 % |
| EER 1-utt, VoxCeleb1-O, TFLite FP32 con recorte central de 180 frames | 1,61 % |
| EER 1-utt, VoxCeleb1-O, TFLite INT8 con recorte central de 180 frames | 1,62 % |
| Fidelidad coseno media FP32 vs INT8 (entradas de 180 frames) | 0,999352 |
| Desviación estándar entre semillas 0-2 del EER 1-utt agrupado (presupuesto S_safe) | 0,08-0,41 % absoluto |
| Ancho medio del intervalo de confianza bootstrap al 95 % (8000 trials) | ~0,8 % |
| Coincidencia de pérdida en paso 0 (crops variables vs. archivo TPU bfloat16) | Diferencia de 0,0011 |

No se han publicado en la información disponible resultados de benchmarks de la familia MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 260 MB en FP32 para 64,4 millones de parámetros en solitario, más el overhead de activaciones y del frontend Mel; el repo completo ocupa 0,8 GB por incluir múltiples formatos y ficheros auxiliares.
- GPU recomendadas: cualquier GPU moderna sirve; las exportaciones TFLite están pensadas para CPU/edge. El entrenamiento original de referencia se ejecutó en TPU en bfloat16, pero para inferencia no se requieren aceleradores de gran memoria.
- Cabe en GPU de consumo: sí, en cualquier GPU con >= 2 GB de VRAM (por ejemplo, RTX 3060 o superior) y previsiblemente en CPU con el modelo INT8; no se han publicado mediciones específicas de latencia o throughput en la información disponible.
- Opciones de despliegue: JAX/Flax con la librería `flaxspeaker` (instalable desde PyPI), y TFLite Runtime o TensorFlow Lite para `model_fp32.tflite` e `model_int8.tflite`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un extractor de embeddings de audio.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| `wq2012/univ_full_eres2conformer_xl_diar` | 64,48 M | hasta 3000 frames (~30 s) en JAX; 180 frames fijos en TFLite | Apache 2.0 | Hugging Face, GitHub, PyPI |
| Alternativas comerciales de reconocimiento de hablante (ECAPA-TDNN, WavLM-based) | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos comparativos de otros modelos de la misma categoría ni de sus métricas EER; por tanto, la comparativa técnica con alternativas concretas queda como no disponible.

## Limitaciones y advertencias

- El propio autor declara que no es un producto oficialmente soportado por Google; es una reimplementación independiente en JAX/Flax basada solo en papers publicados.
- Riesgo de error en condiciones acústicas adversas o idiomas no representados en el entrenamiento; no se documentan idiomas soportados ni sesgos específicos más allá de los inherentes a los corpus de entrenamiento (VoxCeleb, CN-Celeb, LibriSpeech, Fisher, AMI, ICSI y CallHome están dominados por inglés, chino mandarín y audio de canal telefónico/broadcast).
- Las métricas TFLite se degradan frente a JAX de secuencia completa (1,61 % vs. 0,57 % EER en VoxCeleb1-O) porque los TFLite usan una ventana fija sin máscara de 180 frames; para audios más largos se debe usar la inferencia JAX con máscara.
- El frontend no es un `AutoFeatureExtractor` estándar de Hugging Face; es necesario usar `flaxspeaker.AudioFrontend` para reproducir las métricas.
- La calibración AS-Norm requiere usar los centroides incluidos (`cohort_centroids.npz`), que el autor indica como estrictamente libres de VoxCeleb1; los resultados fuera de esa configuración pueden variar.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de las fuentes de datos originales (VoxCeleb, CN-Celeb, LibriSpeech, etc.) si se redistribuye entrenado sobre ellas.
- El intervalo de confianza bootstrap (ancho medio ~0,8 %) es mayor que la variación entre semillas (0,08-0,41 %), lo que limita la interpretación de diferencias pequeñas entre checkpoints.
- El modelo no sirve para tareas de generación de texto ni de comprensión del contenido semántico de la conversación; solo produce identidad de hablante.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/univ_full_eres2conformer_xl_diar
- Colección FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- GitHub: https://github.com/wq2012/FlaxSpeaker
- PyPI: https://pypi.org/project/flaxspeaker/
- GE2E (arXiv:1710.10467): https://arxiv.org/abs/1710.10467
- Dr-Vectors (arXiv:2104.01989): https://arxiv.org/abs/2104.01989
- ATP (arXiv:2202.12163): https://arxiv.org/abs/2202.12163
- PFAS (arXiv:2203.05642): https://arxiv.org/abs/2203.05642
