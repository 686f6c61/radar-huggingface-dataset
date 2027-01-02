# Saystroke/canary-1b-v2-gguf

## Resumen

Saystroke/canary-1b-v2-gguf es una redistribucion en formato GGUF (cuantizacion Q8_0) del modelo de reconocimiento automatico del habla NVIDIA Canary 1B v2, un sistema de transcripcion de voz con 980 millones de parametros y soporte para 25 codigos de idioma. Lo publica el usuario Saystroke como parte de su catalogo de modelos de voz, y esta pensado para ejecutarse en local mediante el runtime transcribe.cpp, lo que permite transcribir audio sin depender de servicios en la nube.

El modelo resuelve la transcripcion de voz (pipeline `automatic-speech-recognition`) con capacidad adicional de traduccion entre los idiomas soportados, y destaca por cubrir una cobertura linguistica amplia que incluye idiomas europeos menos habituales como estonio, leton, lituano, maltes, eslovaco o esloveno, ademas de espanol, ingles, frances, aleman, italiano y portugues. Su relevancia ahora radica en que ofrece una alternativa ligera (1,1 GB en disco) y con licencia CC-BY-4.0 distribuida en GGUF, facil de integrar en aplicaciones locales de dictado y transcripcion.

La model card indica que esta version es una redistribucion sin cambios de la conversion GGUF de handy-computer sobre el modelo original de NVIDIA, y que el autor no ha reproducido de forma independiente las metricas de error que reporta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de NVIDIA Canary 1B v2; arquitectura concreta no detallada en la informacion) |
| Parametros totales | 980.046.848 (~980M, segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico fichero disponible: `canary-1b-v2-Q8_0.gguf`) |
| Idiomas soportados | 25: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk |
| Licencia | cc-by-4.0 |
| Formato de pesos | GGUF (safetensors en el modelo original `nvidia/canary-1b-v2`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna, los datos de entrenamiento ni el proceso de alineacion del modelo original `nvidia/canary-1b-v2`. La model card solo identifica el modelo base, el numero de parametros (980M) y la tarea (`automatic-speech-recognition`), ademas de una funcionalidad adicional de traduccion.

Esta variante concreta no ha sido reentrenada: segun la model card, es una redistribucion sin cambios de la conversion GGUF realizada por handy-computer del modelo de NVIDIA, cuantizada a Q8_0. El repositorio incluye un fichero GGUF de 1,1 GB (1,14 GB indicado en la card) con hash SHA-256 `224f83d1bc487b3303b495a7d6874912fdece93de19d1a04b550829c30a5d289`. No hay informacion disponible sobre decodificacion especulativa, atencion lineal ni otras tecnicas de optimizacion.

## Capacidades

- Transcripcion automatica del habla (speech-to-text) en 25 idiomas, incluyendo espanol, ingles, frances, aleman, italiano, portugues, neerlandes, polaco, griego, hungaro, rumeno, sueco, danes, checo, croata, bulgaro, eslovaco, esloveno, estonio, leton, lituano, maltes, finlandes, ruso y ucraniano.
- Traduccion: la model card lista `translation` entre las funcionalidades soportadas, ademas de la transcripcion.
- Ejecucion local en el escritorio: el runtime transcribe.cpp procesa el audio en el equipo del usuario, sin llamadas a servicios externos.
- Flujo de uso integrado en la aplicacion Saystroke: el usuario descarga el modelo desde la seccion Models y obtiene la transcripcion al detener la grabacion.
- No se menciona soporte de tool calling, agentes, vision, audio en streaming ni modo de razonamiento.
- No se mencionan requisitos de marcas de tiempo ni diarizacion de hablantes en la informacion disponible.

## Casos de uso

- Dictado de voz en local: el modelo permite dictar texto en cualquiera de los 25 idiomas soportados y obtener la transcripcion completamente en el equipo, lo que resulta adecuado para notas personales o documentos con requisitos de privacidad, al no enviarse el audio a la nube.
- Transcripcion de reuniones y clases: con un GGUF de 1,1 GB que cabe en memoria consumer, puede procesarse grabaciones en espanol, ingles o frances tras finalizar la grabacion, como indica el flujo "transcription after recording" de la model card.
- Subtitulado de contenido audiovisual en varios idiomas europeos: la cobertura de 25 idiomas permite transcribir material en idiomas menos cubiertos por otros modelos (lituano, estonio, maltes, esloveno), aunque la informacion disponible no detalla marcas de tiempo.
- Investigacion en PLN multilingue: los investigadores pueden ejecutar transcripcion reproducible de corpus de audio en 25 idiomas con pesos de hashes verificables (SHA-256 publicado) y licencia CC-BY-4.0.
- Integracion en aplicaciones de escritorio mediante transcribe.cpp: el formato GGUF con cuantizacion Q8_0 encaja en aplicaciones C++ o locales que necesiten un backend de ASR sin dependencias de servidores.
- Traduccion ligada a la transcripcion: la funcionalidad de traduccion listada en la card permite escenarios de subtitulado o actas de reunion a partir de audio en un idioma y texto en otro, aunque no se detalla el par de direcciones soportado.
- Prototipado rapido de pipelines de ASR: al ser una redistribucion de un modelo NVIDIA en GGUF, permite evaluar el rendimiento del modelo base en aplicaciones locales sin tener que ejecutar el framework de inferencia original de NVIDIA.

## Benchmarks y rendimiento

La unica metrica disponible proviene de las mediciones upstream reportadas por el autor de la conversion GGUF y citadas en la model card de Saystroke. El autor indica explicitamente que no ha reproducido estas cifras de forma independiente.

| Evaluacion | Word error rate |
|---|---:|
| LibriSpeech test-clean | 1.91% |

No se han publicado resultados de benchmarks de MMLU, HumanEval, GSM8K ni de otros conjuntos de ASR en la informacion disponible. Tampoco hay comparativas numericas con modelos similares.

## Requisitos de hardware

- VRAM estimada: el fichero Q8_0 ocupa 1,1 GB; la model card indica que hay que reservar memoria adicional para el motor y los buffers de audio. La cifra exacta de VRAM no esta disponible.
- GPU recomendadas: no disponible (no hay recomendaciones especificas en la informacion).
- Cabe en GPU consumer: por el tamano del fichero (1,1 GB) es razonable esperar que quepa en tarjetas consumer con 4 GB o mas de VRAM, pero no se dispone de estimaciones oficiales.
- Opciones de despliegue: runtime transcribe.cpp (indicado en la card); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No hay datos de modelos comparables en la informacion proporcionada. Como referencia, la propia card enlaza la conversion GGUF de handy-computer (`handy-computer/canary-1b-v2-gguf`), de la que esta es una redistribucion sin cambios; no se dispone de tablas comparativas con otros sistemas de ASR.

| Modelo | Parametros | Contexto | Benchmark ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saystroke/canary-1b-v2-gguf | ~980M | no disponible | LibriSpeech test-clean: 1.91% WER (upstream) | cc-by-4.0 | Hugging Face, GGUF Q8_0 |
| nvidia/canary-1b-v2 | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| handy-computer/canary-1b-v2-gguf | no disponible | no disponible | fuente de la medicion upstream | no disponible | Hugging Face |

## Limitaciones y advertencias

- Riesgo de alucinacion: la model card no aporta informacion sobre el comportamiento del modelo ante audio ininteligible, silencios o audio con ruido; conviene validar la salida en produccion.
- Sesgos: no se dispone de informacion sobre sesgos demograficos, acusticos o linguisticos.
- Cobertura de idiomas: la card lista 25 codigos de idioma, pero no se informa de la calidad por idioma ni del par de direcciones de traduccion soportado.
- Licencia: el modelo se distribuye bajo CC-BY-4.0, lo que exige atribucion en el uso derivado. La card aclara que la licencia del modelo es independiente de la licencia MIT de la aplicacion Saystroke.
- Redistribucion sin cambios: el autor no ha verificado ni reproducido las metricas declaradas; el fichero es una copia sin cambios de la conversion de handy-computer.
- Integracion limitada al ecosistema Saystroke y transcribe.cpp: no hay informacion sobre compatibilidad con otros runtimes como llama.cpp, Ollama o vLLM.
- No hay datos sobre marcas de tiempo, diarizacion de hablantes ni transcripcion en streaming; el flujo descrito es de transcripcion tras finalizar la grabacion.
- Metadatos del Hub: el repositorio registra 0 descargas y 0 likes en el momento del registro; es una publicacion reciente sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Saystroke/canary-1b-v2-gguf
- Descarga directa del GGUF: https://huggingface.co/Saystroke/canary-1b-v2-gguf/resolve/main/canary-1b-v2-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/canary-1b-v2-gguf/blob/main/LICENSE
- Creditos: https://huggingface.co/Saystroke/canary-1b-v2-gguf/blob/main/NOTICE
- Catalan de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
- Modelo base: https://huggingface.co/nvidia/canary-1b-v2
- Conversion GGUF original de handy-computer: https://huggingface.co/handy-computer/canary-1b-v2-gguf/blob/58d13c2c0102229aad45f7e19a77ddc42b41dd9a/README.md
