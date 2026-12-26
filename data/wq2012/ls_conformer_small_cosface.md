# wq2012/ls_conformer_small_cosface

## Resumen

`ls_conformer_small_cosface` es un checkpoint de reconocimiento y verificacion de hablante desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker, una reimplementacion desde cero en JAX/Flax de algoritmos de speaker recognition publicados en la literatura (GE2E, Dr-Vectors, ATP y PFAS). El modelo toma audio a 16 kHz, aplica un frontend de 80 dimensiones Mel logaritmicas con deteccion de actividad vocal y CMVN, y produce embeddings de hablante de 192 dimensiones mediante un backbone Conformer de tamano pequeno con pooling temporal atencional (ATP) y objetivo de entrenamiento CosFace.

Con 2.029.892 parametros de inferencia, es un modelo muy ligero pensado para experimentacion y comparaciones controladas dentro del benchmark de FlaxSpeaker, no para produccion a gran escala. El checkpoint se entreno hasta convergencia (2.400 pasos, unas 26,54 epocas) sobre LibriSpeech (232 hablantes, 5.788 enunciados) con semilla 42, y alcanza un EER final de 8,03 % en modo 1-utterance y 4,10 % en modo 3-utterance en dominio interno. Su relevancia radica en ser un punto de referencia reproducible, con licencia Apache 2.0 y pesos en SafeTensors, para investigacion en biometria de voz con ecosistema JAX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante "small") con pooling temporal atencional (ATP) y cabeza de verificacion coseno |
| Parametros totales | 2.029.892 (encoder + cabeza de scoring; excluye pesos clasificadores solo de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de audio por recortes variables de 90 a 180 frames en entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (entrenado exclusivamente con LibriSpeech, audio en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`) y Flax Msgpack (`flax_model.msgpack`) |
| Dimension del embedding de salida | 192 |
| Frontend de audio | 80-dim natural-log Mel a 16000 Hz + VAD por energia a nivel de frame + CMVN (`flaxspeaker.AudioFrontend`) |
| Funcion de perdida | CosFace con warmup lineal del margen angular durante 300 pasos |
| Libreria | flaxspeaker |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo emplea un backbone Conformer de tamano pequeno con pooling temporal atencional (ATP, adaptado de un articulo de identificacion de idioma) y una cabeza de verificacion basada en similitud coseno. El objetivo de entrenamiento es CosFace, con un warmup lineal del margen angular durante los primeros 300 pasos antes de fijar el margen objetivo. La representacion de salida es un vector de 192 dimensiones por utterance, que se compara mediante similitud coseno para tareas de verificacion e identificacion de hablante.

El entrenamiento se llevo a cabo durante 2.400 pasos con mini-lotes de 64 utterances (8 hablantes x 4 utterances por lote), lo que supone aproximadamente 26,54 epocas sobre las 5.788 utterances de 232 hablantes de LibriSpeech, con semilla 42 en un workstation de CPU. Se usaron recortes variables de longitud entre 90 y 180 frames con mascara de validez exacta (`variable_length_training: true`). La evolucion del EER en dominio interno fue de 23,73 % (1-utt) / 19,00 % (3-utt) en el paso 400, 8,53 % / 4,50 % en el paso 2000 y 8,03 % / 4,10 % en el paso 2400. Con el pooled universal se obtuvo 17,62 % en 1-utt y 13,67 % en 3-utt.

## Capacidades

- Extraccion de embeddings de hablante de 192 dimensiones a partir de audio de 16 kHz.
- Verificacion de hablante (comprobar si dos clips pertenecen al mismo hablante) mediante similitud coseno.
- Identificacion de hablante contra un conjunto de referencia de embeddings enrolados.
- Scoring PFAS (Parameter-Free Attentive Scoring) para comparaciones entre conjuntos de utterances (A/B/C) mediante el cabezal correspondiente.
- Funcionamiento con 1 o varias utterances de enrolamiento (se reportan metricas 1-utt y 3-utt).
- No soporta tool calling, agentes, multimodalidad, vision ni generacion de texto: es un modelo de extraccion de caracteristicas.

## Casos de uso

- Verificacion de identidad en investigacion biometrica: el modelo permite probar pipelines de verificacion extremo a extremo en JAX/Flax, con embeddings de 192 dimensiones y licencia Apache 2.0 para impulsar experimentos academicos reproducibles.
- Benchmarking comparativo en el propio proyecto FlaxSpeaker: sirve como baseline "small" frente a otros checkpoints del mismo benchmark (mismo entrenamiento y datos) para comparaciones controladas de arquitectura y pooling.
- Prototipado de diarizacion de hablantes: extrayendo embeddings por segmento y aplicando clustering sobre similitud coseno, se puede segmentar audio multi-hablante en entornos de desarrollo con recursos limitados.
- Validacion de frontend de audio: al usar un `flaxspeaker.AudioFrontend` especifico (Mel + VAD por energia + CMVN), el modelo sirve para probar de forma aislada el efecto del preprocesado en tareas de reconocimiento de hablante.
- Enrolamiento y deteccion rapida en edge: con solo 2,03 M de parametros, es viable ejecutarlo en CPU o incluso dispositivos embebidos para prototipos de acceso basado en voz en entornos no criticos.
- Reproduccion de articulos (GE2E, Dr-Vectors, ATP, PFAS): como implementacion de referencia, permite replicar experimentos de los articulos citados y medir desviaciones respecto a los resultados originales.
- Comparacion de scorers: al exponer cabezales GE2E, Dr-Vector y PFAS sobre las mismas representaciones, permite estudiar diferencias entre metodos de verificacion con un mismo encoder.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card provienen de evaluacion en dominio interno (LibriSpeech) y un subconjunto VoxCeleb1-O de 10 hablantes citado en `eval_results.json` (valores concretos de este no se detallan en el texto disponible).

| Metrica (dominio interno LibriSpeech) | 1-utterance | 3-utterance |
|---|---|---|
| EER paso 400 | 23,73 % | 19,00 % |
| EER paso 2000 | 8,53 % | 4,50 % |
| EER final paso 2400 | 8,03 % | 4,10 % |
| EER pooled universal final | 17,62 % | 13,67 % |

Referencias del autor (no son resultados del modelo, sino orientativas): ECAPA-TDNN entrenado en VoxCeleb2-dev alcanza cerca de 0,9 % EER en VoxCeleb1-O (Desplanques et al., 2020) y sistemas de menos de 1 M de parametros cerca de 2 % (Wang et al., EfficientTDNN, 2022). La desviacion estandar entre semillas 0-2 para pooled 1-utt EER es de 0,08-0,41 % absoluto; el intervalo de confianza bootstrap al 95 % con 8.000 ensayos es de ~0,8 %.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 2,03 M de parametros en FP32 el modelo ocupa alrededor de 8 MB de pesos, mas memoria para activaciones del Conformer (dependiente de la duracion del audio).
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100, H100 ni RTX 4090. Puede ejecutarse en CPU sin problema.
- Cabe sobradamente en GPU de consumo (RTX 3060, RTX 4090, GTX 1650, etc.) y en dispositivos embebidos con aceleracion o CPU.
- Opciones de despliegue: el ecosistema nativo es `flaxspeaker` con JAX/Flax; no se menciona soporte de vLLM, Ollama, llama.cpp ni TGI (no aplican a modelos de extraccion de caracteristicas de audio).
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor indica que el entrenamiento se ejecuto en un workstation de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ls_conformer_small_cosface` | 2.029.892 | Recortes de 90-180 frames (audio 16 kHz) | 8,03 % EER 1-utt / 4,10 % 3-utt (LibriSpeech, dominio interno) | Apache 2.0 | Hugging Face, FlaxSpeaker |
| ECAPA-TDNN (Desplanques et al., 2020) | No disponible | No disponible | ~0,9 % EER en VoxCeleb1-O completo (entrenado en VoxCeleb2-dev) | No disponible | Uso academico/industrial, implementaciones disponibles |
| EfficientTDNN (<1M parametros, Wang et al., 2022) | <1 M | No disponible | ~2 % EER en VoxCeleb | No disponible | Paper; codigo no disponible en la informacion |
| Otros checkpoints FlaxSpeaker (mismo benchmark) | No disponible | No disponible | No disponible en la informacion | Apache 2.0 | Coleccion FlaxSpeaker en Hugging Face |

La comparacion directa es dificil porque el modelo aqui descrito esta entrenado sobre un corpus mucho mas pequeno (232 hablantes frente a 5.994 de VoxCeleb2-dev), por lo que el EER absoluto no es comparable con sistemas industriales; su uso previsto es la comparacion relativa dentro del benchmark propio.

## Limitaciones y advertencias

- Checkpoint de convergencia sobre corpus pequeno (232 hablantes, 5.788 utterances de LibriSpeech): el EER absoluto esta acotado por la diversidad de hablantes del entrenamiento.
- No es una reproduccion a gran escala de los articulos originales: los experimentos originales se ejecutaron en infraestructura y datos internos de Google.
- La model card indica explicitamente que "no es un producto oficialmente soportado por Google".
- Sesgos teoricos derivados del corpus LibriSpeech (audio audiobook en ingles, relativamente limpio): el rendimiento en condiciones de ruido, acentos no ingleses o audio de telefonia no esta caracterizado en la informacion disponible.
- Idiomas: solo se entrenó con datos en ingles; no hay datos sobre soporte multilingue.
- Riesgo de alucinacion: no aplica (modelo discriminativo de extraccion de caracteristicas), pero los embeddings derivados pueden no separar hablantes ausentes del dominio de entrenamiento.
- No se detallan restricciones comerciales adicionales mas alla de la licencia Apache 2.0, pero el autor advierte que no debe considerarse un modelo de estado del arte.
- Requiere el frontend especifico de `flaxspeaker` (Mel logaritmicas + VAD por energia + CMVN); no es compatible con un `AutoFeatureExtractor` estandar de Hugging Face.
- El tamano del repo reportado es 0.0 GB (puede reflejar redondeo o artefactos no contabilizados en el Hub).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/ls_conformer_small_cosface
- Coleccion FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E (arXiv:1710.10467): https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors (arXiv:2104.01989): https://arxiv.org/abs/2104.01989
- Paper ATP (arXiv:2202.12163): https://arxiv.org/abs/2202.12163
- Paper PFAS (arXiv:2203.05642): https://arxiv.org/abs/2203.05642
