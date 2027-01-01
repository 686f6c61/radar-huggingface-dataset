# wq2012/univ_conformer_small_pfas

## Resumen

`univ_conformer_small_pfas` es un modelo de extracción de embeddings de hablante (speaker embeddings) para tareas de verificación e identificación de locutor, desarrollado por el usuario `wq2012` dentro del proyecto FlaxSpeaker. Se trata de una implementación en JAX/Flax, escrita desde cero a partir de papers publicados, de un backbone Conformer de tamaño "small" con pooling temporal PFAS (Parameter-Free Attentive Scoring) y una cabeza de scoring PFAS-SN propietaria de la librería. El modelo produce representaciones de 640 dimensiones a partir de audio de 16 kHz.

Su relevancia radica en que forma parte del FlaxSpeaker Ablation Zoo (55 checkpoints), un conjunto de modelos entrenados con presupuestos controlados para experimentos de ablación reproducibles. No es un modelo de producción: se entrenó a convergencia en un subconjunto reducido de 9.447 utterances y 381 hablantes (LibriSpeech, CN-Celeb2 y VoxCeleb1), con 4.600 pasos y 32 utterances por lote (~15,58 épocas), sobre una estación de trabajo con CPU y semilla 42. Su tamaño es muy reducido (2.162.187 parámetros de inferencia), con un repositorio de 0,1 GB.

El modelo resuelve la generación de embeddings de locutor comparables mediante similitud coseno o scoring PFAS, útil para investigación en verificación de hablante y para validar implementaciones de las técnicas de GE2E, Dr-Vectors, ATP y PFAS en un entorno open source con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante `small`) con pooling temporal PFAS y cabeza de scoring PFAS-SN |
| Parametros totales | 2.162.187 (encoder + cabeza de scoring; excluye pesos del clasificador solo de entrenamiento) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (entrada de audio a 16 kHz; ventanas de 90 a 180 frames en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; la model card no documenta cuantizaciones) |
| Idiomas soportados | no disponible (la metadata no declara idiomas; el entrenamiento usa LibriSpeech, CN-Celeb2 y VoxCeleb1) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (JAX/Flax) |
| Dimension de salida (embedding) | 640 |
| Funcion de perdida | Blended Extended-Set Softmax (0.50 row-softmax + 0.50 extended-set con desplazamiento -log N) |
| Entrada de audio | Mel natural-log de 80 dimensiones a 16.000 Hz, VAD por energia por frame y CMVN |
| Datasets de entrenamiento | LibriSpeech, CN-Celeb2, VoxCeleb1 (381 hablantes, 9.447 utterances) |
| Pasos de entrenamiento | 4.600 pasos x 32 utterances (~15,58 epocas), semilla 42 |
| Libreria | flaxspeaker (PyPI) |
| Pipeline | feature-extraction |
| Descargas / likes | 66 / 0 |

## Arquitectura y entrenamiento

El modelo emplea un backbone Conformer de tamaño "small" con pooling temporal PFAS (Parameter-Free Attentive Scoring), una variante de atención propuesta en el paper arXiv:2203.05642. Sobre esa representación se añade una cabeza de scoring PFAS-SN, extensión de FlaxSpeaker que combina `shared_nonlinear` (atención por frame) con un ancla global ATP, con 4 claves de 32 + 128 dimensiones, y que sigue las ecuaciones de scoring 5-7 del paper de PFAS.

El objetivo de entrenamiento es un Blend Extended-Set Softmax: 0,50 de row-softmax más 0,50 de extended-set con un desplazamiento de logit de -log N, que no coincide exactamente con la ecuación 2 del paper original, según indica la model card. El frontend de audio procesa Mel natural-log de 80 dimensiones a 16 kHz con VAD por energía a nivel de frame y CMVN. El entrenamiento se realizó en CPU con semilla 42, 4.600 pasos (con warmup de 460 pasos y margen de seguridad de +2 épocas sobre `S_safe`), lotes de 32 utterances (8 hablantes x 4 utterances) y recortes variables de `U(90, 180)` frames con máscara de validez exacta.

El modelo convergió en un plateau de pequeño corpus: el EER "Universal Pooled" pasó de 25,40 % (1-utt) / 22,33 % (3-utt) en el paso 400 a 17,85 % / 14,87 % en el paso 4.000 (knee) y a 17,60 % / 14,70 % en el paso 4.600. Los resultados absolutos están limitados por la diversidad de hablantes del corpus (381 hablantes, ≤25 utterances por hablante), y la model card advierte explícitamente que no pretenden ser un estado del arte comparable a sistemas entrenados con miles de hablantes (por ejemplo, ECAPA-TDNN alcanza ~0,9 % EER en VoxCeleb1-O completo).

## Capacidades

- Extracción de embeddings de hablante de 640 dimensiones a partir de audio a 16 kHz (`feature-extraction`).
- Verificación de locutor (1:1) mediante similitud coseno o scoring PFAS-SN.
- Identificación de locutor (1:N) usando los embeddings como características.
- Scoring de verificación con la cabeza PFAS-SN (atención por frame compartida y ancla global ATP).
- Procesamiento de audio multi-dominio (inglés, chino y condiciones de VoxCeleb1) gracias a los datasets de entrenamiento.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües de texto: no disponible (el modelo solo opera sobre audio).
- Capacidad especial: checkpoint de ablación con tamaño muy reducido (2,16 M de parámetros) pensado para comparaciones relativas controladas.

## Casos de uso

- Verificación de locutor en investigación: el modelo genera un embedding de 640 dimensiones por utterance y permite comparar pares de audio con similitud coseno; al estar entrenado con un corpus pequeño y controlado, es idóneo para reproducir experimentos y validar pipelines de evaluación con el mismo conjunto de 381 hablantes.
- Identificación de locutor 1:N en prototipos: los embeddings pueden almacenarse en una base vectorial y consultarse por vecino más cercano para identificar al hablante en un conjunto reducido de locutores conocidos.
- Ablación de técnicas de pooling y scoring: al estar etiquetado como checkpoint de ablación junto a 54 modelos del mismo zoo, permite medir el efecto del pooling PFAS y de la cabeza PFAS-SN frente a otras variantes del mismo backbone.
- Validación de implementaciones JAX/Flax: sirve como referencia para comprobar la corrección de reimplementaciones de GE2E, Dr-Vectors, ATP y PFAS en el ecosistema JAX frente a los resultados documentados en `eval_results.json`.
- Evaluación de seguridad y privacidad de modelos de reconocimiento de voz: su tamaño reducido (0,1 GB) y su licencia Apache 2.0 permiten inspeccionar y auditar los pesos en entornos de investigación.
- Pruebas de procedencia de datos de entrenamiento (provenance): la model card documenta el número exacto de hablantes, utterances y pasos, y publica huellas de la pérdida en el paso 0, lo que permite usar el modelo en estudios de reproducibilidad con semillas y recortes verificables.
- Prototipado de pipelines de extracción de características de audio: el checkpoint cabe en entornos limitados y permite integrar la extracción de embeddings en scripts de investigación sin recursos de GPU.

## Benchmarks y rendimiento

La model card reporta métricas internas de EER (tasa de error igual) para el conjunto controlado de validación de 381 hablantes, con progresión a lo largo del entrenamiento:

| Paso | EER pooled 1-utt | EER pooled 3-utt |
|---|---|---|
| 400 | 25,40 % | 22,33 % |
| 4.000 (knee) | 17,85 % | 14,87 % |
| 4.600 (final) | 17,60 % | 14,70 % |

Datos adicionales de reproducibilidad: la desviación estándar entre semillas 0-2 del EER pooled 1-utt es de 0,08-0,41 % absoluto en el presupuesto `S_safe` convergido; el intervalo de confianza bootstrap al 95 % con 8.000 ensayos tiene una semianchura de ~0,8 %. La metadata del modelo declara las métricas `eer`, `min_dcf` y `roc_auc`, pero no se publican valores concretos de `min_dcf` ni de `roc_auc` en la información disponible.

Referencias externas citadas en la model card (no medidas por este checkpoint): ECAPA-TDNN entrenado en VoxCeleb2-dev alcanza ~0,9 % EER en VoxCeleb1-O completo (Desplanques et al., 2020), y sistemas de menos de 1 M de parámetros logran ~2 % (Wang et al., EfficientTDNN, 2022).

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 2.162.187 parámetros y un repositorio de 0,1 GB, el modelo cabe ampliamente en cualquier GPU de consumo; incluso es viable ejecutarlo en CPU, como se hizo durante el entrenamiento.
- GPU recomendadas: no se documentan requisitos específicos; por tamaño, cualquier GPU (RTX 3060, RTX 4090, A100, H100) es sobrada para inferencia.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer actual y en CPU.
- Opciones de despliegue: `flaxspeaker` (librería oficial, PyPI), JAX/Flax en Python; no se documentan exportaciones a GGUF, ONNX, vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible (no se publican datos de latencia ni de throughput).

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Contexto de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `univ_conformer_small_pfas` | Conformer small + PFAS | 2.162.187 | no disponible (audio 16 kHz) | 381 hablantes, 9.447 utterances | Apache 2.0 | Hugging Face / FlaxSpeaker |
| ECAPA-TDNN (referencia, Desplanques et al., 2020) | TDNN + SE + attentive stat pooling | no disponible | audio 16 kHz | VoxCeleb2-dev (5.994 hablantes, ~1,1 M utterances) | no disponible en esta ficha | paper |
| EfficientTDNN (<1 M parámetros, Wang et al., 2022) | TDNN eficiente | <1 M | audio 16 kHz | no disponible | no disponible en esta ficha | paper |
| Otros checkpoints del FlaxSpeaker Ablation Zoo | Conformer/otros backbones | variable | no disponible | mismo corpus controlado | Apache 2.0 | Hugging Face (colección de 55 modelos) |

La diferencia clave respecto a los sistemas de referencia es el corpus de entrenamiento: este checkpoint usa 381 hablantes frente a los 5.994 de VoxCeleb2-dev, lo que explica los EER de dos dígitos frente a cifras sub-1 %. La comparativa no dispone de resultados de benchmarks de `min_dcf` ni `roc_auc` para los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint es un experimento de ablación con presupuesto reducido (4.600 pasos, ~15,58 épocas), no un modelo de producción; la model card remite a los 6 modelos "flagship" de la colección principal para uso productivo.
- Los EER absolutos (17,60 % 1-utt, 14,70 % 3-utt) están limitados por la diversidad de hablantes del corpus (381 hablantes, ≤25 utterances/hablante) y no son comparables con sistemas entrenados con miles de hablantes.
- La pérdida de entrenamiento (Blended Extended-Set Softmax con 0,50/0,50 y desplazamiento -log N) no es la ecuación 2 del paper original; los resultados del paper no se reproducen con este modelo.
- No es un producto oficialmente soportado por Google; la model card incluye un disclaimer explícito al respecto.
- Riesgo de alucinación y sesgos: la model card no documenta sesgos demográficos, de género, edad o acento, pero el corpus de entrenamiento (LibriSpeech y datos multilingües) puede introducir sesgos en la verificación de locutores fuera de su dominio.
- Idiomas: la metadata no declara idiomas soportados; aunque el entrenamiento usa LibriSpeech (inglés), CN-Celeb2 (chino) y VoxCeleb1, la generalización a otras lenguas no está documentada.
- Comercial: la licencia Apache 2.0 permite uso comercial, pero el modelo está pensado para comparaciones relativas y no se recomienda su despliegue en producción sin validación en el dominio objetivo.
- La longitud de contexto (duración máxima de audio aceptable) no se documenta más allá de las ventanas de 90 a 180 frames usadas en entrenamiento.
- La documentación del checkpoint menciona solo la semilla 42 y la desviación entre semillas 0-2; el comportamiento fuera de esas condiciones no está garantizado.
- Las etiquetas del modelo, los enlaces de la colección del zoo y la librería `flaxspeaker` pueden cambiar de versión; las métricas documentadas corresponden a la evaluación con el código actual, cuya huella de paso 0 coincidió con la archivada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_conformer_small_pfas
- Colección FlaxSpeaker Ablation Zoo (55 modelos): https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Colección principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub de FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E (arXiv:1710.10467): https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors (arXiv:2104.01989): https://arxiv.org/abs/2104.01989
- Paper ATP (arXiv:2202.12163): https://arxiv.org/abs/2202.12163
- Paper PFAS (arXiv:2203.05642): https://arxiv.org/abs/2203.05642
- Paper de referencia citado en la metadata (arXiv:2612.45261): https://arxiv.org/abs/2612.45261
- Datasets citados (LibriSpeech ASR, CN-Celeb, VoxCeleb): disponibles en la metadata del Hub; no se incluyen enlaces específicos en la información proporcionada.
