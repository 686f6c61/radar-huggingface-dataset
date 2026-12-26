# wq2012/ls_conformer_base_ge2e

## Resumen

`ls_conformer_base_ge2e` es un modelo de extracción de embeddings de hablante (feature-extraction) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker, una reimplementación desde cero en JAX/Flax de algoritmos de reconocimiento de locutor publicados en la literatura (GE2E, Dr-Vectors, ATP y PFAS). Convierte fragmentos de audio de 16 kHz en vectores de 256 dimensiones que permiten comparar si dos grabaciones pertenecen al mismo hablante mediante similitud coseno.

El modelo combina un backbone Conformer de tamaño "base" con un cabezal de pooling temporal atento (ATP) y un objetivo de entrenamiento GE2E softmax con centroides leave-one-out. Cuenta con 4.551.558 parámetros de inferencia (encoder más cabezal de scoring, excluyendo los pesos del clasificador usados solo en entrenamiento), lo que lo sitúa en la gama ligera: el repositorio completo ocupa aproximadamente 0,1 GB.

Es relevante ahora porque ofrece un punto de partida reproducible y de licencia Apache 2.0 en el ecosistema JAX para tareas de verificación e identificación de hablante, entrenado de forma autocontenida sobre LibriSpeech (232 hablantes, 5.788 enunciados). No obstante, el propio autor advierte de que se trata de un checkpoint de referencia convergido sobre un corpus pequeño (2.600 pasos, ~14,37 épocas) y no de una reproducción a gran escala de los resultados de los papers originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante base) con pooling temporal atento (ATP) y cabezal GE2E |
| Parametros totales | 4.551.556 (parámetros de inferencia: encoder + cabezal de scoring; excluye el clasificador solo de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (audio variable; entrenado con recortes de 90 a 180 frames) |
| Tipos de cuantizacion | No disponible (pesos shippeados sin cuantizar: safetensors y msgpack) |
| Idiomas soportados | No disponible (datos de entrenamiento en inglés: LibriSpeech) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y Flax Msgpack (`flax_model.msgpack`) |
| Dimension de embedding | 256 |
| Backbone | `conformer` (`base`) |
| Pooling temporal | `atp` (attentive temporal pooling) |
| Objetivo de entrenamiento | GE2E softmax (Wan et al. 2018, Eq. 6; centroides leave-one-out exactos) |
| Scorer de verificacion | Similitud coseno (`cosine`) |
| Frontend de audio | Mel natural-log de 80 dimensiones a 16.000 Hz + VAD por energía a nivel de frame + CMVN (`flaxspeaker.AudioFrontend`) |
| Libreria | flaxspeaker (>= 0.9.0) / JAX / Flax |
| Datasets de entrenamiento | LibriSpeech ASR (232 hablantes, 5.788 enunciados); CN-Celeb y VoxCeleb aparecen como datasets de evaluación |
| Metrica evaluada | EER, minDCF, ROC-AUC |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo usa un backbone Conformer de configuración base, una arquitectura que combina bloques de self-attention con convoluciones y módulos feed-forward, adecuada para modelar dependencias locales (forma de onda y fonética) y de largo alcance en secuencias de audio. Sobre las representaciones del encoder se aplica un pooling temporal atento (ATP, repurposed del paper de identificación de idioma arXiv:2202.12163), que agrega los frames en un único vector de 256 dimensiones de forma ponderada por atención. La verificación entre dos embeddings se realiza con similitud coseno. El objetivo de entrenamiento es GE2E softmax con centroides leave-one-out exactos, complementado en el diseño de la librería con cabezales Dr-Vector y PFAS.

El entrenamiento se realizó sobre LibriSpeech únicamente: 232 hablantes y 5.788 enunciados, con 2.600 pasos de gradiente, lotes de 32 utterances (8 hablantes x 4 utterances), calentamiento de 260 pasos y semilla 42, en una estación de trabajo con CPU. El margen de seguridad `S_safe = X + 2 épocas` llevó el total a aproximadamente 14,37 épocas. Se emplearon recortes variables de longitud `U(90, 180)` frames con máscara de validez exacta, y el `config.json` expedido refleja `variable_length_training: true`. En el transcurso del entrenamiento, el EER in-domain de LibriSpeech evolucionó de 19,77 % (1-utt) / 16,60 % (3-utt) en el paso 400 a 12,60 % (1-utt) / 8,80 % (3-utt) en el paso 2200 y a 12,13 % (1-utt) / 8,90 % (3-utt) en el paso 2600. La desviación estándar entre semillas 0-2 del EER agrupado a 1-utt es de 0,08 a 0,41 % absoluto, con un intervalo de confianza bootstrap del 95 % (8.000 ensayos) de ±0,8 %.

Cabe mencionar que esta cifra está muy lejos del estado del arte: sistemas ECAPA-TDNN entrenados sobre VoxCeleb2-dev alcanzan alrededor del 0,9 % de EER en VoxCeleb1-O, mientras que el checkpoint aquí descrito se ha entrenado sobre un corpus reducido de 232 hablantes (frente a los 5.994 hablantes y ~1,1 M utterances de VoxCeleb2-dev). Las innovaciones técnicas destacables son la reimplementación pura en JAX sin código propietario, la combinación de Conformer + ATP + GE2E, y el pipeline de evaluación con intervalos de confianza bootstrap y control de semillas.

## Capacidades

- Extracción de embeddings de hablante de 256 dimensiones para verificación (¿son la misma persona?) e identificación (¿quién habla?).
- Comparación de embeddings mediante similitud coseno (`cosine`).
- Procesamiento de audio a 16 kHz con frontend Mel natural-log de 80 dimensiones, VAD por energía a nivel de frame y CMVN integrados en `flaxspeaker.AudioFrontend`.
- Evaluación y entrenamiento en lotes de utterances con tamaño variable (recortes de 90 a 180 frames en entrenamiento).
- Soporte multi-utterance en scoring: el checkpoint viene evaluado en escenarios de 1-utt y 3-utt (enrolling con varias muestras mejora el EER).
- Soporte de inference vía `flaxspeaker` (pip `flaxspeaker >= 0.9.0`) sobre JAX/Flax.
- No es un modelo generativo: no genera texto, no hace tool calling ni razonamiento multi-paso, ni soporta visión o audio generativo.

## Casos de uso

- **Verificación biométrica de voz en aplicaciones de instalación local**: el modelo extrae un embedding de 256 dimensiones de una frase de enrolamiento y compara mediante coseno con la muestra de acceso. Su tamaño de ~4,5 M parámetros permite ejecutarlo en CPU o en GPUs de gama baja, adecuado para dispositivos o entornos con restricciones de cómputo.
- **Identificación de hablante en grabaciones de reuniones o entrevistas**: segmentando el audio y extrayendo un embedding por segmento, se pueden agrupar por hablante y asignar etiquetas contra un catálogo de embeddings enrolados. La ventana de audio no está limitada por un contexto fijo sino por el propio modelo Conformer y el pooling ATP.
- **Base de comparación en benchmarks de verificación**: dado que el autor publica métricas controladas (EER, minDCF, ROC-AUC, bootstrap CI, control de semillas) sobre LibriSpeech, VoxCeleb1-O subconjunto de 10 hablantes y CN-Celeb, este checkpoint sirve como línea base reproducible para contrastar variantes de arquitectura o frontend dentro del proyecto FlaxSpeaker.
- **Investigación en losses de speaker recognition**: el checkpoint es útil para estudiar el efecto de GE2E softmax frente a alternativas como Dr-Vector o PFAS, ya que la librería expone los cabezales y la configuración completa (`config.json`), permitiendo re-entrenamiento controlado sobre el mismo corpus.
- **Filtrado de calidad o diarización preliminar en pipelines de ASR**: embeddings de hablante permiten separar segmentos por voz y detectar cambios de locutor antes de pasar el audio a un modelo de reconocimiento de voz, mejorando la coherencia de las transcripciones multi-hablante.
- **Pruebas de concepto de autenticación sin datos sensibles**: al ser un checkpoint entrenado con LibriSpeech (dominio público) y licencia Apache 2.0, se puede desplegar en demos y pruebas de concepto sin preocupaciones de licencia, siempre que se entienda que el rendimiento en dominios reales será limitado.
- **Evaluación de frameworks JAX/Flax**: el modelo es un caso de uso real para probar despliegue de modelos de audio no generativos en JAX, serialización en safetensors/msgpack y compatibilidad con el ecosistema Flax.

## Benchmarks y rendimiento

Las cifras publicadas por el autor proceden de `eval_results.json` y de la trayectoria descrita en la model card. La métrica principal es EER (%).

| Metrica | Step 400 | Step 2200 (rodilla) | Step 2600 (final) |
|---|---|---|---|
| LibriSpeech EER 1-utt | 19,77 % | 12,60 % | 12,13 % |
| LibriSpeech EER 3-utt | 16,60 % | 8,80 % | 8,90 % |
| Universal Pooled EER 1-utt (final) | no disponible | no disponible | 20,32 % |
| Universal Pooled EER 3-utt (final) | no disponible | no disponible | 16,73 % |

El autor reporta además una desviación estándar entre semillas 0-2 de 0,08 a 0,41 % absoluto en el EER agrupado a 1-utt, y un intervalo de confianza bootstrap del 95 % de ±0,8 % con 8.000 ensayos. Se menciona evaluación sobre VoxCeleb1-O (subconjunto de 10 hablantes) y CN-Celeb como datasets adicionales, pero no se dan cifras detalladas en la información disponible. No se han publicado resultados de benchmarks adicionales (minDCF, ROC-AUC) en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible en la información proporcionada. Con 4,5 M parámetros de inferencia, el uso de memoria es muy reducido; en FP32 los pesos ocupan aproximadamente 18 MB, y en safetensors/msgpack el repo completo ocupa 0,1 GB (incluyendo pesos de entrenamiento y ficheros auxiliares).
- **GPU recomendadas**: el modelo se entrenó en CPU, lo que indica que la inferencia es viable sin GPU dedicada. No se recomienda ninguna GPU concreta en la información disponible.
- **Cabe en consumer GPU**: sí, con toda probabilidad dado el tamaño, aunque no hay datos explícitos que enumeren modelos compatibles.
- **Opciones de despliegue**: la librería oficial `flaxspeaker` (>= 0.9.0, instalable vía `pip install -U flaxspeaker`) sobre JAX/Flax. No se mencionan soportes para vLLM, llama.cpp, Ollama, TGI u otros servidores de inferencia.
- **Latencia y throughput estimados**: no disponibles. El entrenamiento se realizó en una estación de trabajo con CPU con 2.600 pasos y lotes de 32 utterances, sin cifras de velocidad de inferencia publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | EER relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ls_conformer_base_ge2e` (este modelo) | 4.551.556 (inferencia) | No disponible | LibriSpeech 12,13 % (1-utt) / 8,90 % (3-utt); Universal Pooled 20,32 % / 16,73 % | Apache 2.0 | Hugging Face + PyPI (`flaxspeaker`) |
| ECAPA-TDNN (Desplanques et al., 2020) | ~6,2 M (ECAPA-TDNN 80x192 por arquitectura; el dato exacto no está en la información) | No disponible | ~0,9 % en VoxCeleb1-O completo | Depende de la implementación y checkpoint (no disponible) | Múltiples implementaciones comunitarias (SpeechBrain, etc.) |
| EfficientTDNN (Wang et al., 2022) | <1 M | No disponible | ~2 % en VoxCeleb1-O | No disponible | Repositorios públicos de la publicación |
| Dr-Vectors (Wan et al., 2021) | No disponible | No disponible | No disponible en la información | No disponible | Paper arXiv:2104.01989 |

La comparativa directa con ECAPA-TDNN es notablemente desfavorable respecto al EER en VoxCeleb1-O, pero también desigual en condiciones: ECAPA-TDNN y EfficientTDNN se entrenan sobre VoxCeleb2-dev (5.994 hablantes, ~1,1 M utterances), mientras que este checkpoint usa LibriSpeech (232 hablantes, 5.788 utterances). El valor del modelo es su reproducibilidad, licencia Apache 2.0 y su integración en el ecosistema JAX/Flax, no la competitividad en benchmarks electrónicos.

## Limitaciones y advertencias

- **Reproducción a pequeña escala**: este checkpoint es un resultado convergido sobre un corpus pequeño (232 hablantes, ~14,37 épocas), no una reproducción a escala de los papers originales (los experimentos de estos se realizaron en infraestructura y datos internos de Google).
- **EER absolutos elevados**: el EER in-domain (12,13 % 1-utt / 8,90 % 3-utt) está muy por encima de sistemas entrenados sobre miles de hablantes (ECAPA-TDNN ~0,9 % en VoxCeleb1-O). No debe usarse como estado del arte en verificación de hablante.
- **Dominio limitado**: entrenado solo con LibriSpeech (inglés, lectura), no se ha demostrado generalización a otros idiomas, ruidos, microfonía o acentos; CN-Celeb y VoxCeleb aparecen solo como evaluación, sin datos publicados en la card.
- **Sesgos**: no se documentan análisis de sesgos demográficos (edad, género, acento) en la información disponible; un entrenamiento con 232 hablantes de lectura en inglés probablemente conlleva sesgos notables en dominios reales.
- **Riesgo de alucinación**: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos/negativos en verificación, especialmente con segmentos cortos o ruidosos (Universal Pooled 1-utt EER ~20,32 %).
- **Restricciones de licencia**: la licencia es Apache 2.0, lo que permite uso comercial; sin embargo, el aviso del autor indica explícitamente que "no es un producto oficialmente soportado de Google" y que la implementación se ha hecho desde los papers sin código ni datos propietarios.
- **Librería no estándar**: requiere `flaxspeaker` (>= 0.9.0) y no un `AutoFeatureExtractor` de Hugging Face, lo que implica una integración manual con los pipelines estándar.
- **Rendimiento dependiente de semilla**: el autor reporta desviación estándar entre semillas 0,08-0,41 % absoluto, y CI bootstrap ±0,8 %; comparaciones de diferencias inferiores a ese margen no son fiables.
- **Recortes variables de entrenamiento**: el checkpoint se entrenó con `U(90, 180)` frames; recortes fuera de ese rango pueden degradar el rendimiento.

## Enlaces

- [Modelo en Hugging Face: wq2012/ls_conformer_base_ge2e](https://huggingface.co/wq2012/ls_conformer_base_ge2e)
- [Colección FlaxSpeaker en Hugging Face](https://huggingface.co/collections/wq2012/flaxspeaker)
- [Repositorio GitHub: wq2012/FlaxSpeaker](https://github.com/wq2012/FlaxSpeaker)
- [Paquete PyPI: flaxspeaker](https://pypi.org/project/flaxspeaker/)
- [Paper GE2E: Generalized End-to-End Loss for Speaker Verification (arXiv:1710.10467)](https://arxiv.org/abs/1710.10467)
- [Paper Dr-Vectors: Decision Residual Networks and an Improved Loss for Speaker Recognition (arXiv:2104.01989)](https://arxiv.org/abs/2104.01989)
- [Paper ATP: Attentive Temporal Pooling for Conformer-based Streaming Language Identification (arXiv:2202.12163)](https://arxiv.org/abs/2202.12163)
- [Paper PFAS: Parameter-Free Attentive Scoring for Speaker Verification (arXiv:2203.05642)](https://arxiv.org/abs/2203.05642)
