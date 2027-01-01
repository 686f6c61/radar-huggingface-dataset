# wq2012/ls_transformer_small_ge2e

## Resumen

`ls_transformer_small_ge2e` es un modelo de extracción de embeddings de hablante (speaker verification/recognition) desarrollado por wq2012 dentro del proyecto FlaxSpeaker, una reimplementación desde cero en JAX/Flax de algoritmos clásicos de reconocimiento de hablante (GE2E, Dr-Vectors, ATP y PFAS). El modelo está etiquetado como checkpoint de ablación experimental ("Tier 1 Controlled Zoo"), entrenado sobre un subconjunto reducido y controlado de LibriSpeech, y no como sistema de producción.

La arquitectura combina un backbone transformer pequeño con pooling temporal atentivo y una cabeza de clasificación GE2E softmax, con los que produce representaciones de 192 dimensiones. Con 1.239.622 parámetros de inferencia, el modelo es extremadamente compacto y procesa audio de 16 kHz con un frontend de 80 bandas Mel en escala logarítmica natural, VAD a nivel de trama y CMVN. Su relevancia reside en servir como punto de referencia reproducible y de bajo coste para comparativas controladas de familia de arquitecturas y funciones de pérdida, en un marco (JAX/Flax) de uso abierto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (variante small) con pooling temporal atentivo (ATP) |
| Parámetros totales | 1.239.620 (codificador + cabeza de scoring; excluye pesos del clasificador de entrenamiento) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponibles (pesos en safetensors, sin GGUF incluido) |
| Idiomas soportados | No disponibles (el modelo es de verificación de hablante, no multilingüe por diseño) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (Flax) |

Parámetros adicionales: dimensión de salida 192, función de pérdida GE2E softmax (centroides leave-one-out exactos), scorer basado en similitud coseno, frontend de audio de 80 bandas Mel a 16 kHz con VAD y CMVN, y librería `flaxspeaker`.

## Arquitectura y entrenamiento

El modelo emplea un backbone transformer `small` con pooling temporal de tipo ATP (inspirado en el paper de identificación de idioma de 2202.12163) y se entrena con la pérdida GE2E softmax definida en Wan et al. 2018, Eq. 6, con centroides leave-one-out exactos. La verificación utiliza similitud coseno sobre embeddings de 192 dimensiones. Toda la implementación es una reinterpretación JAX/Flax desde cero basada únicamente en los papers publicados, sin código ni datos propietarios.

El entrenamiento se realizó sobre un subconjunto controlado de LibriSpeech: 5.788 utterances de 232 hablantes, con 2.400 pasos de gradiente en mini-batches de 32 utterances (8 hablantes × 4 utterances), aproximadamente 13,27 épocas, semilla 42 y ejecución en CPU. Se usó un margen de seguridad de 2 épocas (`S_safe = X + 2 epochs`) y warmup de 240 pasos. Los recortes de audio son de longitud variable `U(90, 180)` frames con máscara de validez exacta. Las métricas in-domain de LibriSpeech evolucionaron de EER 22,03% (10-utt) a 13,53% (1-utt) y 8,10% (3-utt) al final, lo que refleja convergencia sobre un corpus pequeño, no rendimiento a escala de miles de hablantes.

## Capacidades

- Extracción de embeddings de hablante de 192 dimensiones para verificación e identificación.
- Verificación de hablante pairwise mediante similitud coseno.
- Reconocimiento de hablante cerrado en el conjunto de los 232 hablantes de entrenamiento.
- Puntuación multicandidato (multi-utterance) usando el scorer coseno, con mejoras al promediar utterances.
- Procesamiento de audio de 16 kHz con frontend Mel de 80 bandas, VAD por energía y normalización CMVN.
- No soporta tool calling, generación de texto ni capacidades multimodales.
- No dispone de modo thinking ni razonamiento explícito.

## Casos de uso

- Evaluación comparativa de arquitecturas de speaker embedding: permite medir de forma reproducible el efecto de cambiar backbone, pooling o pérdida dentro del conjunto de ablación de FlaxSpeaker, eliminando variables no controladas.
- Docencia y formación sobre verificación de hablante: al ser extremadamente pequeño (1,24 M parámetros) y entrenado en CPU, sirve para ilustrar el pipeline completo GE2E-softmax-coseno en aulas o tutoriales.
- Prototipado rápido de sistemas de autenticación por voz en entornos de investigación, con la advertencia de que no debe usarse en producción.
- Baseline para nuevas investigaciones: cualquier idea nueva puede compararse contra este checkpoint en las mismas condiciones de corpus y semilla.
- Testing de infraestructuras de extracción de features: valida pipelines de `flaxspeaker.AudioFrontend` (Mel + VAD + CMVN) y manejo de tensores safetensors en Flax.
- Experimentos de escalado en inferencia: su reducidísimo coste permite probar cuantización o batching en JAX/Flax en hardware modesto.
- Validación de métricas de verificación: ofrece EER, min-DCF y ROC-AUC reproducibles como referencia en pipelines de evaluación de speaker recognition.
- Experimento de promediado multi-utterance: comparar el impacto de usar 1 vs 3 utterances por hablante (13,53% vs 8,10% EER) en esquemas de decisión.

## Benchmarks y rendimiento

Datos in-domain (LibriSpeech, subconjunto de entrenamiento, 232 hablantes):

| Métrica | Condición | Valor EER |
|---|---|---|
| LibriSpeech in-domain (step 400) | 1-utt / 3-utt | 22,03% / 18,20% |
| LibriSpeech in-domain (step 2000) | 1-utt / 3-utt | 14,00% / 8,50% |
| LibriSpeech in-domain (step 2400, final) | 1-utt / 3-utt | 13,53% / 8,10% |
| Universal Pooled (final) | 1-utt / 3-utt | 21,35% / 17,00% |

Referencias externas citadas en la model card (no evaluadas con este checkpoint):

| Sistema | Conjunto de evaluación | EER |
|---|---|---|
| ECAPA-TDNN (Desplanques et al. 2020) | VoxCeleb1-O completo | ~0,9% |
| EfficientTDNN (<1M parámetros, 2022) | no especificado | ~2% |

No se han publicado resultados de MMLU, HumanEval ni GSM8K, dado que el modelo no está orientado a esos dominios.

## Requisitos de hardware

- VRAM estimada: <100 MB, dado que los parámetros de inferencia son 1,24 M y los pesos en fp32 ocupan ~5 MB.
- GPU recomendada: cualquier GPU con soporte JAX, incluidas consumidoras como GTX 1050 o superiores; el modelo se entrenó en una estación de trabajo con CPU.
- Cabe en cualquier consumer GPU y también en CPU sin problemas; inferencia viable en Raspberry Pi y entornos embebidos.
- Opciones de despliegue: librería `flaxspeaker` (JAX/Flax); no incluye soporte oficial para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles como datos oficiales, aunque por el tamaño del modelo se espera del orden de milisegundos por utterance en CPU modernas; no debe asumirse cifra concreta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (EER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ls_transformer_small_ge2e | 1,24 M | no disponible | 13,53% (in-domain, 1-utt) / 8,10% (3-utt) | Apache-2.0 | Hub HF + Flax/FlaxSpeaker |
| ECAPA-TDNN (Desplanques et al. 2020) | ~no disponible en la info | no disponible | ~0,9% (VoxCeleb1-O) | no disponible | Referencia académica |
| EfficientTDNN (Wang et al. 2022) | <1 M | no disponible | ~2% (no especificado) | no disponible | Referencia académica |
| Otros checkpoints del FlaxSpeaker Ablation Zoo | variable según configuración | no disponible | variable según modelo | Apache-2.0 | Hub HF (colección de 55 modelos) |

En términos absolutos el modelo está muy por encima de los sistemas industriales entrenados a escala, precisamente porque su corpus es de 232 hablantes frente a los miles de un sistema desplegado; la comparativa es válida únicamente como referencia dentro del zoo de ablación.

## Limitaciones y advertencias

- No es un producto oficialmente soportado por Google y no está destinado a producción; es un checkpoint de ablación experimental.
- El entrenamiento se limita a 232 hablantes y 5.788 utterances de LibriSpeech; el rendimiento fuera de dominio (voz real, micrófonos variados, ruido ambiental, idiomas distintos) no está caracterizado.
- No es una reproducción a gran escala de los papers originales: sus resultados no son directamente comparables con los publicados.
- Los usuarios con mayor EER del 13% (1-utt) o 17-21% en configuration pooled indican una tasa de error considerable en contextos reales.
- No soporta tool calling, generación de texto ni otras capacidades; su uso está restringido a feature extraction de speaker embeddings.
- No dispone de frontend integrado de Hugging Face `AutoFeatureExtractor`; requiere usar `flaxspeaker.AudioFrontend` para la extracción correcta de características (Mel 80 @ 16 kHz, VAD, CMVN).
- Posibles sesgos derivados del corpus (libros leídos en inglés, hablantes concretos, ruido estacionario); no se han publicado estudios de sesgo.
- No hay datos sobre idiomas soportados más allá del inglés del corpus de entrenamiento.
- El aviso de la model card recomienda usar los 6 flagships del FlaxSpeaker para uso productivo.
- No se proporcionan pesos en formato GGUF ni compatibilidad con ecosistemas de inferencia estándar (Ollama, llama.cpp, vLLM).

## Enlaces

- [Model card en Hugging Face](https://huggingface.co/wq2012/ls_transformer_small_ge2e)
- [Colección FlaxSpeaker Ablation Zoo en Hugging Face](https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo)
- [Colección principal FlaxSpeaker en Hugging Face](https://huggingface.co/collections/wq2012/flaxspeaker)
- [Repositorio GitHub FlaxSpeaker](https://github.com/wq2012/FlaxSpeaker)
- [Paquete PyPI flaxspeaker](https://pypi.org/project/flaxspeaker/)
- [GE2E: Generalized End-to-End Loss for Speaker Verification (arXiv:1710.10467)](https://arxiv.org/abs/1710.10467)
- [Dr-Vectors: Decision Residual Networks and an Improved Loss for Speaker Recognition (arXiv:2104.01989)](https://arxiv.org/abs/2104.01989)
- [ATP: Attentive Temporal Pooling for Conformer-based Streaming Language Identification (arXiv:2202.12163)](https://arxiv.org/abs/2202.12163)
- [PFAS: Parameter-Free Attentive Scoring for Speaker Verification (arXiv:2203.05642)](https://arxiv.org/abs/2203.05642)
- [Paper de ablación citado en los metadatos (arXiv:2612.45261)](https://arxiv.org/abs/2612.45261)
