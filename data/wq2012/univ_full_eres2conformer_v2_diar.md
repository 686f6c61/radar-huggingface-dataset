# wq2012/univ_full_eres2conformer_v2_diar

## Resumen

`univ_full_eres2conformer_v2_diar` es un extractor de embeddings de locutor basado en arquitectura ERes2Conformer (variante large) desarrollado por el autor wq2012 dentro del proyecto FlaxSpeaker, una reimplementación desde cero en JAX/Flax de algoritmos de verificación de locutor publicados en la literatura (GE2E, Dr-Vectors, ATP, PFAS) sin uso de código ni datos propietarios. El modelo transforma fragmentos de audio de 16 kHz en vectores de 256 dimensiones que permiten tareas de verificación de locutor (speaker verification), reconocimiento de locutor (speaker identification) y diarización (asignación de segmentos a hablantes).

Con 36,3 millones de parámetros de inferencia (encoder más cabezas de scoring, excluyendo el clasificador de entrenamiento), el checkpoint se entrenó sobre un pool universal de 7 corpus (VoxCeleb1/2, CN-Celeb 1+2, LibriSpeech 960h, Fisher, AMI, ICSI y CallHome) con 24.110 hablantes y 2,48 millones de enunciados limpios, aplicando aumentación con MUSAN, RIR y perturbación de velocidad en 3 vías. La pérdida es Sub-Center ArcFace (K=3, scale 32, margin 0.32) y la verificación se realiza por similitud coseno.

Es relevante ahora porque ofrece una implementación abierta (licencia Apache 2.0) con peso en SafeTensors, exportaciones TFLite (FP32/INT8) y ONNX de longitud dinámica, además de la librería `flaxspeaker` en PyPI, lo que facilita el despliegue sin dependencia directa de JAX en producción. El sufijo `diar` indica que este checkpoint forma parte del conjunto orientado a diarización conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ERes2Conformer (large) con pooling temporal catp y frontend de 80-dim log-Mel |
| Parametros totales | 36.324.302 (inferencia: encoder + cabeza de scoring; excluye clasificador de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa secuencias de audio de hasta ~3000 frames / 30 s en inferencia JAX con enmascarado; TFLite usa ventana fija de 180 frames / 1,8 s) |
| Tipos de cuantizacion | FP32, INT8 |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma; entrenado con corpus multilingues: ingles, chino y conversacional) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors, Flax Msgpack, TFLite (FP32/INT8), ONNX (FP32/INT8, opset 17, longitud dinamica) |

## Arquitectura y entrenamiento

El modelo emplea un backbone ERes2Conformer en variante large con pooling temporal `catp` (repurposing de Attentive Temporal Pooling propuesto originalmente para identificación de idioma en audio largo, arXiv:2202.12163). El frontend de audio es de 80 dimensiones natural-log Mel a 16 kHz, con VAD a nivel de frame y CMVN, implementado en `flaxspeaker.AudioFrontend` (no es un `AutoFeatureExtractor` de Hugging Face). Sobre el encoder se entrena una cabeza Sub-Center ArcFace (Deng et al. 2020, K=3, scale 32, margin 0.32), y el scoring de verificación se realiza por similitud coseno sobre embeddings de 256 dimensiones.

El entrenamiento se realizó durante 78.000 pasos de gradiente con batch de 512 enunciados (warmup de 1.500 pasos, seed 42, aproximadamente 15,06 épocas sobre el pool de 2,48 millones de enunciados). Se usó entrenamiento con recortes variables de longitud `U(80, 220)` frames y máscara exacta de validez. El pool de datos combina VoxCeleb2-dev, VoxCeleb1-dev, CN-Celeb 1+2, LibriSpeech 960h, Fisher, AMI, ICSI y CallHome (turnos conversacionales con solapamiento extraído), con 24.110 hablantes base, sin solapamiento de hablantes con los conjuntos de evaluación reservados. La augmentación incluye perturbación de velocidad en 3 vías, MUSAN y RIR. No se menciona RLHF/DPO en la información disponible.

## Capacidades

- Extracción de embeddings de locutor de 256 dimensiones a partir de audio de 16 kHz.
- Verificación de locutor (mismo hablante / distinto hablante) mediante similitud coseno.
- Reconocimiento de locutor (identificación 1:N) usando los centroides de cohorte proporcionados (`cohort_centroids.npz`).
- Diarización de locutor en conversaciones multi-hablante, gracias al entrenamiento con corpus conversacionales (AMI, ICSI, CallHome).
- Robusto a múltiples dominios: lectura, conversacional y multilingüe (inglés y chino en el entrenamiento).
- Exportación a TFLite (FP32/INT8) para despliegue en dispositivos con ventana fija de 1,8 s.
- Exportación a ONNX de longitud dinámica `(B, T, 80)` para despliegue sin JAX mediante `ONNXSpeakerRunner`.
- Funciona sobre segmentos de hasta ~30 s en inferencia JAX enmascarada.
- No soporta tool calling, generación de texto ni capacidades de visión o razonamiento lingüístico: es un modelo de audio.

## Casos de uso

- Verificación de identidad por voz en aplicaciones de acceso o banca telefónica: el modelo produce embeddings de 256 dimensiones que se comparan por coseno contra el embedding registrado del usuario; la disponibilidad de exportaciones ONNX de longitud dinámica permite integrarlo en un microservicio sin JAX.
- Diarización de reuniones grabadas: con el entrenamiento sobre AMI, ICSI y CallHome, el modelo asigna embeddings a segmentos y permite agruparlos por hablante tras un clustering (por ejemplo, agglomerative) para generar transcripciones anotadas por interlocutor.
- Anonimización de grabaciones o gestión de derechos de audio: extraer embeddings de locutor permite detectar y etiquetar voces recurrentes en un archivo largo antes de procesos de transcripción o publicación.
- Indexación y búsqueda de archivos de audio por locutor: en archivos de podcasts, entrevistas o llamadas, los embeddings permiten construir un índice vectorial por hablante y recuperar segmentos de una voz concreta.
- Evaluación de calidad de sistemas TTS o clonación de voz: comparar el embedding de la voz sintetizada con el de la voz de referencia mediante similitud coseno para medir fidelidad o detectar intentos de suplantación.
- Despliegue en dispositivos con recursos limitados: la exportación TFLite INT8 con ventana fija de 180 frames (1,8 s) permite ejecutar la extracción de embeddings en móviles o edge con coste reducido, a cambio de EER algo mayor (1,96 % frente a 1,91 % en FP32 sobre VoxCeleb1-O en la ventana de 180 frames).
- Control de asistencia o verificación en grabaciones de llamadas de centros de atención: pipelines por lotes usando ONNX con longitud dinámica para procesar llamadas de hasta 30 s.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks detallados en la información disponible más allá de los siguientes datos declarados en la model card:

| Metrica | Valor | Condiciones |
|---|---|---|
| EER 1-utt VoxCeleb1-O (JAX, secuencia completa enmascarada, hasta 3000 frames) | 0,64 % | Inferencia JAX con máscara completa |
| EER 1-utt VoxCeleb1-O (TFLite FP32, ventana 180 frames, 37.611 trials) | 1,91 % | Ventana fija central de 180 frames |
| EER 1-utt VoxCeleb1-O (TFLite INT8, ventana 180 frames) | 1,96 % | Ventana fija central de 180 frames |
| `cos(FP32, INT8)` medio TFLite | 0,999495 | Sobre ventana de 180 frames |
| Desviación estándar seed-to-seed de EER 1-utt pooled (seeds 0-2) | 0,08-0,41 % absoluto | Presupuesto convergido `S_safe` |
| Semiancho del CI bootstrap al 95 % (8.000 trials) | ~0,8 % | — |

No se reportan en la información disponible valores para MMLU, HumanEval, GSM8K ni benchmarks similares al no ser modelos de lenguaje. Las métricas detalladas de dominio (EER 1-utt y 3-utt, minDCF, ROC-AUC con intervalos bootstrap y subset de 10 hablantes de VoxCeleb1-O) están en el archivo `eval_results.json` del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 0,7 GB; con 36,3 M parámetros, el modelo en FP32 ocupa aproximadamente 145 MB de pesos (más buffers de activación dependientes de la longitud de audio, hasta 3000 frames). En INT8, el peso ronda los 36 MB.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, cualquier GPU con al menos 1-2 GB de VRAM libre puede ejecutar inferencia en FP32; no se requiere A100/H100.
- Cabe en GPU de consumo: sí, en cualquier RTX o incluso en CPU moderna; para procesar audio de 30 s la latencia será mayor en CPU pero viable.
- Opciones de despliegue: librería `flaxspeaker` (JAX/Flax), `flaxspeaker.ONNXSpeakerRunner` (instalación con `pip install flaxspeaker[onnx]`) para ejecución sin JAX vía ONNX Runtime, y exportaciones TFLite FP32/INT8 para dispositivos ligeros con ventana fija de 1,8 s.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos comparativos con modelos externos en la información disponible. Como referencia estructural del propio proyecto:

| Modelo | Arquitectura | Parametros de inferencia | Contexto de audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/univ_full_eres2conformer_v2_diar` | ERes2Conformer large + catp + Sub-Center ArcFace | 36.324.302 | hasta ~30 s (JAX enmascarado) / 1,8 s (TFLite) | Apache 2.0 | Hugging Face + PyPI (`flaxspeaker`) |
| Otros checkpoints de FlaxSpeaker Core Flagships (6 modelos) | distinta combinación de backbone y pooling | no disponible | no disponible | Apache 2.0 | misma colección en Hugging Face |
| Alternativas de la comunidad (por ejemplo, implementaciones ERes2Net/ECAPA abiertas) | no comparadas en la información disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor declara explícitamente que no es un producto oficialmente soportado por Google; la implementación es una reimplementación desde cero y no afiliada a los papers originales.
- Las métricas TFLite (1,91 % FP32, 1,96 % INT8) se midieron sobre recortes centrales de 180 frames (1,8 s); para audios más largos la inferencia JAX enmascarada reproduce el valor de 0,64 % y TFLite no cubre esos casos sin particionar el audio.
- El frontend de audio no es un `AutoFeatureExtractor` estándar de Hugging Face; hay que usar `flaxspeaker.AudioFrontend` para reproducir los resultados y no una pipeline genérica.
- La cuantización FP32/INT8 está disponible; no se reportan otros formatos como GGUF ni cuantizaciones GPTQ/AWQ.
- No se detallan sesgos demográficos conocidos en la información disponible; el pool de entrenamiento proviene de corpus públicos (VoxCeleb, CN-Celeb, LibriSpeech, CallHome, AMI, ICSI), lo que puede introducir sesgos propios de esos datos (condiciones acústicas, distribución de acentos, predominancia de inglés y chino).
- Riesgo de confusión entre hablantes con timbre similar en grabaciones muy cortas (los recortes de 1,8 s en TFLite empeoran el EER frente al audio completo).
- No se aplica a tareas de generación de texto ni a modelado de lenguaje; no ofrece tool calling ni razonamiento.
- En producción conviene calibrar umbrales de coseno con datos propios; los intervalos bootstrap al 95 % (~0,8 % de semiancho) indican la incertidumbre esperable.
- La licencia Apache 2.0 permite uso comercial sin restricciones relevantes, pero el aviso de reproducción y los fingerprints de step-0 indican que variaciones en el pipeline de entrenamiento pueden degradar la reproducibilidad de las métricas.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/univ_full_eres2conformer_v2_diar
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Colección FlaxSpeaker en Hugging Face: https://huggingface.co/collections/wq2012/flaxspeaker
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP (Attentive Temporal Pooling): https://arxiv.org/abs/2202.12163
- Paper PFAS (Parameter-Free Attentive Scoring): https://arxiv.org/abs/2203.05642
- Paper citado en tags: https://arxiv.org/abs/2612.45261
