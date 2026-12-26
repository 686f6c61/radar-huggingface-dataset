# wq2012/ls_ecapa_tdnn_base_ge2e

## Resumen

`ls_ecapa_tdnn_base_ge2e` es un modelo de verificacion e identificacion de hablante (speaker recognition) implementado en JAX/Flax por el autor wq2012 dentro del proyecto FlaxSpeaker. Recibe audio a 16 kHz y produce un embedding de 256 dimensiones por segmento de voz, que se compara mediante similitud coseno para determinar si dos locuciones pertenecen al mismo hablante. Emplea una red ECAPA-TDNN de tamano "base" con pooling por atencion estadistica (`asp`) y un objetivo de entrenamiento GE2E softmax.

Con 3.199.264 parametros totales y un repo de 0,1 GB, es un modelo ligero pensado para inferencia en CPU. Su relevancia radica en que es una reimplementacion desde cero, en codigo abierto y con licencia Apache 2.0, de algoritmos de reconocimiento de hablante publicados en papers (GE2E, Dr-Vectors, ATP y PFAS), sin codigo ni datos propietarios.

La advertencia principal es que se trata de un checkpoint de convergencia sobre un corpus pequeno (232 hablantes, 5.788 enunciados de LibriSpeech, 2.600 pasos, ~14,37 epocas), no una reproduccion a gran escala de los resultados de los papers. Los EER medidos en dominio (LibriSpeech) son del 10,60 % con 1 utterance y del 6,20 % con 3 utterances, muy lejos de los sistemas entrenados en VoxCeleb2-dev.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (`base`) con pooling temporal `asp` |
| Parametros totales | 3.199.264 (metadatos del Hub); 3.190.626 de inferencia (encoder + cabeza de scoring, excluye pesos de clasificador solo de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; se entrena con recortes variables de 90 a 180 frames y el frontend aplica 80-dim Mel a 16 kHz con VAD por energia |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors y msgpack en precision nativa) |
| Idiomas soportados | No disponibles; el entrenamiento usa LibriSpeech (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` (SafeTensors) y `flax_model.msgpack` (Flax Msgpack) |

## Arquitectura y entrenamiento

El backbone es una ECAPA-TDNN de tamano base, una red de tipo TDNN con agregacion de contexto y modulos de atencion por canal, heredera de la linea de Speaker Verification de ECAPA. Sobre la salida del encoder se aplica pooling por atencion estadistica (`asp`) y se proyecta a un embedding de 256 dimensiones. La verificacion se realiza con similitud coseno entre embeddings. El modelo se entrena con el objetivo GE2E softmax (Wan et al. 2018, ecuacion 6, con centroides leave-one-out exactos), y la configuracion incluye cabezas adicionales de Dr-Vectors y PFAS.

El frontend de audio es propio de `flaxspeaker`, no un `AutoFeatureExtractor` de Hugging Face: 80 dimensiones de Mel en escala logaritmica natural a 16.000 Hz, VAD a nivel de frame por energia y normalizacion CMVN. El entrenamiento se realizo con 2.600 pasos de gradiente, batches de 32 utterances (8 hablantes x 4 utterances), warmup de 260 pasos y semilla 42, lo que equivale a ~14,37 epocas sobre 5.788 utterances de 232 hablantes de LibriSpeech, ejecutado en una estacion de trabajo con CPU. Se aplico recortes variables `U(90, 180)` frames con mascara de validez exacta, y el fingerprint de perdida en el paso 0 (2,0984) coincide con el checkpoint publicado.

Las innovaciones tecnicas heredadas de los papers de referencia incluyen el pooling ATP (repurposado de un paper de identificacion de idioma), las cabezas de Dr-Vectors con Decision Residual Networks y el scoring PFAS. El autor declara explicitamente que no es un producto soportado oficialmente por Google y que las experimentaciones originales se ejecutaron con infraestructura y datos internos de Google, no con esta libreria.

## Capacidades

- Extraccion de embeddings de hablante de 256 dimensiones a partir de audio a 16 kHz.
- Verificacion de hablante: comparacion de dos segmentos mediante similitud coseno para decidir si pertenecen al mismo locutor.
- Identificacion de hablante: asignacion de un segmento a uno de un conjunto de hablantes registrados.
- Deteccion de actividad de voz (VAD) integrada por energia a nivel de frame.
- Normalizacion CMVN y frontend Mel de 80 dimensiones incluidos en la libreria `flaxspeaker`.
- Soporte de despliegue en CPU y en JAX/Flax (inferencia en JIT).
- Multiples opciones de scoring: coseno (por defecto), Dr-Vector y PFAS.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo, ni razonamiento multi-paso.

## Casos de uso

- Verificacion biomedica ligera en dispositivos embebidos: el modelo ocupa ~3,2 M de parametros y ~0,1 GB de repo, por lo que puede ejecutarse en CPU para autenticar al usuario por voz en un terminal o un kiosco sin GPU.
- Diarizacion basica asistida: combinado con un segmentador de voz (no incluido en el modelo), los embeddings de 256 dimensiones permiten agrupar por similitud coseno los segmentos de una grabacion y asignarlos a locutores distintos.
- Auditoria de grabaciones cortas: comparar un fragmento de 3 utterances contra una voz de referencia para detectar si coincide con la registrada, util en control de calidad de call centers sobre lotes pequenos.
- Banco de pruebas comparativo para investigacion: al ser un checkpoint de convergencia sobre 232 hablantes, sirve como punto de referencia reproducible y controlado dentro del benchmark FlaxSpeaker para medir cambios de arquitectura o de pooling.
- Prototipos en JAX: al estar implementado en Flax y distribuirse via `flaxspeaker` en PyPI, se integra en pipelines de investigacion que ya entrenan o infieren en JAX sin cambiar a PyTorch.
- Filtrado de contenido no deseado por identidad de voz en conjuntos de datos de audio: usar los embeddings como caracteristica para detectar y agrupar repetidores de locutor antes de etiquetar o balancear un corpus.

## Benchmarks y rendimiento

Los datos publicados por el autor en la model card corresponden a evaluacion en dominio (LibriSpeech) y a un subconjunto de 10 hablantes de VoxCeleb1-O, no a la lista completa. Se reproducen tal cual, sin comparacion directa con otros modelos en la informacion disponible.

| Metrica | 1 utterance | 3 utterances |
|---|---|---|
| EER en LibriSpeech (step 400) | 16,97 % | 13,50 % |
| EER en LibriSpeech (step 2200, "knee") | 10,73 % | 6,80 % |
| EER en LibriSpeech (step 2600, final) | 10,60 % | 6,20 % |
| Universal Pooled final | 20,12 % | 16,47 % |

Notas del autor: la desviacion estandar entre semillas 0-2 del EER pooled 1-utt es de 0,08-0,41 % absoluto, y el intervalo de confianza bootstrap del 95 % con 8.000 ensayos es de ~0,8 %. Para orientacion, el autor cita que los sistemas ECAPA-TDNN publicados entrenados en VoxCeleb2-dev alcanzan alrededor del 0,9 % de EER en la lista completa VoxCeleb1-O (Desplanques et al., 2020), y los sistemas de menos de 1 M de parametros cerca del 2 % (Wang et al., EfficientTDNN, 2022). Ademas, existe un `eval_results.json` con EER, minDCF y ROC-AUC, pero sus valores concretos no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible numericamente; con 3,19 M de parametros de inferencia en precision nativa el peso en memoria es de decenas de MB, muy por debajo de 1 GB.
- GPU recomendadas: no disponible; el modelo fue entrenado en una estacion de trabajo con CPU, lo que sugiere que la inferencia en CPU es viable.
- Cabe en GPU consumer: si, en cualquier GPU consumer actual (por ejemplo, RTX 3060, RTX 4060 o superiores); tambien cabe en CPU sin requisitos especiales.
- Opciones de despliegue: la libreria oficial es `flaxspeaker >= 0.9.0` en PyPI (JAX/Flax); los pesos se distribuyen en `safetensors` y `flax_model.msgpack`. No se documentan soporte de vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | EER de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/ls_ecapa_tdnn_base_ge2e` | 3,19 M (inferencia) | Recortes de 90-180 frames | 10,60 % (1-utt) / 6,20 % (3-utt) en LibriSpeech | Apache 2.0 | Hugging Face + PyPI `flaxspeaker` |
| ECAPA-TDNN (Desplanques et al., 2020) | No disponible | No disponible | ~0,9 % en VoxCeleb1-O completo | No disponible | No disponible como repo en la informacion dada |
| EfficientTDNN (Wang et al., 2022) | < 1 M | No disponible | ~2 % | No disponible | No disponible como repo en la informacion dada |

La comparativa con los dos sistemas citados por el autor se incluye solo como referencia de orden de magnitud: ambos se entrenaron sobre corpus de miles de hablantes (VoxCeleb2-dev, 5.994 hablantes, ~1,1 M de utterances) frente a los 232 hablantes de este checkpoint, por lo que no son comparables en condiciones equivalentes.

## Limitaciones y advertencias

- Entrenado exclusivamente con LibriSpeech (232 hablantes, 5.788 utterances, <= 25 utterances por hablante), por lo que su capacidad de generalizacion a otras condiciones acusticas, idiomas y acentos esta muy limitada.
- Es un checkpoint de convergencia sobre corpus pequeno, no una reproduccion a gran escala de los resultados de los papers; los EER son ~10x peores que un ECAPA-TDNN entrenado en VoxCeleb2-dev.
- El frontend de audio es propio de `flaxspeaker` (80-dim Mel, VAD, CMVN) y no un `AutoFeatureExtractor` de Hugging Face; no se puede usar directamente con los pipelines de audio estandar de `transformers`.
- Licencia Apache 2.0 permite uso comercial, pero el autor declara que no es un producto soportado oficialmente por Google y no ofrece garantias.
- No se documentan sesgos conocidos, pero el corpus de entrenamiento en ingles de audiolibros introduce sesgo hacia hablantes de ingles con condiciones de grabacion limpias.
- Riesgo de falsos positivos y negativos en entornos ruidosos no evaluado en la informacion disponible.
- La evaluacion en VoxCeleb1-O se limita a un subconjunto de 10 hablantes; no hay metricas en la lista completa.
- Idiomas soportados no declarados en los metadatos, pero el entrenamiento es monocorpus en ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/ls_ecapa_tdnn_base_ge2e
- Coleccion FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E (arXiv:1710.10467): https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors (arXiv:2104.01989): https://arxiv.org/abs/2104.01989
- Paper ATP (arXiv:2202.12163): https://arxiv.org/abs/2202.12163
- Paper PFAS (arXiv:2203.05642): https://arxiv.org/abs/2203.05642
- Datasets citados: LibriSpeech (`librispeech_asr`), CN-Celeb (`cnceleb`), VoxCeleb (`voxceleb`)
