# wq2012/univ_conformer_small_dr_vectors

## Resumen
`univ_conformer_small_dr_vectors` es un modelo de extraccion de embeddings de hablante (speaker embeddings) desarrollado por wq2012 dentro del proyecto FlaxSpeaker, una reimplementacion desde cero en JAX/Flax de algoritmos clasicos de reconocimiento de hablante (GE2E, Dr-Vectors, ATP y PFAS). El modelo combina un backbone Conformer de tamano "small" con pooling temporal ATP y una cabeza de verificacion Dr-Vector, y produce vectores de 192 dimensiones aptos para tareas de verificacion e identificacion de hablante.

Es relevante porque forma parte del "Ablation Zoo" del proyecto: un checkpoint de control entrenado sobre un subconjunto reducido (381 hablantes, 9.447 enunciados de LibriSpeech, CN-Celeb2 y VoxCeleb1) para tablas de ablacion de un articulo cientifico. No es un modelo de produccion ni una reproduccion a gran escala de los resultados de los papers originales, sino una referencia convergida y reproducible para comparaciones relativas dentro del benchmark FlaxSpeaker.

Con 2.088.005 parametros de inferencia (encoder mas cabeza de scoring) y un repositorio de 0,1 GB, el modelo es extremadamente ligero y esta pensado para ejecutarse en CPU o GPUs modestas, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante small) con pooling temporal ATP y cabeza Dr-Vector |
| Parametros totales | 2.088.005 (encoder + cabeza de scoring; excluye pesos del clasificador solo de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio variable; entrenamiento con recortes de 90 a 180 frames) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (el modelo procesa audio, no texto; datos de entrenamiento en ingles, chino y multilingue segun los corpus) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Flax/JAX), libreria `flaxspeaker` |

## Arquitectura y entrenamiento
El modelo usa un backbone Conformer de configuracion "small" para procesar caracteristicas de audio, seguido de pooling temporal atencional (ATP) y una cabeza de scoring Dr-Vector reducida (sin separacion base/side-info, con capas ocultas de 128 y 64 con ReLU y LayerNorm, y peso residual fijo de 0,25). El objetivo de entrenamiento es un Extended-Set Softmax combinado (variante FlaxSpeaker: 0,50 row-softmax mas 0,50 extended-set con un desplazamiento de logit -log N), y la representacion de salida tiene 192 dimensiones. El frontend de audio usa Mel en escala logaritmica natural de 80 dimensiones a 16 kHz, con VAD a nivel de frame basado en energia y normalizacion CMVN.

El entrenamiento se realizo durante 4.600 pasos de gradiente con mini-batches de 32 enunciados (8 hablantes x 4 enunciados), equivalentes a unas 15,58 epocas sobre un conjunto controlado de 9.447 enunciados y 381 hablantes (hasta 25 enunciados por hablante) provenientes de LibriSpeech, CN-Celeb2 y VoxCeleb1, con semilla 42 en una estacion de trabajo CPU. Se uso un margen de seguridad de 2 epocas y warmup de 460 pasos, con recortes variables de 90 a 180 frames. El EER agrupado universal paso de 27,12 % (1 enunciado) y 24,90 % (3 enunciados) en el paso 400 a 19,43 % y 15,13 % en el paso 4.600. No se menciona RLHF ni DPO, ya que la tarea no es generativa.

## Capacidades
- Extraccion de embeddings de hablante de 192 dimensiones para verificacion e identificacion (pipeline `feature-extraction`).
- Verificacion de hablante (1:1) mediante scoring con la cabeza Dr-Vector.
- Identificacion de hablante (1:N) comparando embeddings contra una galeria.
- Procesamiento de audio de longitud variable con VAD y CMVN integrados en el frontend.
- Entrenado sobre datos multidominio (ingles, chino y corpus multilingue), aunque no se documentan idiomas soportados explicitamente.
- No soporta generacion de texto, tool calling, agentes ni capacidades multimodales; es un modelo puramente discriminativo de audio.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso
- Verificacion de identidad por voz en aplicaciones de acceso: el modelo compara el embedding de una muestra con el del usuario registrado usando la cabeza Dr-Vector, adecuado por su tamano reducido (2,09 M de parametros) para despliegue en dispositivos.
- Identificacion de hablante en grabaciones de reuniones: se extraen embeddings por segmento y se agrupan por similitud coseno para diarizacion basica.
- Benchmarking y ablation de arquitecturas: al ser un checkpoint de control del FlaxSpeaker Ablation Zoo, sirve para comparar variantes de backbone, pooling y funciones de perdida en condiciones identicas.
- Filtrado de datos de audio: deteccion de duplicados o inconsistencias de hablante en corpus de entrenamiento mediante comparacion de embeddings.
- Prototipado en CPU: su tamano permite ejecutar extraccion de caracteristicas en estaciones sin GPU para experimentos academicos reproducibles.
- Base para fine-tuning en dominios especificos: el checkpoint convergido puede adaptarse a conjuntos pequenos de hablantes de un dominio concreto.

## Benchmarks y rendimiento
Los datos disponibles son metricas internas del entrenamiento sobre el conjunto controlado de 381 hablantes, no benchmarks publicos comparables con la literatura. El autor reporta EER agrupado universal por paso:

| Paso | EER 1 enunciado | EER 3 enunciados |
|---|---|---|
| 400 | 27,12 % | 24,90 % |
| 4000 (rodilla) | 19,49 % | 14,93 % |
| 4600 (final) | 19,43 % | 15,13 % |

La desviacion estandar entre semillas 0-2 del EER agrupado con 1 enunciado es de 0,08-0,41 % absoluto, y el intervalo de confianza bootstrap al 95 % (8.000 ensayos) tiene una semianchura de ~0,8 %. Como referencia, la model card cita que ECAPA-TDNN entrenado en VoxCeleb2-dev alcanza ~0,9 % EER en VoxCeleb1-O completo (Desplanques et al., 2020) y sistemas de menos de 1 M de parametros ~2 % (Wang et al., EfficientTDNN, 2022); el autor aclara que estos checkpoints no pretenden ser estado del arte. No se han publicado resultados de benchmarks estandar (EER/minDCF sobre VoxCeleb1-O completo, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: inferior a 1 GB en inferencia; el repositorio ocupa 0,1 GB y el modelo tiene 2,09 M de parametros, por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (RTX 3060, RTX 4090) seria mas que suficiente; A100/H100 no son necesarias.
- Cabe en consumer GPU: si, en todas las gamas, e incluso en CPU.
- Opciones de despliegue: la libreria `flaxspeaker` (JAX/Flax) es la via oficial; no se documentan soporte en vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| univ_conformer_small_dr_vectors | 2,09 M | audio variable (90-180 frames en entrenamiento) | 19,43 % EER (1-utt) en conjunto interno de 381 hablantes | Apache 2.0 | Hugging Face |
| ECAPA-TDNN (Desplanques et al., 2020) | no disponible en la informacion | audio variable | ~0,9 % EER en VoxCeleb1-O (citado como referencia) | no disponible | referencia bibliografica |
| EfficientTDNN (Wang et al., 2022) | <1 M | audio variable | ~2 % EER (citado como referencia) | no disponible | referencia bibliografica |

La comparativa directa no es posible porque el checkpoint se evalua sobre un conjunto interno de 381 hablantes y los sistemas de referencia sobre VoxCeleb1-O completo; el autor lo indica explicitamente.

## Limitaciones y advertencias
- Checkpoint de ablation: entrenado sobre un subconjunto reducido (381 hablantes, hasta 25 enunciados por hablante), no es un modelo de produccion ni una reproduccion a gran escala de los papers originales.
- EER absoluto elevado (19,43 % con 1 enunciado) en comparacion con sistemas industriales entrenados con miles de hablantes; no debe usarse como estado del arte.
- Sesgos conocidos: no documentados, pero la diversidad limitada de hablantes y dominios del corpus de entrenamiento puede degradar el rendimiento fuera de esos dominios.
- Riesgo de alucinacion: no aplica directamente por ser un modelo discriminativo, pero la similitud de embeddings puede producir falsos positivos en verificacion con audio ruidoso o de baja calidad.
- Idioma: no se documentan idiomas soportados; los corpus de entrenamiento incluyen ingles (LibriSpeech, VoxCeleb1) y chino (CN-Celeb2).
- Licencia Apache 2.0 permite uso comercial, pero el autor advierte que no es un producto oficialmente soportado por Google y que es una reimplementacion desde cero basada solo en papers publicados.
- La variante de Extended-Set Softmax no coincide con la Ecuacion 2 del paper original; los resultados no son directamente comparables con los de la literatura.

## Enlaces
- [Hugging Face: wq2012/univ_conformer_small_dr_vectors](https://huggingface.co/wq2012/univ_conformer_small_dr_vectors)
- [Coleccion FlaxSpeaker Ablation Zoo](https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo)
- [Coleccion principal FlaxSpeaker](https://huggingface.co/collections/wq2012/flaxspeaker)
- [Repositorio GitHub: wq2012/FlaxSpeaker](https://github.com/wq2012/FlaxSpeaker)
- [Paquete PyPI: flaxspeaker](https://pypi.org/project/flaxspeaker/)
- [Paper GE2E (arXiv:1710.10467)](https://arxiv.org/abs/1710.10467)
- [Paper Dr-Vectors (arXiv:2104.01989)](https://arxiv.org/abs/2104.01989)
- [Paper ATP (arXiv:2202.12163)](https://arxiv.org/abs/2202.12163)
- [Paper PFAS (arXiv:2203.05642)](https://arxiv.org/abs/2203.05642)
- [Paper citado en tags (arXiv:2612.45261)](https://arxiv.org/abs/2612.45261)
