# wq2012/ls_resnet_small_ge2e

## Resumen

`ls_resnet_small_ge2e` es un modelo de extracción de embeddings de voz (speaker embeddings) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker. No es un modelo generativo: su función es convertir una grabación de audio en un vector de 192 dimensiones que representa la identidad del hablante, lo que permite tareas de verificación y reconocimiento de locutor mediante similitud coseno. Está implementado en JAX/Flax y se distribuye como una reimplementación desde cero de algoritmos publicados (GE2E, Dr-Vectors, ATP y PFAS), sin código ni datos propietarios.

La arquitectura es una ResNet de variante "small" (2.243.904 parámetros) con pooling temporal de tipo attentive statistics pooling (ASP) y una cabeza de clasificación GE2E softmax con centroides leave-one-out. El modelo se entrenó exclusivamente sobre LibriSpeech (232 hablantes, 5.788 utterances) durante 2.600 pasos, lo que lo convierte en un checkpoint de referencia para comparaciones relativas dentro del benchmark de FlaxSpeaker, no en un sistema de nivel estado del arte.

Su relevancia actual es doble: por un lado, ofrece una implementación abierta y reproducible en JAX de técnicas clásicas de reconocimiento de locutor; por otro, su tamaño reducido (0,1 GB de repositorio) y licencia Apache 2.0 lo hacen útil como baseline ligero y como pieza didáctica para estudiar pipelines de speaker verification sin infraestructura pesada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet (variante small) con pooling ASP y cabeza GE2E softmax |
| Parametros totales | 2.243.904 (encoder + cabeza de scoring; excluye pesos del clasificador solo de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; trabaja con crops de 90 a 180 frames) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado solo con LibriSpeech, inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y flax_model.msgpack |

## Arquitectura y entrenamiento

El modelo emplea una red ResNet de tamaño "small" como backbone, con pooling temporal ASP (attentive statistics pooling) y una dimensión de embedding de salida de 192. La función de pérdida es GE2E softmax (Wan et al. 2018, ecuación 6) con centroides exactos leave-one-out, y la verificación se realiza por similitud coseno. El frontend de audio es propio de la librería FlaxSpeaker: Mel de 80 dimensiones en escala logarítmica natural a 16 kHz, VAD a nivel de frame basado en energía y normalización CMVN; no es un `AutoFeatureExtractor` de Hugging Face.

El entrenamiento se realizó sobre LibriSpeech únicamente (232 hablantes, 5.788 utterances), con 2.600 pasos de gradiente, batches de 32 utterances (8 hablantes x 4 utterances), warmup de 260 pasos y semilla 42, lo que equivale a unas 14,37 épocas. Se usaron crops de longitud variable U(90, 180) frames con máscara de validez exacta. El EER en dominio pasó de 13,60 % (1 utterance) en el paso 400 a 9,53 % en el paso 2.600 (6,00 % con 3 utterances). El autor advierte explícitamente que se trata de un checkpoint de convergencia sobre corpus pequeño, no de una reproducción a gran escala de los papers originales.

## Capacidades

- Extracción de embeddings de locutor de 192 dimensiones a partir de audio.
- Verificación de locutor (1:1) mediante similitud coseno entre embeddings.
- Reconocimiento de locutor (1:N) comparando el embedding contra un conjunto de referencia.
- Scoring con múltiples cabezas: GE2E `w,b`, Dr-Vector y PFAS, incluidas en los pesos.
- Evaluación con métricas EER, minDCF y ROC-AUC, con intervalos de confianza bootstrap del 95 %.
- Soporte de evaluación multi-dominio (LibriSpeech, CN-Celeb y VoxCeleb como datasets de referencia) y subconjunto de 10 hablantes de VoxCeleb1-O.
- No soporta generación de texto, tool calling, agentes ni capacidades multimodales.

## Casos de uso

- Verificación biométrica de voz en aplicaciones de acceso: el modelo genera un embedding de 192 dimensiones y se compara por coseno contra la plantilla del usuario registrado; su tamaño reducido permite ejecutarlo en entornos con pocos recursos.
- Diarización de reuniones y transcripciones: agrupando segmentos de audio por similitud de embeddings se pueden separar interlocutores en grabaciones de entrevistas o llamadas.
- Baseline para investigación en speaker verification: sirve como punto de referencia reproducible en JAX para comparar nuevas técnicas de pooling, pérdidas o frontends sobre el mismo corpus de LibriSpeech.
- Detección de locutor en pipelines de moderación de audio: identificar si un clip pertenece a un hablante concreto previamente registrado en un catálogo.
- Autenticación de segundo factor en asistentes de voz: combinar el reconocimiento de contenido con la verificación de identidad del hablante para reducir suplantaciones.
- Docencia y experimentación con JAX/Flax: el modelo, su configuración y sus scripts de evaluación permiten estudiar de extremo a extremo un pipeline de reconocimiento de locutor en hardware de CPU.
- Evaluación comparativa de frontends de audio: al exponer la configuración completa del frontend (Mel, VAD, CMVN), facilita medir el impacto de cambios en el preprocesado sobre el EER.

## Benchmarks y rendimiento

Resultados reportados por el autor en `eval_results.json` y en la model card (EER en dominio LibriSpeech; el modelo no publica comparaciones directas con otros sistemas en la información disponible):

| Metrica | 1 utterance | 3 utterances |
|---|---|---|
| EER LibriSpeech (paso 400) | 13,60 % | 11,60 % |
| EER LibriSpeech (paso 2200, codo) | 9,83 % | 6,30 % |
| EER LibriSpeech (paso 2600, final) | 9,53 % | 6,00 % |
| EER Universal Pooled (final) | 20,12 % | 15,87 % |

El autor indica una desviación estándar entre semillas de 0,08-0,41 % absoluto en EER pooled 1-utt y un intervalo de confianza bootstrap del 95 % de aproximadamente 0,8 % con 8.000 ensayos. Como referencia externa citada en la model card, ECAPA-TDNN sobre VoxCeleb2-dev alcanza ~0,9 % EER en VoxCeleb1-O y sistemas de menos de 1M de parámetros ~2 % (EfficientTDNN, 2022); estas cifras no son comparables directamente por la diferencia de corpus de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo tiene 2,24 M de parámetros y el repositorio ocupa 0,1 GB, por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; no requiere A100 ni H100. El entrenamiento original se realizó en una estación de trabajo con CPU.
- Cabe en GPU consumer: sí, en todas las RTX y en GPUs integradas con soporte JAX.
- Opciones de despliegue: librería `flaxspeaker >= 0.8.0` (JAX/Flax); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | EER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ls_resnet_small_ge2e` | 2,24 M | audio, crops 90-180 frames | 9,53 % (1-utt) / 6,00 % (3-utt) en LibriSpeech | Apache 2.0 | Hugging Face |
| ECAPA-TDNN (Desplanques et al., 2020) | no disponible | audio | ~0,9 % en VoxCeleb1-O | no disponible en la información | referencia bibliográfica |
| EfficientTDNN (Wang et al., 2022) | <1 M | audio | ~2 % | no disponible en la información | referencia bibliográfica |

La comparación no es directa: los dos sistemas de referencia se entrenaron sobre VoxCeleb2-dev (5.994 hablantes, ~1,1 M utterances), mientras que este checkpoint usa 232 hablantes de LibriSpeech. El propio autor desaconseja interpretar estas cifras como equivalencia de rendimiento.

## Limitaciones y advertencias

- Entrenado solo con 232 hablantes y 5.788 utterances de LibriSpeech; la diversidad de locutores es muy inferior a la de sistemas industriales, lo que limita la generalización.
- El EER en dominio (9,53 % con 1 utterance) está muy lejos del estado del arte; no debe usarse como sistema de producción para biometría de alta seguridad.
- El EER pooled universal (20,12 % con 1 utterance) sugiere degradación notable fuera del dominio de entrenamiento.
- No es un producto oficialmente soportado por Google; es una reimplementación independiente basada solo en papers publicados.
- El frontend de audio es propio de FlaxSpeaker y no es compatible con `AutoFeatureExtractor` de Hugging Face, lo que complica la integración con pipelines estándar.
- Riesgo de alucinación no aplica (no es generativo), pero sí existe riesgo de falsos positivos y falsos negativos en la verificación, con implicaciones de seguridad.
- Sesgos demográficos y de acento no documentados en la información disponible; el corpus LibriSpeech es de dominio público y mayoritariamente inglés.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/ls_resnet_small_ge2e
- Colección FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
