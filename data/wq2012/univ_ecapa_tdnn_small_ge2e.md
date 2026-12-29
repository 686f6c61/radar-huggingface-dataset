# wq2012/univ_ecapa_tdnn_small_ge2e

## Resumen
`univ_ecapa_tdnn_small_ge2e` es un modelo de extracción de embeddings de hablante (speaker verification and recognition) implementado en JAX/Flax por el autor `wq2012`, dentro de su proyecto FlaxSpeaker. Se trata de un checkpoint de ablación del tamaño "small" de la arquitectura ECAPA-TDNN, entrenado con la función de pérdida GE2E softmax y evaluado con similitud coseno. Con solo 1.684.418 parámetros de inferencia y una dimensión de embedding de 192, está pensado para comparaciones controladas dentro de un zoo de ablaciones, no como modelo de producción.

El modelo resuelve la tarea de transformar fragmentos de audio de 16 kHz en vectores de 192 dimensiones que representan la identidad del hablante, permitiendo decidir si dos grabaciones pertenecen a la misma persona. Es relevante para investigadores que quieran reproducir o comparar variantes de ECAPA-TDNN, pooling atencional (ASP) y funciones de pérdida (GE2E, Dr-Vectors, PFAS sin parámetros) en un entorno puramente abierto con JAX/Flax, sin código propietario.

El entrenamiento se realizó sobre un subconjunto controlado de tres dominios (LibriSpeech, CN-Celeb2 y VoxCeleb1) con 381 hablantes y 9.447 utterances, durante 4.600 pasos (~15,58 épocas en CPU, semilla 42). El EER final (pooled, 1-utt) es 17,62 %, muy lejos de los sistemas ECAPA-TDNN entrenados en VoxCeleb2-dev (~0,9 %), lo que refleja la diversidad limitada de hablantes del conjunto de entrenamiento. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (variante small) con pooling temporal atencional (ASP) |
| Parametros totales | 1.684.418 (encoder + cabeza de scoring; excluye clasificador de entrenamiento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings sobre audio de duración variable; durante entrenamiento se usaron recortes U(90, 180) frames) |
| Tipos de cuantizacion | no disponible (pesos en SafeTensors y Flax msgpack; existen exportaciones TFLite según tags) |
| Idiomas soportados | no disponible (modelo de identidad de hablante, independiente del idioma; entrenado con datos en inglés y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`), Flax msgpack (`flax_model.msgpack`), TFLite (según tags del repo) |

## Arquitectura y entrenamiento
El backbone es ECAPA-TDNN en tamaño "small", una red de tipo TDNN con bloques de agregación por atención de múltiples escalas y pooling temporal `asp` (attentive statistics pooling). El frontend de audio procesa Mel-log de 80 dimensiones a 16.000 Hz con VAD por energía por frame y CMVN, implementado en `flaxspeaker.AudioFrontend` y no mediante un `AutoFeatureExtractor` estándar de Hugging Face. La salida es un embedding de 192 dimensiones y la verificación se realiza con similitud coseno; la función de pérdida de entrenamiento es GE2E softmax (Wan et al., 2018, ecuación 6 con centroides exactos leave-one-out).

El entrenamiento se hizo desde cero en JAX/Flax reimplementando los papers GE2E, Dr-Vectors, ATP y PFAS, sin código propietario. Se entrenó durante 4.600 pasos con lotes de 32 utterances (8 hablantes x 4 utterances) sobre 9.447 utterances de 381 hablantes (LibriSpeech + CN-Celeb2 + VoxCeleb1), con 460 pasos de warmup, semilla 42 y en una estación de trabajo de CPU. El EER pooled evolucionó de 28,32 % (1-utt) en paso 400 a 18,35 % en paso 4000 y 17,62 % en paso 4600; el desvío estándar entre semillas 0-2 fue de 0,08-0,41 % absoluto. La métrica de paso 0 coincide con el checkpoint archivado (`2.1851`), confirmando que se usaron recortes variables de longitud `U(90, 180)` frames con máscara de validez exacta.

## Capacidades
- Extracción de embeddings de hablante de 192 dimensiones a partir de audio de 16 kHz.
- Verificación de hablante (1:1) mediante similitud coseno entre embeddings.
- Reconocimiento/identificación de hablante (1:N) comparando el embedding de consulta contra una base de embeddings.
- Pooling temporal atencional (ASP) para agregar información sobre distintas escalas temporales.
- Función de pérdida GE2E softmax con centroides leave-one-out y cabeza de scoring PFAS (basada en los papers citados).
- Frontend de audio integrado: Mel-log 80 dimensiones, VAD por energía por frame y CMVN.
- NO soporta generación de texto, tool calling, agentes ni capacidades multimodales: es un extractor de características.

## Casos de uso
- Comparación controlada de ablaciones en investigación: usar este checkpoint como referencia "small" dentro del FlaxSpeaker Ablation Zoo para medir el efecto de cambios arquitectónicos o de función de pérdida manteniendo presupuesto de entrenamiento constante.
- Reproducción de experimentos GE2E/Dr-Vectors/PFAS: el código y pesos permiten validar implementaciones propias en JAX/Flax contra el EER archivado (17,62 % pooled 1-utt) antes de escalar a corpus mayores.
- Prototipo de verificación biométrica en aplicaciones internas: dadas dos grabaciones cortas, comparar sus embeddings con similitud coseno para decidir si corresponden al mismo hablante.
- Clustering y diarización exploratoria de audio: agrupar segmentos por similitud de embeddings de 192 dimensiones en conjuntos pequeños de hablantes (hasta decenas), donde la baja dimensionalidad reduce coste de comparación.
- Benchmark en CPU o dispositivos embebidos: con 1,68 M de parámetros y exportaciones TFLite, sirve para validar pipelines completos antes de desplegar modelos mayores o cuantizados.
- Generación de datasets de embeddings para entrenar clasificadores downstream: extraer embeddings de un corpus propio y entrenar cabezas de clasificación de hablante o de detección de cambio de locutor.
- Evaluación de métricas (EER, minDCF, ROC-AUC) en pipelines de investigación: el modelo expone evaluaciones archivadas que sirven como punto de control al integrar pipelines de scoring propios.

## Benchmarks y rendimiento

Datos publicados en la model card (EER pooled, evaluación sobre el conjunto de validación del benchmark controlado):

| Metrica | Paso 400 | Paso 4000 | Paso 4600 (final) |
|---|---|---|---|
| EER pooled 1-utt | 28,32 % | 18,35 % | 17,62 % |
| EER pooled 3-utt | 25,27 % | 14,80 % | 14,07 % |

Referencias de orientación citadas por el autor (no son resultados de este checkpoint): sistemas ECAPA-TDNN publicados entrenados en VoxCeleb2-dev alcanzan ~0,9 % EER en la lista completa VoxCeleb1-O (Desplanques et al., 2020); sistemas de menos de 1 M de parámetros ~2 % (Wang et al., EfficientTDNN, 2022). El autor advierte que este checkpoint está entrenado sobre un corpues controlado de 381 hablantes, por lo que no es comparable como estado del arte.

No se han publicado resultados de MMLU, HumanEval ni GSM8K (no aplican a un modelo de audio). El autor reporta desvío estándar entre semillas 0-2 de 0,08-0,41 % absoluto en EER pooled 1-utt y un intervalo de confianza bootstrap del 95 % de ±0,8 % con 8.000 ensayos.

## Requisitos de hardware
- VRAM estimada: inferior a 50 MB con pesos FP32 (1,68 M de parámetros ≈ 6,7 MB en FP32, más buffers de activaciones y frontend); despreciable frente a modelos transformer. No se proporcionan cifras exactas de VRAM del autor.
- GPU recomendadas: cualquier GPU moderna (RTX 3050 o superiores) es más que suficiente; el autor entrenó en CPU, lo que indica que la inferencia es viable en CPU.
- Cabe en cualquier consumer GPU y también en CPU; el tamaño del repo (0,1 GB) incluye varios formatos de peso.
- Opciones de despliegue: Flax/JAX nativo (librería `flaxspeaker`), exportaciones a TFLite, y carga directa de SafeTensors. No se menciona soporte específico para vLLM, llama.cpp ni Ollama (son herramientas para LLM, no aplicables a este modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | EER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| univ_ecapa_tdnn_small_ge2e (este) | 1,68 M | audio variable, embedding 192-dim | 17,62 % pooled 1-utt (corpus controlado) | Apache 2.0 | HF (repo wq2012) |
| ECAPA-TDNN (Desplanques et al., 2020) | ~15-20 M (no disponible exacto en la info) | VoxCeleb1-O | ~0,9 % | no disponible | no disponible en esta ficha |
| EfficientTDNN <1M (Wang et al., 2022) | <1 M | VoxCeleb1-O | ~2 % | no disponible | no disponible en esta ficha |
| Otros modelos del FlaxSpeaker Ablation Zoo | no disponible | corpus controlado 381 hablantes | no disponible | Apache 2.0 (no confirmado para todos) | HF colección wq2012/flaxspeaker-ablation-zoo |

Nota: las cifras de ECAPA-TDNN y EfficientTDNN son valores de referencia citados por el autor para contextualizar; no son comparaciones sobre el mismo corpues y se entrenaron con corpus de miles de hablantes.

## Limitaciones y advertencias
- Checkpoint de ablación, no de producción: el autor indica explícitamente que las métricas están acotadas por la baja diversidad de hablantes (381 hablantes, ≤25 utterances/hablante) y recomienda los 6 modelos full-data de la colección FlaxSpeaker para uso productivo.
- EER absoluto elevado (17,62 % 1-utt): insuficiente para verificación biométrica real; esperar tasas altas de falso positivo y falso negativo.
- Sesgo potencial por dominio e idioma: entrenado con LibriSpeech (inglés leído), CN-Celeb2 (chino) y VoxCeleb1 (inglés in-the-wild), por lo que el rendimiento puede degradarse en otros idiomas, acentos, condiciones de ruido o micrófonos.
- Riesgo de sobreajuste al conjunto de validación controlado y de comparaciones optimistas dentro del zoo; las comparativas externas con sistemas entrenados en VoxCeleb2-dev no son directamente equivalentes.
- La advertencia de que no es un producto oficial de Google y de que la implementación es una reimplementación desde papers (no reproduce los resultados a gran escala de los mismos).
- La interfaz de audio frontend no es un `AutoFeatureExtractor` estándar; requiere usar `flaxspeaker.AudioFrontend` para garantizar la coincidencia exacta con el entrenamiento.
- Contexto/duración de audio: entrenado con recortes variables de 90-180 frames; audios fuera de ese rango pueden requerir recorte o padding, aunque no se documenta el comportamiento fuera de distribución.
- Alucinación no aplica en el sentido de LLM, pero sí la extracción de embeddings poco fiables en audio de baja calidad o con solapamiento de hablantes.
- Licencia Apache 2.0 permite uso comercial; aun así, el autor advierte contra su uso como sistema productivo de verificación sin reentrenamiento.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/wq2012/univ_ecapa_tdnn_small_ge2e
- Colección FlaxSpeaker Ablation Zoo (55 modelos): https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Colección FlaxSpeaker (modelos full-data): https://huggingface.co/collections/wq2012/flaxspeaker
- GitHub FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI flaxspeaker: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP (Attentive Temporal Pooling): https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
- Datasets citados: LibriSpeech ASR, CN-Celeb2, VoxCeleb1 (referenciados en tags, sin URLs explícitas en la info)
