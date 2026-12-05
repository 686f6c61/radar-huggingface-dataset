# wq2012/univ_conformer_small_dr_vectors

## Resumen

`univ_conformer_small_dr_vectors` es un extractor de embeddings de locutor (speaker embeddings) implementado en JAX/Flax y publicado por el autor `wq2012` bajo el paraguas de la libreria FlaxSpeaker. No es un modelo de lenguaje: su funcion es convertir fragmentos de audio en vectores de 192 dimensiones que representan la identidad del hablante, para tareas de verificacion e identificacion de locutor. El checkpoint es una reimplementacion desde cero, basada unicamente en papers publicados (GE2E, Dr-Vectors, ATP y PFAS), de algoritmos de reconocimiento de locutor.

La arquitectura combina un backbone Conformer de tamano "small" con pooling temporal atencional (ATP) y una cabeza de verificacion Dr-Vector reducida. El modelo tiene solo 2.088.007 parametros de inferencia (encoder mas cabeza de scoring, excluyendo los pesos del clasificador de entrenamiento), lo que lo situa en la categoria de modelos ultra-ligeros capaces de ejecutarse en CPU.

Es relevante como referencia reproducible y controlada dentro del benchmark FlaxSpeaker: el autor advierte explicitamente que se entreno sobre un corpus pequeno de 381 locutores y 9.447 utterances, no sobre VoxCeleb2-dev, y que sus EER absolutos no son comparables con sistemas industriales. Su utilidad principal es la comparacion relativa entre variantes y la experimentacion educativa o de prototipado en JAX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante "small") con pooling temporal atencional (ATP) y cabeza de scoring Dr-Vector reducida |
| Parametros totales | 2.088.007 (encoder + cabeza de scoring; excluye pesos del clasificador de entrenamiento) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (crops de entrenamiento variables de U(90, 180) frames) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo es independiente del idioma en la practica, pero la model card no lo declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, Flax msgpack (`flax_model.msgpack`) |
| Dimension del embedding de salida | 192 |
| Frontend de audio | Mel log-natural de 80 dimensiones a 16 kHz, VAD por energia a nivel de frame, CMVN |
| Objetivo de entrenamiento | Extended-Set Softmax mezclado (0,50 row-softmax + 0,50 extended-set con desplazamiento logit de -log N) |
| Datos de entrenamiento | LibriSpeech + CN-Celeb2 + VoxCeleb1 (381 locutores, 9.447 utterances) |
| Pasos de entrenamiento | 4.600 pasos x 32 utterances (~15,58 epocas), semilla 42 |
| Libreria | flaxspeaker (JAX/Flax) |

## Arquitectura y entrenamiento

El backbone es un Conformer de configuracion "small", una arquitectura que combina convoluciones y auto-atencion para capturar patrones locales y globales en la secuencia de frames acusticos. Sobre la salida del encoder se aplica un pooling temporal atencional (ATP), originalmente propuesto para identificacion de idioma en streaming, que agrega la informacion temporal en un unico vector. La cabeza de verificacion es una variante reducida de Dr-Vector sin separacion base/side-info, con capas ocultas (128, 64) con ReLU y LayerNorm, y un peso residual fijo de 0,25. El objetivo de entrenamiento es una variante propia de Extended-Set Softmax que mezcla row-softmax y extended-set con un desplazamiento logit de -log N, distinta de la ecuacion 2 del paper original.

El entrenamiento se realizo sobre un pool controlado de tres dominios (LibriSpeech, CN-Celeb2 y VoxCeleb1) con 381 locutores y 9.447 utterances, usando crops de longitud variable U(90, 180) frames con mascara de validez exacta. Se ejecutaron 4.600 pasos de gradiente con mini-batches de 32 utterances (8 locutores x 4 utterances), lo que equivale a unas 15,58 epocas, con warmup de 460 pasos y semilla 42, en una estacion de trabajo con CPU. El EER agrupado paso de 27,12 % (1 utterance) en el paso 400 a 19,43 % en el paso final 4.600, con una meseta de convergencia clara sobre este corpus pequeno. La desviacion estandar entre semillas 0-2 es de 0,08-0,41 % absoluto en EER agrupado de 1 utterance, y el intervalo de confianza bootstrap al 95 % con 8.000 ensayos tiene una semianchura de aproximadamente 0,8 %.

## Capacidades

- Extraccion de embeddings de locutor de 192 dimensiones a partir de audio a 16 kHz.
- Verificacion de locutor (1:1): comparacion de dos fragmentos para determinar si pertenecen al mismo hablante.
- Identificacion de locutor (1:N): busqueda del locutor mas probable en un conjunto cerrado de referencia.
- Scoring de verificacion mediante la cabeza Dr-Vector reducida, con puntuaciones calibradas para decisiones de umbral.
- Funcionamiento multilingue por diseno (entrenado con LibriSpeech en ingles, CN-Celeb2 en chino y VoxCeleb1 multilingue), aunque la model card no declara una lista de idiomas.
- Inferencia en CPU: el tamano reducido (2,09 M parametros) permite ejecucion sin GPU.
- No soporta tool calling, agentes, vision ni audio generativo; es exclusivamente un extractor de caracteristicas de audio.

## Casos de uso

- Verificacion biometrica de acceso: el modelo genera un embedding del audio capturado y lo compara con el vector de referencia del usuario registrado; su tamano de 2 M parametros permite ejecutarlo en el dispositivo o en un servidor modesto con latencia baja.
- Diarizacion de reuniones: combinado con un segmentador de voz, los embeddings permiten agrupar segmentos por locutor y etiquetar quien habla en cada momento de una transcripcion.
- Control de calidad de datasets de voz: detectar utterances mal etiquetadas o duplicadas comparando embeddings entre muestras del mismo locutor declarado.
- Autenticacion en call centers: verificar de forma pasiva que la persona que llama coincide con el titular registrado, usando fragmentos cortos de audio.
- Investigacion y docencia en reconocimiento de locutor: el checkpoint sirve como referencia reproducible en JAX/Flax para comparar variantes de backbone, pooling y funciones de perdida dentro del benchmark FlaxSpeaker.
- Prototipado de pipelines de audio en JAX: al estar implementado en Flax con pesos en safetensors y msgpack, se integra en flujos de experimentacion con JIT y aceleracion en TPU/GPU sin salir del ecosistema JAX.
- Indexacion y busqueda de archivos de audio: generar embeddings de una biblioteca de grabaciones y permitir busquedas por similitud de voz para localizar intervenciones de una persona concreta.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de EER agrupado durante el entrenamiento y la evaluacion multidominio del checkpoint. No se han publicado resultados de benchmarks estandar (VoxCeleb1-O completo, MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | Paso 400 | Paso 4000 (rodilla) | Paso 4600 (final) |
|---|---|---|---|
| EER agrupado 1 utterance | 27,12 % | 19,49 % | 19,43 % |
| EER agrupado 3 utterances | 24,90 % | 14,93 % | 15,13 % |

Referencias orientativas citadas por el autor: sistemas ECAPA-TDNN entrenados en VoxCeleb2-dev alcanzan ~0,9 % EER en VoxCeleb1-O completo (Desplanques et al., 2020), y sistemas de menos de 1 M de parametros ~2 % (Wang et al., EfficientTDNN, 2022). Estas cifras no son comparables directamente con este checkpoint, entrenado sobre 381 locutores.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 2,09 M parametros en fp32 los pesos ocupan aproximadamente 8 MB, y el consumo dominante es el buffer de audio y las activaciones intermedias.
- GPU recomendadas: cualquier GPU moderna es sobredimensionada; funciona correctamente en CPU. En GPU, una RTX 4090 o A100 no aportan ventaja practica frente a CPU para inferencia por utterance.
- Cabe en cualquier GPU consumer, e incluso en dispositivos embebidos y Raspberry Pi, dado el reducido numero de parametros.
- Opciones de despliegue: libreria `flaxspeaker` (JAX/Flax), carga directa de safetensors o msgpack. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento se realizo en CPU, lo que sugiere que la inferencia por utterance es viable sin acelerador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | EER de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `univ_conformer_small_dr_vectors` | 2,09 M | crops de 90-180 frames | 19,43 % (1 utt) en corpus de 381 locutores | Apache 2.0 | Hugging Face, PyPI |
| ECAPA-TDNN (Desplanques et al., 2020) | ~20 M (tipico) | utterances completas | ~0,9 % en VoxCeleb1-O | codigo de referencia publico | implementaciones comunitarias |
| EfficientTDNN (Wang et al., 2022) | <1 M | utterances completas | ~2 % en VoxCeleb1-O | no disponible | paper |
| Dr-Vectors (paper original) | no disponible | no disponible | no disponible | no disponible | paper |

La comparacion no es homogenea: los EER de ECAPA-TDNN y EfficientTDNN corresponden a VoxCeleb2-dev con miles de locutores, mientras que este checkpoint se entreno con 381 locutores. La comparacion valida es relativa, dentro del benchmark FlaxSpeaker.

## Limitaciones y advertencias

- Corpus de entrenamiento muy pequeno (381 locutores, 9.447 utterances): los EER absolutos estan acotados por la diversidad de locutores y no son representativos de un sistema en produccion.
- No es una reproduccion a gran escala de los papers: el autor lo declara explicitamente como checkpoint de benchmark de corpus pequeno.
- No es un producto oficial de Google; es una reimplementacion independiente.
- Riesgo de sesgo por dominio: el modelo se entreno con tres dominios concretos (lectura en ingles, chino y YouTube multilingue); su rendimiento puede degradarse en condiciones acusticas, canales o idiomas no representados.
- La model card no declara lista de idiomas ni evaluaciones por idioma.
- No hay datos publicados sobre calibracion de umbrales en produccion ni sobre robustez ante ruido, reverberacion o ataques de suplantacion.
- No dispone de frontend `AutoFeatureExtractor` de Hugging Face: requiere usar `flaxspeaker.AudioFrontend` para el preprocesado (Mel de 80 dimensiones, VAD por energia, CMVN), lo que complica la integracion con pipelines estandar de transformers.
- Licencia Apache 2.0 permite uso comercial, pero la falta de garantias y el tamano del corpus desaconsejan su uso como unico sistema biometrico en produccion.
- No se han publicado resultados de benchmarks estandar ni comparaciones homogeneas con sistemas industriales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_conformer_small_dr_vectors
- Coleccion FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
