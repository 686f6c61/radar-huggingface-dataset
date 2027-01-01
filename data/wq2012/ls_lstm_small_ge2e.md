# wq2012/ls_lstm_small_ge2e

## Resumen

`ls_lstm_small_ge2e` es un modelo de extraccion de embeddings de locutor (speaker embeddings) desarrollado por el usuario `wq2012` dentro del proyecto FlaxSpeaker, una reimplementacion desde cero en JAX/Flax de algoritmos de reconocimiento de locutor publicados en la literatura (GE2E, Dr-Vectors, ATP y PFAS). El modelo recibe audio y devuelve un vector de 192 dimensiones que representa la identidad del hablante, pensado para tareas de verificacion y reconocimiento de locutor mediante similitud coseno.

Se trata de un checkpoint de ablacion de la "Tier 1 Controlled Zoo": un LSTM de tamano pequeno (1.710.914 parametros de inferencia) entrenado con la perdida GE2E softmax sobre un subconjunto controlado de LibriSpeech (232 locutores, 5.788 enunciados, 2.400 pasos, aproximadamente 13,27 epocas). Su relevancia es metodologica: sirve para comparaciones relativas controladas dentro del benchmark FlaxSpeaker, no como modelo estado del arte para produccion (el propio autor recomienda los seis modelos "flagship" de datos completos para uso productivo).

La ficha se publica bajo licencia Apache 2.0, con pesos en safetensors y Flax msgpack, y el frontend de audio (Mel logaritmico de 80 dimensiones a 16 kHz con VAD por energia y CMVN) debe gestionarse mediante la libreria `flaxspeaker`, no mediante un `AutoFeatureExtractor` estandar de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM (backbone `lstm` variante `small`) con pooling temporal `asp` (attentive statistics/attentive pooling) y cabeza de scoring |
| Parametros totales | 1.710.914 (parametros de inferencia: encoder + cabeza de scoring, excluyendo pesos de clasificador solo de entrenamiento); metadatos del Hub: 1.710.912 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No es un modelo de contexto textual; entrenado con recortes variables de audio de U(90, 180) frames |
| Tipos de cuantizacion | No disponible (pesos safetensors en precision de entrenamiento; no se documentan cuantizaciones formales) |
| Idiomas soportados | No disponible (idiomas no declarados; datos de entrenamiento en LibriSpeech, fundamentalmente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y Flax msgpack (`flax_model.msgpack`) |

Otros datos tecnicos relevantes:

| Parametro | Valor |
|---|---|
| Dimension de embedding de salida | 192 |
| Objetivo de entrenamiento | GE2E softmax (Wan et al. 2018, Eq. 6; centroides leave-one-out exactos) |
| Scorer de verificacion | Similitud coseno |
| Frontend de audio | Mel logaritmico natural de 80 dimensiones a 16.000 Hz + VAD por energia a nivel de frame + CMVN |
| Libreria | flaxspeaker (JAX/Flax), etiqueta tflite en el Hub |
| Pipeline | feature-extraction |
| Datos de entrenamiento | LibriSpeech (232 locutores, 5.788 enunciados) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de red LSTM pequena con pooling temporal atencional tipo ASP sobre representaciones Mel de 80 dimensiones. La cabeza de entrenamiento implementa la perdida GE2E softmax con centroides leave-one-out exactos, una formulacion clasica para aprendizaje metrico de embeddings de locutor en el que cada embedding se optimiza respecto a los centroides de los demas enunciados del mismo locutor y de los de otros locutores en el minibatch. El scoring de verificacion se realiza por similitud coseno entre embeddings.

El entrenamiento se llevo a cabo en una estacion de trabajo con CPU, semilla 42, durante 2.400 pasos de gradiente con minibatches de 32 enunciados (8 locutores x 4 enunciados), aproximadamente 13,27 epocas sobre 5.788 enunciados de LibriSpeech (232 locutores), con un margen de seguridad de 2 epocas (`S_safe = X + 2`) y warmup de 240 pasos. Se usaron recortes de longitud variable U(90, 180) frames con mascara de validez exacta, coherentes con la configuracion publicada (`variable_length_training: true`). No se documenta RLHF ni DPO; es un modelo de embeddings entrenado con perdida metrica supervisada.

Como innovaciones tecnicas, el proyecto reutiliza ATP (attentive temporal pooling) procedente de un paper de identificacion de idioma y PFAS (parameter-free attentive scoring) para el scoring, y la implementacion Dr-Vectors. El autor enfatiza que la reimplementacion es desde cero usando solo los papers publicados, sin codigo ni datos propietarios, y que este checkpoint es un benchmark de corpus pequeno, no una reproduccion a gran escala de los resultados de los papers originales.

## Capacidades

- Extraccion de embeddings de locutor de 192 dimensiones a partir de audio a 16 kHz.
- Verificacion de locutor (speaker verification) mediante similitud coseno entre embeddings.
- Reconocimiento e identificacion de locutor (speaker recognition) comparando contra embeddings de referencia.
- Adecuado para comparaciones relativas controladas en experimentos de ablacion (tier 1 del zoo).
- Pooling temporal atencional (ASP) que pondera frames informativos y VAD por energia.
- No es un modelo generativo de texto: no ofrece generacion de lenguaje, vision ni tool calling.
- No se declara soporte de agentes ni razonamiento multi-paso; el modelo es de proposito unico (feature-extraction de audio).
- No se documentan capacidades multilingues especificas ni idiomas declarados.

## Casos de uso

- Verificacion de identidad en sistemas de control de acceso: se compara el embedding de una muestra de audio con el embedding registrado del usuario y se acepta o rechaza segun un umbral de similitud coseno ajustado a la tasa de error deseada.
- Benchmark y ablacion de arquitecturas en investigacion: al ser un checkpoint controlado con presupuesto de entrenamiento fijo, sirve para medir de forma relativa el efecto de arquitectura, pooling o funcion de perdida frente a otros modelos del zoo FlaxSpeaker.
- Diarizacion basica de reuniones con pocos locutores: agrupar segmentos de audio por locutor mediante clustering de embeddings extraidos con el modelo.
- Pruebas de concepto de pipelines de audio en JAX/Flax: validar el frontend (Mel, VAD, CMVN) y el flujo de inferencia sin depender de pesos de miles de locutores.
- Deteccion de cambios de locutor en grabaciones cortas: extraer embeddings por ventana y detectar discontinuidad por caida de la similitud coseno.
- Generacion de features para clasificadores descendentes: usar los embeddings de 192 dimensiones como entrada para modelos supervisados de tarea especifica (por ejemplo, clasificacion de hablantes registrados en un dominio acotado).
- Evaluacion de metricas (EER, minDCF, ROC-AUC) en corpus pequenos: el modelo proporciona un punto de referencia reproducible para calibrar umbrales y protocolos de evaluacion.

## Benchmarks y rendimiento

El autor publica metricas EER de LibriSpeech in-domain a lo largo de la trayectoria de entrenamiento y al final:

| Etapa | EER 1-utterance | EER 3-utterances |
|---|---|---|
| Paso 400 | 20,00 % | 16,40 % |
| Paso 2000 (codo) | 14,67 % | 10,80 % |
| Paso 2400 (final) | 14,00 % | 10,20 % |
| Universal Pooled final | 21,73 % | 18,27 % |

Datos adicionales:

| Metrica / dato | Valor |
|---|---|
| Desviacion estandar entre semillas (0-2) de EER pooled 1-utt | 0,08-0,41 % absoluto |
| Intervalo de confianza bootstrap al 95 % (8.000 ensayos) | medio ancho aproximado de 0,8 % |
| Fingerprint de perdida en paso 0 (semilla de liberacion) | 2,1498 (coincide con recortes variables) |

Como referencia orientativa citada en la model card (no medidas con este modelo): sistemas ECAPA-TDNN entrenados en VoxCeleb2-dev alcanzan aproximadamente 0,9 % EER en la lista completa VoxCeleb1-O (Desplanques et al., 2020), y sistemas de menos de 1 millon de parametros alrededor del 2 % (Wang et al., EfficientTDNN, 2022). Las metricas se miden en un corpus de 381 locutores (hasta 25 enunciados por locutor), no en VoxCeleb2-dev (5.994 locutores, aproximadamente 1,1 M de enunciados).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 1.710.914 parametros de inferencia, los pesos en float32 ocupan aproximadamente 6,8 MB (unos 3,4 MB en float16), por lo que el modelo cabe en cualquier GPU consumer actual y tambien en CPU.
- GPU recomendadas: no hay recomendacion oficial; cualquier GPU (incluso integrada o CPU de estacion de trabajo) es suficiente dado el tamano. El autor lo entreno en una estacion de trabajo con CPU.
- Cabe en GPU consumer: si, con margen amplio (por ejemplo, RTX 4060, RTX 3060, RTX 4090, portatiles con GPU dedicada). Tambien es viable en CPU.
- Opciones de despliegue: libreria `flaxspeaker` (JAX/Flax); el Hub etiqueta soporte de TFLite, lo que abre despliegue en dispositivos. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ls_lstm_small_ge2e` (este modelo) | 1.710.914 de inferencia | Audio 16 kHz, recortes de 90-180 frames | EER 14,00 % (1-utt) / 10,20 % (3-utt) en LibriSpeech in-domain | Apache 2.0 | Hugging Face y GitHub (FlaxSpeaker) |
| ECAPA-TDNN (Desplanques et al., 2020) | No disponible en la informacion | Audio; corpus VoxCeleb2-dev | ~0,9 % EER en VoxCeleb1-O (dato citado en la model card) | No disponible | No disponible en la informacion |
| EfficientTDNN (Wang et al., 2022) | Menos de 1 M | Audio; corpus VoxCeleb2-dev | ~2 % EER (dato citado en la model card) | No disponible | No disponible en la informacion |
| Otros checkpoints del FlaxSpeaker Ablation Zoo (55 modelos) | Variable segun checkpoint | Audio | Variables segun checkpoint | Apache 2.0 | Coleccion FlaxSpeaker Ablation Zoo en Hugging Face |

Los datos de ECAPA-TDNN y EfficientTDNN provienen de la model card y corresponden a sistemas entrenados en corpus de miles de locutores, por lo que no son directamente comparables con este checkpoint entrenado en 232 locutores.

## Limitaciones y advertencias

- No es un producto oficial de Google, segun la exencion de responsabilidad de la model card.
- Entrenado solo con LibriSpeech (232 locutores, 5.788 enunciados) y sin datos de VoxCeleb ni otros corpus; el rendimiento fuera del dominio (acentos, ruido, telefono, otros idiomas) no esta documentado y previsiblemente sera peor.
- Destinado a comparaciones relativas controladas y tablas de ablacion; para produccion el autor remite a los modelos de datos completos del proyecto.
- El EER in-domain es alto (14,00 % en 1-utt y 10,20 % en 3-utt); no es un modelo estado del arte.
- Sesgos conocidos: no documentados explicitamente. Dado que el entrenamiento se limita a LibriSpeech, el rendimiento puede degradarse para locutores con caracteristicas poco representadas en ese corpus.
- Riesgo de alucinacion: no aplica en sentido generativo, pero los embeddings pueden producir falsos positivos o falsos negativos de verificacion si se usan umbrales mal calibrados.
- El frontend de audio no es un `AutoFeatureExtractor` estandar de Hugging Face; requiere la libreria `flaxspeaker` (Mel logaritmico de 80 dimensiones, VAD por energia, CMVN).
- La licencia Apache 2.0 permite uso comercial, a condicion de cumplir sus terminos (aviso de licencia, atribucion, aviso de cambios).
- Se desconoce el comportamiento con muestras de audio fuera de longitud de entrenamiento (recortes U(90, 180) frames) y la cuantizacion no esta documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/ls_lstm_small_ge2e
- Coleccion FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- GE2E (arXiv:1710.10467): https://arxiv.org/abs/1710.10467
- Dr-Vectors (arXiv:2104.01989): https://arxiv.org/abs/2104.01989
- ATP (arXiv:2202.12163): https://arxiv.org/abs/2202.12163
- PFAS (arXiv:2203.05642): https://arxiv.org/abs/2203.05642
- Paper de referencia del checkpoint (arXiv:2612.45261): https://arxiv.org/abs/2612.45261
