# wq2012/univ_full_eres2conformer_v2_diar

## Resumen

`univ_full_eres2conformer_v2_diar` es un modelo de extracción de embeddings de locutor (speaker embeddings) basado en la arquitectura ERes2Conformer en su variante `large`, publicado por el usuario wq2012 como parte del proyecto FlaxSpeaker. A diferencia de otras implementaciones, se trata de una reimplementación desde cero en JAX/Flax a partir de los artículos publicados (GE2E, Dr-Vectors, ATP y PFAS), sin uso de código ni datos propietarios. Su objetivo es producir representaciones vectoriales de 256 dimensiones que permitan tareas de verificación de locutor, identificación de hablante y diarización de conversaciones.

El checkpoint es un modelo universal entrenado sobre siete corpus abiertos (VoxCeleb1/2, CN-Celeb 1+2, LibriSpeech 960h, Fisher, AMI, ICSI y CallHome) que suman 24.110 locutores y 2.481.542 enunciados limpios, sin solapamiento de locutores con los conjuntos de evaluación. El entrenamiento se realizó durante 78.000 pasos con lotes de 512, semilla 42, función de pérdida Sub-Center ArcFace y una cabecera de pooling temporal atencional (`catp`).

Su relevancia actual radica en que combina una arquitectura moderna con una licencia permisiva (Apache 2.0), múltiples formatos de exportación (SafeTensors, Flax Msgpack, TFLite y ONNX) y un pipeline completo de calibración incluido. Esto permite usarlo tanto en entornos JAX como en despliegues sin JAX mediante ONNX o en dispositivos ligeros mediante TFLite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ERes2Conformer (`large`) con pooling temporal `catp` |
| Parametros totales | 36.324.302 (encoder + cabecera de scoring; excluye pesos del clasificador de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Segmentos de audio: 1,8 s (180 frames) en TFLite fijo; hasta 3.000 frames / 30 s en JAX con máscara completa |
| Tipos de cuantizacion | FP32 e INT8 (exportaciones TFLite y ONNX) |
| Idiomas soportados | no disponible (los datos de entrenamiento incluyen inglés, chino y conversaciones multi-hablante) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`), Flax Msgpack (`flax_model.msgpack`), TFLite (`fp32`/`int8`), ONNX (`fp32`/`int8`) |
| Dimension de embedding | 256 |
| Libros y frameworks | FlaxSpeaker (JAX/Flax), ONNX, TFLite |
| Frontend de audio | 80-dim natural-log Mel a 16 kHz + VAD por energía + CMVN |

## Arquitectura y entrenamiento

El backbone es un ERes2Conformer en configuración `large`, que combina bloques conformer con mecanismos de atención y convoluciones, seguido de una cabecera de pooling temporal atencional (`catp`, repurposada del artículo de identificación de idioma ATP) y una capa de salida que produce embeddings de 256 dimensiones. La función de pérdida usada durante el entrenamiento es Sub-Center ArcFace (K=3, scale=32, margin=0.32), una variante de ArcFace con múltiples subcentros por identidad que suaviza la frontera entre hablantes. La verificación se resuelve por similitud coseno entre embeddings.

El entrenamiento se realizó sobre siete corpus (VoxCeleb1/2, CN-Celeb 1+2, LibriSpeech 960h, Fisher, AMI, ICSI y CallHome), con 24.110 locutores y 2.481.542 enunciados limpios, expandidos mediante perturbación de velocidad a tres vías y aumentación con MUSAN y RIR. Se ejecutaron 78.000 pasos con batch de 512 (aproximadamente 15,06 épocas), calentamiento de 1.500 pasos y semilla 42. El preprocesado incluye un VAD por energía a nivel de frame y normalización CMVN. Los recortes durante el entrenamiento tienen longitud variable U(80, 220) frames con máscara de validez exacta, y se documenta la reproducibilidad del paso 0 con una diferencia de 0,0028 frente al loss archivado en TPU con bfloat16.

## Capacidades

- Extracción de embeddings de locutor de 256 dimensiones para audio en formato 16 kHz mono.
- Verificación de locutor (misma persona / distinta persona) mediante similitud coseno.
- Identificación de hablante sobre conjuntos cerrados.
- Diarización de conversaciones mediante segmentación y clustering de embeddings.
- Funciona con enunciados variables hasta 30 s en la ruta JAX con máscara completa.
- Exportaciones dinámicas en ONNX (forma `(B, T, 80)`) para inferencia sin JAX.
- Exportaciones TFLite cuantizadas (FP32 e INT8) para dispositivos con recursos limitados.
- Incluye calibración y centroides de cohorte (`cohort_centroids.npz`, `calibration.json`) para scoring y umbralización.
- No es un modelo de generación de texto; no tiene modo de razonamiento, tool calling ni capacidades multimodales.

## Casos de uso

- Diarización de reuniones y llamadas: el modelo se usa sobre segmentos de voz para obtener embeddings que después se agrupan con clustering (por ejemplo, spectral clustering o agglomerative) y así asignar cada turno a un hablante. Su entrenamiento en AMI, ICSI, CallHome y Fisher, con turnos conversaciones sin solapamiento, lo hace adecuado para este escenario.
- Verificación biométrica en acceso a sistemas: comparar el embedding del audio capturado con el del usuario registrado mediante similitud coseno y aplicar un umbral calibrado con los centroides de cohorte incluidos.
- Control de preregistro y auditoría de grabaciones: detectar si una grabación coincide con una identidad ya conocida y si contiene varios hablantes distintos en un mismo fichero.
- Transcripción atribuida por hablante: combinar el modelo de embeddings con un ASR (por ejemplo, Whisper) para anotar cada segmento transcrito con su hablante en pipelines de subtitulado o resúmenes.
- Analítica de calidad en contact center: agrupar llamadas por operador y consumidor, medir adherencia al protocolo y detectar el mismo cliente en llamadas sucesivas.
- Detección de audios sintéticos o manipulados: comparar la consistencia del embedding de un fragmento con el de la grabación completa como señal auxiliar de alerta (requiere umbral específico por dominio).
- Despliegue en dispositivos embebidos: usando `model_int8.tflite`, con ventana fija de 1,8 s, en aplicaciones de verificación offline sobre Raspberry Pi o móviles.

## Benchmarks y rendimiento

No se han publicado en la información proporcionada resultados completos de benchmarks en formato tabular comparable (MMLU, HumanEval, GSM8K, etc.) porque el modelo no es un LLM. Se mencionan métricas de verificación de locutor en la model card:

| Metrica | Valor |
|---|---|
| EER 1-utt, VoxCeleb1-O, JAX con máscara completa | 0,64 % |
| EER 1-utt, VoxCeleb1-O, TFLite FP32 (180-frame) | 1,91 % |
| EER 1-utt, VoxCeleb1-O, TFLite INT8 (180-frame) | 1,96 % |
| Fidelidad coseno FP32 vs INT8 (180-frame) | 0,999495 |
| Desviación estándar entre semillas del EER 1-utt agrupado | 0,08–0,41 % absoluto |
| Intervalo de confianza bootstrap 95 % (8.000 ensayos) | ~0,8 % |

## Requisitos de hardware

- VRAM estimada: un modelo de ~36 M de parámetros ocupa del orden de 150 MB en FP32 y ~36 MB en INT8 (pesos), más activaciones según la duración del audio. La inferencia CABE en CPU para segmentos de varios segundos.
- GPU recomendadas: no se exige GPU potente; cualquier GPU con >=4 GB (GTX 1650, RTX 3050, RTX 4090) es suficiente para procesar audio por lotes. Para procesamiento masivo, A100/H100 o L4 aceleran el batching en JAX.
- Cabe en consumer GPU: sí, en prácticamente cualquier GPU moderna; también funciona en CPU.
- Opciones de despliegue: Flax/JAX nativo (`flaxspeaker`), ONNX Runtime (`flaxspeaker.ONNXSpeakerRunner`, `pip install flaxspeaker[onnx]`), TFLite Runtime para móviles y embebidos.
- Latencia y throughput estimados: no disponible; la model card no publica cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/duracion | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| univ_full_eres2conformer_v2_diar | ~36,3 M | hasta 30 s (JAX) / 1,8 s (TFLite) | Apache 2.0 | HF + PyPI `flaxspeaker` | Reimplementación abierta en JAX; exportaciones ONNX/TFLite |
| WeSpeaker ResNet34 (VoxCeleb) | ~6,3 M | no disponible | Apache 2.0 | PyPI `wespeaker` | Ancho backbone ResNet, entrenamiento sobre VoxCeleb |
| SpeechBrain ECAPA-TDNN | ~20,8 M | segmentos variables | Apache 2.0 | PyPI `speechbrain` | Backbone TDNN con attention pooling; referencia habitual en verificación |
| 3D-Speaker CAM++ | ~7 M | segmentos variables | Apache 2.0 | ModelScope/GitHub | Backbone CAM+ basado en D-TDNN; muy usado en diarización |

La comparativa se apoya en la información pública de cada proyecto; no se dispone en la ficha de una tabla de EER homogénea entre todos ellos en la información proporcionada.

## Limitaciones y advertencias

- Modelo no oficial de Google: la model card lo declara explícitamente; no hay soporte comercial ni garantía de mantenimiento.
- No es un modelo de generación de texto ni multimodal; solo produce embeddings de audio.
- La identificación y la diarización requieren segmentar previamente el audio y aplicar un umbral calibrado; los resultados pueden degradarse en condiciones de ruido, solapamiento severo, cambios de canal o micrófono.
- El TFLite usa una ventana fija de 180 frames (1,8 s), lo que reduce las métricas (EER 1,91–1,96 % frente a 0,64 % con JAX y contexto completo).
- El ONNX cubre solo el encoder; el pooling completo y el scoring deben gestionarse por separado.
- El modelo no incluye etiquetas de idioma; su rendimiento multilingüe proviene del entrenamiento con CN-Celeb, pero no se publican métricas por idioma.
- Riesgo de alucinación no aplica (no genera texto); sin embargo, en verificación biométrica existen falsos positivos y falsos negativos, y el umbral debe calibrarse con datos propios.
- Licencia Apache 2.0: permite uso comercial con atribución y sin reclamar apoyo oficial.
- El tamaño del repo (0,7 GB) incluye todas las exportaciones, no solo los pesos en un formato.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/univ_full_eres2conformer_v2_diar
- Colección FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Artículo GE2E: https://arxiv.org/abs/1710.10467
- Artículo Dr-Vectors: https://arxiv.org/abs/2104.01989
- Artículo ATP: https://arxiv.org/abs/2202.12163
- Artículo PFAS: https://arxiv.org/abs/2203.05642
