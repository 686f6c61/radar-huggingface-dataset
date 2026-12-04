# pilabs-dev/parakeet-ultra-sherpa-onnx-int8

## Resumen

Parakeet Ultra sherpa-onnx int8 es una distribucion cuantizada a int8 del modelo de reconocimiento automatico del habla (ASR) Parakeet Ultra de Moondream, empaquetada en el formato `nemo_transducer` que consume la libreria sherpa-onnx. El modelo base original es NVIDIA Parakeet TDT 0.6B v3, un transformer de tipo transducer (TDT, Token-and-Duration Transducer) con unos 600 millones de parametros, afinado posteriormente por Moondream. Esta version concreta es una copia sin modificaciones del repositorio de tpmaerk, publicada por pilabs-dev para que la aplicacion Android de dictado offline nvoicia no dependa de que un repositorio de terceros siga en linea.

El interes practico del modelo esta en su orientacion a inferencia en CPU: los tres componentes del transducer (encoder, decoder y joiner) estan en ONNX cuantizado a int8, con un peso total de aproximadamente 670 MB, lo que permite ejecutar ASR multilingue en dispositivos sin GPU. Cubre 25 idiomas europeos, entre ellos el espanol, y su licencia CC BY 4.0 permite uso comercial con atribucion.

Frente al Parakeet TDT 0.6B v3 original, el afinado de Moondream reduce la tasa de error de palabra (WER) en la prueba FLEURS de frances del 8,60 % al 7,24 %, manteniendo el mismo tamano y la misma velocidad de inferencia, y reutilizando el mismo `tokens.txt` que v3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer transducer TDT (Token-and-Duration Transducer), formato `nemo_transducer` de sherpa-onnx |
| Parametros totales | aproximadamente 0,6 mil millones (heredados de Parakeet TDT 0.6B v3) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR por segmentos de audio, no de texto) |
| Tipos de cuantizacion | int8 (encoder, decoder y joiner en ONNX int8) |
| Idiomas soportados | 25: bg, cs, da, de, el, en, es, et, fi, fr, hr, hu, it, lt, lv, mt, nl, pl, pt, ro, ru, sk, sl, sv, uk |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX int8 (`encoder.int8.onnx`, `decoder.int8.onnx`, `joiner.int8.onnx`) mas `tokens.txt` |

## Arquitectura y entrenamiento

El modelo es un transducer TDT, una variante de arquitectura encoder-decoder con joiner que predice conjuntamente tokens y duraciones, lo que permite emisiones no autorregresivas mas eficientes que un transducer clasico. La parte acustica es un encoder transformer que procesa caracteristicas de 128 dimensiones (`feature_dim=128`), seguido de un decoder de prediccion y un joiner que combina ambas representaciones. El modelo original procede de NVIDIA (Parakeet TDT 0.6B v3), y Moondream realizo un post-entrenamiento adicional cuyos detalles concretos (datos, numero de tokens, uso de RLHF o DPO) no se documentan en la informacion disponible.

La innovacion de esta distribucion no esta en el entrenamiento sino en el empaquetado: la conversion a sherpa-onnx int8 conserva el mismo `tokens.txt` que v3 y, segun el autor, mantiene la misma velocidad y tamano que la version int8 de v3, con una mejora de WER atribuible al afinado de Moondream. No se dispone de informacion sobre la composicion del dataset de post-entrenamiento ni sobre tecnicas adicionales como decodificacion especulativa.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en 25 idiomas europeos, incluido el espanol.
- Inferencia en CPU gracias a la cuantizacion int8 y al runtime sherpa-onnx, sin necesidad de GPU.
- Procesamiento por segmentos de audio offline (reconocedor `OfflineRecognizer`), adecuado para dictado y transcripcion de ficheros.
- Decodificacion greedy integrada en sherpa-onnx (segun la medicion del autor).
- Multilingue con un unico conjunto de pesos y un unico vocabulario de tokens.
- No soporta tool calling, function calling, agentes, vision, audio generativo ni modo de razonamiento: es exclusivamente un modelo ASR.

## Casos de uso

- Dictado por voz en aplicaciones moviles offline: es precisamente el escenario para el que se publica este repositorio, ya que la app Android nvoicia lo descarga y lo ejecuta en el dispositivo sin conexion, aprovechando el bajo peso (unos 670 MB) y la inferencia en CPU.
- Transcripcion de reuniones y notas de voz en local: el modelo procesa ficheros de audio por segmentos con sherpa-onnx, lo que permite transcribir grabaciones sin enviar datos a la nube, relevante por privacidad.
- Subtitulado y post-produccion de video en espanol y otras lenguas europeas: la cobertura de 25 idiomas permite generar transcripciones base que luego se revisan, con el ahorro de no depender de un servicio externo.
- Sistemas de atencion al cliente con transcripcion previa: se puede usar como primer paso ASR en un pipeline que alimente un LLM o un motor de busqueda sobre las conversaciones, ejecutandose en servidores sin GPU.
- Investigacion en ASR multilingue de bajo coste: al ser int8 y ONNX, sirve como linea base reproducible en CPU para comparar con otros modelos o para experimentar con normalizacion de texto y metricas WER.
- Accesibilidad: conversion de voz a texto en tiempo casi real en equipos modestos para personas con dificultades de escritura o para interfaces manos libres.
- Despliegue en dispositivos embebidos o Raspberry Pi: el formato ONNX int8 y el runtime sherpa-onnx permiten integrar ASR en hardware con recursos limitados donde un modelo en fp32 no cabria.

## Benchmarks y rendimiento

Unica medicion publicada por el autor: sherpa-onnx 1.13.8, CPU, 4 hilos, busqueda greedy, particion de test FLEURS en frances (676 clips, 117 minutos), normalizacion simple (minusculas, sin puntuacion):

| Modelo (int8) | WER |
|---|---|
| Parakeet TDT 0.6B v3 (csukuangfj) | 8,60 % |
| Parakeet Ultra (este repositorio) | 7,24 % |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros idiomas distintos del frances.

## Requisitos de hardware

- VRAM: no aplica en el escenario previsto; el modelo esta pensado para CPU. El peso en disco es de aproximadamente 670 MB (encoder 652 MB, decoder 11,8 MB, joiner 6,4 MB, tokens 94 KB).
- Memoria RAM estimada: del orden de 1 a 1,5 GB durante la inferencia en CPU, segun el runtime y el tamano de los segmentos de audio (estimacion, no dato publicado).
- GPU recomendadas: no se documentan; al ser ONNX int8 puede ejecutarse con ejecucion en CPU. Cualquier GPU moderna (RTX 4090, A100, H100) podria acelerarlo si el runtime lo permite, pero no hay cifras publicadas.
- Cabe en cualquier ordenador de consumo e incluso en moviles Android de gama media, que es el objetivo declarado.
- Opciones de despliegue: sherpa-onnx (libreria oficial, con API Python `OfflineRecognizer.from_transducer`), y en general cualquier runtime compatible con ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR.
- Latencia y throughput: el autor afirma que la velocidad es la misma que la de Parakeet TDT 0.6B v3 int8, pero no publica cifras de RTF ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato / cuantizacion | WER FLEURS fr | Licencia |
|---|---|---|---|---|---|
| Parakeet Ultra sherpa-onnx int8 (este) | ~0,6 B | 25 | ONNX int8 | 7,24 % | CC BY 4.0 |
| Parakeet TDT 0.6B v3 int8 (csukuangfj) | ~0,6 B | 25 (v3) | ONNX int8 | 8,60 % | CC BY 4.0 |
| Parakeet Ultra (moondream, base) | ~0,6 B | 25 | pesos originales NeMo | no disponible | CC BY 4.0 |

No se dispone en la informacion proporcionada de datos comparativos con otros modelos ASR como Whisper, por lo que la comparativa se limita a las variantes del mismo linaje Parakeet.

## Limitaciones y advertencias

- Es un modelo exclusivamente ASR: no genera texto libre, no razona, no hace codigo ni soporta tool calling.
- Los unicos benchmarks publicados son de frances; el rendimiento en espanol y en el resto de los 24 idiomas no esta documentado y puede variar.
- Riesgo de errores de transcripcion en audio con ruido, acentos marcados, solapamiento de hablantes o vocabulario tecnico; no hay datos de robustez publicados.
- No se documentan sesgos especificos, pero al derivar de un modelo entrenado con datos no descritos, pueden aparecer sesgos dialectales o de dominio.
- El repositorio es una copia sin cambios de otro repositorio de terceros; la responsabilidad de mantenimiento y de la conversion recae en el autor original (tpmaerk) y en Moondream, no en pilabs-dev.
- Licencia CC BY 4.0: permite uso comercial, pero exige atribucion a NVIDIA, Moondream y tpmaerk segun la cadena indicada en la model card.
- No se especifican limitaciones de longitud de audio por segmento; conviene trocear audios largos para evitar problemas de memoria.
- El modelo no incluye puntuacion ni mayusculas de forma garantizada (la medicion aplica normalizacion que las elimina).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pilabs-dev/parakeet-ultra-sherpa-onnx-int8
- Modelo base (Moondream): https://huggingface.co/moondream/parakeet-ultra
- Modelo original NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Conversion original a sherpa-onnx int8: https://huggingface.co/tpmaerk/parakeet-ultra-sherpa-onnx-int8
- Version int8 de referencia de v3: https://huggingface.co/csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8
