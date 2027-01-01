# wq2012/univ_lstm_small_ge2e

## Resumen

`univ_lstm_small_ge2e` es un modelo de extraccion de embeddings de locutor (speaker embeddings) desarrollado por el usuario `wq2012` dentro del proyecto FlaxSpeaker, una reimplementacion desde cero en JAX/Flax de algoritmos clasicos de reconocimiento de locutor. El modelo combina un backbone LSTM de tamano "small" con pooling temporal por atencion (`asp`) y un objetivo de entrenamiento GE2E softmax con centroides leave-one-out, produciendo vectores de 192 dimensiones que se comparan por similitud coseno para tareas de verificacion e identificacion de locutor.

El checkpoint pertenece al "FlaxSpeaker Ablation Zoo" (Tier 1), un conjunto de 55 modelos entrenados sobre un subconjunto controlado de 381 locutores y 9.447 enunciados (LibriSpeech + CN-Celeb2 + VoxCeleb1) para experimentos de ablacion, no para produccion. Con 1.710.914 parametros de inferencia y un repositorio de 0,1 GB, esta disenado para comparaciones relativas controladas dentro del benchmark del proyecto, no para igualar el rendimiento de sistemas como ECAPA-TDNN entrenados sobre VoxCeleb2-dev completo.

Su relevancia actual es metodologica: sirve como referencia reproducible en JAX/Flax, con fronteras de error documentadas (EER agrupado de 19,14% en 1-utterance y 14,87% en 3-utterance), lo que permite a desarrolladores e investigadores medir contribuciones arquitectonicas de forma aislada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM (tamano `small`) con pooling temporal por atencion (`asp`) |
| Parametros totales | 1.710.914 (encoder + cabeza de scoring; excluye pesos del clasificador de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa ventanas de audio de 90 a 180 frames con mascara de validez variable) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y msgpack; sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (modelo independiente del idioma; corpus multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), Flax msgpack (`flax_model.msgpack`), tflite |
| Dimension del embedding | 192 |
| Funcion de puntuacion | Similitud coseno |
| Objetivo de entrenamiento | GE2E softmax (Wan et al. 2018, Eq. 6, centroides leave-one-out exactos) |
| Frontend de audio | 80-dim Mel en logaritmo natural a 16 kHz + VAD por energia a nivel de frame + CMVN |
| Libreria | flaxspeaker (JAX/Flax) |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo es un extractor de embeddings de locutor compuesto por un frontend de audio (80 bandas Mel en logaritmo natural a 16 kHz, VAD por energia y CMVN), un backbone LSTM pequeno y un pooling temporal por atencion (`asp`, repurposed del paper de ATP sobre identificacion de idioma en streaming). La salida es un vector de 192 dimensiones, y la verificacion se realiza por similitud coseno. El objetivo de entrenamiento es GE2E softmax con centroides leave-one-out exactos, segun la formulacion de Wan et al. (2018).

El entrenamiento se realizo durante 4.600 pasos de gradiente con mini-batches de 32 enunciados (8 locutores x 4 enunciados), equivalentes a unas 15,58 epocas sobre un pool controlado de 9.447 enunciados y 381 locutores (maximo 25 enunciados por locutor) extraidos de LibriSpeech, CN-Celeb2 y VoxCeleb1, con semilla 42 y una workstation de CPU. Se uso un warmup de 460 pasos y un margen de seguridad `S_safe = X + 2 epochs`. El checkpoint fue entrenado con recortes de longitud variable `U(90, 180)` frames y mascara de validez exacta; la huella de perdida en el paso 0 (`2.1943`) coincide con la configuracion variable, lo que confirma la procedencia de los pesos publicados. El EER agrupado paso de 26,90% (1-utt) / 23,77% (3-utt) en el paso 400 a 19,14% (1-utt) / 14,87% (3-utt) en el paso 4.600.

## Capacidades

- Extraccion de embeddings de locutor de 192 dimensiones para verificacion e identificacion.
- Verificacion de locutor mediante similitud coseno entre embeddings.
- Identificacion de locutor (1:N) mediante comparacion de embeddings contra una galeria.
- Funcionamiento independiente del idioma: el corpus de entrenamiento incluye dominios en ingles (LibriSpeech, VoxCeleb1) y chino (CN-Celeb2).
- Adaptacion a duraciones variables de audio mediante mascara de validez y VAD por energia.
- Exportacion a TFLite ademas de safetensors y msgpack, lo que facilita despliegue en entornos ligeros.
- Inferencia en CPU viable por el tamano reducido (1,71M parametros).
- No dispone de tool calling, razonamiento multi-paso, capacidades de agente, vision ni audio generativo: es un modelo exclusivamente de feature extraction de audio.

## Casos de uso

- Verificacion de locutor en aplicaciones de control de acceso: se extrae el embedding de una muestra de voz y se compara por similitud coseno con el embedding registrado del usuario; la ventana de 90-180 frames permite decidir con grabaciones breves.
- Identificacion de locutor en grabaciones de reunion: se genera un embedding por segmento detectado por el VAD y se agrupa por locutor mediante similitud coseno para producir diarizacion simple en entornos controlados.
- Autenticacion de voz en sistemas de atencion telefonica: el modelo de 1,71M parametros puede ejecutarse en CPU en servidores de telefonia, permitiendo verificar identidad antes de derivar la llamada a un agente.
- Deteccion de suplantacion en entrevistas remotas: se comparan embeddings de la voz declarada frente a muestras de referencia para marcar discrepancias con la puntuacion coseno.
- Linea base experimental en investigacion de reconocimiento de locutor: el checkpoint permite reproducir ablaciones de backbone, pooling y funcion de perdida dentro del FlaxSpeaker Ablation Zoo, con metricas de referencia (EER, min-DCF, ROC-AUC) y desviacion entre semillas de 0,08-0,41% absoluto.
- Evaluacion comparativa de modelos pequenos en dispositivos de borde: la exportacion TFLite y el tamano reducido permiten integrar el extractor en aplicaciones moviles o embebidas para tareas de verificacion local sin conexion.
- Analisis de calidad de datasets de voz: los embeddings sirven para detectar duplicados o locutores solapados entre subconjuntos antes de entrenar otros modelos.

## Benchmarks y rendimiento

Metricas publicadas en la model card (EER agrupado "Universal Pooled EER" sobre el split de validacion del benchmark):

| Metrica | Paso 400 | Paso 4.000 | Paso 4.600 (final) |
|---|---|---|---|
| EER 1-utterance | 26,90% | 19,34% | 19,14% |
| EER 3-utterance | 23,77% | 15,40% | 14,87% |

Datos adicionales de fiabilidad reportados: desviacion estandar entre semillas 0-2 de 0,08-0,41% absoluto en EER agrupado 1-utt, e intervalo de confianza bootstrap del 95% (8.000 ensayos) de aproximadamente 0,8%. La perdida en el paso 0 fue de 2,1943 con recortes variables `U(90, 180)`. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks estandar de reconocimiento de locutor (VoxCeleb1-O) para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB. Con 1.710.914 parametros, los pesos ocupan aproximadamente 6,8 MB en FP32 y unos 3,4 MB a 16 bits; el frontend Mel y los buffers de audio son el factor dominante.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (RTX 3060, RTX 4090) o incluso iGPU es suficiente. El entrenamiento de este checkpoint se realizo en una workstation de CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer y tambien en CPU y dispositivos moviles via TFLite.
- Opciones de despliegue: libreria `flaxspeaker` (JAX/Flax), formato safetensors y `flax_model.msgpack` para entornos Flax/JAX, y TFLite para entornos ligeros o moviles. No consta soporte nativo en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | EER de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/univ_lstm_small_ge2e` | 1,71M | ventanas de 90-180 frames | 19,14% (1-utt) / 14,87% (3-utt) sobre split propio de 381 locutores | Apache 2.0 | Hugging Face (`flaxspeaker`) |
| ECAPA-TDNN (Desplanques et al., 2020) | ~6,2M (tipico) | no disponible | ~0,9% en VoxCeleb1-O completo | no disponible | referencias academicas, implementaciones comunitarias |
| EfficientTDNN (Wang et al., 2022) | <1M | no disponible | ~2% en VoxCeleb1-O completo | no disponible | referencias academicas |

La comparacion no es directamente equivalente: los checkpoints de FlaxSpeaker estan entrenados sobre 381 locutores (<=25 enunciados/locutor), frente a los 5.994 locutores y ~1,1M enunciados de VoxCeleb2-dev. Las cifras de los sistemas ECAPA-TDNN y EfficientTDNN provienen de la model card como orientacion, no de una evaluacion con este modelo.

## Limitaciones y advertencias

- El propio autor indica que este checkpoint es de ablacion, no de produccion: pertenece al Tier 1 Controlled Zoo y debe usarse para comparaciones relativas dentro del benchmark FlaxSpeaker.
- La diversidad de locutores de entrenamiento (381) acota el EER absoluto: 19,14% en 1-utt y 14,87% en 3-utt, muy lejos de los sistemas entrenados sobre miles de locutores.
- Riesgo de sesgo por el corpus: el pool combina LibriSpeech, CN-Celeb2 y VoxCeleb1; la cobertura de acentos, idiomas y condiciones acusticas fuera de esos dominios no esta documentada.
- El modelo es independiente del idioma, pero no se han publicado metricas desglosadas por idioma, genero o condicion acustica, por lo que el sesgo por subgrupo es desconocido.
- El frontend no es un `AutoFeatureExtractor` de Hugging Face: requiere `flaxspeaker.AudioFrontend` (80-dim Mel en logaritmo natural a 16 kHz, VAD por energia y CMVN). Usar otro frontend invalida los resultados.
- La ventana de entrenamiento es de 90 a 180 frames con mascara de validez exacta; audios muy cortos, muy largos o con multiples locutores solapados degradaran la calidad del embedding.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; el aviso del autor aclara que no es un producto oficialmente soportado por Google.
- La varianza entre semillas y el intervalo bootstrap (~0,8% absoluto) implican que diferencias menores entre checkpoints no son estadisticamente significativas.
- No disponer de formatos de cuantizacion publicados limita el despliegue en entornos que esperen GGUF o ONNX; solo constan safetensors, msgpack y TFLite.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/univ_lstm_small_ge2e
- Coleccion FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
- Paper asociado en la model card: https://arxiv.org/abs/2612.45261
