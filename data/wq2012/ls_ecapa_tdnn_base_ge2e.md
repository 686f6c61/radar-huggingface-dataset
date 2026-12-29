# wq2012/ls_ecapa_tdnn_base_ge2e

## Resumen

`ls_ecapa_tdnn_base_ge2e` es un modelo de extracción de embeddings de hablante (speaker embeddings) de 3,19 millones de parámetros, desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker. Su objetivo es la verificación e identificación de hablante: recibe audio a 16 kHz y devuelve un vector de 256 dimensiones que representa la identidad vocal, de modo que dos fragmentos del mismo hablante quedan próximos en espacio coseno.

El modelo es una reimplementación desde cero en JAX/Flax de la arquitectura ECAPA-TDNN (variante `base`), entrenada con la función de pérdida GE2E softmax (Wan et al., 2018) y evaluada con similitud coseno. No es un producto oficial de Google y no reproduce los resultados a gran escala de los artículos originales: es un checkpoint de ablación entrenado sobre un subconjunto controlado de LibriSpeech (232 hablantes, 5.788 enunciados) durante 2.600 pasos (~14,37 épocas) en una estación de trabajo con CPU.

Su relevancia actual es metodológica: forma parte del FlaxSpeaker Ablation Zoo, una colección de 55 checkpoints pensada para comparaciones relativas controladas dentro de un mismo benchmark, no para despliegues en producción. Para producción, el autor remite a los seis modelos insignia entrenados con datos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (variante `base`), pooling temporal ASP, implementada en JAX/Flax |
| Parametros totales | 3.190.626 (encoder + cabecera de puntuación; excluye pesos del clasificador de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; entrada de audio a 16 kHz con ventana de recortes variables U(90, 180) frames durante entrenamiento |
| Tipos de cuantizacion | No disponible (pesos en safetensors/msgpack; sin cuantizaciones publicadas) |
| Idiomas soportados | No disponibles; entrenado únicamente con LibriSpeech (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y `flax_model.msgpack` |

Datos adicionales de la model card: dimensión del vector de salida 256, objetivo de entrenamiento GE2E softmax con centroides leave-one-out exactos, puntuación de verificación por similitud coseno, frontend de audio de 80 dimensiones Mel en escala logarítmica natural a 16.000 Hz con VAD por energía y CMVN, y tamaño del repositorio de 0,1 GB.

## Arquitectura y entrenamiento

El modelo sigue la familia ECAPA-TDNN: una red convolucional temporal con módulos de atención y agregación estadística (pooling ASP, Attentive Statistics Pooling) que colapsa la secuencia temporal en un único embedding de 256 dimensiones. La implementación es una reimplementación independiente en JAX/Flax basada en cuatro artículos publicados: GE2E (arXiv:1710.10467), Dr-Vectors (arXiv:2104.01989), ATP (arXiv:2202.12163) y PFAS (arXiv:2203.05642). Junto con ECAPA-TDNN, la librería integra cabeceras GE2E `w,b`, Dr-Vector y PFAS.

El entrenamiento se realizó durante 2.600 pasos de gradiente con warmup de 260 pasos, mini-batches de 32 enunciados (8 hablantes x 4 enunciados) y semilla 42, lo que equivale a ~14,37 épocas sobre 5.788 enunciados de 232 hablantes de LibriSpeech. Se emplearon recortes de longitud variable U(90, 180) frames con máscara de validez exacta. El EER en dominio (LibriSpeech) evolucionó desde el 16,97 % (1 enunciado) / 13,50 % (3 enunciados) en el paso 400 hasta el 10,60 % / 6,20 % en el paso 2.600. La desviación estándar entre semillas del EER con 1 enunciado se sitúa entre 0,08 y 0,41 puntos porcentuales absolutos, con un intervalo de confianza bootstrap al 95 % de ~0,8 %. No se informa de RLHF ni DPO, al ser una tarea de discriminación y no de generación.

## Capacidades

- Extracción de embeddings de hablante de 256 dimensiones a partir de audio de 16 kHz.
- Verificación de hablante (mismo/diferente locutor) mediante similitud coseno.
- Identificación de hablante por comparación contra una base de embeddings de referencia.
- Agregación de múltiples enunciados del mismo hablante para mejorar la precisión (3 enunciados reducen el EER de 10,60 % a 6,20 % en dominio).
- Pooling temporal atencional (ASP) que pondera los frames relevantes dentro de la grabación.
- Frontend integrado con VAD por energía, lo que permite procesar audio con silencios.
- Procesamiento de recortes de longitud variable (90 a 180 frames) durante entrenamiento.
- No soporta generación de texto, tool calling, agentes, visión ni razonamiento multi-paso.

## Casos de uso

- Verificación biométrica de acceso: comparar el embedding de un fragmento de voz contra el registro previo del usuario con puntuación coseno. Adecuado como bloque de referencia en prototipos, aunque la baja diversidad de hablantes del entrenamiento (232) limita su uso real en autenticación.
- Agrupación de grabaciones por locutor ("diarización de altavoz" básica): extraer embeddings de segmentos de una entrevista y agruparlos por similitud coseno para separar emisores. La ventana variable y el VAD facilitan segmentar audio con pausas.
- Validación de pipelines de speaker recognition: sirve como checkpoint de ablación para comprobar que el frontend de audio, la máscara de validez y los scripts de evaluación reproducen métricas (EER, minDCF, ROC-AUC) antes de pasar a los modelos con datos completos.
- Búsqueda de contenido de audio: indexar embeddings de podcasts o archivos de archivo y recuperar fragmentos del mismo locutor mediante vecino más próximo, útil como componente de un motor de búsqueda.
- Control de calidad de grabaciones: detectar si dos archivos atribuidos al mismo participante en un corpus proceden realmente de la misma persona, comparando embeddings con el umbral de EER calibrado.
- Investigación reproducible en JAX/Flax: disponer de un modelo convergido y pequeño (3,2 M parámetros, 0,1 GB) para experimentar con cabeceras de puntuación (GE2E, Dr-Vector, PFAS) en CPU sin infraestructura de GPU.
- Pruebas unitarias y de integración de la librería flaxspeaker: los fingerprints de pérdida en paso 0 publicados permiten verificar que los cambios de código no alteran el comportamiento numérico.

## Benchmarks y rendimiento

Métricas publicadas en la model card para el checkpoint (LibriSpeech en dominio, semilla 42):

| Metrica | 1 enunciado | 3 enunciados |
|---|---|---|
| EER (paso 400) | 16,97 % | 13,50 % |
| EER (paso 2200) | 10,73 % | 6,80 % |
| EER (paso 2600, final) | 10,60 % | 6,20 % |
| Universal Pooled final | 20,12 % | 16,47 % |

No se publican resultados de MMLU, HumanEval ni GSM8K, ya que el modelo no genera texto. Tampoco se publican métricas detalladas de minDCF ni ROC-AUC, solo figuran como métricas declaradas en los metadatos. La comparación con sistemas ECAPA-TDNN publicados entrenados en VoxCeleb2-dev (~0,9 % EER en VoxCeleb1-O, Desplanques et al. 2020; ~2 % en sistemas de menos de 1 M de parámetros, EfficientTDNN, 2022) no es directa: este checkpoint se entrenó sobre 232 hablantes, no sobre 5.994 hablantes y ~1,1 M de enunciados.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,5 GB en FP32. Con 3,19 M de parámetros, los pesos en precisión completa ocupan ~13 MB, y los componentes adicionales (buffers, activaciones) son mínimos.
- GPU recomendadas: cualquier GPU con soporte JAX, incluidas T4, L4, V100, A100 y H100. El entrenamiento original se realizó en CPU.
- GPU de consumo: cabe holgadamente en cualquier tarjeta de gama media o alta (RTX 3060, RTX 4070, RTX 4090), y también en un portátil sin GPU dedicada.
- Opciones de despliegue: JAX/Flax con la librería `flaxspeaker` (disponible en PyPI); no se publican soportes oficiales para vLLM, llama.cpp, Ollama ni TGI, porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/ls_ecapa_tdnn_base_ge2e` | 3,19 M | audio 16 kHz, recortes 90-180 frames | EER 10,60 % (1 utt) / 6,20 % (3 utt) en LibriSpeech en dominio | Apache-2.0 | Hugging Face, 66 descargas |
| ECAPA-TDNN (Desplanques et al., 2020) | No disponible | audio de haz variable | ~0,9 % EER en VoxCeleb1-O | No disponible | Referencia académica |
| EfficientTDNN (Wang et al., 2022) | < 1 M | no disponible | ~2 % EER en VoxCeleb1-O | No disponible | Referencia académica |
| Otros checkpoints de FlaxSpeaker Ablation Zoo (55 modelos) | No disponible | igual | No disponible | Apache-2.0 | Colección en Hugging Face |

La comparativa no es homogénea: los resultados de los artículos se obtuvieron con conjuntos de entrenamiento órdenes de magnitud mayores (VoxCeleb2-dev) y sobre otro benchmark de evaluación (VoxCeleb1-O). El checkpoint de FlaxSpeaker solo es comparable de forma relativa contra los demás checkpoints del mismo zoo.

## Limitaciones y advertencias

- Checkpoint de ablación, no modelo de producción: el propio autor recomienda usar los seis modelos insignia del repositorio principal para despliegues reales.
- Diversidad de hablantes muy limitada: 232 hablantes de LibriSpeech, con un máximo de 25 enunciados por hablante. Los EER absolutos están acotados por esta diversidad.
- No es una reproducción de los artículos originales: los experimentos se ejecutaron en infraestructura y datos internos de Google, no con esta librería.
- Sesgo de dominio: entrenado exclusivamente con inglés leído de LibriSpeech, por lo que el rendimiento fuera de ese dominio (conversación, otros idiomas, ruido ambiental) es desconocido y previsiblemente peor.
- Riesgo de colisión de identidades: con 256 dimensiones y un entrenamiento pequeño, caben más falsos positivos en verificación que en modelos entrenados con miles de hablantes.
- Sin frontend de tipo `AutoFeatureExtractor`: la extracción de características propia (Mel 80-d, VAD por energía, CMVN) debe replicarse exactamente; usar otro frontend invalida los embeddings.
- Licencia Apache-2.0 permite uso comercial, pero el autor declara que no es un producto oficial de Google y que los pesos proceden de una reimplementación desde cero.
- No se publican cuantizaciones; el despliegue en entornos sin JAX requerirá convertir los pesos.
- El aviso de reproducción exige citar la diferencia entre este presupuesto de entrenamiento y los benchmarks industriales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/ls_ecapa_tdnn_base_ge2e
- Colección FlaxSpeaker Ablation Zoo (55 modelos): https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Colección principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- GE2E, Generalized End-to-End Loss for Speaker Verification: https://arxiv.org/abs/1710.10467
- Dr-Vectors, Decision Residual Networks and an Improved Loss for Speaker Recognition: https://arxiv.org/abs/2104.01989
- ATP, Attentive Temporal Pooling for Conformer-based Streaming Language Identification: https://arxiv.org/abs/2202.12163
- PFAS, Parameter-Free Attentive Scoring for Speaker Verification: https://arxiv.org/abs/2203.05642
