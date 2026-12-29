# wq2012/ls_conformer_small_pfas_ge2e

## Resumen

ls_conformer_small_pfas_ge2e es un checkpoint de extraccion de embeddings de hablante (speaker verification) desarrollado por wq2012 dentro de la coleccion FlaxSpeaker Ablation Zoo. Se trata de una implementacion desde cero en JAX/Flax de arquitecturas y funciones de perdida propuestas en articulos academicos: backbone Conformer de tamano "small", pooling temporal PFAS y objetivo de entrenamiento GE2E softmax. El modelo produce representaciones de 640 dimensiones a partir de audio a 16 kHz y se distribuye en el Hub como modelo de pipeline `feature-extraction` bajo licencia Apache 2.0.

El checkpoint es un punto de control de ablacion controlada (tier 1) entrenado sobre un subconjunto pequeno de LibriSpeech: 232 hablantes y 5.788 enunciados, durante 2.400 pasos (unas 13,27 epocas) con semilla 42. Con 2.162.187 parametros de inferencia, es relevante ahora como referencia reproducible y ligera para comparar variantes de backbone, pooling y funcion de perdida en un entorno de recursos limitados, y no como un modelo de produccion orientado a maximos absolutos de precision.

La model card advierte explicitamente que no se trata de una reproduccion a gran escala de los articulos originales (que se ejecutaron sobre infraestructura y datos internos de Google) y recomienda usar los seis modelos "flagship" de datos completos de la coleccion principal de FlaxSpeaker para casos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante small) con pooling temporal PFAS y objetivo GE2E softmax |
| Parametros totales | 2.162.187 (encoder y cabeza de scoring; excluye pesos del clasificador solo de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; entrenado con recortes variables de 90 a 180 tramas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (evaluado sobre datos de habla inglesa: LibriSpeech, VoxCeleb, CN-Celeb) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria flaxspeaker, framework JAX/Flax) |

## Arquitectura y entrenamiento

El modelo combina un backbone Conformer de tamano "small" con pooling temporal PFAS (Parameter-Free Attentive Scoring) en la variante PFAS-SN de FlaxSpeaker: atencion por tramas `shared_nonlinear` (4 keys x (32 + 128)) mas un ancla global ATP, siguiendo las ecuaciones 5-7 del articulo de PFAS (arXiv:2203.05642). El pooling ATP esta adaptado de un articulo de identificacion de idioma (arXiv:2202.12163). La salida es un embedding de 640 dimensiones.

El entrenamiento usa un objetivo GE2E softmax sobre la matriz de test-vs-enrollment de lotes divididos en pares par/impar (en lugar de centroides leave-one-out, porque el scoring no es coseno). El presupuesto fue de 2.400 pasos con lotes de 32 enunciados (8 hablantes x 4 enunciados), es decir, unas 13,27 epocas sobre 5.788 enunciados de LibriSpeech (232 hablantes), con warmup de 240 pasos y margen de seguridad de 2 epocas, ejecutado en una estacion de trabajo con CPU. El frontend de audio usa 80 coeficientes Mel en escala logaritmica natural a 16 kHz, con VAD por energia a nivel de trama y CMVN.

## Capacidades

- Extraccion de embeddings de hablante de 640 dimensiones para verificacion e identificacion.
- Verificacion de hablante mediante scoring PFAS-SN (atencion por tramas mas ancla global ATP).
- Evaluacion en tareas de speaker recognition con metricas EER, minDCF y ROC-AUC.
- Procesamiento de fragmentos con recortes de longitud variable y mascara de validez exacta.
- Ejecucion en JAX/Flax con pesos en safetensors.
- Soporte de tool calling, agentes, vision o audio generativo: no disponible (no es un modelo generativo ni multimodal).

## Casos de uso

- Ablaciones controladas de investigacion: el checkpoint esta disenado para comparar variantes de backbone, pooling y perdida dentro de la zoo de FlaxSpeaker, manteniendo fija una linea base reproducible (semilla 42, 2.400 pasos).
- Linea base ligera en prototipos de verificacion de hablante: con 2,16 M de parametros y un repositorio de 0,1 GB, permite probar rapidamente pipelines de enrollment y verificacion antes de escalar a un modelo flagship.
- Experimentacion academica con JAX/Flax: sirve como referencia de implementacion desde cero de GE2E y PFAS en un framework distinto a PyTorch/SpeechBrain.
- Evaluacion comparativa de sistemas propios: sirve como cota inferior controlada frente a la cual medir mejoras de modelos del mismo autor o de terceros.
- Regresion de infraestructura de inferencia: util para validar integraciones con la libreria `flaxspeaker` y el formato safetensors en entornos de CPU.
- Docencia y reproduccion de articulos: reproduce a pequena escala el comportamiento descrito en arXiv:1710.10467, arXiv:2104.01989 y arXiv:2203.05642 sin datos internos.

## Benchmarks y rendimiento

Segun la model card, sobre LibriSpeech (in-domain), el EER evoluciono durante el entrenamiento: paso 400 con 20,27 % (1 enunciado) y 18,80 % (3 enunciados); paso 2000 con 12,10 % (1) y 8,00 % (3); paso 2400 final con 11,60 % (1) y 9,20 % (3). Universal Pooled final: 20,57 % (1) y 17,70 % (3).

| Metrica | Contexto | Valor |
|---|---|---|
| EER (1 enunciado) | LibriSpeech in-domain, paso 2400 | 11,60 % |
| EER (3 enunciados) | LibriSpeech in-domain, paso 2400 | 9,20 % |
| EER Universal Pooled (1 enunciado) | paso 2400 | 20,57 % |
| EER Universal Pooled (3 enunciados) | paso 2400 | 17,70 % |
| Desviacion estandar entre semillas (0-2) | EER pooled 1-utt | 0,08-0,41 % absoluto |

No se han publicado resultados de benchmarks fuera de estos datos en la informacion disponible. Como orientacion, la model card cita ~0,9 % EER en VoxCeleb1-O para ECAPA-TDNN entrenado con VoxCeleb2-dev y ~2 % para sistemas sub-1M (Wang et al., EfficientTDNN, 2022), pero esta comparacion no es directa: los corpus y presupuestos son muy distintos.

## Requisitos de hardware

- Inferencia en CPU: viable, dado que el entrenamiento completo se ejecuto en una estacion de trabajo con CPU y el modelo tiene 2,16 M de parametros.
- VRAM estimada para inferencia: no disponible; por tamano (pesos del orden de decenas de MB en safetensors, repo de 0,1 GB) cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no disponible como recomendacion especifica; cualquier GPU con soporte JAX (RTX 4090, A100, H100 o inferiores) puede ejecutarlo sin limitaciones practicas por parametros.
- Despliegue: libreria `flaxspeaker` (PyPI) sobre JAX/Flax; vLLM, llama.cpp, Ollama o TGI no son aplicables a un modelo de embeddings de audio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Datos de entrenamiento | EER de referencia | Licencia |
|---|---|---|---|---|
| ls_conformer_small_pfas_ge2e | 2,16 M | LibriSpeech, 232 hablantes, 5.788 enunciados | 11,60 % (1-utt, in-domain), 20,57 % (pooled) | Apache 2.0 |
| ECAPA-TDNN (Desplanques et al., 2020, citado) | no disponible | VoxCeleb2-dev (5.994 hablantes, ~1,1M enunciados) | ~0,9 % en VoxCeleb1-O | no disponible |
| EfficientTDNN (Wang et al., 2022, citado) | <1 M | no disponible | ~2 % (seguneques de ECAPA-TDNN, contexto VoxCeleb1-O) | no disponible |
| Otros checkpoints FlaxSpeaker Ablation Zoo | no disponible | subconjuntos controlados de ~381 hablantes | no disponible | Apache 2.0 |

## Limitaciones y advertencias

- Punto de control de ablacion: no es un producto soportado oficialmente por Google y esta pensado para comparaciones relativas, no como modelo de estado del arte.
- Precision limitada por diversidad de hablantes: 232 hablantes en entrenamiento frente a miles en benchmarks industriales; los EER absolutos no son comparables con sistemas entrenados en VoxCeleb2-dev.
- No es una reproduccion a gran escala de los articulos originales: los resultados de papel se obtuvieron con infraestructura y datos internos de Google.
- Idiomas: datos de evaluacion en ingles (LibriSpeech, VoxCeleb, CN-Celeb); comportamiento en otras lenguas no documentado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica directamente (no genera texto), pero los embeddings pueden confundir hablantes en condiciones de ruido o con audio de baja calidad.
- Licencia Apache 2.0: permite uso comercial, pero el autor recomienda los numeros "flagship" de datos completos para produccion.
- Caveat de reproducibilidad: las metricas dependen de recortes variables U(90, 180) y mascara de validez; con recortes fijos de 180 tramas el fingerprint de perdida en el paso 0 difiere (2,02 frente a 2,1126).

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/ls_conformer_small_pfas_ge2e
- Coleccion FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- GitHub: https://github.com/wq2012/FlaxSpeaker
- PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
- Paper ECAPA-TDNN (citado en la model card): https://arxiv.org/abs/2005.07143
