# wq2012/ls_conformer_small_cosface

## Resumen

`ls_conformer_small_cosface` es un modelo de extraccion de embeddings de locutor (speaker embeddings) implementado en JAX/Flax y publicado por el usuario `wq2012` dentro de la coleccion FlaxSpeaker Ablation Zoo. Su funcion es convertir un fragmento de audio de voz en un vector de 192 dimensiones que permite verificar o identificar a un hablante mediante similitud coseno, una tarea de feature-extraction orientada a speaker verification y speaker recognition.

El modelo combina un backbone Conformer de tamano `small` como encoder, un cabezal de pooling temporal atento (ATP, tomado del articulo arXiv:2202.12163 sobre identificacion de idioma) y un objetivo de entrenamiento CosFace con margen angular. Los pesos de inferencia (encoder y cabezal de puntuacion, excluyendo el clasificador de entrenamiento) suman 2.029.892 parametros, con una representacion de salida de 192 dimensiones y un frontend de audio de 80 mel bins en escala logaritmica natural a 16.000 Hz con VAD por energia y CMVN.

Conviene leer la model card antes de usarlo: es un checkpoint de ablacion entrenado en un subconjunto controlado y reducido de LibriSpeech (232 locutores, 5.788 enunciados) hasta convergencia en 2.400 pasos, no una reproduccion a gran escala de los articulos de referencia. El autor lo archiva para comparaciones relativas controladas dentro de FlaxSpeaker y remite a los seis modelos flagship de la coleccion principal para uso en produccion. Su interes actual es metodologico: un zoo abierto y reproducible en JAX para comparar arquitecturas y funciones de perdida de reconocimiento de locutor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (backbone `conformer` tamano `small`) + pooling temporal atento (ATP) + cabezal CosFace |
| Parametros totales | 2.029.892 (encoder + cabezal de puntuacion; excluye pesos del clasificador solo de entrenamiento) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible; entrenado con recortes de longitud variable U(90, 180) frames |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan versiones GGUF ni cuantizaciones) |
| Idiomas soportados | No disponible; es un modelo de audio independiente del idioma, entrenado solo con LibriSpeech (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) |
| Dimension del embedding | 192 |
| Scorer de verificacion | Similitud coseno (`cosine`) |
| Frontend de audio | 80 mel bins en log natural a 16.000 Hz, VAD por energia a nivel de frame y CMVN (`flaxspeaker.AudioFrontend`, no un `AutoFeatureExtractor` de Hugging Face) |
| Libreria | `flaxspeaker` (JAX/Flax) |
| Pipeline | feature-extraction |
| Datos de entrenamiento | LibriSpeech (232 locutores, 5.788 enunciados) |
| Descargas / likes | 148 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo sigue un diseno clasico de reconocimiento de locutor: un encoder Conformer que procesa tramas de audio, un pooling temporal atento (ATP) que resume la secuencia en un vector unico y un cabezal de puntuacion CosFace que anade un margen angular sobre el espacio de embeddings. El checkpoint es parte de una reimplementacion desde cero en JAX/Flax, escrita unicamente a partir de articulos publicados (GE2E, Dr-Vectors, ATP y PFAS) y sin codigo ni datos propietarios. El autor declara explicitamente que no es un producto oficialmente soportado por Google y que los experimentos originales de esos articulos se ejecutaron en infraestructura y datos internos de Google, no con esta libreria.

El entrenamiento se hizo hasta convergencia con 2.400 pasos de gradiente y lotes de 64 enunciados (8 locutores x 4 enunciados), es decir, unas 26,54 epocas sobre un pool de LibriSpeech de 5.788 enunciados y 232 locutores, con semilla 42 y ejecucion en una estacion de trabajo con CPU. El calentamiento del margen angular se aplica linealmente durante los primeros 300 pasos antes de fijar el margen objetivo. Los recortes de audio son de longitud variable U(90, 180) frames con mascara exacta de validez, coherente con la configuracion `variable_length_training: true` de los pesos publicados. La evolucion de la tasa de error de igualdad (EER) en dominio LibriSpeech va de 23,73 % (1 enunciado) y 19,00 % (3 enunciados) en el paso 400 a 8,03 % y 4,10 % en el paso 2400; el EER final con pooling universal es de 17,62 % (1 enunciado) y 13,67 % (3 enunciados). La desviacion tipica entre semillas 0-2 del EER agrupado a 1 enunciado es de 0,08-0,41 % absoluto, y el intervalo de confianza bootstrap del 95 % con 8.000 ensayos tiene una semianchura de aproximadamente 0,8 %.

## Capacidades

- Extraccion de embeddings de locutor de 192 dimensiones a partir de audio de voz.
- Verificacion de locutor (misma persona o no) mediante similitud coseno entre embeddings.
- Reconocimiento de locutor cerrado y abierto (identificacion contra un conjunto de referencia) usando el mismo espacio de embeddings.
- Entrada robusta a duraciones variables gracias al frontend con VAD por energia y CMVN.
- Puntuacion con margen angular entrenada con CosFace, que comprime las clases y mejora la separabilidad coseno.
- Modo de evaluacion agrupado (`universal pooling`) para comparaciones de verificacion con varios enunciados.
- No soporta generacion de texto, tool calling, agentes, vision, audio generativo ni capacidades multilingues declaradas.

## Casos de uso

- Verificacion de acceso por voz en aplicaciones de baja criticidad: el modelo genera un embedding de una frase de audio y se compara por coseno con el embedding de referencia; su tamano reducido (2M de parametros) permite ejecutarlo en CPU o en el dispositivo.
- Diarizacion post-proceso de grabaciones: extraccion de embeddings por segmentos y agrupacion con similitud coseno para etiquetar quien habla en cada tramo de una reunion o una clase.
- Autenticacion de locutor en un pipeline de atencion telefónica: comparar el embedding de la llamada con el del cliente registrado, con umbral extraido del EER en el conjunto de evaluacion.
- Evaluacion comparativa de arquitecturas de reconocimiento de locutor: el checkpoint sirve como linea base `conformer small` con perdida CosFace dentro del zoo de ablaciones de FlaxSpeaker, para comparar contra variantes con GE2E, Dr-Vectors o PFAS.
- Reproduccion de investigacion y docencia: permite a un investigador replicar un experimento completo en JAX/Flax sobre un corpus pequeno y libre, sin depender de datos internos ni de implementaciones propietarias.
- Filtrado y curaduria de datasets de audio: detectar duplicados o solapamientos de locutores entre conjuntos mediante la similitud de embeddings.
- Control de calidad en grabacion de locucion: verificar que la voz registrada en una sesion corresponde al locutor contratado antes de aceptar el material.

## Benchmarks y rendimiento

La model card publica EER en dominio LibriSpeech a lo largo del entrenamiento, sin tabla comparativa frente a modelos externos. Los datos disponibles son los siguientes.

| Punto de entrenamiento | EER 1 enunciado | EER 3 enunciados |
|---|---|---|
| Paso 400 | 23,73 % | 19,00 % |
| Paso 2000 | 8,53 % | 4,50 % |
| Paso 2400 (final) | 8,03 % | 4,10 % |
| Paso 2400, pooling universal | 17,62 % | 13,67 % |

El autor menciona como referencia orientativa que los sistemas ECAPA-TDNN publicados entrenados con VoxCeleb2-dev alcanzan aproximadamente un 0,9 % de EER en la lista completa VoxCeleb1-O, y que los sistemas con menos de 1M de parametros se situan alrededor del 2 %. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible, dado que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM para inferencia: del orden de decenas de megas en FP32 con 2,03 M de parametros; no se publican requisitos oficiales.
- GPU recomendadas: no disponible; el autor indica que el entrenamiento se realizo en una estacion de trabajo con CPU.
- Compatibilidad con GPU de consumo: cabe holgadamente en cualquier GPU de consumo y en CPU, tanto por parametros como por tamano de memoria.
- Opciones de despliegue: ejecucion nativa con JAX/Flax mediante la libreria `flaxspeaker`; no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; dependen de la duracion del audio y del backend JAX empleado.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Datos de entrenamiento | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `wq2012/ls_conformer_small_cosface` | Conformer + ATP + CosFace, embedding de 192 d | 2.029.892 | LibriSpeech, 232 locutores, 5.788 enunciados | Recortes de 90-180 frames | Apache-2.0 | Hugging Face y PyPI `flaxspeaker` |
| ECAPA-TDNN (referencia citada en la model card) | TDNN con atencion | No disponible en la informacion | VoxCeleb2-dev | No disponible | No disponible | No disponible |
| Sistemas sub-1M tipo EfficientTDNN (referencia citada) | TDNN eficiente | menos de 1M | No disponible en la informacion | No disponible | No disponible | No disponible |
| Resto del FlaxSpeaker Ablation Zoo (55 modelos) | Variantes de backbone, pooling y perdida | Variables | Mismo corpus controlado | Mismo pipeline | Apache-2.0 | Coleccion de Hugging Face |

Los modelos comparables de la model card se citan solo como orientacion de rendimiento, sin datos de parametros, licencia ni disponibilidad en la informacion disponible.

## Limitaciones y advertencias

- Es un checkpoint de ablacion de tier 1 entrenado con 232 locutores y 5.788 enunciados; el propio autor recomienda los seis modelos flagship de la coleccion principal para uso en produccion.
- El EER absoluto esta acotado por la diversidad de locutores del corpus de entrenamiento: 8,03 % (1 enunciado) y 4,10 % (3 enunciados) en LibriSpeech, frente a valores de referencia del orden del 0,9-2 % en sistemas entrenados con miles de locutores.
- Entrenado exclusivamente con LibriSpeech en ingles; no se declara evaluacion multilingue ni robustez frente a acentos, ruido de fondo o canales telefonicos no vistos.
- Riesgo de falsos positivos y negativos derivado de entrenar sobre un corpus pequeno; el umbral de decision debe calibrarse en el dominio de despliegue.
- El frontend de audio es especifico de la libreria (`flaxspeaker.AudioFrontend`), no un `AutoFeatureExtractor` de Hugging Face, por lo que la integracion en tuberias estandar requiere preprocesado propio con 80 mel bins en log natural a 16.000 Hz, VAD y CMVN.
- La licencia Apache-2.0 permite uso comercial, pero el autor declara que no es un producto oficialmente soportado por Google y que no procede de codigo o datos propietarios.
- El checkpoint es un ejemplo de evaluacion de la pesquisa: los resultados de los articulos de referencia no se reproducen a escala y no deben presentarse como tal.
- No se publican versiones cuantizadas ni formatos GGUF, por lo que no hay ruta documentada para despliegues ligeros fuera del entorno JAX/Flax.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/ls_conformer_small_cosface
- Coleccion FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- GE2E, arXiv:1710.10467: https://arxiv.org/abs/1710.10467
- Dr-Vectors, arXiv:2104.01989: https://arxiv.org/abs/2104.01989
- ATP, arXiv:2202.12163: https://arxiv.org/abs/2202.12163
- PFAS, arXiv:2203.05642: https://arxiv.org/abs/2203.05642
