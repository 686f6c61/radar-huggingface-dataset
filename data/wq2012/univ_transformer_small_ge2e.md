# wq2012/univ_transformer_small_ge2e

## Resumen
`universal_transformer_small_ge2e` es un checkpoint de extracción de embeddings de voz (speaker embeddings) de 192 dimensiones, desarrollado por el autor `wq2012` dentro del ecosistema FlaxSpeaker, una reimplementación from-scratch en JAX/Flax de algoritmos clásicos de reconocimiento de hablante (GE2E, Dr-Vectors, ATP y PFAS). El modelo toma audio a 16 kHz, aplica un frontend Mel de 80 dimensiones con VAD y CMVN, y devuelve un vector de 192 componentes que se compara por similitud coseno para tareas de verificación e identificación de hablante.

Se trata de un checkpoint de ablación del "Tier 1 Controlled Zoo" del proyecto: cuenta con 1.239.620 parámetros de inferencia (encoder y cabeza de scoring, excluyendo pesos de clasificación solo de entrenamiento) y se entrenó hasta convergencia sobre un subconjunto controlado de 9.447 enunciados de 381 hablantes (LibriSpeech + CN-Celeb2 + VoxCeleb1), no sobre el corpus completo VoxCeleb2-dev. Es relevante ahora como referencia reproducible de bajo coste para comparaciones relativas dentro del benchmark FlaxSpeaker y como ejemplo minimalista de transformer de 1,2 M de parámetros para embeddings de voz en entornos con recursos muy limitados.

La licencia Apache 2.0 y el formato SafeTensors lo hacen fácilmente integrable en pipelines propios. El autor advierte explícitamente de que no es un producto oficial de Google ni un modelo state-of-the-art: sus EER absolutos están acotados por la diversidad del corpus de entrenamiento (381 hablantes), y para producción recomienda los seis modelos flagship de datos completos de la colección principal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (`small`) con temporal pooling atento (`atp`) |
| Parámetros totales | 1.239.620 (encoder + cabeza de scoring; excluye pesos de clasificador solo de entrenamiento) |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (entrada variable; crops de entrenamiento `U(90, 180)` frames) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo acústico de hablante; idioma no especificado) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`), Flax (`flax_model.msgpack`) |
| Objetivo de entrenamiento | GE2E softmax (Wan et al. 2018, Eq. 6; centroides exactos leave-one-out) |
| Scorer de verificación | Similitud coseno |
| Dimensión del embedding | 192 |
| Frontend de audio | Mel natural-log de 80 dims @ 16 kHz + VAD por energía + CMVN (`flaxspeaker.AudioFrontend`; no es `AutoFeatureExtractor` de HF) |
| Dataset de entrenamiento | LibriSpeech + CN-Celeb2 + VoxCeleb1 (multi-dominio, 381 hablantes, 9.447 enunciados) |
| Pasos de entrenamiento / batch | 4.600 pasos × 32 enunciados (~15,58 épocas), semilla 42 |
| Librería | flaxspeaker (JAX/Flax) |

## Arquitectura y entrenamiento
El modelo es un transformer de tamaño `small` seguido de una cabeza de pooling temporal atento (`atp`, "Attentive Temporal Pooling", repurpose de la cabeza de un paper de identificación de idioma, arXiv:2202.12163), que colapsa la secuencia de frames en un embedding de 192 dimensiones. Sobre ese embedding se aplica la pérdida GE2E softmax (con centroides exactos leave-one-out) al estilo Wan et al. 2018, y la verificación se realiza por similitud coseno. La reimplementación incluye variantes de referencia como Dr-Vectors (arXiv:2104.01989) y PFAS (arXiv:2203.05642), aunque el objetivo activo en este checkpoint es `ge2e_softmax` con scorer coseno.

El entrenamiento se ejecutó hasta convergencia en una estación de trabajo de CPU con semilla 42: 4.600 pasos con warmup de 460 pasos y margen de seguridad `S_safe = X + 2 épocas`, sobre mini-batches de 32 enunciados (8 hablantes × 4 enunciados), lo que supone ~15,58 épocas sobre el pool controlado de 9.447 enunciados de 381 hablantes. Los crops de entrenamiento fueron de longitud variable `U(90, 180)` frames con máscara de validez exacta (verificado mediante fingerprint de pérdida en paso 0: 2.2208 archivado vs. 2.2208 con crops variables). El EER pooled universal evolucionó de 27,14 % (1-utt) / 23,57 % (3-utt) en el paso 400 a 19,15 % / 14,93 % en el paso 4.000 (codo) y 18,73 % / 14,87 % en el paso final 4.600. No se menciona RLHF, DPO ni ajuste por instrucciones: es un modelo puramente acústico de extracción de características.

## Capacidades
- Extracción de embeddings de hablante de 192 dimensiones a partir de audio a 16 kHz.
- Verificación de hablante (misma voz / distinta voz) mediante similitud coseno.
- Identificación de hablante (búsqueda 1:N) comparando el embedding contra una base de galería.
- Procesamiento de audio de longitud variable con VAD por energía y CMVN incorporados en el frontend.
- Scoring de configuraciones de coro/enrolamiento 1-utt y 3-utt reportado en la model card.
- Métricas de evaluación soportadas por la librería: EER, minDCF y ROC-AUC.
- Integración nativa en JAX/Flax (`flaxspeaker`), con pesos en SafeTensors y Flax msgpack.
- No soporta generación de texto, tool calling, agentes ni capacidades multimodal más allá del audio.

## Casos de uso
- Verificación biométrica de acceso en entornos de bajos recursos: con 1,24 M de parámetros y embeddings de 192 dims, el modelo cabe en CPU y puede usarse para confirmar la identidad de un usuario en dispositivos de borde (Raspberry Pi, móvil) comparando el embedding de la frase de paso contra el enrolado por coseno.
- Autenticación de llamadas en centralitas y contact centers: el modelo permite puntuar cada turno de audio del cliente y comparar contra el enrolamiento previo (1-utt o 3-utt), con la ventaja de que el frontend VAD+CMVN ya normaliza la entrada.
- Diarización simplificada por clustering: generar embeddings por ventana y agrupar por coseno para separar interlocutores en grabaciones de reuniones o entrevistas, útil cuando no se dispone de GPU.
- Detección de suplantación y fraude en locución: comparar el embedding de una locución nueva contra el centroide histórico de un locutor para marcar desviaciones y enviar a revisión humana.
- Investigación y ablación reproducible: el checkpoint sirve como referencia de convergencia en un corpus controlado de 381 hablantes para comparar contra los modelos flagship de FlaxSpeaker y medir el efecto de cambios arquitectónicos o de pooling.
- Prototipado de sistemas de identificación 1:N en catálogos pequeños: indexar embeddings de hasta unos cientos de hablantes y recuperar por coseno el candidato más probable, con umbral calibrado sobre la métrica EER/minDCF de la propia librería.
- Benchmark educativo de modelos transformer pequeños en audio: su tamaño (1,24 M) y su pipeline explícito (Mel 80 + VAD + CMVN + transformer) lo convierten en un ejemplo didáctico reproducible para experimentos de JAX/Flax.

## Benchmarks y rendimiento

| Métrica | Paso 400 | Paso 4.000 (codo) | Paso 4.600 (final) |
|---|---|---|---|
| EER pooled universal (1-utt) | 27,14 % | 19,15 % | 18,73 % |
| EER pooled universal (3-utt) | 23,57 % | 14,93 % | 14,87 % |

Datos de referencia del propio autor (no son resultados de este checkpoint): sistemas ECAPA-TDNN entrenados en VoxCeleb2-dev alcanzan ~0,9 % EER en VoxCeleb1-O completo (Desplanques et al., 2020), y sistemas de menos de 1 M de parámetros ~2 % (Wang et al., EfficientTDNN, 2022). La variabilidad entre semillas 0–2 en EER pooled 1-utt es de 0,08–0,41 % absoluto; el intervalo de confianza bootstrap del 95 % (8.000 ensayos) tiene una semi-amplitud de ~0,8 %. No se han publicado en la información disponible valores de minDCF ni ROC-AUC concretos.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 100 MB en fp32 (1,24 M de parámetros ≈ 5 MB de pesos, más buffers del frontend Mel y del activaciones de secuencia de frames); no disponible cifra oficial.
- GPU recomendadas: cualquier GPU es sobredimensionada; el autor entrenó el modelo en una estación de trabajo de CPU, lo que confirma viabilidad en CPU.
- Cabe en GPU de consumo y en CPU: sí, en cualquier RTX/GTX, iGPU y en CPU multinúcleo.
- Opciones de despliegue: librería `flaxspeaker` (PyPI), JAX/Flax, carga directa de `model.safetensors` o `flax_model.msgpack`. No se indica soporte en vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un extractor de características de audio).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Corpus de entrenamiento | EER de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/univ_transformer_small_ge2e` | 1.239.620 | 381 hablantes / 9.447 enunciados (LibriSpeech + CN-Celeb2 + VoxCeleb1) | 18,73 % (1-utt) / 14,87 % (3-utt) en split controlado | Apache 2.0 | Hugging Face + PyPI `flaxspeaker` |
| ECAPA-TDNN (Desplanques et al., 2020) | no disponible en la información | VoxCeleb2-dev (5.994 hablantes, ~1,1 M enunciados) | ~0,9 % en VoxCeleb1-O | no disponible | Referencia publicada |
| EfficientTDNN (Wang et al., 2022) | sub-1M | literatura no detallada | ~2 % | no disponible | Referencia publicada |

La comparación directa de EER no es válida entre corpus de distinto tamaño: el modelo descrito está entrenado con 381 hablantes frente a los 5.994 de VoxCeleb2-dev. Su propósito es la comparación relativa dentro del benchmark FlaxSpeaker, no competir en estado del arte.

## Limitaciones y advertencias
- Checkpoint de ablación: entrenado sobre 381 hablantes (≤ 25 enunciados por hablante), el EER absoluto (~18,7 % 1-utt) lo hace inadecuado para verificación biométrica real; el autor recomienda los modelos flagship de datos completos de FlaxSpeaker.
- Sesgos conocidos: no se han publicado análisis de sesgo por género, edad, acento o dominio; el reparto multi-dominio (inglés LibriSpeech, chino CN-Celeb2, multilingüe VoxCeleb1) está fuertemente desequilibrado por el muestreo reducido.
- Riesgo de error alucinatorio no aplicable en el sentido generativo, pero sí riesgo de falsos positivos/negativos por similitud coseno, acentuado en altavoces fuera de distribución.
- El frontend de audio no es `AutoFeatureExtractor` de Hugging Face: usar el pipeline estándar de transformers sin el `flaxspeaker.AudioFrontend` (Mel 80 natural-log @ 16 kHz + VAD + CMVN) produce resultados incorrectos.
- No hay soporte de longitudes de audio arbitrarias verificado más allá de los crops de entrenamiento `U(90, 180)` frames; evaluar con longitudes muy distintas requiere comprobación empírica.
- Licencia Apache 2.0 permite uso comercial, pero el autor descarga responsabilidad ("This is not an officially supported Google product") y advierte de que no es una reproducción a gran escala de los papers.
- Modelo solo de audio: no gestiona texto, instrucciones ni tool calling; cualquier aplicación de producción debe envolverlo en un pipeline de detección de actividad, segmentación y calibración de umbral.
- Repo de tamaño 0.0 GB y solo 68 descargas en el momento de la consulta: ecosistema muy pequeño, sin garantía de mantenimiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_transformer_small_ge2e
- Colección FlaxSpeaker Ablation Zoo (55 modelos): https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Colección FlaxSpeaker (modelos flagship): https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- GE2E — Generalized End-to-End Loss for Speaker Verification: https://arxiv.org/abs/1710.10467
- Dr-Vectors — Decision Residual Networks and an Improved Loss for Speaker Recognition: https://arxiv.org/abs/2104.01989
- ATP — Attentive Temporal Pooling for Conformer-based Streaming Language Identification in Long-form Speech: https://arxiv.org/abs/2202.12163
- PFAS — Parameter-Free Attentive Scoring for Speaker Verification: https://arxiv.org/abs/2203.05642
