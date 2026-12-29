# wq2012/ls_conformer_small_sphereface

## Resumen

`ls_conformer_small_sphereface` es un modelo de extracción de embeddings de hablante (speaker embeddings) implementado en JAX/Flax y publicado por el usuario wq2012 dentro del proyecto FlaxSpeaker. Se trata de un checkpoint de ablación de la "Tier 1 Controlled Zoo" del proyecto: un modelo pequeño (2.029.892 parámetros de inferencia) con backbone Conformer de tamaño `small`, pooling temporal ATP, objetivo de entrenamiento SphereFace y verificación por similitud coseno. Su salida es un vector de 192 dimensiones que representa la identidad vocal de un fragmento de audio.

El modelo resuelve el problema de verificación e identificación de hablante (speaker verification / recognition): dado un par de audios, determinar si pertenecen a la misma persona, o bien comparar un embedding contra una base de enrollments. Es relevante porque FlaxSpeaker es una reimplementación desde cero, en JAX/Flax y solo a partir de papers publicados (GE2E, Dr-Vectors, ATP, PFAS), que permite reproducir y comparar ablaciones de forma controlada sin código propietario.

Conviene remarcar que no es un modelo de producción: se entrenó en CPU sobre un subconjunto controlado de LibriSpeech (232 hablantes, 5.788 utterances), durante 2.400 pasos (~26,54 épocas), y sus tasas de error (EER del 8,40 % con 1 utterance y 4,10 % con 3 utterances en dominio) están acotadas por la diversidad de hablantes del corpus, muy inferior a la de benchmarks industriales como VoxCeleb2-dev (5.994 hablantes, ~1,1 M de utterances).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (`small`) con pooling temporal ATP (Attentive Temporal Pooling) |
| Parametros totales | 2.029.892 (encoder + cabeza de scoring; excluye pesos de clasificador usados solo en entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada en frames de audio; entrenamiento con crops variables de 90 a 180 frames) |
| Tipos de cuantizacion | no disponible (pesos publicados sin cuantizar) |
| Idiomas soportados | no disponible (modelo agnóstico al idioma; entrenado con LibriSpeech, inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`) y Flax Msgpack (`flax_model.msgpack`) |

Datos adicionales: dimensión de salida del embedding 192; frontend de audio de 80 mel en escala logarítmica natural a 16.000 Hz con VAD por energía a nivel de frame y CMVN (no es un `AutoFeatureExtractor` de Hugging Face); scorer de verificación por similitud coseno; librería `flaxspeaker`.

## Arquitectura y entrenamiento

El modelo usa un backbone Conformer de tamaño `small` seguido de un pooling temporal ATP (Attentive Temporal Pooling, tomado de un paper de identificación de idioma) que colapsa la secuencia de frames en un embedding de 192 dimensiones. El objetivo de entrenamiento es SphereFace, una variante de loss angular con margen multiplicativo, y la verificación en inferencia se realiza con similitud coseno. Incluye las cabezas GE2E (`w,b`), Dr-Vector y PFAS descritas en la documentación del proyecto.

El entrenamiento se realizó durante 2.400 pasos de gradiente con mini-batches de 64 utterances (8 hablantes x 4 utterances), con warmup de 240 pasos, semilla 42 y una aproximación de ~26,54 épocas sobre 5.788 utterances de 232 hablantes de LibriSpeech, en una estación de trabajo con CPU. Se usaron crops de longitud variable `U(90, 180)` frames con máscara de validez exacta (`variable_length_training: true`). La trayectoria de EER en dominio (LibriSpeech) fue: paso 400 con 25,03 % (1 utterance) / 19,80 % (3 utterances); paso 2000 (rodilla) con 8,93 % / 4,30 %; paso 2400 (final) con 8,40 % / 4,10 %. Con pooling universal, el EER final fue 16,60 % (1 utterance) y 12,13 % (3 utterances). No se reporta uso de RLHF ni DPO, dado que es un modelo de embeddings y no generativo.

## Capacidades

- Extracción de embeddings de hablante de 192 dimensiones a partir de audio de 16 kHz (pipeline `feature-extraction`).
- Verificación de hablante: comparación de pares de embeddings mediante similitud coseno.
- Identificación de hablante: comparación de un embedding contra una base de enrollments.
- Métricas de evaluación soportadas en la librería: EER, min-DCF y ROC-AUC.
- Entrenado con VAD por energía a nivel de frame y CMVN en el frontend, lo que aporta robustez básica frente a silencios y variaciones de nivel.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio-texto; es exclusivamente un extractor de características de audio.

## Casos de uso

- Verificación biométrica en aplicaciones de acceso: enrollar la voz de un usuario y comparar el embedding coseno del audio entrante contra el enrollment; adecuado para prototipos y pruebas de concepto por su tamaño reducido (2 M de parámetros) y licencia Apache 2.0.
- Investigación en reconocimiento de hablante: servir como baseline controlado en ablaciones comparando backbone Conformer `small` con otras configuraciones del FlaxSpeaker Ablation Zoo bajo los mismos datos y presupuesto.
- Reproducción de papers: validar implementaciones propias de GE2E, Dr-Vectors, ATP y PFAS en JAX/Flax usando este checkpoint como referencia numérica (los fingerprints de paso 0 y los resultados de evaluación están publicados).
- Diarización de hablantes en pipelines de transcripción: agrupar segmentos de audio por similitud de embeddings para etiquetar quién habla en grabaciones con pocos hablantes y audio limpio (el EER de 4,10 % con 3 utterances en dominio lo hace viable en escenarios controlados).
- Detección de locutor en conjuntos de datos de investigación: preprocesar corpus de audio propios (por ejemplo, dominios cercanos a LibriSpeech) para filtrar o etiquetar hablantes de forma automática.
- Evaluación de metadatos de audio en entornos educativos: demostrar el flujo completo de un sistema de speaker verification (frontend mel + VAD + CMVN, encoder Conformer, pooling ATP, scoring coseno) con un modelo pequeño que corre en CPU.
- Integración en servicios con presupuesto de memoria muy ajustado: el modelo ocupa unos pocos megabytes en disco (tamaño de repositorio redondeado a 0,0 GB) y se puede desplegar en contenedores ligeros con `flaxspeaker` o exportando a ONNX si se requiere.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los EER en dominio (LibriSpeech) durante el entrenamiento:

| Metrica | Paso 400 | Paso 2000 (rodilla) | Paso 2400 (final) |
|---|---|---|---|
| EER 1 utterance (pooled) | 25,03 % | 8,93 % | 8,40 % |
| EER 3 utterances (pooled) | 19,80 % | 4,30 % | 4,10 % |
| EER 1 utterance (Universal Pooled) | no disponible | no disponible | 16,60 % |
| EER 3 utterances (Universal Pooled) | no disponible | no disponible | 12,13 % |

La desviación estándar entre semillas 0-2 del EER pooled con 1 utterance es de 0,08-0,41 % absoluto, y el intervalo de confianza bootstrap del 95 % con 8.000 pruebas tiene una semianchura de ~0,8 %. No se han publicado resultados de benchmarks sobre VoxCeleb1-O, CN-Celeb ni otros conjuntos estándar en la información disponible. Como referencia externa citada por el autor (no medida con este modelo): ECAPA-TDNN entrenado en VoxCeleb2-dev alcanza ~0,9 % EER en VoxCeleb1-O completo (Desplanques et al., 2020) y sistemas de menos de 1 M de parámetros ~2 % (Wang et al., EfficientTDNN, 2022).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32; el modelo tiene 2.029.892 parámetros (~8 MB en FP32) más el estado del frontend de audio, por lo que puede ejecutarse cómodamente en CPU.
- GPU recomendadas: innecesaria; cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU de escritorio es suficiente. El entrenamiento del checkpoint se realizó íntegramente en CPU.
- Cabe en cualquier GPU consumer y en dispositivos de borde con varios cientos de megabytes de memoria libre.
- Opciones de despliegue: librería `flaxspeaker` (JAX/Flax, disponible en PyPI) o carga directa de `model.safetensors` con Flax/JAX; no se mencionan soportes específicos para vLLM, llama.cpp, Ollama ni TGI (son orientados a modelos generativos).
- Latencia y throughput estimados: no disponibles. El modelo emplea crops de entrenamiento de 90 a 180 frames, lo que sugiere ventanas de audio de aproximadamente 1 a 2 segundos, pero no se publican cifras de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/ls_conformer_small_sphereface` | 2.029.892 | crops de 90-180 frames en entrenamiento | EER 8,40 % (1 utt) / 4,10 % (3 utt) en LibriSpeech | Apache 2.0 | Hugging Face, PyPI `flaxspeaker`, GitHub |
| ECAPA-TDNN (referencia citada, Desplanques et al., 2020) | no disponible | no disponible | ~0,9 % EER en VoxCeleb1-O | no disponible | implementaciones publicas de terceros |
| EfficientTDNN (<1 M parametros, Wang et al., 2022) | <1 M | no disponible | ~2 % EER en VoxCeleb1-O | no disponible | no disponible |
| Otros checkpoints del FlaxSpeaker Ablation Zoo | no disponible en esta informacion | no disponible | no disponible | Apache 2.0 | Hugging Face (colección de 55 modelos) |

La comparación directa no es homogénea: los sistemas ECAPA-TDNN y EfficientTDNN se entrenaron con miles de hablantes de VoxCeleb2-dev, mientras que este checkpoint usa 232 hablantes de LibriSpeech, por lo que las cifras de EER no son directamente comparables.

## Limitaciones y advertencias

- No es un producto oficialmente soportado por Google; es una reimplementación independiente en JAX/Flax a partir de papers publicados.
- Es un checkpoint de ablación para tablas controladas de un paper, no un modelo de producción: el autor remite a los 6 modelos "flagship" de datos completos de la colección principal de FlaxSpeaker para uso real.
- El EER absoluto está limitado por la diversidad de hablantes del corpus (232 hablantes, <=25 utterances por hablante, 5.788 utterances), muy lejos de los miles de hablantes de benchmarks industriales.
- El entrenamiento se realizó en CPU con 2.400 pasos y semilla 42; la incertidumbre estadística es notable (IC bootstrap del 95 % con semianchura de ~0,8 % en EER).
- El frontend de audio es propio (mel logarítmico natural de 80 dimensiones a 16 kHz, VAD por energía, CMVN) y no es un `AutoFeatureExtractor` de Hugging Face, por lo que hay que usar `flaxspeaker.AudioFrontend` para reproducir los resultados.
- Dominio de entrenamiento en inglés (LibriSpeech); el comportamiento en otros idiomas o en audio ruidoso/reverberante no está documentado ("idiomas: no disponibles" en los metadatos).
- Riesgo de degradación en condiciones acústicas muy distintas de las de entrenamiento; no se han publicado pruebas de robustez.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribución y avisos, pero sin garantía del autor.
- Aun siendo una reimplementación, no se ha publicado evidencia de sesgos demográficos ni de equidad por edad, género o acento; cualquier despliegue biométrico real requeriría auditoría propia.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/ls_conformer_small_sphereface
- Colección FlaxSpeaker Ablation Zoo (55 modelos): https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Colección principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- GitHub del proyecto: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E (arXiv:1710.10467): https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors (arXiv:2104.01989): https://arxiv.org/abs/2104.01989
- Paper ATP (arXiv:2202.12163): https://arxiv.org/abs/2202.12163
- Paper PFAS (arXiv:2203.05642): https://arxiv.org/abs/2203.05642
