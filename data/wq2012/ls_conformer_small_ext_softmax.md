# wq2012/ls_conformer_small_ext_softmax

## Resumen

`ls_conformer_small_ext_softmax` es un modelo de extracción de embeddings de locutor (speaker embeddings) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker, una reimplementación desde cero en JAX/Flax de algoritmos de reconocimiento de locutor publicados en la literatura (GE2E, Dr-Vectors, ATP y PFAS). El modelo convierte audio de voz en vectores de 192 dimensiones que permiten tareas de verificación e identificación de locutor mediante similitud coseno.

Se trata de un checkpoint de ablación controlada: un Conformer de tamaño "small" con pooling temporal atento (ATP) y una función de pérdida Extended-Set Softmax, entrenado únicamente con LibriSpeech (232 locutores, 5.788 enunciados) durante 2.400 pasos, lo que equivale a unas 13,27 épocas. Cuenta con 2.029.894 parámetros de inferencia y se distribuye en formato safetensors con licencia Apache 2.0.

Su relevancia es metodológica más que de producción: sirve como referencia reproducible y abierta para comparaciones relativas dentro del zoo de ablaciones de FlaxSpeaker (55 modelos), no como un sistema de reconocimiento de locutor de última generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante small) con pooling temporal atento (ATP) |
| Parametros totales | 2.029.894 (encoder + cabeza de scoring; excluye pesos del clasificador de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio con crops variables de 90 a 180 frames durante entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (JAX/Flax, librería flaxspeaker) |
| Dimension de salida (embedding) | 192 |
| Funcion de perdida | Blended Extended-Set Softmax (0,50 row-softmax + 0,50 extended-set con desplazamiento de logit -log N) |
| Scorer de verificacion | Similitud coseno |
| Frontend de audio | Mel logarítmico natural de 80 dimensiones a 16.000 Hz + VAD por energía a nivel de frame + CMVN |
| Datos de entrenamiento | LibriSpeech (232 locutores, 5.788 enunciados) |
| Presupuesto de entrenamiento | 2.400 pasos, batch de 32 enunciados (8 locutores x 4), ~13,27 épocas, semilla 42 |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo emplea un backbone Conformer de tamano small seguido de una cabeza de pooling temporal atento (ATP), tomada de un trabajo de identificacion de idioma (Attentive Temporal Pooling for Conformer-based Streaming Language Identification in Long-form Speech) y reutilizada aqui para agregar la secuencia temporal en un embedding de 192 dimensiones. La funcion de perdida es una variante propia de Extended-Set Softmax que mezcla al 50% una row-softmax y al 50% extended-set con un desplazamiento de logit -log N; el autor aclara explicitamente que no corresponde a la ecuacion 2 del paper original. El scorer de verificacion es la similitud coseno entre embeddings.

El entrenamiento se realizo en una estacion de trabajo CPU con semilla 42, usando crops de longitud variable U(90, 180) frames con mascara de validez exacta. El modelo convergio en 2.400 pasos, con warmup de 240 pasos y un margen de seguridad de 2 epocas. La evolucion del EER in-domain en LibriSpeech pasa de 24,90% (1-utt) / 22,20% (3-utt) en el paso 400 a 14,00% (1-utt) / 9,20% (3-utt) en el paso 2.400. Con pooling universal, el EER final es de 22,32% (1-utt) y 18,23% (3-utt). La desviacion estandar entre semillas 0-2 es de 0,08-0,41% absoluto y el intervalo de confianza bootstrap al 95% con 8.000 ensayos tiene una semianchura de aproximadamente 0,8%. Como referencia, el autor cita que sistemas ECAPA-TDNN entrenados en VoxCeleb2-dev alcanzan ~0,9% EER en VoxCeleb1-O y sistemas sub-1M alcanzan ~2%, lo que contextualiza que este checkpoint tiene un EER muy superior por estar entrenado en un corpus mucho menor (232 locutores frente a los 5.994 de VoxCeleb2-dev).

## Capacidades

- Extraccion de embeddings de locutor: genera vectores de 192 dimensiones para cada segmento de audio.
- Verificacion de locutor (1:1): mediante similitud coseno entre embeddings.
- Identificacion de locutor (1:N): comparando embeddings contra una galeria registrada.
- Speaker diarization como tarea derivada (segmentacion + clustering de embeddings), aunque no se documenta explicitamente.
- Procesamiento de audio a 16.000 Hz con VAD integrado y normalizacion CMVN.
- No se documenta soporte de tool calling, agentes, generacion de texto, vision ni capacidades multilingues, dado que es un modelo de extraccion de features de audio.

## Casos de uso

- Verificacion de locutor en entornos controlados: comparar el embedding de un audio nuevo contra el registro del usuario con similitud coseno, apropiado para prototipos de autenticacion por voz con calidad de grabacion consistente.
- Investigacion comparativa en el zoo de ablaciones: reproducir tablas de ablacion del proyecto FlaxSpeaker (este checkpoint es Tier 1, es decir, referencia controlada para tablas del paper).
- Validacion de pipelines JAX/Flax de audio: al tener un repo ligero (~0,0 GB) y 2M de parametros, es util como caso de prueba rapido para integrar audio en stacks JAX sin GPU.
- Clustering de grabaciones para analisis de conversaciones: agrupar segmentos por similitud de embedding en datasets de pocos hablantes, por ejemplo, entrevistas o grabaciones de reuniones.
- Educacion y cursos sobre reconocimiento de locutor: sirve para explicar las diferencias entre funciones de perdida (softmax vs extended-set), pooling (ATP) y scorers (coseno) con codigo abierto y dataset publico.
- Benchmark interno de frontends de audio: validar cambios en el frontend (Mel de 80 dimensiones, VAD, CMVN) comparando el EER obtenido por este checkpoint de referencia.
- Deteccion de segmentos del mismo hablante en corpus academicos de tamano moderado: util como baseline para comparar con modelos entrenados en CN-Celeb o VoxCeleb.

## Benchmarks y rendimiento

Los resultados publicados en la model card son los siguientes (in-domain, LibriSpeech):

| Metrica | 1-utt | 3-utt |
|---|---|---|
| EER paso 400 (pooling atento) | 24,90% | 22,20% |
| EER paso 2000 (pooling atento) | 14,27% | 9,20% |
| EER paso 2400 final (pooling atento) | 14,00% | 9,20% |
| EER final con pooling universal | 22,32% | 18,23% |

Referencias externas citadas por el autor (no evaluadas con este modelo): ~0,9% EER para ECAPA-TDNN en VoxCeleb1-O (Desplanques et al., 2020) y ~2% para sistemas sub-1M en EfficientTDNN (Wang et al., 2022).

## Requisitos de hardware

- Inferencia en CPU: viable dado el tamano (2M de parametros) y el repo de ~0,0 GB; de hecho el entrenamiento se realizo en una estacion de trabajo CPU.
- VRAM estimada: no disponible en la model card, pero para 2M de parametros en float32 el peso ronda los 8 MB, por lo que cabe en cualquier GPU consumer.
- GPU: no se especifican recomendaciones; cualquier GPU (incluso integrada) es suficiente para inferencia.
- Despliegue: libreria `flaxspeaker` (PyPI) sobre JAX/Flax; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son frameworks de LLM, no aplicables a este modelo de audio).
- Frontend: se requiere el `flaxspeaker.AudioFrontend` (no un `AutoFeatureExtractor` de Hugging Face), con Mel de 80 dimensiones, VAD y CMVN.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | EER de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ls_conformer_small_ext_softmax | 2,03 M | crops 90-180 frames | 14,00% (1-utt) / 9,20% (3-utt) in-domain LibriSpeech | Apache 2.0 | Hugging Face (flaxspeaker) |
| ECAPA-TDNN (Desplanques et al., 2020) | no disponible | no disponible | ~0,9% en VoxCeleb1-O | no disponible | referencia paper |
| EfficientTDNN sub-1M (Wang et al., 2022) | <1 M | no disponible | ~2% | no disponible | referencia paper |

Nota: las cifras externas corresponden a corpus y condiciones mucho mayores (VoxCeleb2-dev), por lo que la comparacion directa de EER no es equivalente; el autor indica explicitamente que este checkpoint es para comparaciones relativas dentro del benchmark de FlaxSpeaker.

## Limitaciones y advertencias

- Entrenado solo con 232 locutores de LibriSpeech: la diversidad de locutores es muy limitada frente a los miles de VoxCeleb2-dev, por lo que el rendimiento en dominios reales sera inferior al que sugieren los EER in-domain.
- Checkpoint de ablacion (Tier 1 Controlled Zoo): el autor recomienda usar los 6 modelos full-data de la coleccion principal de FlaxSpeaker para produccion.
- No es un producto oficial de Google y no debe presentarse como reproduccion a gran escala de los papers originales (las infraestructuras de los papers eran internas de Google).
- Riesgo de sobreajuste al frente de audio de LibriSpeech: no se documenta robustez ante ruido, reverberacion, microfonos lejanos o idiomas distintos.
- El frontend no es un `AutoFeatureExtractor` estandar de Hugging Face; requiere `flaxspeaker.AudioFrontend`, lo que complica la interoperabilidad con pipelines estandar.
- La evaluacion es in-domain; no se publican resultados out-of-domain (CN-Celeb, VoxCeleb) pese a figurar en los tags.
- Licencia Apache 2.0 permite uso comercial, pero no se documenta ningun servicio o soporte oficial.

## Enlaces

- https://huggingface.co/wq2012/ls_conformer_small_ext_softmax
- https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- https://huggingface.co/collections/wq2012/flaxspeaker
- https://github.com/wq2012/FlaxSpeaker
- https://pypi.org/project/flaxspeaker/
- https://arxiv.org/abs/1710.10467
- https://arxiv.org/abs/2104.01989
- https://arxiv.org/abs/2202.12163
- https://arxiv.org/abs/2203.05642
