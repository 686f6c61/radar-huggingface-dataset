# Xylolabs/dots.scribe-MLX-8bit

## Resumen
dots.scribe-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo dots.scribe de dots-studio, orientado a reconocimiento automatico de voz (ASR) multihablante y diarizacion de hablantes, con enfasis en la deteccion de voz solapada. Xylolabs, un proyecto comunitario independiente, publica esta version optimizada para Apple Silicon, manteniendo en BF16 el encoder de audio de 32 capas, el encoder de vision, las normalizaciones y los tensores 1D, y cuantizando a 8 bits las proyecciones del modelo de lenguaje, los expertos MoE, los embeddings, las puertas del router y el lm_head.

El modelo base emplea una arquitectura Qwen3-Omni MoE multimodal (texto, audio y vision) segun la etiqueta `qwen3_omni_moe` del repositorio. Su propuesta tecnica es resolver el "problema del cocktail party": transcribir y separar hablantes en grabaciones con solapamiento intenso, un escenario donde los ASR clasicos degradan notablemente. En la model card del modelo base se reportan un 91,9 % de recall sostenido en solapamiento y un 5,4 % de DER en el benchmark ciego CHiME-8 NOTSOFAR-1 (160 sesiones, canal unico).

Es relevante ahora porque permite ejecutar localmente en Mac un modelo multimodal de gran tamano (34,8 GB de pesos) con una perdida de fidelidad medida muy baja frente a BF16: KL media de 0,004175 y un 96,95 % de acuerdo top-1. La cuantizacion abre la puerta a pipelines de transcripcion y diarizacion privados, sin subir audio a la nube, en equipos de sobremesa Apple Silicon con memoria unificada amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE (familia Qwen3-Omni MoE) con encoder de audio de 32 capas y encoder de vision |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 8-bit affine con `group_size=64`; encoder de audio, encoder de vision, normas y tensores 1D en BF16 |
| Idiomas soportados | no disponible (la model card del modelo base solo documenta ingles de forma explicita) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), repositorio de 34,815 GB |

## Arquitectura y entrenamiento
El modelo base, dots-studio/dots.scribe (revision `bb1f044bdc`), es un modelo multimodal de la familia Qwen3-Omni MoE. Combina un backbone de lenguaje con mezcla de expertos, un encoder de audio de 32 capas y un encoder de vision; el pipeline declarado es `automatic-speech-recognition`. La cuantizacion de Xylolabs aplica 8 bits affine con tamano de grupo 64 a las proyecciones del modelo de lenguaje, los expertos MoE, los embeddings, las puertas del router y el lm_head, y conserva en BF16 los encoders, las normalizaciones y los tensores unidimensionales para limitar la perdida de calidad en las partes sensibles del modelo. Existe tambien una variante de 6 bits (27,185 GB) del mismo autor.

El entrenamiento del modelo base (datos, numero de tokens, composicion del dataset y si se uso RLHF o DPO) no esta documentado en la informacion disponible; en la model card del modelo base figura un informe tecnico como "coming soon". La innovacion tecnica documentada es el mecanismo TM2S descrito en el README del modelo base y el enfoque "overlap-first" para ASR multihablante con solapamiento. Xylolabs no aporta entrenamiento adicional: solo cuantizacion y verificacion de precision frente a BF16.

## Capacidades
- Reconocimiento automatico de voz (ASR) para audio de una o varias pistas.
- Diarizacion de hablantes y deteccion de solapamiento con alto recall (91,9 % de recall sostenido en CHiME-8 NOTSOFAR-1, segun el modelo base).
- Entrada multimodal: audio y vision (por los encoders conservados en BF16), ademas de texto.
- Generacion de salida estructurada: la model card del modelo base cita formatos JSON, RTTM, SRT y VTT.
- Ejecucion local en Apple Silicon mediante MLX y la libreria `mlx-vlm`.
- Cuantizacion de 8 bits con perdida medida minima: KL media 0,004175 y 96,95 % de acuerdo top-1 frente a BF16.
- Capacidades concretas de tool calling, agentes o razonamiento multi-paso: no disponibles en la informacion proporcionada.

## Casos de uso
- Transcripcion y diarizacion de reuniones en local: con el comando de `mlx-vlm` (`--audio`, prompt "Transcribe and diarize the audio.", `--temperature 0`) se obtienen transcripciones etiquetadas por hablante sin enviar el audio a servicios externos, algo critico en entornos con requisitos de confidencialidad.
- Actas de reuniones en formato SRT o VTT para video: la salida en subtitulos permite alimentar directamente flujos de postproduccion de video y generar subtitulos por hablante con marcas temporales.
- Investigacion en procesamiento de audio: cuantizar un modelo de esta escala y medir su deriva en KL y acuerdo top-1 frente a BF16 sirve de referencia metodologica para estudiar tolerancia a la cuantizacion en modelos MoE multimodales.
- Prototipado en portatiles Apple Silicon: con 34,8 GB de pesos en 8 bits, un Mac con memoria unificada grande puede ejecutar inferencia local sin dependencia de GPUs NVIDIA, reduciendo costes de desarrollo.
- Grabaciones con solapamiento en entornos reales: audios de grupos de trabajo, juicios, ruedas de prensa o clases donde varias personas hablan a la vez se benefician del enfoque overlap-first documentado para el modelo base.
- Generacion de atribuciones en sistemas de cumplimiento y archivo: convertir audio en JSON con hablantes y tiempos facilita la indexacion, busqueda y auditoria posterior de grabaciones extensas.

## Benchmarks y rendimiento
La model card proporciona una tabla de fidelidad frente a BF16 (medida en PyTorch sobre NVIDIA H200; 8 bits en FP16 y el resto en BF16; TF32 desactivado). No son benchmarks de tarea (MMLU, HumanEval, etc.), sino metricas de divergencia respecto al modelo original:

| Build | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 34,815 GB | 0,005419 | 0,003567 | 0,003540 | 0,004175 | 96,95 % | 6/7 |
| Xylolabs MLX 6-bit | 27,185 GB | 0,011045 | 0,007710 | 0,007347 | 0,008701 | 95,75 % | 6/7 |

En el caso del modelo base, la model card aporta dos cifras de tarea en CHiME-8 NOTSOFAR-1 (benchmark ciego de reunion, 160 sesiones, canal unico): 91,9 % de recall sostenido en solapamiento y 5,4 % de DER. No se han publicado resultados de benchmarks comparativos adicionales en la informacion disponible.

## Requisitos de hardware
- El repositorio pesa 34,8 GB; la inferencia requiere memoria unificada disponible de al menos 35-40 GB, aproximadamente.
- Pensado para Apple Silicon con memoria unificada amplia (variantes de Mac Studio o MacBook Pro de gama alta); el tamano concreto de chip no esta especificado en la informacion disponible.
- No cabe en GPUs de consumo con 24 GB de VRAM sin reducir aun mas la precision; no hay datos de VRAM especificos para CUDA.
- Despliegue: `mlx-vlm` (`python -m mlx_vlm.generate`) sobre Apple Silicon. Segun la model card del modelo base, el modelo original soporta vLLM v0.32.0; las variantes MLX no indican otros backends.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato / tamano | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Xylolabs/dots.scribe-MLX-8bit | MLX 8-bit, 34,815 GB | no disponible | Apache 2.0 | Mean KL 0,004175, Top-1 96,95 % |
| Xylolabs/dots.scribe-MLX-6bit | MLX 6-bit, 27,185 GB | no disponible | Apache 2.0 | Mean KL 0,008701, Top-1 95,75 % |
| dots-studio/dots.scribe (BF16) | BF16 | no disponible | Apache 2.0 | Modelo de referencia; no se indica su tamano |
| dots-studio/dots.scribe-fp8 | FP8 | no disponible | Apache 2.0 | Variante FP8 del modelo base |
| Xylolabs/dots.scribe-Tenstorrent-Tensix | Tenstorrent Tensix | no disponible | Apache 2.0 | Otra conversión del mismo autor |

No se dispone de datos de benchmarks comparativos frente a otros sistemas ASR/diarizacion (por ejemplo, Whisper o pyannote), por lo que no se puede establecer una comparativa de rendimiento de tarea en esta ficha.

## Limitaciones y advertencias
- Versión cuantizada: la precision diverge respecto a BF16 (Mean KL 0,004175; 6 de 7 respuestas identicas en la evaluacion), por lo que en tareas sensibles conviene validar frente al modelo original.
- Exclusiva de MLX/Apple Silicon: no ejecutable con llama.cpp, vLLM o TGI sin conversion adicional.
- Idiomas: la model card no declara listado de idiomas; el modelo base documenta solo ingles de forma explicita, asi que el multilingue no esta garantizado.
- Riesgo de alucinacion en ASR: no hay datos sobre tasa de errores en audio ruidoso fuera de los benchmarks citados.
- La licencia Apache 2.0 del modelo base se mantiene, con la modificacion de cuantizacion documentada en LICENSE y NOTICE; conviene revisar el NOTICE para atribuciones.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a dicha empresa.
- No hay informe tecnico publicado aun para el modelo base, por lo que la metodologia de entrenamiento y evaluacion no es verificable.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/dots.scribe-MLX-8bit
- Modelo base: https://huggingface.co/dots-studio/dots.scribe
- Revision upstream: https://huggingface.co/dots-studio/dots.scribe/tree/bb1f044bdc562e2738e748abdb571dc9ceb57008
- Variante 8-bit FP8: https://huggingface.co/dots-studio/dots.scribe-fp8
- Variante 6-bit MLX: https://huggingface.co/Xylolabs/dots.scribe-MLX-6bit
- Variante Tenstorrent Tensix: https://huggingface.co/Xylolabs/dots.scribe-Tenstorrent-Tensix
- Repositorio GitHub (modelo base): https://github.com/studio-dots-ai/dots.scribe
- Documentacion de uso: https://github.com/studio-dots-ai/dots.scribe/blob/main/docs/USAGE.md
- Demo interactiva: https://studio-dots-ai.github.io/dots.scribe/
- Coleccion en Hugging Face: https://huggingface.co/collections/dots-studio/dotsscribe
- Sitio de dots studio: https://studio.dots.ai/
- Repositorio del autor de la cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: https://huggingface.co/Xylolabs/dots.scribe-MLX-8bit/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/dots.scribe-MLX-8bit/blob/main/accuracy-by-size.csv
