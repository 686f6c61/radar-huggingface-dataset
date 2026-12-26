# wq2012/cn_conformer_small_dr_vectors

## Resumen

`cn_conformer_small_dr_vectors` es un modelo de extraccion de embeddings de hablante (feature extraction de audio) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker. Implementa una arquitectura Conformer de tamano pequeno con pooling temporal atento (ATP) y una cabeza de puntuacion derivada de Dr-Vectors, reimplementada desde cero en JAX/Flax a partir de articulos publicados (GE2E, Dr-Vectors, ATP y PFAS). Su proposito es generar vectores de 192 dimensiones que permiten tareas de verificacion e identificacion de hablante.

El checkpoint tiene 2.088.007 parametros de inferencia (encoder y cabeza de puntuacion, excluyendo clasificadores de entrenamiento) y un repositorio de 0,1 GB en formato SafeTensors y Msgpack. Se ha entrenado sobre CN-Celeb2 (119 hablantes, 2.909 enunciados) durante 1.600 pasos, unas 17,60 epocas, en CPU.

Es relevante como referencia reproducible y ligera para experimentacion comparativa dentro del ecosistema JAX/Flax, no como un sistema de produccion: sus errores EER (24,53 % con 1 enunciado y 20,80 % con 3 en CN-Celeb2) estan limitados por la diversidad de hablantes del corpus de entrenamiento, muy inferior a la de corpus industriales como VoxCeleb2-dev.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer de tamano pequeno (encoder attention + convolucion), pooling temporal atento (ATP) y cabeza de puntuacion Dr-Vector reducida |
| Parametros totales | 2.088.007 (encoder y cabeza de puntuacion; excluye pesos de clasificador solo de entrenamiento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en tokens; ventana de audio de 90 a 180 frames con mascara de validez variable en entrenamiento; dimension de salida 192 |
| Tipos de cuantizacion | no disponible (pesos en SafeTensors y Msgpack, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (el autor no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`) y Flax Msgpack (`flax_model.msgpack`) |

## Arquitectura y entrenamiento

El modelo sigue la familia Conformer: un encoder con bloques de auto-atencion y convolucion para procesar espectrogramas Mel de 80 dimensiones a 16 kHz, con frontend de audio propio de `flaxspeaker.AudioFrontend` que aplica logaritmo natural de Mel, deteccion de actividad de voz (VAD) por energia a nivel de frame y CMVN. No usa `AutoFeatureExtractor` de Hugging Face. El pooling temporal es atento (ATP, extraido de un trabajo de identificacion de idioma, arXiv:2202.12163), y la puntuacion de verificacion emplea una variante reducida de Dr-Vector: sin division de informacion base/lateral, con ocultas de (128, 64) ReLU y LayerNorm y peso residual fijo de 0,25. El objetivo de entrenamiento es una Softmax de conjunto extendido combinada (0,50 softmax por filas y 0,50 conjunto extendido con desplazamiento de logit de -log N, variante propia respecto a la ecuacion 2 del articulo original).

El entrenamiento se realizo solo con CN-Celeb2 (119 hablantes, 2.909 enunciados), lotes de 32 enunciados (8 hablantes x 4 enunciados), 1.600 pasos con una margen de seguridad de 2 epocas y warmup de 160 pasos, semilla 42, sobre una estacion de trabajo con CPU. No se indica uso de RLHF ni DPO. En cuanto a datos, las etiquetas del repositorio mencionan `librispeech_asr`, `cnceleb` y `voxceleb`, pero la model card especifica que el entrenamiento real fue exclusivamente con CN-Celeb2. La trayectoria de EER en dominio fue de 24,60 % / 21,90 % en el paso 400, 25,10 % / 20,70 % en el paso 1400 y 24,53 % / 20,80 % en el paso 1600 (1 enunciado / 3 enunciados). La desviacion estandar entre semillas de EER con 1 enunciado es de 0,08 a 0,41 puntos porcentuales y la anchura del intervalo bootstrap al 95 % (8.000 ensayos) es de aproximadamente 0,8 %.

## Capacidades

- Extraccion de embeddings de hablante de 192 dimensiones para verificacion e identificacion (pipeline de feature extraction).
- Verificacion de hablantes mediante similitud de embeddings y puntuacion Dr-Vector.
- Puntuacion alternativa con PFAS (Parameter-Free Attentive Scoring) segun el diseno del repositorio.
- Funcionamiento con audio variable de 90 a 180 frames durante el entrenamiento, con mascara de validez exacta; en inferencia se procesa audio a 16 kHz con VAD y CMVN.
- Incluye cabezas GE2E (`w`, `b`), Dr-Vector y PFAS en los pesos publicados.
- No soporta generacion de texto, razonamiento, codigo, vision ni tool calling: es exclusivamente un modelo de embeddings de audio.
- No se declara soporte multilingue ni de agentes.

## Casos de uso

- Verificacion de identidad de voz en prototipos: comparar el embedding de 192 dimensiones de una frase contra la plantilla del usuario mediante similitud coseno o puntuacion Dr-Vector; adecuado por su tamano minimo y su licencia permisiva.
- Diarizacion de hablantes en grabaciones pequenas: agrupar segmentos por similitud de embeddings para separar interlocutores en reuniones o llamadas de pocos hablantes.
- Autenticacion de voz en demos de investigacion: montar un cliente ligero con JAX/Flax o convertir los pesos SafeTensors a un formato portable y servir peticiones de verificacion.
- Evaluacion comparativa interna (benchmark de laboratorio): reproducir las metricas de EER, min-DCF y ROC-AUC del proyecto FlaxSpeaker para contrastar configuraciones de backbone, pooling o funcion de perdida.
- Deteccion de cambio de hablante en grabaciones de atencion al cliente: aplicar puntuaciones de similitud sobre ventanas de audio para marcar transiciones y derivar el numero de participantes.
- Prototipado de busqueda por voz de hablante en corpus cortos: indexar los embeddings de 192 dimensiones en un indice vectorial para recuperar grabaciones del mismo hablante.

## Benchmarks y rendimiento

Resultados publicados en la model card (EER en CN-Celeb2, en dominio):

| Metrica | 1 enunciado | 3 enunciados |
|---|---|---|
| EER, paso 400 | 24,60 % | 21,90 % |
| EER, paso 1400 | 25,10 % | 20,70 % |
| EER, paso 1600 (final) | 24,53 % | 20,80 % |
| EER final, Universal Pooled | 28,91 % | 25,57 % |

El repositorio tambien menciona `eval_results.json` con metricas de evaluacion multidominio (EER, min-DCF y ROC-AUC), pero sus valores detallados no aparecen en la informacion proporcionada.

## Requisitos de hardware

- No se publica una estimacion de VRAM; con 2.088.007 parametros de inferencia y pesos en FP32, el uso de memoria del modelo es de aproximadamente 8 MB (la model card no lo indica, es una estimacion a partir del numero de parametros).
- Al ejecutarse con JAX/Flax, puede correr en CPU (la model card indica que el propio entrenamiento se hizo en CPU) y en GPU NVIDIA compatibles con XLA (modelos como A100, H100 o RTX 4090; no hay datos de rendimiento por GPU).
- Cabe en cualquier GPU de consumo y en CPU, dado el tamano del modelo.
- Opciones de despliegue: libreria `flaxspeaker` (PyPI) y codigo JAX/Flax del repositorio; no se documentan rutas vLLM, llama.cpp, Ollama ni TGI para este tipo de modelo de embeddings de audio.
- No se han publicado datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Datos de entrenamiento | EER de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wq2012/cn_conformer_small_dr_vectors | 2.088.007 (encoder y cabeza) | CN-Celeb2, 119 hablantes | 24,53 % / 20,80 % (1/3 utt, CN-Celeb2) | Apache 2.0 | Hugging Face, FlaxSpeaker |
| ECAPA-TDNN (Desplanques et al., 2020) | no disponible | VoxCeleb2-dev | ~0,9 % en VoxCeleb1-O | no disponible | articulo publicado |
| EfficientTDNN (Wang et al., 2022) | sub-1M | VoxCeleb2-dev | ~2 % | no disponible | articulo publicado |

La comparacion no es directa: los modelos publicados usan corpus de miles de hablantes y se evaluan en VoxCeleb1-O, mientras que este checkpoint se entrena y evalua en un subconjunto pequeno de CN-Celeb2. No hay otros modelos de la misma categoria en la informacion proporcionada para una comparativa mas ajustada.

## Limitaciones y advertencias

- No es un producto oficialmente soportado por Google.
- Entrenado solo con 119 hablantes de CN-Celeb2; la diversidad de voces es muy limitada y el EER absoluto es alto (24,53 % con un enunciado). No debe usarse como estimacion de rendimiento en entornos reales con miles de hablantes.
- No es una reproduccion a gran escala de los articulos originales; es un checkpoint de referencia para corpus pequeno.
- Sensibilidad probable a la calidad de la grabacion, ruido, canal y dominio acustico; las metricas multidominio no se detallan en la informacion disponible.
- La evaluacion emplea la cabecera de puntuacion del propio modelo; resultados con verificacion por coseno pueden variar.
- Idiomas soportados no especificados; no hay datos de sesgo ni de riesgo de alucinacion aplicables (no genera texto), pero si hay riesgo de identificacion erronea de hablantes.
- Licencia Apache 2.0: uso comercial permitido con atribucion y aviso de cambios; no hay restricciones adicionales declaradas.
- El frontend de audio es propio (`flaxspeaker.AudioFrontend`), no compatible directamente con `AutoFeatureExtractor`; integrar en pipelines estandar requiere el codigo de la libreria.
- Es recomendable consultar `eval_results.json` y la documentacion del repositorio para conocer las condiciones exactas de evaluacion antes de usar el modelo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/cn_conformer_small_dr_vectors
- Coleccion FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- GE2E: https://arxiv.org/abs/1710.10467
- Dr-Vectors: https://arxiv.org/abs/2104.01989
- ATP: https://arxiv.org/abs/2202.12163
- PFAS: https://arxiv.org/abs/2203.05642
