# qvac/TranscribePsy2-0.6B

## Resumen

TranscribePsy2-0.6B es un modelo de reconocimiento automatico del habla (ASR) multilingue desarrollado por Tether AI Research (Tether Data, S.A. de C.V.) y publicado bajo el identificador qvac en Hugging Face. Se trata de un ajuste fino (finetune) del modelo NVIDIA Parakeet-TDT-0.6B-v3, del que hereda la arquitectura y la cobertura de 25 idiomas europeos, y esta disenado para ejecucion en dispositivo (on-device AI) dentro de la familia QVAC Psy.

El modelo emplea una arquitectura FastConformer como codificador y un decodificador TDT (Token-and-Duration Transducer), con 627,02 millones de parametros mas 27,53 millones adicionales para el llamado modo limpio (clean mode). Cubre 25 idiomas europeos, entre ellos el espanol, y se distribuye con licencia Apache 2.0, lo que facilita su uso comercial.

Su relevancia radica en que mejora al modelo base en los 25 conjuntos de prueba del Open ASR Leaderboard (un 19 % menos de errores en ingles y un 17 % en la pista multilingue) y en 21 de 24 idiomas de Common Voice, manteniendo el mismo tamano y velocidad. Ademas, se ofrecen builds GGUF para su despliegue en CPU y telefonos, lo que lo posiciona como una opcion practica para transcripcion multilingue en produccion y en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (codificador) + decodificador TDT |
| Parametros totales | 627,02 M + 27,53 M (modo limpio) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | builds GGUF disponibles (cuantizaciones concretas no disponibles) |
| Idiomas soportados | 25 idiomas europeos: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, ru, sk, sl, es, sv, uk |
| Licencia | Apache 2.0 |
| Formato de pesos | NeMo (checkpoint) y GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura FastConformer para el codificador, combinada con un decodificador TDT (Token-and-Duration Transducer), la misma configuracion del modelo base NVIDIA Parakeet-TDT-0.6B-v3. Esta arquitectura esta orientada a ASR de alto rendimiento con buena relacion precision/velocidad, y el modelo se situa en la frontera de Pareto de precision frente a velocidad y precision frente a tamano, tanto en la pista inglesa como en la multilingue del Open ASR Leaderboard.

El entrenamiento consiste en un ajuste fino sobre Parakeet-TDT-0.6B-v3 utilizando varios corpus: Common Voice Scripted Speech 25.0, Multilingual LibriSpeech, LibriSpeech (con LibriSpeech-PC), AMI Meeting Corpus, VCTK, National Speech Corpus, VoxPopuli y YODAS2. Los datos de entrenamiento se reetiquetaron con NVIDIA-Nemotron-3.5-Transcribe-30B-A4B y TheStageAI thewhisper-large-v3-turbo, conservando las transcripciones humanas cuando estaban disponibles. El modo limpio opcional se basa en el modulo de modo limpio de Fluid Speech Pro (FluidVoice), que fue ajustado finamente. Los detalles completos se remiten a un informe tecnico aun no publicado.

## Capacidades

- Reconocimiento automatico del habla multilingue en 25 idiomas europeos, incluido el espanol.
- Transcripcion de audio con arquitectura transducer TDT, adecuada para streaming y procesamiento por lotes.
- Modo limpio (clean mode) opcional con 27,53 M de parametros adicionales para mejorar la calidad de transcripcion.
- Ejecucion en GPU, servidores, portatiles y telefonos: los checkpoints NeMo en GPU y los builds GGUF en CPU y moviles.
- Rendimiento superior al modelo base en los 25 conjuntos de prueba del Open ASR Leaderboard y en 21 de 24 idiomas de Common Voice.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion multilingue en produccion: el modelo cubre 25 idiomas europeos con un unico checkpoint, lo que simplifica pipelines que antes requeririan varios modelos especializados por idioma.
- Subtitulado y transcripcion de reuniones: gracias a su entrenamiento con AMI Meeting Corpus, es adecuado para diarizacion asistida y actas automaticas en entornos corporativos.
- Asistentes de voz en dispositivo: los builds GGUF permiten ejecutar la transcripcion en telefonos y portatiles sin conexion, reduciendo latencia y preservando la privacidad del audio.
- Atencion al cliente automatizada: la transcripcion en tiempo real de llamadas permite alimentar sistemas de analisis de sentimiento o resumen de conversaciones en varios idiomas europeos.
- Accesibilidad: generacion de subtitulos en directo para contenidos audiovisuales y videollamadas en espanol y otras lenguas europeas.
- Investigacion en ASR: al ser un finetune abierto de Parakeet con scripts de evaluacion publicados, sirve como base para experimentos de ajuste fino en dominios especificos o idiomas concretos.
- Procesamiento de archivos de audio historicos o de archivo: el modo limpio puede ayudar en grabaciones con ruido o calidad irregular.

## Benchmarks y rendimiento

La model card no presenta cifras numericas absolutas de WER en tablas, sino comparaciones relativas frente a Parakeet-TDT-0.6B-v3 y graficos de Pareto. Los datos disponibles son:

| Benchmark | Resultado frente a Parakeet-TDT-0.6B-v3 |
|---|---|
| Open ASR Leaderboard, ingles (19 conjuntos) | 19 % menos de errores |
| Open ASR Leaderboard, pista multilingue | 17 % menos de errores |
| Common Voice 25.0, 24 idiomas | 20 % menos de errores de media; mejor en 21 de 24 idiomas |

No se han publicado en la informacion disponible valores absolutos de WER, MMLU, HumanEval ni GSM8K (no aplicables a un modelo ASR). La sumision al leaderboard esta en curso segun la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 627 M de parametros, un checkpoint en fp16 rondaria los 1,3 GB de pesos, por lo que cabria en GPUs consumer con holgura.
- GPU recomendadas: no especificadas; por tamano, es apto para GPUs consumer (RTX 4090, RTX 3060 y superiores) y para GPUs de servidor (A100, H100) si se busca mayor throughput.
- Cabe en GPU consumer: si, segun el tamano del modelo.
- Opciones de despliegue: NeMo (checkpoints nativos), llama.cpp u otros runtimes compatibles con GGUF para CPU y moviles; vLLM y TGI no se mencionan para este modelo.
- Latencia y throughput: no disponibles; la model card indica que mantiene la misma velocidad que el modelo base y que esta en la frontera de Pareto precision/velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| TranscribePsy2-0.6B | 627,02 M + 27,53 M | 25 europeos | NeMo, GGUF | Apache 2.0 | Mejora al base en todos los test sets del leaderboard |
| NVIDIA Parakeet-TDT-0.6B-v3 | 0,6 B | 25 europeos | NeMo | no disponible en la informacion | Modelo base; referencia de comparacion |
| TranscribePsy2-250M-EU-sub | 253,93 M | 8 (MLS) | NeMo, GGUF | Apache 2.0 | Version mas pequena y rapida del mismo autor |
| Whisper large-v3-turbo (TheStageAI) | no disponible | multilingue | no disponible | no disponible | Usado como reetiquetador en el entrenamiento |

## Limitaciones y advertencias

- Al ser un modelo ASR, no genera texto libre ni razona; su unica funcion es transcribir audio.
- La cobertura se limita a 25 idiomas europeos; no se documentan otros idiomas.
- Los sesgos concretos no se detallan en la informacion disponible; como todo modelo entrenado con corpus publicos, puede presentar sesgos demograficos y de acento.
- Riesgo de errores en audio con ruido, solapamiento de hablantes o dominios alejados de los datos de entrenamiento.
- Las comparaciones con el leaderboard se prepararon a fecha de 2 de diciembre de 2026 y no reflejan modelos posteriores; la sumision oficial esta en curso.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los corpus de entrenamiento subyacentes si se redistribuye el modelo.
- El informe tecnico con detalles de entrenamiento aun no esta publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qvac/TranscribePsy2-0.6B
- Builds GGUF: https://huggingface.co/qvac/TranscribePsy2-0.6B-ggufs
- Version 250M: https://huggingface.co/qvac/TranscribePsy2-250M-EU-sub
- Version 250M GGUF: https://huggingface.co/qvac/TranscribePsy2-250M-EU-sub-ggufs
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Reetiquetador Nemotron: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B
- Reetiquetador Whisper: https://huggingface.co/TheStageAI/thewhisper-large-v3-turbo
- Fluid Speech Pro: https://huggingface.co/FluidVoice-Labs/fluid-speech-pro
- QVAC models: https://qvac.tether.io/products/models
- Tether: https://tether.io/
- Common Voice: https://commonvoice.mozilla.org/en/datasets
- Multilingual LibriSpeech: https://www.openslr.org/94/
- LibriSpeech: https://www.openslr.org/12
- LibriSpeech-PC: https://www.openslr.org/145/
- AMI Meeting Corpus: https://groups.inf.ed.ac.uk/ami/corpus/
- VCTK: https://datashare.ed.ac.uk/handle/10283/3443
- National Speech Corpus: https://www.imda.gov.sg/how-we-can-help/national-speech-corpus
- VoxPopuli: https://github.com/facebookresearch/voxpopuli
