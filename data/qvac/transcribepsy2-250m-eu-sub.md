# qvac/TranscribePsy2-250M-EU-sub

## Resumen

TranscribePsy2-250M-EU-sub es un modelo de reconocimiento automatico del habla (ASR) multilingue desarrollado por Tether AI Research (Tether Data, S.A. de C.V.) dentro de la familia QVAC Psy, orientada a IA en dispositivo. Es la segunda generacion de TranscribePsy-250M-EU-sub, manteniendo el mismo tamano de 253,93 millones de parametros, y cubre las ocho lenguas europeas del corpus Multilingual LibriSpeech: neerlandes, ingles, frances, aleman, italiano, polaco, portugues y espanol.

El modelo emplea una arquitectura FastConformer de 24 capas con dimension 640 y decodificador TDT (Token-and-Duration Transducer), una combinacion disenada para equilibrar precision y velocidad de inferencia. Se inicializa desde el modelo de primera generacion y se destila a partir de TranscribePsy2-0.6B, el modelo hermano de mayor tamano que cubre 25 idiomas, lo que permite heredar capacidad multilingue en un empaquetado compacto.

Su relevancia actual reside en que ocupa la frontera de Pareto entre precision y tamano, y entre precision y velocidad, en la pista multilingue del Open ASR Leaderboard, segun los datos internos del autor a fecha de 2 de diciembre de 2026. Ademas, puede ejecutarse en telefonos y portatiles mediante builds GGUF y en GPU con NeMo o exportado a TensorRT mediante fast-gpu-asr, algo que la generacion anterior no soportaba. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer encoder (24 capas, 640-dim) + decodificador TDT |
| Parametros totales | 253,93 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (builds oficiales en TranscribePsy2-250M-EU-sub-ggufs); niveles concretos no disponibles |
| Idiomas soportados | 8: neerlandes (nl), ingles (en), frances (fr), aleman (de), italiano (it), polaco (pl), portugues (pt), espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | NeMo checkpoint (.nemo, 1,02 GB); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo es un sistema ASR end-to-end basado en un encoder FastConformer de 24 capas y 640 dimensiones, acoplado a un decodificador TDT. FastConformer es una variante de Conformer con atencion submuestreada que reduce el coste computacional del encoder manteniendo la capacidad de modelar dependencias locales y globales. El decodificador TDT predice conjuntamente tokens y duraciones, lo que permite un alineamiento mas eficiente que los transductores clasicos y mejora el rendimiento en velocidad de decodificacion.

El entrenamiento parte de los pesos de TranscribePsy-250M-EU-sub y aplica destilacion de conocimiento desde TranscribePsy2-0.6B sobre las ocho lenguas, usando los mismos datos de entrenamiento reetiquetados que el modelo profesor. Los corpus empleados incluyen Common Voice Scripted Speech 25.0, Multilingual LibriSpeech, LibriSpeech con LibriSpeech-PC, AMI Meeting Corpus, VCTK, National Speech Corpus, VoxPopuli, YODAS2, YODAS-Granary, Libri-Light, Europarl-ASR, FalAR y People's Speech. El autor indica que los detalles completos se publicaran en un informe tecnico proximamente. No se especifica el numero total de tokens de audio ni la composicion exacta del dataset.

Una innovacion destacable es el soporte de exportacion a TensorRT mediante fast-gpu-asr, ausente en la generacion anterior, que habilita despliegues de baja latencia en GPU. El modelo usa un unico conjunto de pesos para las ocho lenguas, por lo que no es necesario declarar el idioma de entrada.

## Capacidades

- Transcripcion automatica del habla multilingue en ocho lenguas europeas con un unico conjunto de pesos.
- Reconocimiento en ingles, neerlandes, frances, aleman, italiano, polaco, portugues y espanol sin seleccion manual de idioma.
- Decodificacion con beam search (por ejemplo, 4 haces mediante la estrategia `malsd_batch` en NeMo).
- Ejecucion en dispositivo (telefonos, portatiles) mediante builds GGUF.
- Ejecucion en GPU con NeMo y exportacion a TensorRT con fast-gpu-asr.
- Entrada de audio a 16 kHz mono.
- No se documentan capacidades de traduccion, diarizacion, puntuacion automatica ni marcas de tiempo en la informacion disponible.
- No se documenta soporte de tool calling ni de agentes, por tratarse de un modelo ASR puro.

## Casos de uso

- Subtitulado y transcripcion de reuniones multilingues: el modelo puede transcribir audio de reuniones en cualquiera de las ocho lenguas con un unico checkpoint, lo que simplifica pipelines que antes requerian un modelo por idioma. Es adecuado por su tamano compacto y su soporte de audio de 16 kHz mono, formato estandar en grabaciones de voz.
- Asistentes de voz en dispositivo: al ejecutarse como GGUF en telefonos y portatiles, permite reconocimiento de voz local sin enviar audio a la nube, lo que reduce latencia y mejora la privacidad en aplicaciones de dictado o comandos por voz.
- Transcripcion de contenido audiovisual europeo: con cobertura de ocho lenguas, sirve para generar subtitulos en plataformas de video que operan en varios mercados europeos, usando un solo modelo en lugar de ocho despliegues separados.
- Atencion al cliente por voz: integrado en sistemas de telefonia o VoIP, transcribe llamadas en tiempo real en la lengua del cliente, y su naturaleza ligera permite desplegarlo en servidores modestos o en el propio dispositivo del agente.
- Documentacion clinica o legal dictada: la transcripcion de dictados en ingles, aleman, frances, espanol, italiano, portugues, neerlandes o polaco puede integrarse en flujos de trabajo que convierten voz en texto para su revision posterior, con la ventaja de la licencia Apache 2.0 para uso comercial.
- Investigacion en ASR multilingue: como modelo de 250 M en la frontera de Pareto, sirve de base para experimentos de destilacion, ajuste fino o comparacion de arquitecturas FastConformer/TDT en entornos con recursos limitados.
- Procesamiento por lotes de archivos de audio en GPU: mediante NeMo o la exportacion a TensorRT con fast-gpu-asr, permite transcribir grandes volumenes de audio con alta velocidad de inferencia en servidores con GPU.

## Benchmarks y rendimiento

El autor declara mejoras respecto a la generacion anterior en los 25 conjuntos de prueba del Open ASR Leaderboard: un 27 % menos de errores en ingles y un 25 % menos en la pista multilingue, al mismo tamano. Sin embargo, no se proporcionan cifras absolutas de WER ni de RTFx en la informacion disponible, y las posiciones en las graficas de Pareto se describen como proyecciones de datos oficiales con el envio al leaderboard en curso.

| Metrica | Resultado |
|---|---|
| Reduccion de errores en ingles vs generacion anterior | 27 % |
| Reduccion de errores en pista multilingue vs generacion anterior | 25 % |
| WER absoluto por conjunto de prueba | no disponible |
| RTFx | no disponible |

No se han publicado resultados numericos de benchmarks detallados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint NeMo ocupa 1,02 GB en disco; en FP32 los 253,93 M de parametros equivalen a aproximadamente 1,0 GB de pesos, y en FP16 a unos 0,5 GB. No se detallan requisitos oficiales de VRAM.
- GPU recomendadas: no se especifican modelos concretos; el autor menciona ejecucion en GPU con NeMo y exportacion a TensorRT con fast-gpu-asr, sin detallar que GPU.
- Cabe en GPU de consumo: si, por el tamano del modelo (250 M de parametros) y la existencia de builds GGUF orientados a telefonos y portatiles. No se enumeran modelos concretos.
- Opciones de despliegue: NeMo (`nemo_toolkit[asr]`, probado con 2.7.2), builds GGUF (repo TranscribePsy2-250M-EU-sub-ggufs) y exportacion a TensorRT mediante fast-gpu-asr.
- Latencia y throughput estimados: no disponibles; el autor situa el modelo en la frontera de Pareto de precision frente a RTFx en la pista multilingue, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| TranscribePsy2-250M-EU-sub | 253,93 M | 8 | NeMo, GGUF | Apache 2.0 | Este modelo; frontera de Pareto en precision/tamano y precision/velocidad |
| TranscribePsy2-0.6B | 627,02 M + 27,53 M (modo clean) | 25 | NeMo | no disponible en la informacion | Modelo hermano de mayor tamano y cobertura; profesor de destilacion |
| TranscribePsy2-0.6B-ggufs | 627,02 M | 25 | GGUF | no disponible en la informacion | Version GGUF del 0.6B |
| TranscribePsy-250M-EU-sub | 250 M (aprox.) | 8 | NeMo | no disponible en la informacion | Generacion anterior; base de inicializacion |

No se dispone de datos de benchmarks comparativos con modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Cobertura limitada a ocho lenguas europeas; no cubre las 25 lenguas del modelo hermano 0.6B.
- No se documentan sesgos especificos, pero al entrenarse con corpus como Common Voice, LibriSpeech y VoxPopuli puede heredar sesgos de dominio, acento y demografia presentes en esos datasets.
- Riesgo de alucinacion en audio ruidoso o fuera de dominio no cuantificado en la informacion disponible.
- Requiere audio a 16 kHz mono; otras frecuencias o canales deben remuestrearse previamente.
- No se documentan marcas de tiempo, puntuacion ni diarizacion, lo que puede limitar su uso directo en subtitulado profesional sin postprocesado.
- Las comparaciones con el Open ASR Leaderboard son internas del autor y corresponden al 2 de diciembre de 2026; el envio oficial al leaderboard esta en curso, por lo que las posiciones pueden variar.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los corpus de entrenamiento si se redistribuyen derivados.
- No se dispone de informe tecnico publicado; los detalles de entrenamiento y datos exactos quedan pendientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qvac/TranscribePsy2-250M-EU-sub
- Modelo hermano 0.6B: https://huggingface.co/qvac/TranscribePsy2-0.6B
- Builds GGUF del 250M: https://huggingface.co/qvac/TranscribePsy2-250M-EU-sub-ggufs
- Builds GGUF del 0.6B: https://huggingface.co/qvac/TranscribePsy2-0.6B-ggufs
- Generacion anterior: https://huggingface.co/qvac/TranscribePsy-250M-EU-sub
- QVAC Psy (Tether): https://qvac.tether.io/products/models
- Tether: https://tether.io/
- Open ASR Leaderboard: https://huggingface.co/spaces/hf-audio/open_asr_leaderboard
- Multilingual LibriSpeech: https://www.openslr.org/94/
- Common Voice: https://commonvoice.mozilla.org/en/datasets
- LibriSpeech: https://www.openslr.org/12
- LibriSpeech-PC: https://www.openslr.org/145/
- AMI Meeting Corpus: https://groups.inf.ed.ac.uk/ami/corpus/
- VCTK: https://datashare.ed.ac.uk/handle/10283/3443
- National Speech Corpus: https://www.imda.gov.sg/how-we-can-help/national-speech-corpus
- VoxPopuli: https://github.com/facebookresearch/voxpopuli
- YODAS2: https://huggingface.co/datasets/espnet/yodas2
- YODAS-Granary: https://huggingface.co/datasets/espnet/yodas-granary
- Libri-Light: https://github.com/facebookresearch/libri-light
- Europarl-ASR: https://www.mllp.upv.es/europarl-asr/
- FalAR: https://huggingface.co/datasets/inesc-id/FalAR
- People's Speech: https://huggingface.co/datasets/MLCommons/peoples_speech
