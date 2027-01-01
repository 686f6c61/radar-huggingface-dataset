# wq2012/ls_conformer_small_arcface

## Resumen
`ls_conformer_small_arcface` es un modelo de extraccion de embeddings de hablante desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker, una reimplementacion desde cero en JAX/Flax de algoritmos de reconocimiento de hablante publicados en la literatura (GE2E, Dr-Vectors, ATP y PFAS).
Se trata de un checkpoint de ablacion de la "Tier 1 Controlled Zoo", entrenado sobre un subconjunto reducido de LibriSpeech (232 hablantes, 5.788 enunciados) para generar tablas comparativas controladas dentro del benchmark FlaxSpeaker, no como modelo de produccion.

El modelo combina un backbone Conformer de tamano pequeno con pooling temporal atentivo (ATP) y una funcion de perdida ArcFace, produciendo embeddings de 192 dimensiones que se comparan mediante similitud coseno.
Su relevancia actual es metodologica: sirve como referencia reproducible (seed 42, presupuesto de entrenamiento documentado, fingerprints de paso 0) para comparar variantes arquitectonicas y funciones de perdida dentro del ecosistema JAX/Flax, con licencia Apache 2.0 y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (`small`) con pooling temporal atentivo (ATP) y cabeza de clasificacion ArcFace |
| Parametros totales | 2.029.892 (encoder + cabeza de scoring, sin pesos de clasificador solo de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (audio por ventanas; entrenamiento con recortes variables de 90 a 180 frames) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Flax) |

## Arquitectura y entrenamiento
El backbone es un Conformer de configuracion `small` orientado a extraccion de features de audio. Sobre las representaciones del encoder se aplica pooling temporal atentivo (ATP, tomado de un paper de identificacion de idioma) para obtener un embedding de hablante de 192 dimensiones. El entrenamiento usa la perdida ArcFace con un calentamiento lineal del margen angular durante los primeros 300 pasos, y la verificacion en inferencia se realiza por similitud coseno. El frontend de audio no es un `AutoFeatureExtractor` de Hugging Face, sino `flaxspeaker.AudioFrontend`: Mel de 80 dimensiones en escala logaritmica natural a 16 kHz, VAD por energia a nivel de frame y CMVN.

El entrenamiento se llevo a cabo durante 2.400 pasos de gradiente con mini-batches de 64 enunciados (8 hablantes x 4 enunciados), lo que equivale a unas 26,54 epocas sobre 5.788 enunciados de 232 hablantes de LibriSpeech, en una estacion de trabajo con CPU y con semilla 42. Los recortes de audio fueron variables entre 90 y 180 frames con mascara de validez exacta. El EER en dominio (LibriSpeech) evoluciono de 24,47 % (1 enunciado) / 20,20 % (3 enunciados) en el paso 400 a 8,13 % / 4,20 % en el paso 2.400; con pooling universal los valores finales fueron 16,23 % y 12,40 %. La desviacion estandar entre semillas 0-2 del EER 1-utt agrupado es de 0,08-0,41 % absoluto, y el intervalo de confianza bootstrap al 95 % (8.000 ensayos) tiene una semianchura de ~0,8 %.

## Capacidades
- Extraccion de embeddings de hablante de 192 dimensiones para tareas de verificacion e identificacion.
- Verificacion de hablante mediante similitud coseno entre embeddings.
- Identificacion de hablante (clasificacion 1:N) usando los embeddings como representacion.
- Procesamiento de audio a 16 kHz con frontend Mel de 80 dimensiones, VAD por energia y CMVN integrados.
- Evaluacion con metricas EER, minDCF y ROC-AUC (declaradas en la model card).
- No soporta generacion de texto, tool calling, agentes ni capacidades multimodales.

## Casos de uso
- Comparativas controladas de investigacion: el checkpoint esta disenado para tablas de ablacion dentro del benchmark FlaxSpeaker, permitiendo comparar variantes de backbone, pooling y perdida bajo el mismo presupuesto de entrenamiento.
- Validacion de reproducibilidad en JAX/Flax: los fingerprints de paso 0 y los resultados archivados permiten verificar que una ejecucion reproduce el entrenamiento original.
- Desarrollo y depuracion de pipelines de reconocimiento de hablante: al ser un modelo pequeno (~2 M de parametros) y con licencia Apache 2.0, sirve para probar extraccion de embeddings, VAD y CMVN en entornos de CPU.
- Prototipado academico de verificacion de hablante: util para estudiantes e investigadores que quieran experimentar con ArcFace y ATP sin necesidad de GPU.
- Tests de integracion de la libreria `flaxspeaker`: el checkpoint y su `eval_results.json` sirven como caso de regresion para cambios en el codigo.
- Evaluacion comparativa frente a modelos de referencia: su EER documentado en LibriSpeech permite situar rapidamente nuevas propuestas en la misma escala.

## Benchmarks y rendimiento

| Metrica | Paso 400 | Paso 2000 | Paso 2400 (final) |
|---|---|---|---|
| EER LibriSpeech 1-utt | 24,47 % | 8,33 % | 8,13 % |
| EER LibriSpeech 3-utt | 20,20 % | 4,40 % | 4,20 % |
| EER Universal Pooled 1-utt | No disponible | No disponible | 16,23 % |
| EER Universal Pooled 3-utt | No disponible | No disponible | 12,40 % |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otras tareas de texto. La model card cita como orientacion valores de literatura: ECAPA-TDNN entrenado en VoxCeleb2-dev alcanza ~0,9 % EER en VoxCeleb1-O y sistemas de menos de 1 M de parametros ~2 % (EfficientTDNN, 2022); esos datos no corresponden a este checkpoint.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con 2.029.892 parametros en fp32 el peso ocupa ~8 MB, por lo que cabe ampliamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el entrenamiento se realizo en CPU, lo que sugiere que la inferencia es viable en CPU y en GPUs modestas (por ejemplo, GTX 1060 o superiores).
- Cabe en consumer GPU: si, practicamente en cualquier GPU actual.
- Opciones de despliegue: la libreria `flaxspeaker` (PyPI) con JAX/Flax; no se mencionan exportaciones a GGUF, ONNX, vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | EER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ls_conformer_small_arcface` | 2.029.892 | Ventanas de 90-180 frames en entrenamiento | 8,13 % (LibriSpeech 1-utt) | Apache 2.0 | Hugging Face, PyPI (`flaxspeaker`) |
| ECAPA-TDNN (literatura) | No disponible | No disponible | ~0,9 % en VoxCeleb1-O | No disponible | Referencia en paper |
| EfficientTDNN (<1M) (literatura) | ~1 M | No disponible | ~2 % | No disponible | Referencia en paper |
| Otros modelos del FlaxSpeaker Ablation Zoo | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face (55 modelos) |

La comparativa directa con ECAPA-TDNN o EfficientTDNN debe interpretarse con cautela: este checkpoint fue entrenado sobre 232 hablantes de LibriSpeech, frente a los 5.994 hablantes y ~1,1 M de enunciados de VoxCeleb2-dev.

## Limitaciones y advertencias
- Checkpoint de ablacion: no es un modelo de produccion; la propia model card recomienda usar los 6 modelos full-data de la coleccion principal de FlaxSpeaker para uso real.
- Diversidad de hablantes muy limitada: 232 hablantes del corpus LibriSpeech, lo que acota el rendimiento absoluto en comparacion con sistemas industriales.
- Sesgos conocidos: no documentados explicitamente; el dominio de entrenamiento (ingles leido de LibriSpeech) puede inducir sesgo hacia ese tipo de habla.
- Riesgo de alucinacion: no aplica a un modelo de embeddings, aunque los EER pueden degradarse fuera de dominio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo se distribuye como "no oficialmente soportado por Google" y sin garantias.
- Caveat de reproducibilidad: el frontend de audio (`flaxspeaker.AudioFrontend`) no es un `AutoFeatureExtractor` estandar de Hugging Face, por lo que no se puede cargar directamente en pipelines convencionales.
- No hay datos publicados sobre cuantizacion, latencia ni despliegue en motores de inferencia tipicos (vLLM, TGI, llama.cpp).

## Enlaces
- Hugging Face: https://huggingface.co/wq2012/ls_conformer_small_arcface
- Coleccion FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion FlaxSpeaker principal: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
- Paper etiquetado en la model card: https://arxiv.org/abs/2612.45261
