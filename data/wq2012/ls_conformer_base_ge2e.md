# wq2012/ls_conformer_base_ge2e

## Resumen

`ls_conformer_base_ge2e` es un modelo de verificación e identificación de hablante (speaker verification/recognition) desarrollado por el usuario wq2012 como parte de la librería FlaxSpeaker, una reimplementación desde cero en JAX/Flax de algoritmos publicados de reconocimiento de hablante. El modelo extrae embeddings de hablante de 256 dimensiones a partir de audio de 16 kHz y está pensado para tareas de comparación biométrica de voz mediante similitud coseno.

La arquitectura combina un backbone Conformer de tamaño base con pooling temporal atento (ATP, adaptado de un paper de identificación de idioma) y se entrena con la función de pérdida GE2E softmax, complementada con las mejoras Dr-Vectors y PFAS de los papers citados. El checkpoint tiene 4.551.558 parámetros de inferencia (encoder más cabeza de scoring) y un tamaño de repositorio de 0,1 GB.

Es relevante como referencia reproducible y ligera para experimentación con reconocimiento de hablante en ecosistema JAX, pero conviene subrayar que no es un modelo de producción: se entrenó hasta convergencia sobre un corpus pequeño (232 hablantes, 5.788 enunciados de LibriSpeech) y sus EER absolutos están muy lejos de los sistemas industriales entrenados con miles de hablantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (base) con pooling temporal atento (ATP) |
| Parametros totales | 4.551.558 (encoder + cabeza de scoring; excluye pesos del clasificador de entrenamiento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio con crops variables de 90 a 180 frames en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y msgpack; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (entrenado solo con LibriSpeech, inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y Flax Msgpack (`flax_model.msgpack`) |

## Arquitectura y entrenamiento

El modelo usa un backbone Conformer de configuración base con pooling temporal atento (ATP), una cabeza de pooling originalmente propuesta para identificación de idioma en streaming y reutilizada aquí para agregar la secuencia de frames en un único embedding de 256 dimensiones. La función de pérdida es GE2E softmax (Wan et al. 2018, Eq. 6) con centroides leave-one-out exactos, y el scoring de verificación se realiza por similitud coseno. El frontend de audio es propio de la librería (`flaxspeaker.AudioFrontend`): Mel logarítmico natural de 80 dimensiones a 16 kHz, VAD a nivel de frame basado en energía y CMVN; no es un `AutoFeatureExtractor` de Hugging Face.

El entrenamiento se realizó únicamente con LibriSpeech: 232 hablantes y 5.788 enunciados, con 2.600 pasos de gradiente (batch de 32 enunciados, 8 hablantes × 4 enunciados), aproximadamente 14,37 épocas, semilla 42, sobre una estación de trabajo con CPU. Se usaron crops variables de 90 a 180 frames con máscara de validez exacta. No se documenta RLHF, DPO ni ajuste por preferencias; es un modelo puramente discriminativo de embeddings. El autor advierte explícitamente que es un checkpoint de benchmark de corpus pequeño, no una reproducción a gran escala de los papers.

## Capacidades

- Extracción de embeddings de hablante de 256 dimensiones a partir de audio de 16 kHz.
- Verificación de hablante (1:1) mediante similitud coseno entre embeddings.
- Identificación de hablante (1:N) por comparación contra un conjunto de embeddings de referencia.
- Métricas de evaluación soportadas: EER, minDCF y ROC-AUC.
- Procesamiento de audio con VAD por energía y normalización CMVN integrados en el frontend.
- Compatible con evaluación 1-utt y 3-utt (promediado de embeddings de varios enunciados).
- No soporta tool calling, agentes, visión, audio generativo ni capacidades multimodales.
- Capacidades multilingües: no documentadas; el entrenamiento es solo en inglés (LibriSpeech).

## Casos de uso

- Verificación biométrica de voz en prototipos: comparar el embedding de un audio entrante con el de referencia de un usuario mediante similitud coseno para aceptar o rechazar la identidad.
- Identificación de hablante en grabaciones cortas: generar embeddings de un conjunto cerrado de locutores y asignar el más cercano al audio consultado.
- Segmentación y diarización ligera en experimentos: usar los embeddings por segmento para agrupar fragmentos de una misma voz en pipelines de investigación.
- Benchmarking de pipelines JAX/Flax: servir como referencia reproducible para comparar cambios en frontend, pooling o pérdida dentro de la propia librería FlaxSpeaker.
- Docencia y experimentación académica: modelo pequeño (4,5 M de parámetros, 0,1 GB) que cabe en CPU y permite estudiar el efecto de la diversidad de hablantes en el EER.
- Pruebas de integración en sistemas de autenticación de bajo riesgo: validar el flujo completo de captura, extracción de embedding y scoring antes de sustituir por un modelo entrenado con miles de hablantes.
- Investigación sobre pérdidas metric-learning: comparar GE2E softmax frente a alternativas (Dr-Vectors, PFAS) usando la misma infraestructura de evaluación.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (EER en dominio LibriSpeech, conjunto de validación):

| Metrica | Paso 400 | Paso 2200 (knee) | Paso 2600 (final) |
|---|---|---|---|
| EER 1-utt | 19,77 % | 12,60 % | 12,13 % |
| EER 3-utt | 16,60 % | 8,80 % | 8,90 % |
| EER pooled 1-utt (Universal Pooled) | no disponible | no disponible | 20,32 % |
| EER pooled 3-utt (Universal Pooled) | no disponible | no disponible | 16,73 % |

Datos adicionales de estabilidad: desviación estándar entre semillas 0-2 del EER pooled 1-utt de 0,08-0,41 % absoluto; intervalo de confianza bootstrap del 95 % (8.000 ensayos) con semiancho aproximado de 0,8 %. El autor cita como orientación sistemas ECAPA-TDNN sobre VoxCeleb2-dev con ~0,9 % EER en VoxCeleb1-O y sistemas de menos de 1 M de parámetros con ~2 % EER, pero no son resultados de este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo tiene 4,5 M de parámetros y el repositorio pesa 0,1 GB.
- GPU recomendadas: cualquier GPU moderna es suficiente; el autor entrenó en CPU, por lo que la inferencia en CPU es viable.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en dispositivos con poca memoria.
- Opciones de despliegue: librería `flaxspeaker >= 0.8.0` (pip), con pesos en safetensors o msgpack nativo de Flax. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no es un modelo generativo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / datos de entrenamiento | EER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ls_conformer_base_ge2e` (este) | 4,55 M | LibriSpeech, 232 hablantes | 12,13 % (1-utt, LibriSpeech) | Apache 2.0 | Hugging Face + PyPI |
| ECAPA-TDNN (Desplanques et al. 2020) | ~20 M (referencia) | VoxCeleb2-dev, 5.994 hablantes | ~0,9 % en VoxCeleb1-O | según implementación | Referencia académica |
| EfficientTDNN (Wang et al. 2022) | <1 M | VoxCeleb2-dev | ~2 % en VoxCeleb1-O | según implementación | Referencia académica |

La comparación es orientativa: los EER no son directamente comparables porque el conjunto de evaluación y la diversidad de hablantes difieren sustancialmente. Este checkpoint está pensado para comparaciones relativas dentro del benchmark FlaxSpeaker.

## Limitaciones y advertencias

- Corpus de entrenamiento muy pequeño (232 hablantes, 5.788 enunciados): el EER absoluto está acotado por la diversidad de hablantes y no es competitivo con sistemas industriales.
- Entrenado solo con LibriSpeech (inglés); el comportamiento en otros idiomas o acentos no está documentado.
- No es un producto oficial de Google; es una reimplementación independiente y el autor lo declara explícitamente.
- Riesgo de sobreajuste al dominio de LibriSpeech y de degradación en condiciones acústicas distintas (ruido, canales telefónicos, micrófonos lejanos).
- No es un modelo generativo: no produce texto ni admite instrucciones; su única salida es un embedding de hablante.
- La licencia Apache 2.0 permite uso comercial, pero el autor desaconseja tratarlo como modelo de producción sin validación previa en el dominio objetivo.
- El frontend de audio es propio de `flaxspeaker`; no es intercambiable con `AutoFeatureExtractor` de Transformers, lo que complica la integración en pipelines estándar.
- Los intervalos de confianza bootstrap (~0,8 %) son del mismo orden que las diferencias entre configuraciones cercanas, por lo que comparaciones finas deben interpretarse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/ls_conformer_base_ge2e
- Colección FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP (pooling): https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
