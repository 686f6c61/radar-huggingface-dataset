# wq2012/ls_conformer_small_ge2e

## Resumen

`ls_conformer_small_ge2e` es un modelo de extracción de embeddings de hablante (speaker embeddings) de 2.029.894 parámetros, desarrollado por el usuario `wq2012` dentro del proyecto FlaxSpeaker. Su propósito es convertir fragmentos de audio en vectores de 192 dimensiones que permiten tareas de verificación e identificación de hablante mediante similitud coseno. No es un modelo generativo: es un extractor de características de audio que se integra en pipelines biométricos o de diarización.

El modelo emplea una arquitectura Conformer de tamaño pequeño (`small`) con pooling temporal atento (ATP) y se entrena con la función de pérdida GE2E softmax (centroides exactos leave-one-out), siguiendo las formulaciones descritas en los papers arXiv:1710.10467 y arXiv:2202.12163. Está escrito en JAX/Flax y se distribuye con pesos en SafeTensors y formato nativo `flax_model.msgpack`.

Es un checkpoint de ablación controlada (etiqueta Tier 1 del FlaxSpeaker Ablation Zoo): se ha entrenado sobre un subconjunto reducido de LibriSpeech (232 hablantes, 5.788 enunciados) durante 2.400 pasos (~13,27 épocas) en CPU. Su relevancia es metodológica: sirve para comparaciones relativas reproducibles dentro del benchmark del proyecto, no como modelo de estado del arte para producción. El autor advierte explícitamente que no reproduce los resultados a gran escala de los papers originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (`small`) con pooling ATP (Attentive Temporal Pooling) |
| Parametros totales | 2.029.894 (encoder + cabecera de scoring; excluye clasificadores de entrenamiento) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada por recortes variables de 90-180 frames) |
| Tipos de cuantizacion | no disponible (pesos publicados en SafeTensors y msgpack nativo) |
| Idiomas soportados | no disponible (entrenado solo con LibriSpeech, inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`) y Flax/msgpack (`flax_model.msgpack`) |

Datos adicionales: dimensión de salida de embeddings de 192, frontend de audio de 80 dimensiones de Mel en escala logarítmica natural a 16.000 Hz con VAD a nivel de frame y CMVN, objetivo de entrenamiento GE2E softmax, scorer de verificación por similitud coseno.

## Arquitectura y entrenamiento

La red es un Conformer pequeño con pooling temporal atento (ATP, repurposed del paper de identificación de idioma arXiv:2202.12163). El pipeline de audio aplica un frontend de 80 características Mel logarítmicas a 16 kHz, detecta voz con un VAD por frame y normaliza con CMVN. El entrenamiento usa recortes de longitud variable U(90, 180) frames con máscara de validez exacta, lotes de 32 utterances (8 hablantes x 4 utterances), 2.400 pasos con warmup de 240, semilla 42 y margen de seguridad de +2 épocas. Los datos son únicamente LibriSpeech: 232 hablantes y 5.788 utterances, aproximadamente 13,27 épocas. No se reporta RLHF, DPO ni ajuste por preferencias; el objetivo es puramente discriminativo con pérdida GE2E softmax.

El modelo implementa una reimplementación from-scratch en JAX/Flax basada solo en papers publicados (GE2E, Dr-Vectors, ATP y PFAS), sin código ni datos propietarios. La innovación relevante es de reproducibilidad: se documenta un fingerprint de pérdida en el paso 0 (2,2379 con recortes variables), la variación entre semillas (desviación estándar de EER 1-utt de 0,08-0,41 % absoluto entre semillas 0-2) y el intervalo de confianza bootstrap al 95 % (semiancho ~0,8 %).

## Capacidades

- Extracción de embeddings de hablante de 192 dimensiones a partir de audio a 16 kHz.
- Verificación de hablante (1:1) mediante similitud coseno entre embeddings.
- Identificación de hablante (1:N) comparando el embedding contra una galería de referencia.
- Puntuación con cabeceras GE2E `w,b`, Dr-Vector o PFAS según el checkpoint.
- Procesamiento de audio con recortes de longitud variable y máscara de validez.
- Métricas de evaluación disponibles: EER, min-DCF y ROC-AUC.
- No soporta generación de texto, tool calling, agentes, visión ni razonamiento multi-step: es estrictamente un extractor de características de audio.

## Casos de uso

- Verificación de acceso por voz en aplicaciones internas: comparar el embedding del usuario con una plantilla de referencia mediante coseno; adecuado para pruebas de concepto y validación de pipelines de identificación.
- Diarización y agrupación de grabaciones: generar embeddings por segmento y agrupar con clustering para etiquetar intervenciones en reuniones o entrevistas.
- Benchmark comparativo de arquitecturas: usar este checkpoint como referencia controlada en tablas de ablación frente a otros modelos del FlaxSpeaker Ablation Zoo, con métricas reproducibles y semilla fijada.
- Investigación en pérdidas de verificación: evaluar el efecto de GE2E softmax frente a Dr-Vector o PFAS manteniendo constante el backbone Conformer small.
- Validación de frontends de audio: probar variantes de VAD, Mel logarítmico y CMVN sobre un modelo ligero (2 M de parámetros) que se ejecuta en CPU.
- Telemetría de calidad de datasets: medir la separabilidad entre hablantes de un corpus (LibriSpeech, CN-Celeb, VoxCeleb) antes de entrenar modelos mayores.
- Prototipos educativos de biometría de voz: demostrar el flujo completo desde audio PCM hasta decisión de verificación con umbral coseno.

## Benchmarks y rendimiento

| Etapa | EER 1-utt | EER 3-utt |
|---|---|---|
| Paso 400 | 19,50 % | 14,80 % |
| Paso 2000 (rodilla) | 12,40 % | 7,50 % |
| Paso 2400 (final) | 12,07 % | 7,50 % |
| Universal Pooled final | 20,20 % | 16,93 % |

Los resultados corresponden a evaluación in-domain sobre el subconjunto de LibriSpeech del benchmark. Como referencia, el autor cita ECAPA-TDNN publicado con ~0,9 % EER en VoxCeleb1-O entrenado con VoxCeleb2-dev, y sistemas sub-1M de parámetros con ~2 % (EfficientTDNN, 2022); advierte que estos valores no son comparables porque este checkpoint se entrena sobre 232 hablantes frente a los 5.994 hablantes y ~1,1 M de utterances de VoxCeleb2-dev. No se han publicado resultados de MMLU, HumanEval ni GSM8K porque el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 2.029.894 parámetros (unos 8 MB en fp32, ~4 MB en fp16); el cuello de botella es el frontend de audio, no la VRAM.
- GPU recomendadas: cualquier GPU moderna o CPU; el autor entrenó en un puesto de trabajo con CPU.
- Cabe en GPU consumer: sí, holgadamente en cualquier RTX o iGPU con soporte JAX.
- Opciones de despliegue: FlaxSpeaker (JAX/Flax), formato TFLite (etiqueta `tflite`), SafeTensors y msgpack nativo; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un encoder de ~2 M de parámetros, la latencia esperada es del orden de milisegundos por segmento en CPU, pero no consta dato medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | EER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ls_conformer_small_ge2e` (este) | 2,03 M | 90-180 frames | 12,07 % (1-utt, LibriSpeech 232 spk) | Apache 2.0 | Hugging Face (FlaxSpeaker) |
| ECAPA-TDNN (referencia del autor) | decenas de millones | no disponible | ~0,9 % en VoxCeleb1-O | según implementación | implementaciones públicas diversas |
| EfficientTDNN sub-1M | <1 M | no disponible | ~2 % | no disponible | citado en paper (Wang et al., 2022) |
| Otros checkpoints FlaxSpeaker Ablation Zoo | 55 modelos, tamaños variables | según backbone | métricas internas de ablación | Apache 2.0 | HF Collections de wq2012 |

La comparación directa con los sistemas publicados no es válida por la diferencia de corpus de entrenamiento (232 hablantes frente a miles), tal como subraya la model card.

## Limitaciones y advertencias

- No es un producto oficial de Google; es una reimplementación comunitaria en JAX/Flax basada en papers.
- Es un checkpoint de ablación Tier 1 entrenado sobre 232 hablantes; los EER de 12,07 % (1-utt) y 7,50 % (3-utt) están lejos de sistemas de producción (~0,9 % en VoxCeleb1-O).
- No debe usarse como modelo de estado del arte; el uso previsto es comparación controlada dentro del benchmark del proyecto.
- El frontend no es un `AutoFeatureExtractor` de Hugging Face: requiere `flaxspeaker.AudioFrontend` con 80 Mel logarítmico, VAD y CMVN.
- El entrenamiento se hizo solo con LibriSpeech (inglés); el comportamiento en otros idiomas o acentos no está evaluado.
- Riesgo de alucinación no aplica por ser un extractor; sí aplica riesgo de falsos positivos/negativos en verificación con umbrales no calibrados fuera del dominio.
- Posibles sesgos derivados de la distribución de LibriSpeech (lectura de audiolibros, desbalance de género y acento).
- Licencia Apache 2.0: permite uso comercial, pero conviene citar los papers de referencia y validar el rendimiento antes de llevarlo a producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/ls_conformer_small_ge2e
- Colección FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Colección principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
