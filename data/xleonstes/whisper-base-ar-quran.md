# xLeonSTES/whisper-base-ar-quran

## Resumen

whisper-base-ar-quran es un ajuste fino (fine-tuning) del modelo de reconocimiento automatico del habla openai/whisper-base, publicado por el usuario xLeonSTES en Hugging Face. El modelo parte de la arquitectura encoder-decoder transformer de Whisper, con aproximadamente 74 millones de parametros en su version base, y ha sido especializado mediante entrenamiento supervisado sobre un corpus de audio en arabe orientado a la recitacion del Coran. El problema que aborda es la transcripcion de audio arabe en el dominio religioso, donde el vocabulario, la prosodia y las reglas de recitacion (tajwid) difieren del arabe conversacional generico que cubre el modelo original.

La relevancia de esta ficha es limitada pero concreta: se trata de un modelo de nicho, con solo 18 descargas y sin likes en el momento de la consulta, lo que indica un uso muy restringido. No obstante, para proyectos de transcripcion de recitacion coranica puede resultar util como punto de partida, dado que declara un WER de 5,7544 sobre su conjunto de evaluacion, una cifra notablemente baja que conviene interpretar con cautela por la falta de documentacion sobre el dataset.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en formato PyTorch (no se especifica safetensors ni GGUF), y un tamano de repositorio de 0,3 GB. La model card es la generada automaticamente por el Trainer de Hugging Face y contiene secciones sin completar ("More information needed"), por lo que muchos datos tecnicos no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper base) |
| Parametros totales | no disponible (el modelo base Whisper base tiene ~74 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper base procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (dominio de recitacion coranica); resto no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch (pytorch_model.bin / checkpoint de Trainer); no se confirma safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de openai/whisper-base: un transformer encoder-decoder con atencion multitesta, positional embeddings sinusoidales y procesamiento de audio en ventanas de 30 segundos convertidas a espectrogramas log-Mel de 80 canales. Whisper base emplea 6 capas en encoder y 6 en decoder, con un ancho de modelo de 512 y 8 cabezas de atencion, sumando aproximadamente 74 millones de parametros. El ajuste fino no modifica la arquitectura, solo los pesos.

El entrenamiento se realizo con el Trainer de Hugging Face sobre un dataset no identificado en la model card (aparece como "None dataset"). Los hiperparametros documentados son: learning rate 1e-4, batch total de 128 (16 por dispositivo en 8 GPUs), optimizador Adam con betas (0,9; 0,999) y epsilon 1e-8, scheduler lineal con 500 pasos de warmup, 5000 pasos de entrenamiento y precision mixta nativa AMP. El entrenamiento alcanzo aproximadamente 3,2 epocas segun la tabla de resultados. No se documenta el numero de tokens de audio, la composicion del dataset, ni si hubo augmentacion, RLHF o DPO (no aplica en ASR supervisado). La version de framework usada fue Transformers 4.26.0.dev0 y PyTorch 1.13.0+cu117.

## Capacidades

- Reconocimiento automatico del habla (ASR) en arabe, especializado en recitacion coranica.
- Transcripcion de audio a texto con vocabulario y prosodia del dominio religioso.
- No se documenta soporte de tool calling ni function calling (no es una capacidad propia de un modelo ASR).
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue no confirmada; el ajuste fino se orienta a un unico idioma y dominio.
- No dispone de modo thinking, vision ni audio generativo; es exclusivamente ASR.
- No se documentan capacidades de diarizacion, timestamps por palabra ni traduccion.

## Casos de uso

- Transcripcion de recitaciones coranicas para archivos digitales: el modelo puede convertir grabaciones de recitadores en texto para indexacion y busqueda, aprovechando su ajuste especifico al vocabulario y la prosodia del Coran.
- Generacion de subtitulos para videos religiosos: util para plataformas que publican recitaciones y necesitan subtitulos en arabe con bajo coste computacional, dado el tamano reducido del modelo.
- Verificacion de memorizacion (hifz) en entornos educativos: comparar la transcripcion automatica con el texto canonico para detectar omisiones o errores en la recitacion, aunque requiere validacion humana por el riesgo de alucinacion.
- Investigacion en procesamiento de habla arabe: servir como baseline ajustado para experimentos de ASR en dominio religioso, con la cautela de que el dataset de entrenamiento no esta documentado.
- Prototipado rapido en aplicaciones moviles o edge: al ser un modelo base (~74 M de parametros y 0,3 GB de repositorio), puede desplegarse en entornos con recursos limitados, aunque la cuantizacion no esta documentada.
- Archivado y catalogacion de bibliotecas de audio: transcripcion por lotes de grabaciones para generar metadatos y facilitar la recuperacion por texto.

## Benchmarks y rendimiento

La model card declara los siguientes resultados sobre el conjunto de evaluacion (loss 0,0839 y WER 5,7544 al final del entrenamiento). La tabla siguiente reproduce la evolucion registrada por el Trainer:

| Paso | Epoca | Validation loss | WER |
|---|---|---|---|
| 250 | 0,05 | 0,1969 | 13,3890 |
| 500 | 0,1 | 0,1583 | 10,6375 |
| 750 | 0,15 | 0,1109 | 8,8468 |
| 1000 | 0,2 | 0,1157 | 7,9754 |
| 1250 | 0,25 | 0,1000 | 7,5360 |
| 1500 | 1,03 | 0,0933 | 6,8227 |
| 1750 | 1,08 | 0,0955 | 6,9638 |
| 2000 | 1,13 | 0,0824 | 6,3586 |
| 2250 | 1,18 | 0,0830 | 6,3444 |
| 2500 | 1,23 | 0,1015 | 6,3025 |
| 2750 | 2,01 | 0,0863 | 6,0639 |
| 3000 | 2,06 | 0,0905 | 6,0213 |
| 3250 | 2,11 | 0,0864 | 6,0293 |
| 3500 | 2,16 | 0,0887 | 5,9308 |
| 3750 | 2,21 | 0,0777 | 5,9159 |
| 4000 | 2,26 | 0,0847 | 5,8749 |
| 4250 | 3,05 | 0,0827 | 5,8352 |
| 4500 | 3,1 | 0,0826 | 5,7800 |
| 4750 | 3,15 | 0,0833 | 5,7625 |
| 5000 | 3,2 | 0,0839 | 5,7544 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K no aplican a un modelo ASR) en la informacion disponible. El unico dato de rendimiento es el WER de 5,7544 sobre un conjunto de evaluacion no descrito.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de ~74 M de parametros en precision FP32 se estima en torno a 0,3-0,5 GB, y en FP16 en torno a 0,15-0,25 GB, sin contar el buffer de audio.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente en la practica; A100, H100 o RTX 4090 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1050 en adelante) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (pipeline de automatic-speech-recognition), y potencialmente llama.cpp/whisper.cpp si se convierte el checkpoint, aunque no se documenta conversion a GGUF. vLLM y TGI no estan orientados a ASR.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-base-ar-quran | ~74 M (base) | ventanas de 30 s | WER 5,7544 (eval propio, dataset no descrito) | apache-2.0 | Hugging Face, 18 descargas |
| openai/whisper-base | ~74 M | ventanas de 30 s | no disponible en esta ficha | MIT (modelo original) | Hugging Face, ampliamente usado |
| openai/whisper-small | ~244 M | ventanas de 30 s | no disponible en esta ficha | MIT | Hugging Face |
| Otros fine-tunes de Whisper para arabe | variable | ventanas de 30 s | no disponible | variable | Hugging Face |

La comparacion cuantitativa con alternativas no es posible con la informacion disponible, ya que no se han publicado WER comparables en el mismo conjunto de evaluacion. El modelo original whisper-base sirve como referencia arquitectonica, pero no se dispone de su WER en el dominio coranico.

## Limitaciones y advertencias

- La model card esta generada automaticamente y contiene secciones sin completar; el dataset de entrenamiento y evaluacion no esta identificado ("None dataset"), lo que impide reproducir o validar el WER declarado.
- Riesgo de alucinacion en ASR: como todo modelo de transcripcion, puede generar texto plausible pero incorrecto, especialmente en pasajes con ruido, recitadores con acento no visto o audio de baja calidad.
- Dominio muy restringido: el ajuste fino se orienta a recitacion coranica; su rendimiento en arabe conversacional, dialectal o en otros idiomas no esta documentado y probablemente sea inferior al del modelo base.
- Sesgos conocidos: no se documentan, pero al entrenar sobre un corpus religioso concreto puede heredar sesgos de la seleccion de recitadores, escuelas de recitacion o calidad de audio del dataset.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Whisper de OpenAI se distribuye bajo licencia MIT; conviene verificar la compatibilidad y los terminos del checkpoint original.
- Sin garantias de produccion: no hay tests, no hay versionado de dataset, no hay evaluacion en conjuntos externos y el numero de descargas es muy bajo (18), lo que sugiere escasa validacion por la comunidad.
- No se documenta cuantizacion ni formatos alternativos, lo que limita el despliegue en entornos sin PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xLeonSTES/whisper-base-ar-quran
- Modelo base: https://huggingface.co/openai/whisper-base
- Repositorio oficial de Whisper (OpenAI): https://github.com/openai/whisper
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Documentacion de Transformers para ASR: https://huggingface.co/docs/transformers/tasks/asr
