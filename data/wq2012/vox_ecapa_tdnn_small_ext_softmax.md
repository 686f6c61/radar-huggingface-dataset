# wq2012/vox_ecapa_tdnn_small_ext_softmax

## Resumen
`vox_ecapa_tdnn_small_ext_softmax` es un modelo de extracción de embeddings de locutor (speaker embeddings) de tipo ECAPA-TDNN en su variante small, desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker. Está implementado en JAX/Flax y se distribuye en formato safetensors mediante la librería flaxspeaker, con 1.690.176 parámetros totales y una representación de salida de 192 dimensiones. Resuelve el problema de verificación e identificación de hablantes (speaker verification y speaker recognition) mediante similitud coseno entre embeddings.

El punto clave que debe tenerse en cuenta antes de usarlo es que se trata de un checkpoint de ablación de tier 1, entrenado sobre un subconjunto pequeño y controlado de VoxCeleb1 (30 locutores, 750 utterances, 1.000 pasos de gradiente, ~42,67 épocas) para alimentar tablas comparativas de ablate dentro del zoo de experimentos del proyecto. No es una reproducción a gran escala de los papers de referencia (GE2E, Dr-Vectors, ATP, PFAS) ni un modelo listo para producción; el propio autor recomienda los six full-data flagships de la colección principal para producción.

Su relevancia actual es la de servir como referencia reproducible y ligera (menos de 1,7 millones de parámetros, entrenable en CPU) para comparativas controladas de arquitecturas y funciones de pérdida en reconocimiento de locutor, con licencia Apache 2.0.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (variante small), pooling temporal ASP (Attentive Statistics Pooling) |
| Parametros totales | 1.690.176 (metadatos Hugging Face); 1.684.418 parámetros de inferencia (encoder + cabeza de scoring, excluye pesos clasificadores de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en el sentido de ventana de texto; la entrada es audio de 16 kHz con recortes variables de U(90, 180) frames durante entrenamiento |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de voz independiente del idioma; entrenado solo con VoxCeleb1) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo en JAX/Flax, librería flaxspeaker) |

## Arquitectura y entrenamiento
El modelo es una ECAPA-TDNN de tamaño small con pooling temporal ASP y una dimensión de embedding de 192. La parte frontal de audio es un `flaxspeaker.AudioFrontend` con 80 dimensiones Mel en escala logarítmica natural a 16 kHz, VAD a nivel de frame basado en energía y CMVN; no es un `AutoFeatureExtractor` de Hugging Face. La función de pérdida es un Blended Extended-Set Softmax, variante de FlaxSpeaker que combina un 0,50 de row-softmax con un 0,50 de extended-set con un desplazamiento de logits de -log N (no es la Eq. 2 del paper original). El scoring de verificación se realiza por similitud coseno.

El entrenamiento se realizó durante 1.000 pasos de gradiente (warmup de 100 pasos, margen de seguridad `S_safe = X + 2 epochs`), con mini-batches de 32 utterances (8 locutores x 4 utterances), lo que equivale a ~42,67 épocas sobre las 750 utterances y 30 locutores del subconjunto de VoxCeleb1 test partition, con semilla 42, en una estación de trabajo CPU. La evolución de EER in-domain en VoxCeleb1 fue: paso 400 -> 23,10 % (1-utt) / 18,80 % (3-utt); paso 900 (rodilla) -> 22,30 % / 17,20 %; paso 1000 (final) -> 22,40 % / 16,80 %; con pooling universal final de 25,10 % (1-utt) / 21,73 % (3-utt). Los recortes de entrenamiento fueron variables U(90, 180) frames con máscara de validez exacta, coherentes con el `config.json` liberado. La desviación típica entre semillas 0-2 de EER pooled 1-utt es de 0,08-0,41 % absoluto, y el intervalo de confianza bootstrap del 95 % (8.000 ensayos) tiene una semianchura ~0,8 %. El autor advierte explícitamente que la diversidad de locutores limita el EER absoluto frente a sistemas entrenados sobre miles de hablantes (referencias: ~0,9 % EER en VoxCeleb1-O con ECAPA-TDNN sobre VoxCeleb2-dev; ~2 % con sistemas sub-1M parámetros).

## Capacidades
- Extracción de embeddings de locutor de 192 dimensiones a partir de audio a 16 kHz.
- Verificación de locutor (1:1) mediante similitud coseno entre embeddings.
- Identificación/reconocimiento de locutor (1:N) a partir de los embeddings generados.
- Scoring mediante cosine similarity, con métricas declaradas EER, minDCF y ROC-AUC.
- Procesamiento de audio con recortes de longitud variable (rango de entrenamiento U(90, 180) frames).
- Capacidad multilingüe: no disponible / no documentada (el modelo de voz no depende del idioma, pero el entrenamiento solo usa VoxCeleb1).
- No soporta tool calling, agentes, visión, texto generativo ni razonamiento; es estrictamente un extractor de características (`feature-extraction`).

## Casos de uso
- Verificación biométrica 1:1 en entornos de acceso controlado: comparar el embedding de una muestra de voz frente a la plantilla registrada del usuario con similitud coseno, adecuado por su tamaño mínimo (1,7M parámetros) y baja huella de cómputo.
- Identificación de locutor en conjuntos cerrados pequeños: extraer embeddings de utterances y asignar la identidad más cercana en un conjunto de referencia; su entrenamiento en 30 locutores lo hace adecuado solo para dominios de pocos hablantes.
- Benchmarking reproducible de pérdidas y arquitecturas: servir como checkpoint de ablación tier 1 para comparar variantes de ECAPA-TDNN, pooling ASP y funciones de pérdida extended-set softmax dentro del FlaxSpeaker Ablation Zoo.
- Experimentación académica en CPU: al haberse entrenado en una estación de trabajo CPU, permite reproducir experimentos de extracción de embeddings sin GPU.
- Análisis de similitud entre grabaciones de una misma persona: agrupar o detectar duplicados de locutor en colecciones de audio pequeñas mediante distancia coseno entre embeddings.
- Prototipado de pipelines de diarización o segmentación preliminar: usar los embeddings como entrada a un clustering posterior (no es un sistema de diarización completo, sino un componente).
- Detección de instancias de un locutor en datasets propios pequeños: construir plantillas de referencia y aplicar umbrales de cosine similarity controlados experimentalmente.

## Benchmarks y rendimiento
Los únicos datos publicados en la información disponible corresponden a EER in-domain sobre el subconjunto de entrenamiento VoxCeleb1 (30 locutores). No hay tablas de benchmarks comparativos con otros modelos en la información proporcionada.

| Metrica | Paso 400 | Paso 900 | Paso 1000 (final) | Pooling universal final |
|---|---|---|---|---|
| EER VoxCeleb1 (1 utterance) | 23,10 % | 22,30 % | 22,40 % | 25,10 % |
| EER VoxCeleb1 (3 utterances) | 18,80 % | 17,20 % | 16,80 % | 21,73 % |

Notas: desviación típica entre semillas 0-2 de EER pooled 1-utt: 0,08-0,41 % absoluto; semianchura del CI bootstrap 95 % (8.000 ensayos): ~0,8 %. Huella de pérdida en paso 0 con semilla liberada: 2,0068 (coincide con U(90, 180) variable). El `eval_results.json` reproduce estas métricas. No se han publicado resultados comparativos adicionales en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible con exactitud; con 1,69 millones de parámetros, los pesos en fp32 ocupan del orden de unos 6-7 MB y en fp16 unos 3-4 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: innecesaria para inferencia a gran escala por tamaño; cabe en GPUs consumer (RTX 3060, RTX 4060, RTX 4090) y funciona en CPU, dado que el entrenamiento se realizó en CPU.
- Cabe en consumer GPU: sí, en cualquier GPU con soporte para JAX/Flax.
- Opciones de despliegue: librería `flaxspeaker` (JAX/Flax) como vía principal; el repo es safetensors, por lo que es transmisible con tooling de Hugging Face, aunque no se documentan exportaciones GGUF/Ollama ni integraciones vLLM/TGI. No es un `AutoFeatureExtractor` estándar, por lo que requiere el `AudioFrontend` de flaxspeaker.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No hay una comparativa directa dentro de los checkpoints documentados en la información disponible. Como referencia orientativa del propio model card:

| Modelo | Parametros | Entrenamiento | EER VoxCeleb1-O | Licencia |
|---|---|---|---|---|
| `vox_ecapa_tdnn_small_ext_softmax` | 1,69M | VoxCeleb1 (30 locutores, 750 utterances) | ~22,4 % (subconjunto in-domain) | Apache 2.0 |
| ECAPA-TDNN (Desplanques et al., 2020) | no disponible | VoxCeleb2-dev (5.994 locutores, ~1,1M utterances) | ~0,9 % | no disponible |
| EfficientTDNN sub-1M (Wang et al., 2022) | <1M | no disponible en la información | ~2 % | no disponible |

La diferencia de EER se explica por la diversidad de locutores del entrenamiento, no por una superioridad del checkpoint frente a los sistemas de referencia.

## Limitaciones y advertencias
- Es un checkpoint de ablación de tier 1, entrenado con solo 30 locutores y 750 utterances (VoxCeleb1 test partition); no es adecuado para uso en producción. El autor recomienda los six full-data flagships de la colección principal.
- EER absoluto alto (22,40 % 1-utt / 16,80 % 3-utt in-domain), por encima de referencias (~0,9 % con ECAPA-TDNN sobre VoxCeleb2-dev y ~2 % con sistemas sub-1M), consecuencia directa del bajo número de hablantes.
- Riesgo de sesgo: la diversidad demográfica, acento, género y acústica del entrenamiento está limitada a 30 locutores de VoxCeleb1; el comportamiento fuera de dominio no está validado.
- Restricción de licencia: Apache 2.0 permite uso comercial, pero el autor remite a los checkpoints full-data para producción.
- No es un producto oficial de Google; la implementación es una reimplementación desde cero en JAX/Flax basada en papers publicados.
- Requiere el `AudioFrontend` específico de flaxspeaker (Mel 80-d a 16 kHz, VAD por energía y CMVN); no es compatible directamente con `AutoFeatureExtractor` de Hugging Face.
- El repo ocupa 0,0 GB y no se documentan más formatos (no disponible GGUF, ONNX, etc.).
- La métrica de EER in-domain está medida sobre el subconjunto de 30 locutores, no sobre la lista completa VoxCeleb1-O; no debe compararse directamente con cifras de sistemas entrenados sobre VoxCeleb2-dev.

## Enlaces
- Hugging Face: https://huggingface.co/wq2012/vox_ecapa_tdnn_small_ext_softmax
- Colección FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Colección principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
- Datasets referenciados: librispeech_asr, cnceleb, voxceleb (disponibles en Hugging Face)
- Citas adicionales mencionadas en el model card: Desplanques et al. (2020) ECAPA-TDNN; Wang et al. (2022) EfficientTDNN (enlace no disponible)
