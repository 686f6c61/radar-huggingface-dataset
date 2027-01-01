# wq2012/vox_conformer_small_ge2e

## Resumen

`vox_conformer_small_ge2e` es un modelo de extracción de embeddings de hablante (speaker embeddings) desarrollado por el usuario `wq2012` dentro del proyecto FlaxSpeaker, una reimplementación desde cero en JAX/Flax de algoritmos de reconocimiento de hablante publicados en la literatura (GE2E, Dr-Vectors, ATP y PFAS). El modelo combina un backbone Conformer de tamaño pequeño con pooling temporal atento (ATP) y un objetivo de entrenamiento GE2E softmax con centroides leave-one-out exactos, y produce representaciones de 192 dimensiones comparables mediante similitud coseno.

Con 2.029.894 parámetros de inferencia, está diseñado como checkpoint de ablación controlada dentro del "FlaxSpeaker Ablation Zoo": se entrenó hasta convergencia durante 1.000 pasos (unas 42,67 épocas) sobre un subconjunto pequeño de VoxCeleb1 de 30 hablantes y 750 utterances, con semilla 42. Su relevancia es metodológica: ofrece un punto de referencia reproducible y ligero para comparaciones relativas dentro del benchmark FlaxSpeaker, no un modelo de estado del arte.

Es importante señalar que el propio autor advierte de que no es un producto oficialmente soportado por Google y de que los resultados absolutos (EER del 20,50 % en 1-utterance y 16,00 % en 3-utterance sobre VoxCeleb1 en dominio) están limitados por la diversidad de hablantes del corpus de entrenamiento, muy inferior a la de sistemas industriales entrenados sobre VoxCeleb2-dev.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante small) con pooling temporal atento (ATP) |
| Parametros totales | 2.029.894 (encoder + cabeza de scoring; excluye pesos del clasificador solo de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; entrenado con recortes variables de 90 a 180 frames |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de audio independiente del idioma; no se declaran idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Flax/JAX) |

Datos adicionales de la model card: dimensión de salida de la representación 192; objetivo de entrenamiento GE2E softmax (Wan et al. 2018, Eq. 6, centroides leave-one-out exactos); scorer de verificación por similitud coseno; frontend de audio de 80 dimensiones Mel en escala logarítmica natural a 16.000 Hz con VAD a nivel de frame por energía y CMVN, implementado en `flaxspeaker.AudioFrontend` (no es un `AutoFeatureExtractor` de Hugging Face).

## Arquitectura y entrenamiento

El modelo usa un backbone Conformer pequeño (bloques de convolución y autoatención) seguido de un pooling temporal atento (ATP, *Attentive Temporal Pooling*) tomado de un trabajo de identificación de idioma (arXiv:2202.12163) y un objetivo de pérdida GE2E softmax con centroides leave-one-out exactos. La verificación se realiza con similitud coseno entre embeddings de 192 dimensiones, y las cabezas incluidas en `model.safetensors` cubren GE2E `w,b`, Dr-Vector y PFAS. El frontend extrae 80 coeficientes Mel logarítmicos a 16 kHz con VAD por energía y normalización CMVN.

El entrenamiento se realizó en una estación de trabajo con CPU y semilla 42: 1.000 pasos de gradiente con lotes de 32 utterances (8 hablantes x 4 utterances), lo que equivale a unas 42,67 épocas sobre el pool de entrenamiento de VoxCeleb1 de 750 utterances y 30 hablantes (partición de test), con warmup de 100 pasos y margen de seguridad de 2 épocas. Se usaron recortes de longitud variable `U(90, 180)` frames con máscara de validez exacta, coherente con el `config.json` distribuido (`variable_length_training: true`). La huella de pérdida en el paso 0 con semilla publicada es 2,1807, que coincide con la del código actual usando recortes `U(90, 180)`. La desviación estándar entre semillas 0-2 del EER pooled 1-utterance es de 0,08-0,41 % absoluto, y el intervalo de confianza bootstrap al 95 % con 8.000 ensayos tiene una semianchura de ~0,8 %.

## Capacidades

- Extracción de embeddings de hablante de 192 dimensiones para tareas de verificación e identificación de hablante.
- Comparación de locutores mediante similitud coseno (scorer `cosine`).
- Verificación 1:1 (mismo hablante o no) y reconocimiento 1:N por comparación contra un conjunto de embeddings registrados.
- Entrada de audio a 16 kHz con frontend Mel de 80 dimensiones, VAD por energía y CMVN integrados en la librería `flaxspeaker`.
- Procesamiento de segmentos de audio de longitud variable (entrenado con recortes de 90 a 180 frames).
- Independencia del contenido semántico: trabaja sobre características acústicas de locutor, no sobre transcripción.
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni modo de pensamiento.

## Casos de uso

- Verificación de identidad por voz en aplicaciones de banca telefónica o control de acceso: se extrae el embedding de la utterance entrante y se compara por coseno contra el embedding de referencia del usuario; la ventana de 90-180 frames es adecuada para frases cortas de desafío.
- Agrupación de grabaciones por hablante (diarización ligera): con embeddings de 192 dimensiones se pueden aplicar clustering (k-means, agglomerative) sobre segmentos de una reunión o entrevista para separar locutores.
- Detección de locutor en archivos de audio de centro de atención al cliente: indexar embeddings de llamadas y buscar coincidencias 1:N contra una base de clientes registrados mediante búsqueda vectorial.
- Etiquetado automático de corpus de audio para investigación: generar embeddings de cada utterance de un dataset y analizar la estructura de hablantes o detectar duplicados antes de entrenar otros modelos.
- Benchmark y ablación de arquitecturas de reconocimiento de hablante: el checkpoint sirve como punto de referencia reproducible (semilla 42, presupuesto fijo de 1.000 pasos) para comparar variantes de backbone, pooling u objetivo dentro de FlaxSpeaker.
- Filtrado de datos en pipelines de ASR: descartar o separar segmentos con múltiples hablantes comparando embeddings entre ventanas contiguas antes de transcribir.
- Prototipado en entornos sin GPU: al tener 2 millones de parámetros y ejecutarse en JAX/Flax sobre CPU, permite validar flujos de verificación de hablante en máquinas modestas.

## Benchmarks y rendimiento

Los datos publicados en la model card son EER (equal error rate) sobre VoxCeleb1 en dominio durante la trayectoria de entrenamiento:

| Metrica | Paso 400 | Paso 900 | Paso 1000 (final) |
|---|---|---|---|
| EER 1-utterance | 22,50 % | 20,25 % | 20,50 % |
| EER 3-utterance | 20,20 % | 16,60 % | 16,00 % |
| EER Universal Pooled (final) | no disponible | no disponible | 23,64 % (1-utt) / 20,70 % (3-utt) |

Referencias citadas por el autor para contexto (no son resultados de este modelo): sistemas ECAPA-TDNN entrenados sobre VoxCeleb2-dev alcanzan ~0,9 % EER en la lista completa VoxCeleb1-O (Desplanques et al., 2020), y sistemas con menos de 1M de parámetros ~2 % (Wang et al., EfficientTDNN, 2022). El modelo aquí descrito se entrenó sobre un corpus de 30 hablantes, no sobre VoxCeleb2-dev (5.994 hablantes, ~1,1M utterances).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 2.029.894 parámetros en FP32 los pesos ocupan aproximadamente 8 MB, más buffers de activación del frontend Mel y del Conformer, que dominan el consumo. No se han publicado mediciones exactas de VRAM.
- GPU recomendadas: cualquier GPU con soporte JAX, incluidas NVIDIA (A100, H100, RTX 4090, RTX 3090) y aceleradores con XLA; el autor entrenó en CPU, por lo que la inferencia en CPU es viable.
- Cabe en GPU de consumo: sí, con holgura en cualquier GPU consumer actual; incluso es ejecutable en CPU.
- Opciones de despliegue: la librería nativa es `flaxspeaker` (JAX/Flax, disponible en PyPI); el paquete requiere el frontend `flaxspeaker.AudioFrontend`, no un `AutoFeatureExtractor` de Hugging Face. No se han publicado recetas para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de embeddings de audio).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | EER VoxCeleb1-O | Licencia |
|---|---|---|---|---|
| `vox_conformer_small_ge2e` (este) | 2.029.894 | recortes 90-180 frames | 20,50 % (1-utt) / 16,00 % (3-utt) sobre split en dominio de 30 hablantes | Apache 2.0 |
| ECAPA-TDNN (Desplanques et al., 2020) | no disponible en la informacion | no disponible | ~0,9 % (VoxCeleb2-dev) | no disponible en la informacion |
| EfficientTDNN (Wang et al., 2022) | < 1M | no disponible | ~2 % (VoxCeleb2-dev) | no disponible en la informacion |

La comparación no es homogénea: los sistemas ECAPA-TDNN y EfficientTDNN se entrenaron sobre VoxCeleb2-dev con miles de hablantes, mientras que este checkpoint se entrenó sobre 30 hablantes. El autor indica explícitamente que las cifras absolutas no son comparables con estado del arte y que el objetivo es la comparación relativa dentro del benchmark FlaxSpeaker.

## Limitaciones y advertencias

- Checkpoint de ablación: entrenado sobre 750 utterances de 30 hablantes; la diversidad de hablantes limita la generalización a locutores no vistos y a condiciones acústicas distintas de VoxCeleb1.
- EER absoluto elevado (20,50 % en 1-utterance) frente a sistemas entrenados sobre miles de hablantes; no está pensado para producción sin reentrenamiento.
- Sesgos: no se documentan análisis de sesgo por género, edad, acento o idioma; el corpus de entrenamiento (VoxCeleb1, 30 hablantes) es reducido y puede sesgar los embeddings.
- El modelo procesa audio independientemente del idioma, pero no se declaran idiomas soportados ni evaluación fuera de dominio.
- Frontend no estándar: requiere `flaxspeaker.AudioFrontend` (Mel de 80 dimensiones, 16 kHz, VAD por energía, CMVN); usar un `AutoFeatureExtractor` de Hugging Face daría resultados incorrectos.
- Reproducción: la huella de pérdida en el paso 0 solo coincide con recortes `U(90, 180)`; recortes fijos de 180 frames producen una huella distinta (2,1082), lo que puede afectar a la reproducibilidad si se modifica la tubería.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el autor no ofrece garantías y declara que no es un producto oficialmente soportado por Google.
- Descargas y validación comunitaria muy bajas (98 descargas, 0 likes a fecha de la información); sin evaluaciones independientes publicadas.
- Riesgo de falsos positivos/negativos en verificación 1:N al aumentar el tamaño de la galería; no se publican curvas ROC ni DCF mínimos más allá de las métricas declaradas (eer, min_dcf, roc_auc) sin valores concretos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/vox_conformer_small_ge2e
- Colección FlaxSpeaker Ablation Zoo (55 modelos): https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Colección principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
- Paper del checkpoint: https://arxiv.org/abs/2612.45261
