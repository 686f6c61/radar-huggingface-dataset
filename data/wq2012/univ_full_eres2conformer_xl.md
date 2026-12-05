# wq2012/univ_full_eres2conformer_xl

## Resumen

`univ_full_eres2conformer_xl` es un modelo de verificación e identificación de hablante (speaker verification y speaker recognition) desarrollado por el usuario wq2012 como parte de la biblioteca FlaxSpeaker. No es un modelo de lenguaje: es un extractor de embeddings de voz que transforma una señal de audio en un vector de 256 dimensiones que representa la identidad del hablante, de modo que dos fragmentos del mismo hablante producen vectores próximos en similitud coseno. Está implementado en JAX/Flax como reimplementación desde cero, basada únicamente en papers públicos, de los algoritmos GE2E, Dr-Vectors, ATP y PFAS.

La arquitectura combina un backbone ERes2Conformer en variante `xl` con pooling temporal `catp` (attentive temporal pooling) y un objetivo de entrenamiento Sub-Center ArcFace (K=3, scale=32, margin=0.32). El modelo tiene unos 64,4 millones de parámetros en inferencia (encoder más cabeza de scoring, excluyendo los pesos del clasificador usados solo en entrenamiento) y se distribuye bajo licencia Apache 2.0 en formato SafeTensors, Msgpack de Flax y exportaciones TFLite en FP32 e INT8.

Es relevante para quienes necesitan un sistema de reconocimiento de hablante de código abierto, reproducible y desplegable en entornos JAX o en dispositivos mediante TFLite, entrenado sobre un pool multi-corpus (VoxCeleb, CN-Celeb y LibriSpeech) con 12.193 hablantes. La model card insiste en que no es un producto oficial de Google y que reproduce los papers con datos de corpus abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ERes2Conformer (`xl`) con pooling temporal `catp` |
| Parametros totales | 64.485.852 (safetensors); 64.376.300 en inferencia (encoder + cabeza de scoring, excluye clasificador de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica como contexto de texto; audio de entrada hasta 3000 frames (30 s) en inferencia JAX con máscara; TFLite con ventana fija de 180 frames (1,8 s) |
| Tipos de cuantizacion | FP32 (JAX y TFLite), INT8 (TFLite) |
| Idiomas soportados | no disponible (el modelo es independiente del idioma en la práctica, pero no se declara un listado) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors, Flax Msgpack (`flax_model.msgpack`), TFLite (`model_fp32.tflite`, `model_int8.tflite`) |

## Arquitectura y entrenamiento

El modelo es un extractor de embeddings de hablante basado en un backbone ERes2Conformer de tamaño `xl`, con pooling temporal atentivo (`catp`, derivado del paper de ATP para identificación de idioma) y una cabeza de clasificación Sub-Center ArcFace (K=3 subcentros, escala 32, margen 0.32) durante el entrenamiento. La verificación en inferencia se realiza por similitud coseno entre embeddings de 256 dimensiones. El frontend de audio es propio de FlaxSpeaker: Mel de 80 dimensiones en escala logarítmica natural a 16 kHz, VAD a nivel de frame y CMVN; no es un `AutoFeatureExtractor` de Hugging Face.

El entrenamiento usó 145.000 pasos de gradiente con batch de 512 utterances (semilla 42), lo que equivale a unas 41,95 épocas sobre un pool universal de 12.193 hablantes y 1.708.852 utterances limpias procedentes de VoxCeleb2-dev, VoxCeleb1-dev, CN-Celeb 1+2 y LibriSpeech 960h, con aumento de datos mediante perturbación de velocidad en tres vías y ruido MUSAN/RIR. Los crops de entrenamiento fueron de longitud variable U(140, 200) frames con máscara de validez exacta; la model card documenta una verificación del fingerprint de pérdida en el paso 0 (11,7048 archivado frente a 11,7055 con crops variables). No se menciona RLHF ni DPO, ya que no es un modelo generativo.

## Capacidades

- Extracción de embeddings de hablante de 256 dimensiones a partir de audio.
- Verificación de hablante (1:1) mediante puntuación de similitud coseno.
- Identificación de hablante (1:N) mediante comparación de embeddings contra una galería.
- Reconocimiento multi-corpus y multi-dominio: entrenado con datos de VoxCeleb, CN-Celeb y LibriSpeech.
- Evaluación con métricas estándar de la tarea: EER, minDCF y ROC-AUC, con intervalos de confianza bootstrap.
- Soporte de audio de hasta 30 s en inferencia JAX con máscara completa.
- Exportación TFLite (FP32 e INT8) para despliegue en dispositivos con ventana fija de 1,8 s.
- No soporta tool calling, agentes, generación de texto, visión ni razonamiento multi-paso: es un modelo exclusivamente de audio.

## Casos de uso

- Verificación biométrica de acceso por voz: el modelo compara el embedding de una frase de verificación con el de un locutor enrolado y devuelve una puntuación coseno; es adecuado por su EER bajo en VoxCeleb1-O (0,44 % en JAX con secuencia completa).
- Identificación de hablante en reuniones y transcripciones: se extraen embeddings por segmento y se agrupan por similitud para etiquetar quién habla en cada tramo, aprovechando la ventana de hasta 30 s.
- Autenticación en dispositivos móviles o embebidos: la exportación TFLite INT8 permite ejecutar el encoder en un dispositivo con ventana de 1,8 s y un EER medido de 1,70 % en VoxCeleb1-O.
- Deduplicación y control de calidad de corpus de audio: comparar embeddings de distintas grabaciones para detectar hablantes repetidos o inconsistencias en un dataset antes de entrenar otros modelos.
- Análisis forense y de archivo: comparar una muestra de voz dubitada con una galería de referencia para tareas de cotejo, siempre con revisión humana y bajo las limitaciones legales aplicables.
- Segmentación de locutores en atención al cliente: procesar llamadas grabadas y separar turnos por hablante para análisis de calidad o cumplimiento, con el modelo ejecutándose en JAX sobre GPU.
- Investigación en reconocimiento de hablante: servir como referencia reproducible en JAX/Flax para comparar variantes de arquitectura o de función de pérdida frente a implementaciones en PyTorch.

## Benchmarks y rendimiento

La model card reporta métricas de evaluación en `eval_results.json` y mediciones TFLite. Los valores principales disponibles son:

| Metrica | Valor |
|---|---|
| VoxCeleb1-O, JAX secuencia completa (mascarada), 1-utt EER | 0,44 % |
| VoxCeleb1-O, TFLite FP32, crop central 180 frames, 1-utt EER | 1,67 % |
| VoxCeleb1-O, TFLite INT8, crop central 180 frames, 1-utt EER | 1,70 % |
| Similitud coseno media FP32 vs INT8 (TFLite) | 0,999556 |
| Fidelidad coseno TFLite vs JAX (entradas de 180 frames) | >= 0,9999 |
| Desviación estándar entre semillas 0-2 del EER agrupado 1-utt | 0,08-0,41 % absoluto |
| Semiancho del IC bootstrap al 95 % (8000 ensayos) | ~0,8 % |

No se han publicado en la información disponible resultados comparativos con otros modelos en MMLU, HumanEval, GSM8K ni benchmarks de texto, ya que no aplican a esta tarea. Los EER de 3-utt, minDCF, ROC-AUC y el subconjunto de 10 hablantes de VoxCeleb1-O están en `eval_results.json` pero sus valores numéricos no se detallan en el extracto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene unos 64,4 M de parámetros; en FP32 ocupa aproximadamente 258 MB de pesos, y en INT8 unos 64 MB. El consumo real depende del tamaño del lote y de la longitud del audio.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM puede ejecutar el encoder; para lotes grandes o galerías extensas se recomienda A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores, e incluso en CPU para audios cortos.
- Opciones de despliegue: JAX/Flax mediante la biblioteca `flaxspeaker` (>= 0.8.0), y TFLite (FP32 o INT8) para dispositivos embebidos y móviles. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma explícita; la ventana TFLite de 180 frames (1,8 s) está pensada para inferencia de baja latencia en dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | EER VoxCeleb1-O | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `univ_full_eres2conformer_xl` (este) | 64,4 M | hasta 30 s (JAX); 1,8 s (TFLite) | 0,44 % (JAX); 1,67 % (TFLite FP32) | Apache 2.0 | Hugging Face, PyPI, GitHub |
| ECAPA-TDNN (referencia de la literatura) | ~20 M típico | variable | no disponible en esta ficha | varía según implementación | múltiples implementaciones |
| WavLM-based speaker models | ~90-300 M | variable | no disponible en esta ficha | varía | Hugging Face y otros |

No se dispone en la información proporcionada de resultados numéricos de los modelos alternativos para establecer una comparación cuantitativa rigurosa; los datos de ECAPA-TDNN y WavLM se indican solo como referencia de categoría y deben verificarse en sus respectivas fichas.

## Limitaciones y advertencias

- No es un producto oficial de Google; es una reimplementación independiente basada en papers públicos.
- El EER empeora notablemente al pasar de inferencia JAX con secuencia completa (0,44 %) a TFLite con crop de 1,8 s (1,67-1,70 %): la ventana corta y el recorte central descartan información.
- El frontend de audio es propio de FlaxSpeaker y no es compatible con `AutoFeatureExtractor` de Hugging Face; hay que usar la biblioteca `flaxspeaker` >= 0.8.0.
- Los pesos TFLite solo incluyen el encoder y usan una ventana fija sin máscara; no reproducen el pipeline completo de inferencia JAX.
- Riesgo de sesgo por dominio e idioma: el entrenamiento se apoya en VoxCeleb, CN-Celeb y LibriSpeech, por lo que el rendimiento puede degradarse en acentos, idiomas o condiciones acústicas poco representadas.
- Riesgo de falsos positivos y negativos en verificación biométrica; no debe usarse como único factor de autenticación en producción sin umbrales calibrados y revisión humana.
- La licencia Apache 2.0 permite uso comercial, pero el uso de biometría de voz está sujeto a normativa de protección de datos (RGPD) y a requisitos de consentimiento.
- No se declara una lista de idiomas soportados ni métricas específicas por idioma.
- El intervalo de confianza bootstrap del 95 % es de aproximadamente 0,8 % absoluto, por lo que diferencias menores entre modelos pueden no ser significativas.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/univ_full_eres2conformer_xl
- Colección FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
