# nphearum/PsarAI-Transcribe-2B-GGUF

## Resumen

PsarAI-Transcribe-2B-GGUF es la distribucion en formato GGUF de PsarAI-Transcribe-2B, un modelo de reconocimiento automatico del habla (ASR) de 2.000 millones de parametros desarrollado por nphearum. El modelo esta especializado en jemer (khmer) y en habla con mezcla de jemer e ingles o frances (code-switching), y ademas cubre los 14 idiomas del modelo base cohere-transcribe-2.0, del que es un fine-tune independiente no oficial. Se distribuye bajo licencia Apache 2.0.

La relevancia de esta version radica en que permite ejecutar el modelo sin Python mediante audio.cpp, una implementacion en C/C++ con soporte para CPU, CUDA y Vulkan. Los ficheros GGUF son autocontenidos: incluyen configuracion, tokenizer (con 78 caracteres jemeres anadidos) y una especificacion de modelo que anade el jemer a los idiomas soportados. El repositorio ocupa 9,9 GB e incluye cuatro cuantizaciones (bf16, q8_0, q6_k y q4_k), siendo q6_k la recomendada por el autor por mantener la precision de bf16 con un 43 % del tamano.

El modelo resuelve un problema concreto y poco cubierto: la transcripcion de jemer y de conversaciones que alternan jemer con ingles o frances, con resultados de CER muy bajos en conjuntos de prueba especificos. No es un modelo oficial de Cohere y no esta afiliado ni respaldado por dicha empresa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia `cohere_asr2` en audio.cpp; modelo base cohere-transcribe-2.0) |
| Parametros totales | 2B (segun nombre y model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (segmentacion automatica de audio hasta 35 s por fragmento) |
| Tipos de cuantizacion | bf16, q8_0, q6_k, q4_k |
| Idiomas soportados | km, en, fr, de, es, it, pt, nl, pl, el, vi, ar, ko, ja, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. La model card indica que es un fine-tune independiente de cohere-transcribe-2.0, identificado en audio.cpp con la familia `cohere_asr2`. El modelo es un reconocedor de voz de 2B parametros, no un modelo de lenguaje generativo, y su pipeline es `automatic-speech-recognition`.

El fine-tune anade el jemer como idioma principal y refuerza el habla con code-switching jemer-ingles y jemer-frances. Para ello se incorporaron 78 caracteres jemeres al tokenizer, y cada fichero GGUF incluye una especificacion de modelo que extiende la lista de idiomas del spec integrado de Cohere (que solo cubre 14 idiomas) para aceptar `km`. No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacable es la conversion a GGUF para audio.cpp, que permite inferencia sin Python en CPU, CUDA y Vulkan. El autor verifico la fidelidad de la cuantizacion comparando cada fichero GGUF contra el modelo original en transformers bf16 sobre los mismos clips de validacion.

## Capacidades

- Transcripcion de voz a texto en jemer, con manejo de caracteres y marcas diacriticas jemeres.
- Reconocimiento de habla con code-switching jemer-ingles y jemer-frances en una misma grabacion.
- Transcripcion en 14 idiomas adicionales: ingles, frances, aleman, espanol, italiano, portugues, neerlandes, polaco, griego, vietnamita, arabe, coreano, japones y chino.
- Deteccion automatica de idioma si se omite el parametro `--language`.
- Segmentacion automatica de grabaciones largas en fragmentos de hasta 35 s cortados en puntos de silencio.
- Servidor compatible con la API OpenAI de transcripciones (`/v1/audio/transcriptions`), con subida de ficheros WAV.
- Ejecucion en CPU (con hilos configurables), CUDA y Vulkan.
- Salida a fichero de texto (`--text-out`).
- No dispone de tool calling, razonamiento multi-paso ni capacidades de vision o audio generativo; es exclusivamente ASR.

## Casos de uso

- Transcripcion de reuniones y entrevistas en jemer: el modelo transcribe audio de forma local sin Python, lo que facilita el despliegue en entornos con restricciones de dependencias y permite procesar grabaciones largas gracias a la segmentacion automatica en fragmentos de hasta 35 s.
- Subtitulado de contenido audiovisual jemer: con CER del 11,90 % en FLEURS Khmer (q6_k), es adecuado para generar subtitulos en jemer que luego se revisan manualmente, reduciendo el coste frente a la transcripcion manual.
- Atencion al cliente en centros de llamadas bilingues: el soporte de code-switching jemer-ingles y jemer-frances permite transcribir conversaciones donde el agente y el cliente alternan idiomas, algo que los modelos monolingues no manejan bien.
- Analisis de medios de comunicacion jemer: con CER del 16,39 % en noticias jemeres (grkpp, 348 clips), sirve para indexar y buscar contenido en archivos de noticias, aceptando una tasa de error mayor que en otros dominios.
- Despliegue en servidores sin GPU: la cuantizacion q4_k (1,31 GB) y el backend CPU permiten ejecutar el modelo en hardware modesto, util para prototipos o entornos edge.
- Integracion en pipelines de transcripcion mediante API: el servidor OpenAI-compatible permite conectar el modelo a herramientas existentes que ya consumen la API de transcripciones, sin cambiar el codigo cliente.
- Documentacion de reuniones multilingues en organizaciones internacionales: al cubrir 15 idiomas, un mismo despliegue puede transcribir intervenciones en espanol, frances, aleman, vietnamita, etc., con un unico modelo.

## Benchmarks y rendimiento

Los datos de la model card miden CER de contenido (solo letras y marcas; se ignoran espacios, puntuacion y mayusculas) con decodificacion greedy sobre una RTX 3090. Se comparan el modelo original en transformers bf16 y las cuatro cuantizaciones GGUF.

| Conjunto de prueba | transformers bf16 | GGUF bf16 | GGUF q8_0 | GGUF q6_k | GGUF q4_k |
|---|---:|---:|---:|---:|---:|
| FLEURS Khmer (100) | 11,93 % | 12,24 % | 14,09 % | 11,90 % | 11,99 % |
| Mixto jemer+ingles/frances (300) | 0,45 % | 0,45 % | 0,45 % | 0,44 % | 0,48 % |
| Noticias jemeres, grkpp (348) | 16,36 % | 16,13 % | 16,57 % | 16,39 % | 16,15 % |
| khmer10 (10) | 0,65 % | 0,97 % | 0,65 % | 0,43 % | 1,18 % |
| Validacion DDD (300) | 1,87 % | 1,86 % | 1,84 % | 1,89 % | 1,86 % |

| FLEURS test, 100 clips | transformers bf16 | GGUF bf16 | GGUF q8_0 | GGUF q6_k | GGUF q4_k |
|---|---:|---:|---:|---:|---:|
| Ingles | 3,32 % | 3,33 % | 3,35 % | 3,36 % | 3,43 % |
| Frances | 1,91 % | 1,87 % | 1,94 % | 1,95 % | 1,94 % |
| Aleman | 1,62 % | 1,56 % | 1,63 % | 1,62 % | 1,59 % |
| Espanol | 1,51 % | 1,53 % | 1,53 % | 1,53 % | 1,50 % |
| Italiano | 3,09 % | 3,04 % | 3,04 % | 3,05 % | 4,09 % |
| Portugues | 3,23 % | 2,40 % | 2,37 % | 3,22 % | 2,34 % |
| Neerlandes | 2,21 % | 2,24 % | 2,25 % | 2,25 % | 2,20 % |
| Polaco | 2,82 % | 2,84 % | 2,84 % | 2,82 % | 2,90 % |
| Griego | 5,41 % | 5,36 % | 5,33 % | 5,37 % | 5,23 % |
| Vietnamita | 4,01 % | 4,07 % | 4,23 % | 4,16 % | 3,86 % |
| Arabe | 2,37 % | 2,39 % | 2,36 % | 2,37 % | 2,41 % |
| Coreano | 5,89 % | 5,80 % | 5,84 % | 5,91 % | 6,09 % |
| Japones | 6,66 % | 6,72 % | 6,66 % | 6,51 % | 6,58 % |
| Chino | 11,74 % | 11,60 % | 11,60 % | 11,77 % | 12,01 % |

Media sobre los 14 idiomas FLEURS: transformers bf16 3,99 %, bf16 3,91 %, q8_0 3,93 %, q6_k 3,99 %, q4_k 4,01 %. La cuantizacion q6_k mantiene la precision de bf16 en practicamente todos los conjuntos. No se han publicado resultados de benchmarks estandar de ASR (WER sobre LibriSpeech, Common Voice, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas overhead. bf16 4,34 GB; q8_0 2,37 GB; q6_k 1,86 GB; q4_k 1,31 GB.
- GPU recomendadas: el autor valido sobre RTX 3090. Cualquier GPU con al menos 2 GB de VRAM libre puede ejecutar q4_k; q6_k requiere unos 2 GB y bf16 unos 5 GB.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas, incluso con q4_k o q6_k en tarjetas de gama baja.
- Opciones de despliegue: audio.cpp (CLI `audiocpp_cli` y servidor `audiocpp_server`), con backends CPU (hilos configurables), CUDA y Vulkan. Requiere una compilacion con `cohere_asr2` (anadido en diciembre de 2026, probado en el commit `9ab4e8fc`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto audio | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| PsarAI-Transcribe-2B-GGUF | 2B | 15 (km + 14) | fragmentos de hasta 35 s | apache-2.0 | GGUF | Especializado en jemer y code-switching |
| cohere-transcribe-2.0 | no disponible | 14 | no disponible | no disponible | no disponible | Modelo base del que deriva el fine-tune |
| Whisper large-v3 | 1,55B | ~99 | 30 s | MIT | safetensors, GGUF | Referencia generalista; cobertura jemer limitada, sin code-switching especializado |

La comparativa con Whisper large-v3 es orientativa: no se dispone de resultados de benchmarks cruzados en la informacion proporcionada. El modelo base cohere-transcribe-2.0 es el punto de referencia natural, pero sus especificaciones completas no estan disponibles en los datos facilitados.

## Limitaciones y advertencias

- No es un modelo oficial de Cohere; es un fine-tune independiente sin afiliacion ni respaldo de la empresa.
- El spec integrado de audio.cpp solo lista 14 idiomas y rechaza `--language km`; es obligatorio pasar `--model-spec-override embedded` para usar el jemer.
- La cuantizacion q8_0 empeora el CER en FLEURS Khmer (14,09 % frente a 11,90 % de q6_k), por lo que no es la opcion recomendada para jemer pese a su mayor tamano.
- La cuantizacion q4_k presenta perdidas en italiano (4,09 % frente a 3,09 % en transformers bf16) y en khmer10 (1,18 % frente a 0,65 %).
- El CER en noticias jemeres (grkpp) es del 16,39 % con q6_k, notablemente superior al de otros dominios; conviene revision humana en contenido editorial.
- El CER en chino es el mas alto de los 14 idiomas FLEURS (11,77 % con q6_k).
- La segmentacion automatica corta el audio en fragmentos de hasta 35 s; grabaciones con ruido continuo o sin pausas claras pueden segmentarse mal.
- No se documentan sesgos especificos ni tasas de alucinacion; como todo modelo ASR, puede inventar texto en audio ininteligible o con ruido.
- El servidor solo acepta subidas en WAV.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de cohere-transcribe-2.0 conviene verificar las condiciones del modelo base antes de un despliegue comercial.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/nphearum/PsarAI-Transcribe-2B-GGUF
- Modelo base: https://huggingface.co/nphearum/PsarAI-Transcribe-2B
- cohere-transcribe-2.0: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- audio.cpp: https://github.com/0xShug0/audio.cpp
