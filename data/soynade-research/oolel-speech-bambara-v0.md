# soynade-research/Oolel-Speech-Bambara-v0

## Resumen

Oolel-Speech-Bambara-v0 es un modelo de voz a texto y traduccion directa de voz a texto para bambara y diula (manding), desarrollado por Soynade Research y publicado bajo licencia GNU AGPL-3.0. Combina un codificador acustico basado en facebook/omniASR-CTC-1B-v2 (con las 12 capas superiores y la normalizacion final ajustadas) con un adaptador de voz de unos 16,52 M de parametros y un backbone de lenguaje Qwen3-8B (a partir de soynade-research/wolof-bambara-multilingual-llm-v0) con LoRA r=64 fusionado.

El modelo resuelve un problema practico poco cubierto: transcribir y traducir voz real de bambara y diula, incluyendo cambios de codigo bambara-frances, con ortografia estandar de Mali (ɛ, ɔ, ɲ, ŋ), supresion nativa de alucinaciones mediante la etiqueta `<NO_SPEECH>` y un modo Speech-CoT de una sola pasada que devuelve transcripcion y traduccion en etiquetas transcript y translation. Segun la model card, ocupa el puesto numero 1 en la lista publica MALIBA-AI Bambara ASR Leaderboard, con un WER de 43,93 % y un CER de 12,61 % en un conjunto de prueba ciego de 500 clips.

Es relevante ahora porque la mayoria de los sistemas ASR multilingues tienen un rendimiento muy pobre en lenguas manding (el codificador base omniASR-CTC-1B-v2 obtiene un WER de 69,62 % en la misma prueba) y porque el modelo ofrece traduccion directa a frances e ingles sin pipeline separado de ASR mas traduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Speech-LLM: codificador acustico omniASR-CTC-1B-v2 (48 capas, capas 36-47 y layer_norm ajustadas) + SpeechAdapter (~16,52 M params) + backbone Qwen3-8B con LoRA r=64 fusionado |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; tamano del repo 16,9 GB) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bm (bambara), dyu (diula), fr (frances), en (ingles) |
| Licencia | GNU AGPL-3.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo sigue un diseno de Speech-LLM en cascada interna: audio mono a 16 kHz entra en el codificador omniASR-CTC-1B-v2, donde se ajustan conjuntamente las 12 capas superiores (36 a 47) y la normalizacion final (236,1 M de parametros, fichero encoder_top12.safetensors). La salida pasa por un SpeechAdapter de aproximadamente 16,52 M de parametros (RMSNorm, dos convoluciones enmascaradas Conv1d con factor 4, reduccion a unos 12,5 Hz, SwiGLU y proyeccion a 4096 dimensiones) y llega al backbone Qwen3-8B con LoRA r=64 ya fusionado, sin dependencia externa de LoRA en inferencia y con use_cache=True.

El entrenamiento se realizo sobre soynade-research/Bambara-Speech-Translation-Data v2 (CC-BY-SA 4.0, division train disjunta por grabacion), combinado con bambara espontaneo curado, diula, noticias de radio, voz con cambio de codigo bambara-frances, anclas acusticas de Africa Occidental y de frances e ingles estandar, empalme dinamico de clips largos (6 s a 16 s) y anclas `<NO_SPEECH>`. El modelo soporta cinco modos de inferencia en un unico modelo: bm_asr, bm_fr, bm_en, bm_cot_fr y bm_cot_en. La innovacion destacada es la supresion nativa de alucinaciones: el modelo emite la etiqueta `<NO_SPEECH>` sobre silencio, musica o ruido con una precision del 96,7 % segun la model card, lo que evita heuristicas externas fragiles en transcripcion por trozos.

## Capacidades

- Reconocimiento automatico de voz (ASR) en bambara y diula con ortografia estandar de Mali (ɛ, ɔ, ɲ, ŋ) y puntuacion.
- Traduccion directa de voz a texto: bambara/diula a bambara, a frances y a ingles en una sola pasada.
- Modo Speech-CoT de una sola pasada que devuelve transcripcion y traduccion en etiquetas transcript y translation.
- Manejo de cambio de codigo bambara-frances y de voz en frances o ingles de forma literal.
- Supresion nativa de alucinaciones mediante la etiqueta `<NO_SPEECH>` en silencio, musica y ruido ambiental.
- Inferencia con cache activada (use_cache=True) y sin LoRA externo.
- Compatibilidad con text-generation-inference y endpoints compatibles segun las etiquetas del repositorio.
- Capacidades de tool calling, agentes o vision: no disponibles.

## Casos de uso

- Subtitulado de contenido audiovisual en bambara y diula: el modelo transcribe voz espontanea y cambio de codigo con puntuacion y puede traducir directamente a frances o ingles en el mismo paso, lo que simplifica la generacion de subtitulos bilingues.
- Transcripcion por trozos de grabaciones largas: la emision nativa de `<NO_SPEECH>` sobre musica, silencio y ruido evita texto inventado en los cortes, algo critico al segmentar programas de radio o podcasts.
- Traduccion directa de voz para acceso a servicios publicos: un hablante de bambara o diula puede grabar una consulta y obtener la traduccion a frances o ingles sin pipeline ASR mas MT separado.
- Curación de corpus de voz para investigacion: el modelo permite transcribir grabaciones de campo y filtrar segmentos no verbales de forma automatica, reduciendo el trabajo manual en la creacion de datasets de lenguas manding.
- Educacion y alfabetizacion: transcripcion de clases o materiales orales en bambara con ortografia estandar de Mali, util para generar materiales escritos a partir de audio.
- Herramientas comunitarias de accesibilidad: dictado y busqueda por voz en aplicaciones para hablantes de bambara y diula, con salida en frances o ingles cuando se requiera.
- Analisis de medios de comunicacion en Africa Occidental: procesamiento de noticias radiofonicas con mezcla de frances y bambara para extraer transcripciones y traducciones indexables.

## Benchmarks y rendimiento

Resultados en la lista publica MALIBA-AI Bambara ASR Leaderboard (MALIBA-AI/bambara-asr-benchmark, 500 clips de prueba ciega, 1,075 h de discurso constitucional maliense en registro legal formal, fuera de dominio). Normalizacion canonica de bambara sin tonos (normalize_for_asr, preservando ɛ, ɔ, ɲ, ŋ, ɓ, ɗ, ƴ). Instantanea del 12 de diciembre de 2026.

| Puesto | Modelo | Licencia | WER ↓ | CER ↓ | Combinado 70/30 ↓ | Combinado 50/50 ↓ |
|---:|---|---|---:|---:|---:|---:|
| 1 | soynade-research/Oolel-Speech-Bambara-v0 (Speech-CoT) | GNU AGPL-3.0 | 43,93 % | 12,61 % | 34,54 % | 28,27 % |
| 2 | MALIBA-AI/bambara-asr-v3 | Open Source | 45,73 % | 13,45 % | 36,05 % | 29,59 % |
| 3 | djelia/asr-v2 | Propietaria | 47,50 % | 13,56 % | 37,32 % | 30,53 % |
| 4 | RobotsMali/soloba-ctc-0.6b-v3 | Open Source | 46,76 % | 16,02 % | 37,54 % | 31,39 % |
| 5 | djelia/asr-v1 | Propietaria | 48,56 % | 13,00 % | 37,89 % | 30,78 % |
| 6 | RobotsMali/soloni-114m-tdt-ctc-v3 | Open Source | 48,32 % | 14,81 % | 38,27 % | 31,57 % |
| 24 | facebook/mms-1b-all | Open Source | 61,06 % | 14,71 % | 47,15 % | 37,88 % |
| 26 | meta/omniASR_LLM_7B | Open Source | 62,57 % | 15,08 % | 48,32 % | 38,83 % |
| 39 | meta/omniASR_CTC_1B_v2 (codificador base) | Open Source | 69,62 % | 21,93 % | 55,31 % | 45,77 % |

La model card indica que el modelo ocupa el puesto 1 de 55 modelos de codigo abierto y propietarios en esa lista. No se han publicado resultados de benchmarks para los modos de traduccion bm_fr, bm_en ni Speech-CoT en la informacion disponible. La model card advierte que, en evaluaciones de escucha humana, la calidad percibida es sustancialmente mejor que lo que sugiere el WER estricto, debido a variacion ortografica y de segmentacion legitima en bambara escrito; recomienda usar CER y revision humana como medidas mas fieles.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El tamano del repositorio es de 16,9 GB, lo que da una referencia del orden de magnitud para pesos en precision completa; el recuento de parametros no esta verificado y no se debe inferir de el.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference y endpoints compatibles segun las etiquetas del repositorio. El wrapper de inferencia detecta y aplica automaticamente encoder_top12.safetensors. No se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Licencia | WER (MALIBA-AI) | CER (MALIBA-AI) | Contexto | Disponibilidad |
|---|---|---:|---:|---|---|
| soynade-research/Oolel-Speech-Bambara-v0 | GNU AGPL-3.0 | 43,93 % | 12,61 % | no disponible | Hugging Face |
| MALIBA-AI/bambara-asr-v3 | Open Source | 45,73 % | 13,45 % | no disponible | Hugging Face |
| djelia/asr-v2 | Propietaria | 47,50 % | 13,56 % | no disponible | Propietaria |
| RobotsMali/soloba-ctc-0.6b-v3 | Open Source | 46,76 % | 16,02 % | no disponible | Hugging Face |
| facebook/mms-1b-all | Open Source | 61,06 % | 14,71 % | no disponible | Hugging Face |

La ventaja de Oolel-Speech-Bambara-v0 frente a los modelos de la lista es que combina el mejor WER y CER con traduccion directa de voz a frances e ingles, modo Speech-CoT y supresion nativa de alucinaciones, capacidades que los modelos comparados de la lista no documentan. Su principal desventaja relativa es la licencia AGPL-3.0, mas restrictiva para uso comercial cerrado que las licencias abiertas de MALIBA-AI o RobotsMali.

## Limitaciones y advertencias

- Licencia GNU AGPL-3.0: impone obligaciones de copyleft y de puesta a disposicion del codigo fuente en servicios en red; puede ser incompatible con despliegues comerciales propietarios sin revision legal.
- El modelo esta disenado para investigacion abierta, educacion, accesibilidad, subtitulado y herramientas comunitarias de voz. La model card desaconseja explicitamente su uso en flujos criticos de seguridad, medicos, legales, financieros o de emergencia sin revision humana cualificada.
- Riesgo de alucinacion: aunque la supresion con `<NO_SPEECH>` alcanza un 96,7 % de precision segun la model card, el 3,3 % restante implica falsos positivos y falsos negativos en audio no verbal.
- El WER absoluto sigue siendo alto (43,93 %) en registro legal formal fuera de dominio; el rendimiento en otros dominios y registros no esta cuantificado en la informacion disponible.
- La evaluacion principal es en un unico conjunto de prueba de 1,075 h de discurso constitucional; no hay datos publicados de generalizacion a otros dominios, acentos o paises.
- El modelo base de lenguaje es Qwen3-8B, por lo que hereda los sesgos y limitaciones de ese backbone, no documentados en la model card.
- La ortografia y segmentacion del bambara escrito presentan variacion legitima, lo que penaliza las metricas automaticas de WER y complica la comparacion directa con otros sistemas.
- No se han publicado datos de contexto maximo, cuantizaciones soportadas ni requisitos de hardware, lo que limita la planificacion de despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/soynade-research/Oolel-Speech-Bambara-v0
- Dataset de entrenamiento: https://huggingface.co/datasets/soynade-research/Bambara-Speech-Translation-Data
- Lista MALIBA-AI Bambara ASR Leaderboard: https://huggingface.co/spaces/MALIBA-AI/bambara-asr-leaderboard
- Modelo base de lenguaje: https://huggingface.co/soynade-research/wolof-bambara-multilingual-llm-v0
- Codificador base: https://huggingface.co/facebook/omniASR-CTC-1B-v2
