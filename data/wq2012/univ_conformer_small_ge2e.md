# wq2012/univ_conformer_small_ge2e

## Resumen
`univ_conformer_small_ge2e` es un modelo de extracción de embeddings de hablante (speaker embeddings) desarrollado por el usuario `wq2012` dentro del proyecto FlaxSpeaker, una reimplementación en JAX/Flax de algoritmos clásicos de reconocimiento de hablante. Su propósito es generar representaciones vectoriales de 192 dimensiones a partir de fragmentos de audio de 16 kHz que permiten verificar o identificar la identidad de un hablante mediante similitud coseno. El checkpoint pertenece al "Ablation Zoo" del proyecto, la colección de 55 modelos entrenados sobre subconjuntos controlados para tablas de ablación de un artículo.

Arquitectura Conformer de tamaño "small" con pooling temporal atento (ATP) y objetivo de entrenamiento GE2E softmax con centroides leave-one-out exactos. El modelo ocupa apenas 2.029.894 parámetros de inferencia, lo que lo sitúa en la categoría de modelos ultraligeros orientados a entornos con restricciones de memoria o despliegue en CPU.

Es relevante ahora como referencia reproducible y abierta: el repositorio pesa 0,1 GB, incluye pesos en safetensors y se distribuye bajo licencia Apache 2.0. Debe considerarse, no obstante, un checkpoint de benchmark con corpus reducido (381 hablantes, 9.447 utterances), no un modelo listo para producción a gran escala.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante small) con pooling temporal atento (ATP) |
| Parametros totales | 2.029.894 (parámetros de inferencia: encoder + cabecera de scoring; excluye el clasificador de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada por recortes variables de 90-180 frames) |
| Tipos de cuantizacion | no disponible explícitamente; pesos en safetensors (cuantificación posterior no documentada) |
| Idiomas soportados | no disponible (modelo independiente del idioma; entrenado con datos multilingües de LibriSpeech, CN-Celeb2 y VoxCeleb1) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y Flax msgpack (`flax_model.msgpack`) |

## Arquitectura y entrenamiento
El backbone es un Conformer (bloques de atención más convolución, en la línea de Gulati et al.) en configuración "small", con un frontend de audio propio de FlaxSpeaker: Mel natural-log de 80 dimensiones a 16 kHz, VAD por energía a nivel de frame y normalización CMVN. La extracción del embedding se hace mediante ATP (Attentive Temporal Pooling, tomado de un artículo de identificación de idioma, arXiv:2202.12163), que produce una representación de 192 dimensiones. Durante el entrenamiento se aplica la pérdida GE2E softmax (Wan et al. 2018, Ecuación 6) con centroides leave-one-out exactos, siguiendo la formulación de Dr-Vectors (arXiv:2104.01989). La verificación se realiza con similitud coseno; los autores también citan PFAS (arXiv:2203.05642) como método de scoring.

El entrenamiento se llevó a cabo sobre un pool controlado de tres dominios: LibriSpeech, CN-Celeb2 y VoxCeleb1. En conjunto suman 381 hablantes y 9.447 utterances (máximo 25 utterances por hablante). Se realizaron 4.600 pasos de gradiente con mini-batches de 32 utterances (8 hablantes x 4 utterances), que equivalen a unas 15,58 épocas, con semilla 42, sobre una estación de trabajo con CPU. El calentamiento duró 460 pasos y se añadió un margen de seguridad de 2 épocas. El EER pooled descendió de 25,52 % (una utterance) a 17,54 % al final del entrenamiento, y de 22,37 % a 13,87 % para el caso de tres utterances. Los propios autores advierten que no es una reproducción a gran escala de los artículos originales.

## Capacidades
- Extracción de embeddings de hablante de 192 dimensiones a partir de audio de 16 kHz.
- Verificación de hablante (autenticación uno contra uno) mediante similitud coseno.
- Identificación de hablante (uno contra muchos) agrupando los embeddings en espacios vectoriales.
- Segmentación temporal mediante ATP, con capacidad de manejar recortes variables de 90 a 180 frames durante el entrenamiento.
- Procesamiento de audio multilingüe implícito (el modelo no depende del idioma; los datos de entrenamiento son multilingües).
- Salida compatible con pipelines de `feature-extraction` de Hugging Face.
- Ejecución posible en CPU por su reducido tamaño (2 M de parámetros).
- No incluye tool calling, agentes, visión ni generación de texto: es un modelo estrictamente de embeddings de audio.

## Casos de uso
- Autenticación biométrica en aplicaciones locales: integrar el extractor en un dispositivo embebido para comparar el embedding de la voz entrante con un vector registrado en local y decidir con un umbral de coseno. Cabe en memoria mínima por sus 2 M de parámetros.
- Verificación de hablante en call centers con recursos limitados: usar el modelo como filtro rápido en CPU para comprobar la identidad en llamadas entrantes antes de derivar a un modelo más grande.
- Diarización de reuniones grabadas: extraer embeddings por segmento y agruparlos por similitud para etiquetar quién habla en cada turno.
- Detección de fraude o suplantación en audio: comparar el embedding de una grabación sospechosa con la firma del cliente; el EER de un dígito bajo en el benchmark controlado lo hace adecuado para un filtro preliminar.
- Investigación y reproducción de ablaciones: el checkpoint está pensado para tablas comparativas dentro del FlaxSpeaker Ablation Zoo, útil para validar pipelines en JAX/Flax frente a implementaciones en PyTorch.
- Sistemas de control de acceso por voz para entornos domésticos o de oficina: la ventana variable y el VAD integrante permiten procesar segmentos cortos sin preprocesado adicional.
- Benchmarking interno en entornos sin GPU: al correr en CPU con JAX/Flax, sirve para validar métricas (EER, minDCF, ROC-AUC) antes de escalar a modelos completos.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| EER pooled 1-utterance (inicio, paso 400) | 25,52 % |
| EER pooled 3-utterances (inicio, paso 400) | 22,37 % |
| EER pooled 1-utterance (knee, paso 4000) | 17,91 % |
| EER pooled 3-utterances (knee, paso 4000) | 13,90 % |
| EER pooled 1-utterance (final, paso 4600) | 17,54 % |
| EER pooled 3-utterances (final, paso 4600) | 13,87 % |
| Desviación estándar entre semillas 0-2 (EER 1-utt) | 0,08-0,41 % absoluto |
| Intervalo de confianza bootstrap (95 %, 8.000 pruebas) | anchura ~0,8 % |

La model card cita, como referencia externa, unos ~0,9 % EER en VoxCeleb1-O para sistemas ECAPA-TDNN entrenados con VoxCeleb2-dev (Desplanques et al., 2020) y ~2 % para sistemas con menos de 1 M de parámetros (Wang et al., EfficientTDNN, 2022). Esas cifras no corresponden a este checkpoint, sino a orientación en el estado del arte. El propio autor indica que este modelo no está pensado como estado del arte, sino para comparaciones relativas dentro del benchmark de FlaxSpeaker.

## Requisitos de hardware
- VRAM estimada: despreciable en inferencia; los pesos de 2 M de parámetros ocupan unos pocos MB en fp32.
- GPU: no requiere GPU dedicada. En CPU es totalmente viable; soporta JAX/Flax en CPU y aceleración opcional en GPU (A100, H100, RTX, etc.).
- Consumer GPU: cabe holgadamente en cualquier GPU comercial, incluso integradas; también en Raspberry Pi y similares.
- Opciones de despliegue: JAX/Flax (librería oficial `flaxspeaker`), conversión a TFLite (etiqueta `tflite` en el repositorio), y carga directa de `model.safetensors`. No está soportado como `AutoModel` estándar de Hugging Face ni como `AutoFeatureExtractor`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ejecución | EER relevante (benchmark externo o propio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `univ_conformer_small_ge2e` | 2,03 M | 90-180 frames, CPU/GPU | 17,54 % (1-utt) / 13,87 % (3-utt) en corpus 381 hablantes | Apache 2.0 | HF + GitHub FlaxSpeaker |
| ECAPA-TDNN (Desplanques et al., 2020) | ~20 M (referencia externa) | Full-utterance, GPU típica | ~0,9 % en VoxCeleb1-O | variable (referencia) | Implementaciones PyTorch |
| EfficientTDNN (Wang et al., 2022) | <1 M | GPU/CPU | ~2 % (EER en VoxCeleb) | variable (referencia) | Implementaciones PyTorch |
| No disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con ECAPA-TDNN y EfficientTDNN procede de cifras citadas en la model card como referencia externa sobre benchmarks distintos (VoxCeleb) y no está medida sobre el mismo corpus que este checkpoint.

## Limitaciones y advertencias
- Entrenado con un corpus muy reducido: 381 hablantes y 9.447 utterances (máximo 25 por hablante). Los EER absolutos (~17,5 % en 1-utt) están muy lejos del estado del arte en VoxCeleb1-O y no son extrapolables a entornos reales.
- La model card advierte explícitamente de que es un checkpoint de ablación, no un modelo de producción; recomienda usar los "6 full-data flagships" de FlaxSpeaker para producción.
- No es un producto oficialmente soportado por Google; es una reimplementación independiente basada solo en artículos publicados.
- La cabecera de scoring es específica (GE2E softmax + coseno); el uso con métodos no documentados (por ejemplo, PLDA) puede requerir recalibración.
- El frontend de audio es propio (`flaxspeaker.AudioFrontend`): no es un `AutoFeatureExtractor` estándar de Hugging Face, por lo que el preprocesado debe replicarse exactamente (Mel natural-log de 80 dims a 16 kHz, VAD por energía, CMVN).
- Riesgo de sesgo hacia los idiomas y acentos presentes en LibriSpeech (inglés), CN-Celeb2 (chino) y VoxCeleb1 (inglés mayoritariamente); el rendimiento en otros idiomas no está documentado.
- Riesgo de degradación en audio ruidoso o en condiciones acústicas muy distintas a las del entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse la atribución y la nota de no soporte oficial.
- Las métricas EER tienen un intervalo de confianza bootstrap de ~0,8 % de anchura al 95 %: diferencias pequeñas entre modelos deben interpretarse con cautela.

## Enlaces
- Hugging Face: https://huggingface.co/wq2012/univ_conformer_small_ge2e
- Colección FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Colección principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- GitHub FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
- Paper adicional citado en tags: https://arxiv.org/abs/2612.45261
