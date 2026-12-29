# wq2012/univ_lstm_small_ge2e

## Resumen

`univ_lstm_small_ge2e` es un modelo de extraccion de embeddings de locutor (speaker embeddings) desarrollado por el usuario `wq2012` dentro del proyecto FlaxSpeaker, una reimplementacion desde cero en JAX/Flax de algoritmos clasicos de reconocimiento de locutor. El modelo combina un backbone LSTM de tamano pequeno con pooling temporal ASP (attentive temporal pooling) y se entrena con la funcion de perdida GE2E softmax (Wan et al., 2018, ecuacion 6, con centroides leave-one-out exactos), produciendo vectores de 192 dimensiones que se comparan mediante similitud coseno para tareas de verificacion e identificacion de locutor.

Es un checkpoint de ablacion ("paper ablation checkpoint", Tier 1 Controlled Zoo) entrenado sobre un subconjunto controlado de 9.447 utterances de 381 locutores procedentes de LibriSpeech, CN-Celeb2 y VoxCeleb1, durante 4.600 pasos (~15,58 epocas) con semilla 42. Con 1.710.914 parametros de inferencia y un repositorio de 0,1 GB, esta pensado para comparaciones relativas controladas dentro del benchmark de FlaxSpeaker, no como modelo de produccion ni como reproduccion a gran escala de los resultados publicados en los papers.

Su relevancia actual es metodologica: sirve como punto de referencia reproducible y ligero para investigacion de verificacion de locutor, experimentos de ablacion de arquitecturas y despliegue en entornos con recursos muy limitados, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone LSTM (`small`) + pooling temporal ASP; extraccion de caracteristicas de audio (80-dim log-Mel @ 16 kHz, VAD por energia por frame y CMVN) fuera del modelo |
| Parametros totales | 1.710.914 (encoder + cabeza de scoring; excluye pesos de clasificador solo de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio para embeddings; entrenado con recortes variables `U(90, 180)` frames) |
| Tipos de cuantizacion | No disponible (pesos en safetensors/msgpack; tag `tflite` indica exportacion, sin detalles de cuantizacion) |
| Idiomas soportados | No disponible (entrenado con audio multilingue de LibriSpeech, CN-Celeb2 y VoxCeleb1, pero la model card no lista idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` y `flax_model.msgpack` (Flax Msgpack); tag `tflite` |
| Objetivo de entrenamiento | GE2E softmax (centroides leave-one-out exactos) |
| Scorer de verificacion | Similitud coseno |
| Dimension del embedding | 192 |
| Libreria | `flaxspeaker` (JAX/Flax) |
| Metadatos de evaluacion | Metricas `eer`, `min_dcf`, `roc_auc` |

## Arquitectura y entrenamiento

El modelo usa un backbone LSTM de tamano pequeno con pooling temporal ASP (attentive temporal pooling, repurposeado del paper de identificacion de idioma Conformer streaming, arXiv:2202.12163) y una cabeza GE2E softmax con centroides leave-one-out exactos. La reimplementacion en JAX/Flax sigue los papers GE2E (arXiv:1710.10467), Dr-Vectors (arXiv:2104.01989), ATP (arXiv:2202.12163) y PFAS (arXiv:2203.05642). La frontend de audio extrae 80 coeficientes log-Mel naturales a 16 kHz con VAD por energia por frame y CMVN; no es un `AutoFeatureExtractor` de Hugging Face.

El entrenamiento se realizo en una estacion de trabajo con CPU: 4.600 pasos de gradiente con minilotes de 32 utterances (8 locutores x 4 utterances), warmup de 460 pasos, margen de seguridad `S_safe = X + 2` epocas y ~15,58 epocas sobre el pool controlado de 9.447 utterances y 381 locutores, semilla 42. Los recortes de entrenamiento fueron variables `U(90, 180)` frames con mascara exacta de validez, coherente con `variable_length_training: true` en la configuracion. El EER agregado universal evoluciono de 26,90 % (1-utt) / 23,77 % (3-utt) en el paso 400 a 19,34 % / 15,40 % en el paso 4.000 y 19,14 % / 14,87 % en el paso 4.600, con desviacion estandar entre semillas 0-2 de 0,08-0,41 % absoluto y un intervalo de confianza bootstrap del 95 % de ~0,8 %.

## Capacidades

- Generacion de embeddings de locutor de 192 dimensiones para verificacion (misma persona o no) e identificacion de locutor.
- Extraccion de caracteristicas de audio con frontend integrado en la libreria: 80-dim log-Mel @ 16 kHz, VAD por energia por frame y CMVN.
- Scoring por similitud coseno, adecuado para comparaciones directas y busqueda por similitud en indices vectoriales.
- Soporte de multi-utterance enrollment (se evalua tanto 1-utt como 3-utt) mediante agregacion de embeddings/centroides.
- Entrenado en un pool multi-dominio (LibriSpeech, CN-Celeb2, VoxCeleb1), lo que aporta cierta robustez a dominios distintos sin garantias de idioma especifico.
- Objetivos y cabezas de investigacion asociadas disponibles en el ecosistema del proyecto (GE2E, Dr-Vector, PFAS).
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multimodales mas alla del audio.

## Casos de uso

- Verificacion de identidad por voz en aplicaciones de acceso restringido: el modelo produce un embedding de 192 dimensiones que se compara con el perfil enrolado mediante similitud coseno, permitiendo autenticacion sin dependencias de modelos grandes.
- Investigacion comparativa y ablacion de arquitecturas: al ser un checkpoint de control en el FlaxSpeaker Ablation Zoo, permite medir el impacto de pooling, objetivos de perdida y tamano de backbone con presupuestos de entrenamiento identicos.
- Agrupacion y diarizacion basica offline: los embeddings permiten clusterizar segmentos de audio de una reunion o llamada por locutor en pipelines de analisis de conversaciones.
- Indexacion y busqueda de audio por voz en archivos: generacion de embeddings de cada segmento y almacenamiento en un indice vectorial para recuperacion por similitud.
- Validacion de pipelines en entornos de recursos limitados: con ~1,7 M de parametros y 0,1 GB de repositorio, es viable en CPU y en dispositivos embebidos (tag `tflite`) para prototipos y pruebas de integracion.
- Benchmark de telemetria y quality gates: uso como linea base fija en CI para detectar regresiones de procesado de audio (frontend, VAD, CMVN) antes de entrenar modelos mayores.
- Deteccion de duplicados en corpus de audio: identificar grabaciones duplicadas o del mismo locutor en conjuntos de datos de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card ofrece cifras de EER de la trayectoria de entrenamiento sobre el banco de pruebas controlado:

| Metrica | Paso 400 | Paso 4.000 | Paso 4.600 (final) |
|---|---|---|---|
| EER universal, 1-utt | 26,90 % | 19,34 % | 19,14 % |
| EER universal, 3-utt | 23,77 % | 15,40 % | 14,87 % |

Como referencia del paper citado (no de este modelo): sistemas ECAPA-TDNN entrenados en VoxCeleb2-dev alcanzan ~0,9 % de EER en la lista completa VoxCeleb1-O (Desplanques et al., 2020), y sistemas con menos de 1 M de parametros ~2 % (Wang et al., EfficientTDNN, 2022). Esta diferencia se debe a la diversidad de locutores del corpus de entrenamiento (381 frente a 5.994 y ~1,1 M de utterances en VoxCeleb2-dev).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con ~1,7 M de parametros (unos pocos MB en fp32), el modelo cabe en CPU y en cualquier GPU domestica.
- GPU recomendadas: no requiere GPU dedicada; se ha entrenado e inferido en estacion de trabajo CPU. Cualquier GPU (RTX 3060 o superior) acelera la extraccion por lotes, pero no es necesaria.
- Cabe en consumer GPU: si, sobradamente, incluso en dispositivos moviles aquitectonicamente hablando (segun tag `tflite`).
- Opciones de despliegue: libreria `flaxspeaker` (JAX/Flax), carga de pesos `model.safetensors` o `flax_model.msgpack`; exportacion a TFLite segun el tag del repositorio. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/embedding | Rendimiento EER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/univ_lstm_small_ge2e` | 1.710.914 | Embedding de 192 dims | 19,14 % (1-utt) / 14,87 % (3-utt) en su pool de 381 locutores | Apache 2.0 | Hugging Face |
| ECAPA-TDNN (Desplanques et al., 2020) | No disponible | No disponible | ~0,9 % en VoxCeleb1-O (VoxCeleb2-dev) | No disponible en la informacion | Paper |
| EfficientTDNN <1M (Wang et al., 2022) | <1 M | No disponible | ~2 % | No disponible en la informacion | Paper |

La comparacion directa no es equivalente: los modelos de referencia se entrenaron en corpus con miles de locutores, mientras que este checkpoint usa 381 locutores y ~9.447 utterances; las cifras de EER no son directamente trasladables.

## Limitaciones y advertencias

- Checkpoint de ablacion: no es un modelo de produccion; la model card remite a los seis flagships de datos completos de la coleccion principal de FlaxSpeaker para uso real.
- Rendimiento limitado por la diversidad de entrenamiento: 381 locutores y 9.447 utterances, con EER del ~19 % en 1-utt; no debe usarse como referencia de estado del arte.
- Sesgos: el pool procede de LibriSpeech, CN-Celeb2 y VoxCeleb1, con posibles sesgos de acento, idioma, genero y calidad de grabacion de dichos corpus; la model card no lista idiomas soportados.
- Riesgo de alucinacion en el sentido de falsos positivos/negativos: los umbrales de similitud coseno deben calibrarse por dominio, ya que el EER de ~15-19 % implica tasas de error altas fuera del banco de evaluacion controlado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card advierte explicitamente que "no es un producto oficialmente soportado de Google" y que es una reimplementacion no oficial.
- Caveat de reproducibilidad: los pesos liberados usan recortes variables `U(90, 180)` frames; evaluar con recortes fijos de 180 frames no reproduce las metricas archivadas. La huella de perdida en paso 0 se conserva para verificar coincidencia.
- La frontend de audio no es un `AutoFeatureExtractor` de Hugging Face, por lo que los pipelines estandar de audio de Transformers no funcionan sin adaptador.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wq2012/univ_lstm_small_ge2e
- Coleccion FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- GE2E (Wan et al., 2018): https://arxiv.org/abs/1710.10467
- Dr-Vectors (2021): https://arxiv.org/abs/2104.01989
- ATP (2022): https://arxiv.org/abs/2202.12163
- PFAS (2022): https://arxiv.org/abs/2203.05642
