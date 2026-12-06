# wq2012/ls_conformer_small_ext_softmax

## Resumen

`ls_conformer_small_ext_softmax` es un modelo de verificación e identificación de hablante (speaker verification) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker. No es un modelo de lenguaje: su función es extraer embeddings de audio de 192 dimensiones que representan la identidad vocal de un hablante, de modo que dos fragmentos del mismo hablante produzcan embeddings próximos en similitud coseno. El modelo combina un backbone Conformer de tamano pequeno con una cabeza de pooling atencional temporal (ATP) y un objetivo de entrenamiento de softmax de conjunto extendido (extended-set softmax).

La relevancia de este checkpoint es fundamentalmente metodológica: se trata de una reimplementación desde cero en JAX/Flax, basada únicamente en papers publicados (GE2E, Dr-Vectors, ATP y PFAS), sin código ni datos propietarios. Sirve como referencia reproducible y ligera (2.029.894 parámetros de inferencia) para experimentar con pipelines de speaker recognition en ecosistema JAX.

Conviene subrayar que el modelo se entrenó hasta convergencia pero sobre un corpus pequeno: LibriSpeech con 232 hablantes y 5.788 utterances, 2.400 pasos (~13,27 épocas). El autor lo presenta explícitamente como un checkpoint de benchmark de corpus reducido para comparaciones relativas dentro de FlaxSpeaker, no como un modelo de estado del arte entrenado sobre miles de hablantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (`small`) con pooling atencional temporal (ATP) |
| Parametros totales | 2.029.894 (encoder + cabeza de scoring; excluye pesos del clasificador de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio; crops de entrenamiento de 90 a 180 frames) |
| Tipos de cuantizacion | no disponible (pesos entregados en safetensors y msgpack sin cuantizar) |
| Idiomas soportados | no disponible (modelo acustico dependiente de los datos; entrenado solo con LibriSpeech, inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`) y Flax Msgpack (`flax_model.msgpack`) |
| Dimension del embedding de salida | 192 |
| Objetivo de entrenamiento | Extended-set softmax mezclado (0,50 row-softmax + 0,50 extended-set con desplazamiento de logit -log N) |
| Scorer de verificacion | Similitud coseno |
| Frontend de audio | Mel log natural de 80 dimensiones a 16.000 Hz + VAD por energia a nivel de frame + CMVN |
| Libreria | `flaxspeaker` (PyPI) |
| Pipeline HF | feature-extraction |

## Arquitectura y entrenamiento

El backbone es un Conformer de configuracion `small`, una arquitectura que combina convoluciones y auto-atencion para modelar dependencias locales y globales en secuencias de audio. Sobre las representaciones del encoder se aplica un pooling atencional temporal (ATP), tomado del paper de identificación de idioma de referencia, que agrega la secuencia temporal en un vector unico de 192 dimensiones. La verificación se realiza por similitud coseno entre embeddings, y el entrenamiento usa una variante propia de extended-set softmax (mezcla al 50 % de row-softmax y extended-set con desplazamiento de logit -log N), que no coincide exactamente con la ecuación 2 del paper original.

El entrenamiento se ejecutó en una estación de trabajo con CPU, semilla 42, con mini-batches de 32 utterances (8 hablantes x 4 utterances), warmup de 240 pasos y un presupuesto total de 2.400 pasos (~13,27 épocas) sobre las 5.788 utterances de LibriSpeech de 232 hablantes. Se usaron crops de longitud variable U(90, 180) frames con máscara de validez exacta. El autor documenta la progresión de EER en dominio: 24,90 % (1 utterance) en el paso 400, 14,27 % en el paso 2000 y 14,00 % en el paso 2400. La desviación estándar entre semillas del EER agrupado a 1 utterance es de 0,08 a 0,41 puntos absolutos.

## Capacidades

- Extraccion de embeddings de hablante de 192 dimensiones a partir de audio a 16 kHz.
- Verificación de hablante (1:1) mediante similitud coseno entre embeddings.
- Identificación de hablante (1:N) comparando el embedding contra un conjunto de referencia.
- Puntuación con cabezas GE2E (`w`, `b`), Dr-Vector y PFAS incluidas en los pesos.
- Procesamiento de audio con VAD por energía y normalización CMVN integrados en el frontend.
- Evaluación con métricas EER, minDCF y ROC-AUC (incluidas en `eval_results.json`).
- No soporta tool calling, agentes, visión, audio-a-texto ni generación de texto: es un extractor de características de audio.

## Casos de uso

- Verificación biométrica de voz en aplicaciones de acceso: se extrae el embedding del audio de entrada y se compara por similitud coseno contra el embedding de referencia del usuario; el modelo es adecuado por su tamano reducido y su latencia baja en CPU.
- Identificación de hablante en reuniones o transcripciones: se segmenta el audio por turnos y se compara cada embedding contra un registro de participantes para atribuir intervenciones.
- Benchmarking reproducible de pipelines de speaker recognition: al ser una implementación JAX/Flax de referencia con métricas publicadas, permite comparar variantes de pooling, pérdida o frontend bajo condiciones controladas.
- Detección de locutor en datasets de investigación: útil para tareas de diarización preliminar o control de calidad de corpus de audio en entornos académicos.
- Prototipado educativo de sistemas de verificación de voz: el modelo y la librería `flaxspeaker` permiten estudiar el pipeline completo (frontend, encoder, pooling, scoring) sin dependencias propietarias.
- Filtrado de audio por hablante en archivos multimedia: indexar fragmentos por embedding para recuperar intervenciones de una persona concreta en una colección de grabaciones.
- Integración en pipelines JAX existentes: al estar en formato Flax Msgpack y SafeTensors, se puede cargar directamente en flujos de trabajo JAX sin conversión a otros frameworks.

## Benchmarks y rendimiento

Datos de evaluación reportados por el autor en `eval_results.json` (EER en dominio, LibriSpeech):

| Metrica | Paso 400 | Paso 2000 | Paso 2400 (final) |
|---|---|---|---|
| EER 1 utterance | 24,90 % | 14,27 % | 14,00 % |
| EER 3 utterances | 22,20 % | 9,20 % | 9,20 % |
| EER universal pooled 1 utterance | no disponible | no disponible | 22,32 % |
| EER universal pooled 3 utterances | no disponible | no disponible | 18,23 % |

Referencias externas citadas por el autor (no resultados de este modelo): sistemas ECAPA-TDNN entrenados en VoxCeleb2-dev alcanzan ~0,9 % EER en VoxCeleb1-O completo; sistemas de menos de 1M de parámetros, ~2 % (EfficientTDNN). El modelo también reporta evaluación en un subconjunto de 10 hablantes de VoxCeleb1-O, pero los valores concretos no se detallan en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 2,03M de parámetros, los pesos en fp32 ocupan unos 8 MB, por lo que cualquier GPU consumer es suficiente.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU moderna (RTX 3060 o superior, A100, H100) acelera la extracción por lotes.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: librería `flaxspeaker` (JAX/Flax) como vía principal; los pesos SafeTensors pueden cargarse con `safetensors`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de audio).
- Latencia y throughput: no disponibles en la información proporcionada; el entrenamiento se realizó en CPU, lo que sugiere inferencia viable en CPU para cargas moderadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/datos | EER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ls_conformer_small_ext_softmax` | 2,03M | LibriSpeech, 232 hablantes | 14,00 % (1 utt, dominio) | Apache 2.0 | Hugging Face, JAX/Flax |
| ECAPA-TDNN (Desplanques et al., 2020) | ~20M (referencia) | VoxCeleb2-dev, 5.994 hablantes | ~0,9 % (VoxCeleb1-O) | no disponible | Referencia académica |
| EfficientTDNN (Wang et al., 2022) | <1M | VoxCeleb2-dev | ~2 % | no disponible | Referencia académica |

La comparación no es directa: los sistemas de referencia se entrenan sobre corpus de miles de hablantes, mientras que este checkpoint usa 232. El autor advierte que las cifras no son comparables en términos absolutos y que el modelo está pensado para comparaciones relativas dentro del benchmark FlaxSpeaker.

## Limitaciones y advertencias

- Corpus de entrenamiento muy reducido (232 hablantes, 5.788 utterances): el EER absoluto está acotado por la diversidad de hablantes y no representa el rendimiento en producción sobre poblaciones amplias.
- EER en dominio del 14,00 % (1 utterance) y 9,20 % (3 utterances): valores muy superiores a los sistemas estado del arte entrenados en VoxCeleb2-dev.
- Entrenado solo con LibriSpeech (inglés): el comportamiento en otros idiomas o acentos no está documentado (idiomas soportados: no disponible).
- No es un producto oficial de Google; es una reimplementación independiente basada en papers.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de degradación con audio ruidoso, canales telefónicos o condiciones acústicas distintas de las de entrenamiento; no se documentan evaluaciones fuera de dominio salvo el subconjunto de VoxCeleb1-O.
- El frontend no es un `AutoFeatureExtractor` de Hugging Face; requiere usar `flaxspeaker.AudioFrontend` para reproducir los resultados.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías de idoneidad para aplicaciones biométricas reales.
- La variante de extended-set softmax implementada difiere de la ecuación del paper original; los resultados no son directamente comparables con los publicados allí.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/ls_conformer_small_ext_softmax
- Colección FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
