# wq2012/cn_conformer_small_dr_vectors

## Resumen

`cn_conformer_small_dr_vectors` es un modelo de extracción de embeddings de locutor (speaker embeddings) desarrollado por wq2012 dentro del proyecto FlaxSpeaker, una reimplementación desde cero en JAX/Flax de algoritmos de verificación e identificación de locutor publicados en la literatura (GE2E, Dr-Vectors, ATP y PFAS). El modelo no genera texto: recibe audio y produce un vector de 192 dimensiones que representa la identidad de la voz, pensado para tareas de verificación (¿son la misma persona?) y reconocimiento (¿quién habla?) de locutores.

La arquitectura combina un backbone Conformer de tamaño "small" con pooling temporal atento (ATP) y una cabeza de scoring Dr-Vector reducida. Se entrenó exclusivamente sobre CN-Celeb2 (119 locutores, 2.909 enunciados) durante 1.600 pasos, lo que lo convierte en un checkpoint de referencia para comparaciones relativas dentro del benchmark de FlaxSpeaker, no en un modelo de producción a gran escala.

Es relevante ahora porque ofrece una implementación completamente abierta (Apache 2.0, pesos en safetensors y msgpack) de un pipeline de speaker recognition en el ecosistema JAX, un nicho donde la mayoría de los modelos disponibles están en PyTorch. Con solo ~2,09 millones de parámetros de inferencia, es un punto de partida ligero y reproducible para experimentación e integración en sistemas de diarización o autenticación por voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (small) + pooling temporal ATP + cabeza de scoring Dr-Vector |
| Parametros totales | 2.088.007 (encoder + cabeza de scoring; excluye pesos del clasificador de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa recortes de audio de 90 a 180 frames) |
| Tipos de cuantizacion | No disponible (pesos en safetensors y msgpack; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | No disponible como lista; entrenado solo con CN-Celeb2 (chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, flax_model.msgpack |
| Dimension del embedding de salida | 192 |
| Frontend de audio | Mel log-natural de 80 dims a 16 kHz + VAD por energia + CMVN |
| Libreria | flaxspeaker (JAX/Flax) |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo usa un backbone Conformer de configuracion "small" sobre features Mel de 80 dimensiones extraidas a 16 kHz, con deteccion de actividad de voz (VAD) a nivel de frame y normalizacion CMVN. Sobre las representaciones del encoder se aplica un pooling temporal atento (ATP), tomado de un paper de identificacion de idioma, que agrega la secuencia en un unico vector de 192 dimensiones. La verificacion se realiza con una variante reducida de Dr-Vector: sin separacion base/side-info, con MLP oculto (128, 64) con ReLU y LayerNorm y un peso residual fijo de 0,25.

El objetivo de entrenamiento es un Extended-Set Softmax mezclado (0,50 row-softmax + 0,50 extended-set con desplazamiento de logit -log N), una variante propia del autor respecto a la ecuacion original del paper. El entrenamiento se hizo en una estacion de trabajo con CPU, semilla 42, con 1.600 pasos de gradiente y mini-batches de 32 enunciados (8 locutores x 4 enunciados), lo que equivale a unas 17,60 epocas sobre las 2.909 utterances de CN-Celeb2 (119 locutores). Los recortes de audio son de longitud variable U(90, 180) frames con mascara de validez exacta.

## Capacidades

- Extraccion de embeddings de locutor de 192 dimensiones a partir de audio.
- Verificacion de locutor (comparacion 1:1 mediante puntuacion Dr-Vector).
- Identificacion de locutor y reconocimiento cerrado/abierto sobre un conjunto de referencia.
- Scoring con PFAS (Parameter-Free Attentive Scoring) como alternativa de verificacion.
- Procesamiento de audio de longitud variable con VAD y CMVN integrados en el frontend.
- Salida compatible con metricas EER, minDCF y ROC-AUC para evaluacion.
- No soporta generacion de texto, tool calling, agentes ni capacidades multimodales mas alla del audio.
- No se documentan modos de razonamiento, thinking mode ni soporte multilingue explicito.

## Casos de uso

- Verificacion de identidad por voz en autenticacion telefonica: el modelo genera un embedding de 192 dims por utterance y se compara contra el vector de referencia del usuario mediante la cabeza Dr-Vector, adecuado por su bajo coste computacional (~2M parametros).
- Diarizacion de reuniones: extraer embeddings por segmento y agrupar por similitud coseno para separar interlocutores en grabaciones de pocos participantes, aprovechando el frontend VAD integrado.
- Control de calidad de datasets de voz: detectar utterances mal etiquetadas o duplicadas comparando embeddings dentro de un corpus, usando EER como umbral de decision.
- Prototipado e investigacion en JAX: servir como baseline reproducible en Flax para comparar variantes de pooling (ATP vs. estadisticas) o de funciones de perdida (softmax extendido vs. GE2E puro).
- Pruebas de regresion en pipelines de audio: integrar el checkpoint en CI para verificar que cambios en el frontend o en el encoder no degradan las metricas archivadas en `eval_results.json`.
- Sistemas embebidos o edge: al caber en CPU y tener un repo de 0,1 GB, puede desplegarse en dispositivos con recursos limitados para tareas de "quien habla" en local.
- Generacion de caracteristicas para modelos downstream: usar los embeddings como entrada para clasificadores de emocion, edad o genero entrenados aparte.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre CN-Celeb2 (in-domain), EER en porcentaje:

| Punto de entrenamiento | 1-utt EER | 3-utt EER |
|---|---|---|
| Paso 400 | 24,60 % | 21,90 % |
| Paso 1400 (rodilla) | 25,10 % | 20,70 % |
| Paso 1600 (final) | 24,53 % | 20,80 % |
| Universal Pooled final | 28,91 % | 25,57 % |

El autor indica ademas que la desviacion estandar entre semillas 0-2 del EER pooled 1-utt es de 0,08-0,41 % absoluto, y que el intervalo de confianza bootstrap al 95 % con 8.000 ensayos tiene una semianchura de ~0,8 %. Como referencia externa, el autor cita ECAPA-TDNN sobre VoxCeleb2-dev con ~0,9 % EER en VoxCeleb1-O y sistemas sub-1M de parametros con ~2 % EER (EfficientTDNN, 2022), pero advierte que este checkpoint no es comparable por haber sido entrenado con solo 119 locutores.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 para los ~2,09M parametros de inferencia; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte JAX/CUDA; no requiere A100 ni H100. Funciona tambien en CPU (el propio checkpoint se entreno en CPU).
- Cabe en GPU consumer: si, incluidas GTX 1050, RTX 3060, RTX 4090 y similares; el cuello de botella es el frontend de audio, no el modelo.
- Opciones de despliegue: libreria `flaxspeaker` (PyPI) sobre JAX/Flax; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrenamiento | EER reportado | Licencia | Framework |
|---|---|---|---|---|---|
| cn_conformer_small_dr_vectors | 2,09 M | CN-Celeb2, 119 locutores | 24,53 % (1-utt, in-domain) | Apache 2.0 | JAX/Flax |
| ECAPA-TDNN (Desplanques et al., 2020) | ~20 M (tipico) | VoxCeleb2-dev, 5.994 locutores | ~0,9 % en VoxCeleb1-O | Codigo abierto (varia) | PyTorch |
| EfficientTDNN (Wang et al., 2022) | <1 M | VoxCeleb2-dev | ~2 % en VoxCeleb1-O | No disponible | PyTorch |

La comparacion directa no es valida en terminos absolutos: el checkpoint de FlaxSpeaker se entrena sobre un corpus mucho menor y su EER refleja la diversidad limitada de locutores, no una deficiencia arquitectonica. La comparativa debe interpretarse como referencia de orden de magnitud.

## Limitaciones y advertencias

- Entrenado solo con CN-Celeb2 (119 locutores, 2.909 utterances): el EER absoluto (~20-25 %) esta muy lejos de sistemas industriales y no debe usarse como indicador de calidad en produccion.
- No es un producto oficial de Google; es una reimplementacion independiente basada solo en papers publicados.
- El autor advierte explicitamente que no es una reproduccion a gran escala de los resultados de los papers originales.
- Riesgo de sobreajuste al dominio chino y a condiciones acusticas de CN-Celeb2; el rendimiento fuera de dominio no esta documentado.
- El frontend de audio no es un `AutoFeatureExtractor` de Hugging Face: requiere usar `flaxspeaker.AudioFrontend`, lo que complica la integracion con pipelines estandar.
- Licencia Apache 2.0 permite uso comercial, pero sin garantias ni soporte.
- No se documentan sesgos demograficos ni evaluaciones de equidad por genero, edad o acento.
- La informacion sobre cuantizacion y despliegue en entornos de produccion es inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/cn_conformer_small_dr_vectors
- Coleccion FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP (pooling): https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
