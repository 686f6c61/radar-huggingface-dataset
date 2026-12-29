# wq2012/ls_resnet_small_ge2e

## Resumen

`ls_resnet_small_ge2e` es un modelo de extraccion de embeddings de voz (speaker embeddings) desarrollado por el usuario wq2012 y publicado en Hugging Face dentro de la libreria `flaxspeaker`, una reimplementacion en JAX/Flax de algoritmos de reconocimiento de locutor basada exclusivamente en articulos publicados. El modelo resuelve la tarea de verificacion e identificacion de hablante mediante un backbone ResNet de tamano small, pooling temporal ASP y una funcion de perdida GE2E softmax con puntuacion por similitud coseno.

Es relevante porque forma parte del FlaxSpeaker Ablation Zoo, un conjunto controlado de checkpoints destinados a comparativas relativas en experimentos de ablacion, no a produccion. El checkpoint se entrena hasta convergencia sobre un subconjunto pequeno y autocontenido de LibriSpeech (232 locutores, 5.788 enunciados, unas 14,37 epocas en 2.600 pasos con semilla 42) y cuenta con 2.239.922 parametros de inferencia que producen representaciones de 192 dimensiones.

Su valor para desarrolladores e investigadores es que sirve como referencia reproducible de ablaciones controladas en verificacion de locutor, con pesos en SafeTensors, inferencia en JAX y una licencia Apache 2.0 permisiva. El autor advierte que sus cifras de EER no son comparables a sistemas industriales entrenados con miles de locutores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet small con pooling temporal ASP y cabeza de puntuacion GE2E |
| Parametros totales | 2.239.922 (encoder + cabeza de scoring, excluyendo la cabeza clasificadora de entrenamiento); 2.243.904 en metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio; frontend de 80 mel a 16.000 Hz con recortes variables U(90, 180) frames en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo opera sobre senal de audio, no sobre texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y flax_model.msgpack (Flax Msgpack) |

## Arquitectura y entrenamiento

El modelo es un encoder ResNet de tamano small que procesa caracteristicas de audio de 80 dimensiones de mel logaritmico natural a 16.000 Hz, aplica VAD por energia a nivel de fotograma y normalizacion CMVN, y genera un embedding de 192 dimensiones mediante pooling temporal ASP. La funcion de perdida es GE2E softmax (Wan et al. 2018, Eq. 6) con centroides leave-one-out exactos, y la verificacion se realiza por similitud coseno. El backbone y la cabeza estan implementados desde cero en JAX/Flax, sin codigo ni datos propietarios de Google.

El entrenamiento se ejecuto en una estacion de trabajo con CPU, con 2.600 pasos de gradiente, lotes de 32 enunciados (8 locutores x 4 enunciados), calentamiento de 260 pasos, margen de seguridad de dos epocas (`S_safe`) y semilla 42, sobre el subconjunto de entrenamiento de LibriSpeech con 232 locutores y 5.788 enunciados. El EER en dominio evoluciono de 13,60 % (1 enunciado) / 11,60 % (3 enunciados) en el paso 400 a 9,83 % / 6,30 % en el paso 2200 y 9,53 % / 6,00 % en el paso final 2600, con 20,12 % / 15,87 % en Universal Pooled. La desviacion estandar entre semillas 0-2 es de 0,08-0,41 % absoluto y el intervalo de confianza bootstrap al 95 % con 8.000 pruebas tiene una semianchura de ~0,8 %. Se trata de una convergencia de corpus pequeno, no de una reproduccion a gran escala de los articulos.

## Capacidades

- Extraccion de embeddings de locutor de 192 dimensiones a partir de audio.
- Verificacion de locutor (misma persona vs distinta persona) mediante similitud coseno, con metricas EER, min-DCF y ROC-AUC.
- Identificacion de locutor en tareas de comparacion contra un conjunto de referencia.
- Reconocimiento de hablante en audio corto: metricas reportadas con 1 y 3 enunciados por locutor.
- Entrada de audio con recortes de longitud variable (U(90, 180) fotogramas) con mascara de validez exacta.
- No dispone de capacidades de generacion de texto, codigo, vision, tool calling ni agentes: es un modelo de extraccion de caracteristicas exclusivamente de audio.
- Capacidades multilingues: no disponibles, ya que el modelo no procesa texto y sus datos de entrenamiento son LibriSpeech en ingles.

## Casos de uso

- Benchmark reproducible de ablaciones: sirve como punto de control para comparar variantes de backbone, pooling o funcion de perdida dentro de la propia zoo de FlaxSpeaker, gracias a que el checkpoint esta fijado a 2.600 pasos, semilla 42 y corpus conocido.
- Verificacion de locutor en entornos de investigacion: permite construir sistemas de autenticacion por voz en laboratorio y medir EER y min-DCF sobre particiones controladas de LibriSpeech y Cnceleb.
- Segmentacion y diarizacion preliminar: los embeddings de 192 dimensiones pueden alimentar clustering por similitud coseno para agrupar fragmentos de audio por hablante en prototipos.
- Validacion de pipelines de frontend de audio: el modelo incluye un frontend propio de 80 mel a 16 kHz con VAD y CMVN, util para comprobar coherencia de preprocesado en proyectos JAX/Flax.
- Experimentos de destilacion hacia modelos mas pequenos: al tener 2,24 millones de parametros y pesos en SafeTensors, es una referencia asequible para estudiantes o modelos comprimidos.
- Educacion y documentacion tecnica: al ser una reimplementacion en codigo abierto con articulos citados, sirve para ensenar la implementacion de GE2E softmax y Dr-Vectors en JAX.

## Benchmarks y rendimiento

| Metrica | 1 enunciado | 3 enunciados |
|---|---|---|
| EER LibriSpeech en dominio (paso 2600) | 9,53 % | 6,00 % |
| EER LibriSpeech en dominio (paso 2200, roda) | 9,83 % | 6,30 % |
| EER Universal Pooled | 20,12 % | 15,87 % |

Referencia del autor para orientacion, no comparable directamente: sistemas ECAPA-TDNN publicados sobre VoxCeleb2-dev alcanzan ~0,9 % EER en VoxCeleb1-O (Desplanques et al., 2020) y sistemas de menos de 1M de parametros alrededor de 2 % (Wang et al., EfficientTDNN, 2022). El modelo reportado aqui entrena sobre 232 locutores, no sobre las 5.994 de VoxCeleb2-dev, por lo que sus EER absolutos estan acotados por la diversidad de locutores del corpus.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa por el reducido numero de parametros (2,24 M); caben varias instancias en GPU modesta o incluso en CPU.
- GPU recomendadas: no requiere GPU; entrenado en CPU. Para inferencia, cualquier GPU consumer como RTX 3060, RTX 4090 o superior funciona sin restricciones de memoria.
- Cabe en GPU consumer: si, en cualquier modelo actual.
- Opciones de despliegue: inferencia mediante la libreria `flaxspeaker`; no se documentan exportaciones a vLLM, llama.cpp, Ollama o TGI, y el autor indica que el frontend de audio es propio y no un `AutoFeatureExtractor` de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / corpus | EER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ls_resnet_small_ge2e` | 2,24 M de inferencia | Subconjunto LibriSpeech 232 locutores | 9,53 % (1 utt) / 6,00 % (3 utt) en dominio | Apache 2.0 | Hugging Face y GitHub |
| ECAPA-TDNN (referencia citada) | no disponible | VoxCeleb2-dev, 5.994 locutores | ~0,9 % en VoxCeleb1-O | no disponible | no disponible |
| EfficientTDNN (referencia citada) | < 1 M | VoxCeleb2-dev | ~2 % | no disponible | no disponible |

No se dispone de comparativas directas con otros checkpoints del FlaxSpeaker Ablation Zoo en la informacion proporcionada.

## Limitaciones y advertencias

- No es un producto oficial de Google; se trata de una reimplementacion independiente con fines de investigacion.
- No es un modelo de estado del arte: el autor advierte que el EER absoluto esta acotado por los 232 locutores de entrenamiento frente a las miles de voces de corpus industriales.
- En dominios fuera de LibriSpeech, el EER universal empeora hasta 20,12 % con 1 enunciado y 15,87 % con 3 enunciados.
- El checkpoint esta entrenado a partir de `U(90, 180)` fotogramas con mascara de validez exacta; evaluar con recortes fijos cambia la huella de perdida del paso 0 (2,0628 frente a 2,0705) y puede variar el comportamiento.
- El frontend de audio no es un `AutoFeatureExtractor` estandar de Hugging Face, lo que complica la integracion fuera de la libreria `flaxspeaker`.
- Riesgo de alucinacion no aplica (modelo de extraccion de caracteristicas), pero si existe riesgo de asignar mal un locutor por similitud coseno en audio ruidoso o con cambios de canal.
- Sesgos de dominio: el entrenamiento solo cubre LibriSpeech, y los idiomas soportados no estan declarados.
- Licencia Apache 2.0: permite uso comercial, pero el autor recomienda explicitamente los seis modelos flagship de datos completos para produccion, no este checkpoint de ablacion.
- Semianchura bootstrap de ~0,8 % en EER con 8.000 pruebas: las diferencias menores a ~1 punto absoluto no son fiables sin replicacion.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/ls_resnet_small_ge2e
- Coleccion FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- GE2E, Generalized End-to-End Loss for Speaker Verification: https://arxiv.org/abs/1710.10467
- Dr-Vectors, Decision Residual Networks and an Improved Loss for Speaker Recognition: https://arxiv.org/abs/2104.01989
- ATP, Attentive Temporal Pooling for Conformer-based Streaming Language Identification: https://arxiv.org/abs/2202.12163
- PFAS, Parameter-Free Attentive Scoring for Speaker Verification: https://arxiv.org/abs/2203.05642
