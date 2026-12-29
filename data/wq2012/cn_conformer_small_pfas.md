# wq2012/cn_conformer_small_pfas

## Resumen

`cn_conformer_small_pfas` es un checkpoint de extraccion de embeddings de hablante desarrollado por el usuario `wq2012` dentro del proyecto FlaxSpeaker, una reimplementacion desde cero en JAX/Flax de algoritmos de reconocimiento de hablante publicados en la literatura (GE2E, Dr-Vectors, ATP y PFAS). El modelo combina un backbone Conformer de tamano pequeno con un pooling temporal PFAS y un objetivo de entrenamiento Extended-Set Softmax, y produce embeddings de 640 dimensiones para tareas de verificacion e identificacion de hablante.

Con 2.162.187 parametros de inferencia y un repositorio de 0,1 GB, es un modelo muy ligero pensado para ejecutarse incluso en CPU. No obstante, debe interpretarse como un checkpoint de ablacion de Tier 1 dentro del "FlaxSpeaker Ablation Zoo": se entreno hasta convergencia sobre un subconjunto controlado de solo 119 hablantes y 2.909 utterances de CN-Celeb2, por lo que sus cifras absolutas de EER no son comparables con sistemas industriales entrenados sobre VoxCeleb2-dev.

Su relevancia actual es metodologica: permite reproducir comparativas relativas controladas entre variantes de arquitectura, pooling y funcion de perdida en un entorno completamente abierto (JAX/Flax, safetensors, licencia Apache 2.0), sin depender de codigo o datos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante `small`) con pooling temporal PFAS |
| Parametros totales | 2.162.187 (parametros de inferencia: encoder + cabeza de scoring; excluye pesos de clasificador solo de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; entrenado con recortes de longitud variable U(90, 180) fotogramas |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors en precision de entrenamiento) |
| Idiomas soportados | No disponibles (el entrenamiento usa CN-Celeb2; la model card no declara conjunto de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `flaxspeaker`, framework JAX/Flax) |

Datos adicionales relevantes:

| Propiedad | Valor |
|---|---|
| Dimension de salida del embedding | 640 |
| Funcion de perdida | Blended Extended-Set Softmax (0.50 row-softmax + 0.50 extended-set con desplazamiento -log N) |
| Scorer de verificacion | PFAS-SN (`shared_nonlinear` frame attention + ancla ATP global; 4 keys x (32 + 128)) |
| Frontend de audio | Mel log-natural de 80 dimensiones a 16.000 Hz + VAD por energia a nivel de fotograma + CMVN |
| Datos de entrenamiento | CN-Celeb2 unicamente (119 hablantes, 2.909 utterances) |
| Presupuesto de entrenamiento | 1.600 pasos x 32 utterances (~17,60 epochs), semilla 42 |
| Pipeline | feature-extraction |
| Descargas / likes | 136 / 0 |

## Arquitectura y entrenamiento

El backbone es un Conformer de configuracion `small`, una arquitectura que combina bloques de auto-atencion con convoluciones para modelar dependencias locales y globales en secuencias de audio. Sobre la salida del encoder se aplica un pooling temporal PFAS (Parameter-Free Attentive Scoring), en la variante PFAS-SN de FlaxSpeaker: atencion por fotograma con cuatro claves de dos dimensiones (32 y 128) mas un ancla ATP global. El modelo devuelve un embedding de 640 dimensiones.

El entrenamiento se realizo con el objetivo Blended Extended-Set Softmax, una variante de FlaxSpeaker que mezcla al 50 % una row-softmax clasica y al 50 % extended-set con desplazamiento `-log N` en los logits (no la Ecuacion 2 del paper original). Se uso el frontend de audio de la libreria: Mel log-natural de 80 dimensiones a 16 kHz, VAD por energia y CMVN. El checkpoint se entreno con recortes de longitud variable U(90, 180) fotogramas y mascara de validez exacta, durante 1.600 pasos con mini-batches de 32 utterances (8 hablantes x 4 utterances), es decir, unas 17,60 epochs sobre las 2.909 utterances de CN-Celeb2 (119 hablantes), en una estacion de trabajo CPU con semilla 42. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Extraccion de embeddings de hablante de 640 dimensiones para verificacion e identificacion.
- Verificacion de hablante (comparacion 1:1) mediante el scorer PFAS-SN incluido en la libreria.
- Identificacion de hablante (comparacion 1:N) mediante busqueda de vecino mas cercano sobre los embeddings.
- Scoring atencional parametrizado por fotograma, con ancla ATP global para agregacion temporal.
- Procesamiento de audio de entrada variable gracias a los recortes de longitud variable y la mascara de validez.
- Uso como checkpoint de referencia para ablaciones controladas de arquitectura, pooling y perdida.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplica (modelo de vision/audio discriminativo, no generativo).
- Capacidades multilingues declaradas: no disponibles.

## Casos de uso

- Verificacion de identidad por voz en aplicaciones de control de acceso: el modelo genera un embedding de 640 dimensiones por locucion y el scorer PFAS-SN compara dos embeddings para aceptar o rechazar. Su tamano de 2,16 M de parametros permite ejecutarlo en el dispositivo o en CPU.
- Investigacion en reconocimiento de hablante: sirve como linea base reproducible (semilla 42, pipeline documentado, fingerprint de paso 0) para comparar arquitecturas o funciones de perdida en condiciones controladas.
- Ablaciones academicas de pooling y perdida: al existir 55 checkpoints en el Ablation Zoo, permite aislar el efecto de Conformer `small` frente a otras variantes y de PFAS frente a otros esquemas de pooling.
- Deteccion de anomalias en audio en entornos con pocos hablantes: si el dominio de despliegue comparte las caracteristicas acusticas de CN-Celeb2, los embeddings pueden alimentar un clasificador simple de regresion logistica o k-NN.
- Prototipado rapido en JAX/Flax: la libreria `flaxspeaker` se instala desde PyPI, por lo que el modelo se puede integrar en pipelines JAX existentes sin conversiones de formato.
- Filtrado de datos de audio para construir corpus de hablante: el modelo puede agrupar utterances por similitud de embedding en conjuntos con decenas de locutores, usando un umbral calibrado manualmente.
- Docencia sobre sistemas de speaker recognition: el modelo es lo bastante pequeno para entrenar y evaluar en CPU en pocos minutos, lo que lo hace apto para practicas de laboratorio.

## Benchmarks y rendimiento

Resultados publicados en la model card para el conjunto de evaluacion en dominio CN-Celeb2:

| Variante | EER 1-utt | EER 3-utt |
|---|---|---|
| Paso 400 | 25,10 % | 23,50 % |
| Paso 1400 (codo de convergencia) | 23,43 % | 22,40 % |
| Paso 1600 (final) | 22,20 % | 20,70 % |
| Pooled universal (final) | 27,65 % | 25,47 % |

Notas de fiabilidad de las cifras:

- Desviacion tipica entre semillas 0-2 del EER pooled 1-utt: 0,08-0,41 % absoluto.
- Intervalo de confianza bootstrap al 95 % (8.000 ensayos): semiancho de ~0,8 %.

Referencias orientativas con las que el propio autor contextualiza (no son resultados de este modelo):

| Sistema | EER |
|---|---|
| ECAPA-TDNN publicado en VoxCeleb2-dev (Desplanques et al., 2020) | ~0,9 % en VoxCeleb1-O completo |
| Sistemas sub-1M (Wang et al., EfficientTDNN, 2022) | ~2 % |

El autor advierte explicitamente de que las metricas no son comparables: su modelo se entreno sobre 119 hablantes, frente a los 5.994 hablantes y ~1,1 M utterances de VoxCeleb2-dev. Series de la model card correspondientes a 381 hablantes (<=25 utterances/hablante) se refieren al corpus de benchmark en general, no al conjunto de entrenamiento de este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa, dado que el modelo tiene 2.162.187 parametros (~8,6 MB en float32) mas buffers de activacion. El repositorio completo ocupa 0,1 GB.
- GPU recomendadas: ninguna en particular; el checkpoint se entreno en CPU y su tamano permite inferencia en cualquier GPU moderna, incluidas RTX 3060, RTX 4090, A100 y H100 sin aprovechar su capacidad.
- Cabida en GPU de consumo: si, en practicamente cualquier GPU consumer; tambien es viable en CPU.
- Opciones de despliegue: la model card solo documenta la libreria `flaxspeaker` (JAX/Flax) para carga en formato safetensors. No se reporta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo discriminativo de este tipo. La conversion a otros runtimes (ONNX, CoreML) requeriria trabajo adicional no documentado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / datos | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/cn_conformer_small_pfas` | 2.162.187 | Recortes U(90, 180) fotogramas; CN-Celeb2 (119 hablantes, 2.909 utterances) | EER 22,20 % (1-utt) / 20,70 % (3-utt) en CN-Celeb2 | Apache 2.0 | Hugging Face, safetensors, JAX/Flax |
| ECAPA-TDNN (Desplanques et al., 2020) | No disponible en la informacion proporcionada | VoxCeleb2-dev (5.994 hablantes, ~1,1 M utterances) | ~0,9 % EER en VoxCeleb1-O | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada |
| EfficientTDNN sub-1M (Wang et al., 2022) | < 1 M | No disponible en la informacion proporcionada | ~2 % EER | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada |
| Otros checkpoints del FlaxSpeaker Ablation Zoo (55 modelos) | No disponible en la informacion proporcionada | Mismo protocolo de benchmark | No disponible en la informacion proporcionada | Apache 2.0 (segun la coleccion) | Hugging Face |

La comparacion directa de rendimiento no es valida porque los sistemas de referencia se entrenaron con corpus ordenes de magnitud mayores. Los modelos de la misma coleccion FlaxSpeaker son los unicos comparables en condiciones equivalentes.

## Limitaciones y advertencias

- Checkpoint de ablacion, no de produccion: el autor recomienda usar las 6 flagships de datos completos de la coleccion principal FlaxSpeaker para produccion.
- Diversidad de hablantes muy baja: 119 hablantes y 2.909 utterances en entrenamiento, lo que limita fuertemente la generalizacion a voces fuera de ese reparto.
- EER absoluto elevado: 20,70-22,20 % en dominio (1-utt/3-utt), del orden de 20 veces peor que un ECAPA-TDNN entrenado en VoxCeleb2-dev.
- Dominio probablemente restringido a chino/mandarin (CN-Celeb2) para el material de entrenamiento; el conjunto de idiomas soportados no esta declarado.
- Sin resultados publicados fuera del conjunto CN-Celeb2 indicado: no hay evaluacion en VoxCeleb1-O ni en otros corpus.
- Riesgo de sobreajuste al pequeno reparto de entrenamiento; la convergencia se evaluo con una desviacion entre semillas de 0,08-0,41 % y un intervalo bootstrap de ~0,8 %, lo que limita la resolucion de las diferencias entre variantes.
- No es un producto oficialmente soportado por Google, segun la exencion de responsabilidad del autor.
- La implementacion reproduce algoritmos de papers publicados sin codigo ni datos propietarios; las cifras de los papers originales no son reproducidas por este modelo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la falta de datos sobre condiciones de despliegue en audio real y la baja calidad del modelo hacen desaconsejable su uso en sistemas de autenticacion con requisitos de seguridad.
- No dispone de capacidades de generacion de texto, razonamiento, codigo ni vision; no debe plantearse como asistente conversacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/cn_conformer_small_pfas
- Coleccion FlaxSpeaker Ablation Zoo (55 modelos): https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub de FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI `flaxspeaker`: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
