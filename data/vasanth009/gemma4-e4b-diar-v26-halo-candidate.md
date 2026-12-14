# vasanth009/gemma4-e4b-diar-v26-halo-candidate

## Resumen

Gemma 4 E4B Overlapping Diarization + ASR (identificador interno `e4b_halo_v26`, checkpoint `v26_s35_sc100`) es un ajuste fino del modelo multimodal google/gemma-4-E4B-it orientado a dos tareas conjuntas de audio: reconocimiento automatico del habla (ASR) y diarizacion de hablantes, incluyendo solapamiento de voces. Lo desarrolla el usuario vasanth009 (equipo liderado por @vasanthsreeram) en el marco de la competicion White Circle Halo, en la pista `ft-gemma`, sobre la imagen de contenedor `public.ecr.aws/whitecircle/halo:hopper-1.3.0`.

El modelo parte de la arquitectura Gemma 4 de Google (transformer multimodal con entrada de audio) y anade un entrenamiento supervisado (SFT) distribuido con FSDP2 sobre 4 GPU H200, seguido de una fase de RLVR (aprendizaje por refuerzo con verificacion) de 60 pasos centrada en la tasa de error de diarizacion (DER), el cpWER y la prevencion de bucles. El resultado es un modelo que transcribe audio y etiqueta quien habla en cada segmento, con capacidad declarada de manejar solapamientos y clips de mas de 30 segundos.

Es relevante porque aborda una tarea practica dificil (diarizacion con solapamiento) sobre un modelo base abierto de Google, con una licencia Gemma que permite uso comercial bajo condiciones, y porque publica una scorecard detallada con metricas de DER, cpWER y tasas de alucinacion. El repositorio ocupa 15,9 GB y los pesos suman 7.941.100.874 parametros totales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Gemma 4 (base google/gemma-4-E4B-it), ajustado para ASR y diarizacion |
| Parametros totales | 7.941.100.874 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (la model card no especifica idiomas) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Gemma 4 E4B instruct de Google, un transformer multimodal con capacidad de procesar audio, y se especializa mediante ajuste fino para producir transcripciones con atribucion de hablante. El entrenamiento se realizo en dos etapas documentadas en la model card. La etapa 1 consistio en SFT con FSDP2 sobre 4 GPU H200 usando Halo 1.3.0 y la variable `HALO_WRAPPER_FLCE=1`, partiendo de un dataset de 138.105 filas sin fuga de datos (`vasanth009/halo-gemma4-e4b-v24-mega-train`). La etapa 2 fue un RLVR de 60 pasos con un regimen dual que combina DER, cpWER y una penalizacion anti-bucle, sobre el banco `vasanth009/halo-gemma4-e4b-v26-rlvr-bank`, dando lugar al checkpoint `v26_s35_sc100`.

La innovacion tecnica destacable es el uso de RLVR especifico para diarizacion, con verificacion automatica de metricas (DER, cpWER, conteo de hablantes) y un mecanismo anti-bucle que, segun la scorecard, mantiene `0/790` de deriva en el conjunto Frozen Fortress. Tambien se reporta una tasa de alucinacion del 2,0 % y un 100 % de rechazo ante silencio, lo que sugiere un entrenamiento orientado a evitar transcripciones inventadas en tramos sin voz.

## Capacidades

- Reconocimiento automatico del habla (ASR) con transcripcion de audio.
- Diarizacion de hablantes, incluyendo escenarios de solapamiento de voces.
- Conteo de hablantes por clip (exact speaker count accuracy reportada).
- Manejo de clips largos (se reporta `long_gt30s_cnt_acc_pct` de 60,0 %).
- Rechazo de silencio (silence refusal del 100 % en el benchmark RealWorld-Bench-100).
- Formato de salida con mayusculas y puntuacion (truecase/punctuation del 100 % en el mismo benchmark).
- Razonamiento aritmetico basico: la scorecard incluye GSM8K con 80 % de acierto en 50 preguntas, lo que indica que el ajuste no destruye por completo las capacidades del modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card no detalla idiomas.
- Capacidades de vision o audio adicionales: no disponible mas alla del audio descrito.

## Casos de uso

- Transcripcion de reuniones con atribucion de hablante: el modelo genera texto y etiqueta quien habla en cada segmento, adecuado para actas automaticas donde se necesita separar intervenciones y manejar solapamientos.
- Analisis de llamadas de atencion al cliente: permite transcribir y separar agente y cliente en conversaciones grabadas, util para control de calidad y extraccion de metricas por interlocutor.
- Subtitulado de contenido audiovisual con multiples locutores: la salida con mayusculas y puntuacion (100 % en el benchmark reportado) reduce el postprocesado necesario para publicar subtitulos.
- Investigacion en diarizacion: sirve como punto de partida o baseline reproducible para experimentos de DER y cpWER, dado que la model card publica la scorecard completa y los conjuntos de entrenamiento.
- Procesado de entrevistas y podcasts: el soporte de clips de mas de 30 segundos y el rechazo de silencio lo hacen util para material largo con pausas y turnos de palabra.
- Generacion de datasets etiquetados: puede usarse para preanotar audio con hablantes y transcripcion antes de una revision humana, acelerando la creacion de corpus de diarizacion.
- Moderacion y analisis de audio en entornos con ruido: la scorecard reporta `quiet_far_spk_recall_pct` de 35,62 %, lo que orienta su uso a escenarios donde los hablantes lejanos no son criticos o se combinan con otra senal.

## Benchmarks y rendimiento

Resultados publicados en la model card del autor:

| Benchmark | Metrica | Valor |
|---|---|---|
| Halo-300 (3 semillas, rp=1.05) | cpWER (%) | 55,38 (std 0,45) |
| Halo-300 | Word accuracy (%) | 44,62 |
| Halo-300 | tcpWER (%) | 55,71 |
| Halo-300 | DER (%) | 45,55 (std 0,22) |
| Halo-300 | Count accuracy (%) | 41,0 |
| RealWorld-Bench-100 | Whisper-agnostic WER (%) | 44,33 |
| RealWorld-Bench-100 | Whisper cpWER (%) | 49,82 |
| RealWorld-Bench-100 | Speaker attribution gap (%) | 5,49 |
| RealWorld-Bench-100 | Quiet far speaker recall (%) | 35,62 |
| RealWorld-Bench-100 | DER (%) | 28,25 |
| RealWorld-Bench-100 | Miss (%) | 18,19 |
| RealWorld-Bench-100 | False alarm (%) | 3,36 |
| RealWorld-Bench-100 | Confusion (%) | 6,69 |
| RealWorld-Bench-100 | Exact speaker count accuracy (%) | 71,0 |
| RealWorld-Bench-100 | Hallucination rate (%) | 2,0 |
| RealWorld-Bench-100 | Truecase/punctuation (%) | 100,0 |
| RealWorld-Bench-100 | Silence refusal (%) | 100,0 |
| RealWorld-Bench-100 | Long >30 s count accuracy (%) | 60,0 |
| RealWorld-Bench-100 | RTF medio | 0,0564 |
| RealWorld-Bench-100 | Tiempo total (100 clips) | 82,7 s |
| Audio Lab-11 | cpWER (%) | 72,72 |
| Audio Lab-11 | DER (%) | 46,27 |
| Audio Lab-11 | Count accuracy (%) | 36,4 |
| GSM8K (n=50) | Accuracy (%) | 80,0 |
| GSM8K (n=50) | Tiempo total | 36,3 s |

No se proporcionan comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 7,94 mil millones de parametros, en FP16 se necesitan aproximadamente 16 GB solo para pesos, mas overhead de activaciones y del codificador de audio; en cuantizacion de 8 bits rondaria 8-9 GB y en 4 bits unos 5-6 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: el entrenamiento se realizo en 4 GPU H200; para inferencia se puede usar una A100 (40/80 GB) o H100 para FP16 sin problemas de memoria, y una RTX 4090 (24 GB) para FP16 con margen ajustado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en FP16 con batch pequeno, y en GPUs de 12-16 GB solo mediante cuantizacion no documentada por el autor.
- Opciones de despliegue: al ser pesos safetensors de un modelo Gemma 4, es compatible con frameworks que soporten esa familia (vLLM, TGI, transformers), aunque la model card no confirma integraciones especificas. No se documenta soporte en llama.cpp u Ollama.
- Latencia y throughput: la scorecard reporta un RTF medio de 0,0564 y 82,7 s para 100 clips en RealWorld-Bench-100, lo que indica inferencia mas rapida que tiempo real en el hardware usado, aunque no se especifica la GPU de evaluacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E4B Diarization + ASR (este) | 7,94 B | no disponible | ASR + diarizacion con solapamiento | gemma | Hugging Face (repo de 15,9 GB) |
| google/gemma-4-E4B-it | no disponible | no disponible | Modelo base multimodal instruct | gemma | Hugging Face |
| Whisper large-v3 | no disponible en esta ficha | no disponible | ASR (sin diarizacion nativa) | MIT | Hugging Face |
| pyannote/speaker-diarization | no disponible en esta ficha | no disponible | Diarizacion (sin ASR) | condiciones del autor | Hugging Face |

No se dispone de datos de benchmarks comparativos publicados en la informacion proporcionada para establecer una comparacion cuantitativa con estos modelos.

## Limitaciones y advertencias

- El DER reportado es alto en algunos conjuntos: 45,55 % en Halo-300 y 46,27 % en Audio Lab-11, lo que indica un rendimiento limitado en escenarios dificiles.
- El cpWER en Audio Lab-11 alcanza el 72,72 %, lo que refleja errores importantes de transcripcion en ese conjunto.
- La precision de conteo de hablantes es baja en Halo-300 (41,0 %) y Audio Lab-11 (36,4 %), aunque sube al 71,0 % en RealWorld-Bench-100.
- El recall de hablantes lejanos y silenciosos es del 35,62 %, por lo que voces debiles pueden perderse.
- Tasa de alucinacion del 2,0 % reportada; aun asi, existe riesgo de transcripciones inventadas en audio ruidoso.
- No se documentan idiomas soportados ni sesgos conocidos; se desconoce el comportamiento fuera del ingles o de los dominios de evaluacion.
- La licencia Gemma impone condiciones de uso comercial (terminos de Google) y restricciones de redistribucion; debe revisarse antes de produccion.
- El modelo se publica como candidato de competicion (`halo-candidate`), con 0 descargas y sin validacion externa, por lo que no debe tratarse como un release estable.
- No se documentan cuantizaciones oficiales ni soporte en herramientas de inferencia populares, lo que anade trabajo de integracion.
- El contexto maximo de audio no se especifica; el rendimiento en clips muy largos mas alla de 30 s es limitado (60 % de acierto de conteo).

## Enlaces

- Hugging Face: https://huggingface.co/vasanth009/gemma4-e4b-diar-v26-halo-candidate
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset de entrenamiento SFT: https://huggingface.co/datasets/vasanth009/halo-gemma4-e4b-v24-mega-train (referenciado en la model card)
- Banco RLVR: https://huggingface.co/datasets/vasanth009/halo-gemma4-e4b-v26-rlvr-bank (referenciado en la model card)
- Imagen de competicion: public.ecr.aws/whitecircle/halo:hopper-1.3.0
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada.
