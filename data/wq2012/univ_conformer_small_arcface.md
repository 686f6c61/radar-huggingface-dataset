# wq2012/univ_conformer_small_arcface

## Resumen

`univ_conformer_small_arcface` es un modelo de extraccion de embeddings de hablante (speaker embeddings) implementado en JAX/Flax y publicado por el autor wq2012 dentro del ecosistema FlaxSpeaker. Su proposito es generar representaciones vectoriales de 192 dimensiones a partir de audio de voz para tareas de verificacion y reconocimiento de hablante, puntuadas mediante similitud coseno. El modelo combina un backbone Conformer de tamano "small" con pooling temporal atento (ATP) y una funcion objetivo ArcFace, siguiendo la linea de trabajos como GE2E, Dr-Vectors, ATP y PFAS citados en su documentacion.

El modelo tiene 2.029.892 parametros de inferencia (encoder mas cabeza de scoring, excluyendo los pesos del clasificador usados solo en entrenamiento) y fue entrenado sobre un corpus controlado de 9.447 utterances y 381 hablantes procedente de LibriSpeech, CN-Celeb2 y VoxCeleb1. Es relevante ahora porque constituye un checkpoint de ablacion reproducible y pequeño que permite comparaciones controladas en JAX/Flax, con codigo abierto bajo licencia Apache 2.0 y pesos en safetensors.

Conviene subrayar que no es un modelo de produccion ni pretende serlo: el propio autor lo describe como un checkpoint de ablacion (Tier 1 Controlled Zoo) con un presupuesto de entrenamiento reducido (4.600 pasos, unas 31,16 epocas) y EER finales del 14,80 % (1 utterance) y del 10,10 % (3 utterances) en su conjunto de validacion, muy lejos del estado del arte en reconocimiento de hablante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante small) con pooling temporal atento (ATP) y objetivo ArcFace |
| Parametros totales | 2.029.892 (encoder + cabeza de scoring; excluye clasificador de entrenamiento) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible en terminos de tokens; el frontend usa recortes variables de 90 a 180 frames |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (modelo independiente del idioma; entrenado con datos en ingles y chino procedentes de LibriSpeech, CN-Celeb2 y VoxCeleb1) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Flax) |

Otras especificaciones relevantes:

| Parametro | Valor |
|---|---|
| Dimension del embedding de salida | 192 |
| Funcion de scoring | Similitud coseno |
| Frontend de audio | Mel de 80 dimensiones en escala logaritmica natural a 16.000 Hz, VAD por energia a nivel de frame y CMVN |
| Libreria | flaxspeaker (JAX/Flax) |
| Pipeline en el Hub | feature-extraction |
| Repo en el Hub | 0.0 GB segun metadatos |

## Arquitectura y entrenamiento

La arquitectura es un Conformer de tamano small, un modelo hibrido que combina bloques de atencion y convoluciones para modelar secuencias de audio. Sobre la salida del encoder se aplica un pooling temporal atento (ATP, repurposed de un paper de identificacion de idioma) que agrega la informacion a lo largo del tiempo en un vector de 192 dimensiones. El entrenamiento usa la perdida ArcFace, que introduce un margen angular en el espacio de embeddings para mejorar la separabilidad entre hablantes, y la verificacion se realiza con similitud coseno entre embeddings. Adicionalmente, la documentacion menciona componentes derivados de Dr-Vectors y PFAS en los ficheros del modelo.

El entrenamiento se realizo con 4.600 pasos de gradiente, lotes de 64 utterances (8 hablantes x 4 utterances), aproximadamente 31,16 epocas sobre un pool controlado de 9.447 utterances y 381 hablantes, con semilla 42 y entrenamiento sobre una estacion de trabajo con CPU. El calentamiento del margen angular se aplico linealmente durante los primeros 500 pasos. Los datos combinan LibriSpeech, CN-Celeb2 y VoxCeleb1, con recortes de longitud variable U(90, 180) frames y mascara de validez exacta. La evolucion del EER en validacion fue de 28,12 % (1 utterance) y 24,93 % (3 utterances) en el paso 400 a 14,80 % y 10,10 % en el paso 4.600, con un codo de rendimiento en el paso 4.000 (14,59 % y 10,00 %).

## Capacidades

- Extraccion de embeddings de hablante de 192 dimensiones a partir de audio de voz.
- Verificacion de hablante (comprobar si dos audios corresponden a la misma persona) mediante similitud coseno.
- Reconocimiento de hablante (identificacion de un hablante entre un conjunto cerrado dado un embedding).
- Procesamiento de audio con recortes de longitud variable entre 90 y 180 frames.
- Frontend de audio integrado: Mel de 80 dimensiones, VAD por energia y CMVN.
- Multiples dominios de entrenamiento: lectura en ingles (LibriSpeech) y voz en chino e ingles (CN-Celeb2, VoxCeleb1).
- No dispone de soporte de tool calling, agentes ni generacion de texto; es un extractor de caracteristicas de audio.
- Ejecucion sobre JAX/Flax, con pesos en safetensors y libreria `flaxspeaker` en PyPI.

## Casos de uso

- Prototipado de sistemas de verificacion de hablante en JAX/Flax: investigar y reproducir pipelines de extraccion de embeddings y scoring coseno sin depender de implementaciones propietarias, usando una libreria abierta en PyPI.
- Ablaciones controladas en investigacion: el checkpoint forma parte de un zoo de ablacion de 55 modelos, util para comparar variantes de backbone (Conformer small) frente a ConvNeXt o ECAPA en el mismo corpus y con el mismo presupuesto de entrenamiento.
- Desarrollo de demos educativas sobre reconocimiento de hablante: al tratarse de un modelo de 2 millones de parametros entrenado en CPU, puede ejecutarse en entornos modestos para ilustrar el ciclo completo de extraccion, enrollment y scoring.
- Pruebas unitarias y de regresion de librerias de audio: su tamano reducido y su bajo coste de inferencia permiten usarlo como fixture en tests que validan frontends, VAD, CMVN y pooling atento.
- Validacion de pipelines multi-dominio (ingles y chino): permite evaluar de forma cualitativa como se comporta un sistema de embeddings cuando se alimenta con audio de dominios diversos antes de pasar a modelos entrenados en miles de hablantes.
- Analisis de robustez en entornos de baja diversidad de hablantes: sirve para estudiar como escala la EER con el numero de utterances por hablante (comparativa 1 vs 3 utterances) en un corpus pequeño y controlado.

## Benchmarks y rendimiento

Datos de validacion reportados por el autor en la propia model card (conjunto controlado de 381 hablantes):

| Metrica | Paso 400 | Paso 4.000 | Paso 4.600 (final) |
|---|---|---|---|
| EER, 1 utterance | 28,12 % | 14,59 % | 14,80 % |
| EER, 3 utterances | 24,93 % | 10,00 % | 10,10 % |

Notas adicionales de la model card:
- Desviacion estandar entre semillas (0-2) del EER agrupado con 1 utterance: 0,08-0,41 % absoluto.
- Amplitud de la ventana de bootstrap del IC al 95 % (8.000 pruebas): ~0,8 %.

Referencias orientativas del propio autor (no del modelo):
- Sistemas ECAPA-TDNN publicados entrenados en VoxCeleb2-dev alcanzan ~0,9 % EER en la lista completa VoxCeleb1-O (Desplanques et al., 2020).
- Sistemas con menos de 1 millon de parametros alcanzan ~2 % EER (Wang et al., EfficientTDNN, 2022).

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K y similares no aplican a esta tarea) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~2 millones de parametros (unos 8 MB en fp32), puede ejecutarse integramente en CPU, tal y como confirma el autor respecto al entrenamiento. En GPU la huella de memoria es negligible.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU con soporte JAX o incluso CPU es suficiente. No aplican recomendaciones de A100, H100 o RTX 4090.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: JAX/Flax mediante la libreria `flaxspeaker` (PyPI) y pesos safetensors; no se documentan versiones para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de extraccion de caracteristicas de audio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / corpus | Rendimiento EER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `univ_conformer_small_arcface` (este) | 2,03 M | Pool controlado de 381 hablantes, 9.447 utterances | 14,80 % (1 utt) / 10,10 % (3 utt) en su validacion | Apache 2.0 | Hub + PyPI flaxspeaker |
| ECAPA-TDNN (Desplanques et al., 2020) | No disponible en la informacion | VoxCeleb2-dev (5.994 hablantes, ~1,1 M utterances) | ~0,9 % en VoxCeleb1-O | No disponible | No disponible |
| EfficientTDNN (Wang et al., 2022) | < 1 M | VoxCeleb2-dev (segun el autor) | ~2 % | No disponible | No disponible |

Las cifras de ECAPA-TDNN y EfficientTDNN provienen de las referencias citadas por el autor y no son comparables directamente en terminos de conjunto de evaluacion ni de datos de entrenamiento. No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de ablacion: el autor lo describe como "Tier 1 Controlled Zoo" para tablas de ablacion de paper; recomienda usar los 6 modelos full-data de la coleccion principal para produccion.
- Rendimiento lejos del estado del arte: el EER en su propio conjunto controlado (14,80 % / 10,10 %) es muy superior al de sistemas entrenados en VoxCeleb2-dev (~0,9 %-2 %). El modelo esta limitado por la diversidad de hablantes (381 frente a miles).
- Hazards de generalizacion: al entrenarse sobre un pool pequeno y controlado, no hay garantia de rendimiento en audios del mundo real con ruido, canales distintos o acentos no cubiertos.
- Sesgos: no se documentan analisis de sesgo por genero, edad, acento o idioma; los datos proceden principalmente de LibriSpeech (ingles), CN-Celeb2 (chino) y VoxCeleb1 (ingles), lo que puede introducir sesgos hacia esos dominios.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos/negativos en la verificacion de locutor (FAR/FRR), mellitus relevante para aplicaciones de control de acceso.
- Licencia: Apache 2.0, por lo que el uso comercial esta permitido segun los terminos de dicha licencia; el autor aclara explicitamente que no es un producto oficial soportado de Google.
- Frontend no estandar: el modelo no usa un `AutoFeatureExtractor` de Hugging Face; el frontend Mel+CMVN esta integrado en `flaxspeaker.AudioFrontend` y requiere el uso de la libreria correspondiente.
- Documentacion incompleta: no se informan tipos de cuantizacion, latencias ni soporte multilingue explicito.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/wq2012/univ_conformer_small_arcface
- Coleccion FlaxSpeaker Ablation Zoo (55 modelos): https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
