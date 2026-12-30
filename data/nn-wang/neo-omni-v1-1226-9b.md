# nn-wang/Neo-Omni-v1-1226-9B

## Resumen

NEO-Omni-9B es un modelo omni-modal nativo desarrollado por el equipo BeierLab (autor en Hugging Face: nn-wang) que procesa audio, imagen, vídeo y texto dentro de un unico backbone, sin encoders separados de audio ni de vision. En lugar de encadenar un encoder visual y otro de audio a un modelo de lenguaje, el modelo proyecta parches visuales, segmentos de audio y tokens de texto sobre una misma secuencia de tokens mediante capas de embedding ligeras. El checkpoint publicado tiene 10.267.704.192 parametros en pesos BF16 en formato Safetensors (tamano del repositorio: 20,5 GB).

El modelo se presenta junto al articulo arXiv 2612.46057, "From Pixels to Sounds – Towards Native Omni-Modal Understanding", y tiene un hermano menor de 2B en el mismo hub. Su interes principal reside en la alineacion temporal audiovisual: la Native RoPE asigna a un fotograma de video y al sonido que suena en ese instante la misma posicion temporal, ademas de conservar la posicion espacial de los parches dentro del fotograma, lo que permite asociar un sonido con lo que se ve en pantalla. Segun la model card, promedia 59,70 en diez benchmarks de audio y audio-video, frente a 50,12 de Gemma 4 12B Unified y 61,61 de Qwen3-Omni-30B-A3B.

La ficha se redacta con la informacion disponible en el Hub y en la model card; el modelo no declara licencia, idiomas soportados, longitud de contexto ni requisitos de hardware en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer omni-modal nativo con backbone unico sin encoders separados de audio ni vision; Native RoPE temporal-espacial |
| Parametros totales | 10.267.704.192 (checkpoint 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Safetensors (BF16), mas configuracion, tokenizer y chat template |
| Modelo de salida | Texto |
| Entradas | Audio, imagen, video y texto |
| Entrada de video | 1 fotograma por segundo por defecto, maximo 256 fotogramas |
| Dependencias de ejecucion | Python 3.12, GPU CUDA con soporte BF16, FFmpeg 6 o superior para video |

## Arquitectura y entrenamiento

El modelo evita la arquitectura habitual de encoders encadenados: capas de embedding ligeras mapean parches visuales, audio y palabras a una unica secuencia de tokens que procesa un solo backbone. La innovacion central es la Native RoPE, que asigna la misma posicion temporal a un fotograma de video y al sonido que suena en ese momento, conservando a la vez la posicion espacial de cada parche dentro del fotograma. Con ello, el modelo puede vincular un evento sonoro con su instante y con lo visible en pantalla dentro de una misma representacion secuencial.

No se han detallado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o aprendizaje por refuerzo. Tampoco se describen mecanismos adicionales como decodificacion especulativa o atencion lineal. El autor publica el articulo tecnicamente complementario en arXiv 2612.46057, donde probablemente se detallen estos aspectos, pero no se dispone de su contenido.

## Capacidades

- Comprension de audio: preguntas y respuestas sobre contenido sonoro, con evaluacion en MMAU, MMAU-Pro, MMAR y MMSU.
- Comprension de audio-video conjunta: razonamiento sobre la relacion entre imagen en movimiento y banda sonora, con evaluacion en Daily-Omni, Video-Holmes, WorldSense, JointAVBench, OmniVideoBench y MER-UniBench.
- Comprension de imagen y texto (tareas image-text-to-text), segun el pipeline y los tags del repositorio.
- Generacion de respuestas en texto a partir de entradas multimodales; el modelo no genera audio, imagen ni video.
- Alineacion temporal de eventos sonoros con fotogramas de video gracias a la Native RoPE.
- Entrada de video con muestreo configurable a 1 fotograma por segundo y tope de 256 fotogramas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible.
- Modos de razonamiento extendido o modo "thinking": no disponible.

## Casos de uso

- Analisis de reuniones grabadas: el modelo recibe el video y la pista de audio conjunto y responde preguntas sobre quien habla, en que minuto y que se muestra en pantalla en ese instante, aprovechando la correspondencia temporal entre fotograma y sonido de la Native RoPE.
- Indexado y busqueda de contenido audiovisual: en un pipeline por lotes se extraen 1 fotograma por segundo (hasta 256) y se generan descripciones textuales con referencias a eventos sonoros, utiles para alimentar un motor de busqueda interno.
- Moderacion de contenido multimedia: combinacion de video y audio en una unica inferencia para detectar escenas con sonidos o dialogos problematicos, con la ventaja de no necesitar dos modelos encadenados y dos pasos de alineacion temporal.
- Atencion al cliente sobre grabaciones: transcripcion y analisis de llamadas o videos de usuario en un solo paso, generando resumenes con referencias al momento exacto del audio.
- Evaluacion automatica de accesibilidad: generar descripciones de video con pistas auditivas relevantes para subtitulados descriptivos y avisos sonoros.
- Investigacion en modelos omni-modales: el checkpoint de 9B y el articulo asociado sirven de base para experimentos de ablacion sobre representacion temporal compartida en audio y video, con una alternativa ligera (2B) para pruebas rapidas.
- Prototipos de asistencia a la conduccion o a la inspeccion industrial en video: consultas sobre sonidos anomalos y lo que se ve en el fotograma en el momento en que aparecen, siempre que se respeten los limites de contexto (no disponibles).

## Benchmarks y rendimiento

Resultados agregados de la model card sobre diez benchmarks de audio y audio-video con el mismo peso:

| Modelo | Audio (4) | Audio-video (6) | Global (10) |
| :--- | ---: | ---: | ---: |
| NEO-Omni-9B | 62,14 | 58,08 | 59,70 |
| NEO-Omni-2B | 58,17 | 56,20 | 56,99 |
| Gemma 4 12B Unified | 55,79 | 46,35 | 50,12 |
| Qwen3-Omni-30B-A3B | 68,53 | 57,00 | 61,61 |
| MiniCPM-o 4.5 | 58,32 | 61,09 | 59,98 |
| Qwen2.5-Omni-7B | 59,63 | 49,66 | 53,65 |

Desglose de audio:

| Benchmark | NEO-Omni-2B | NEO-Omni-9B |
| :--- | ---: | ---: |
| MMAU | 73,40 | 75,50 |
| MMAU-Pro | 52,08 | 56,27 |
| MMAR | 52,80 | 56,80 |
| MMSU | 54,38 | 59,98 |

Desglose de audio-video:

| Benchmark | NEO-Omni-2B | NEO-Omni-9B |
| :--- | ---: | ---: |
| Daily-Omni | 70,68 | 73,18 |
| Video-Holmes | 56,23 | 56,61 |
| WorldSense | 45,62 | 45,68 |
| JointAVBench | 56,89 | 62,25 |
| OmniVideoBench | 36,20 | 37,60 |
| MER-UniBench | 71,57 | 73,15 |

El autor indica que el 9B supera a Gemma 4 12B Unified en los diez benchmarks por una media de 9,58 puntos y a Qwen3-Omni-30B-A3B en 4 de los 6 de audio-video. Advierte ademas que MER-UniBench y las preguntas abiertas y de seguimiento de instrucciones de MMAU-Pro requieren evaluacion separada, y que las puntuaciones automaticas estrictas pueden diferir de los resultados revisados. No se publican resultados de benchmarks de texto puro (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible.

## Requisitos de hardware

- Checkpoint de pesos: 10.267.704.192 parametros en BF16, es decir, unos 20,5 GB solo de pesos en el repositorio.
- VRAM estimada para inferencia en BF16: no disponible de forma explicita; por el tamano de pesos se necesitan al menos ~21 GB solo para cargar el modelo, a lo que hay que sumar cache KV, estado del tokenizer multimodal y activaciones, sin cuantizaciones alternativas publicadas.
- GPU recomendadas: no indicadas por el autor. Las GPU que pueden alojar 20,5 GB de pesos mas sobrecoste son, entre otras, A100 40/80 GB, H100, L40S, RTX A6000 (48 GB) y, con margen mas ajustado, RTX 4090 (24 GB) solo si la carga y las activaciones caben en esos 24 GB.
- Consumer GPU: no confirmado. Cabe tecnicamente en tarjetas de 24 GB con margen pequeno; no cabe en tarjetas de 16 GB o menos sin cuantizacion, y no se publican pesos cuantizados en la informacion disponible.
- Opciones de despliegue: el autor recomienda su runtime `neo_omni` del repositorio de GitHub (Python 3.12, CUDA con BF16, FFmpeg 6 o superior para video). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Restricciones de video: 1 fotograma por segundo por defecto, hasta 256 fotogramas, lo que fija un coste foreseeable segun la duracion del clip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Global medio (10 benchmarks) | Audio-video (6) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NEO-Omni-9B | 10.267.704.192 | no disponible | 59,70 | 58,08 | no disponible | Hugging Face (nn-wang/Neo-Omni-v1-1226-9B) |
| NEO-Omni-2B | no disponible (2B) | no disponible | 56,99 | 56,20 | no disponible | Hugging Face (nn-wang/Neo-Omni-v1-1226-2B) |
| Qwen3-Omni-30B-A3B | 30B (A3B) | no disponible | 61,61 | 57,00 | no disponible en la info | no disponible en la info |
| Gemma 4 12B Unified | 12B | no disponible | 50,12 | 46,35 | no disponible en la info | no disponible en la info |
| MiniCPM-o 4.5 | no disponible | no disponible | 59,98 | 61,09 | no disponible | no disponible en la info |
| Qwen2.5-Omni-7B | 7B | no disponible | 53,65 | 49,66 | no disponible en la info | no disponible en la info |

Nota: las cifras de comparativas proceden de la model card del autor; los datos de licencia, contexto y disponibilidad de los modelos alternativos no se han verificado en esta ficha.

## Limitaciones y advertencias

- Licencia no declarada: el repositorio no indica licencia en la informacion disponible, por lo que no se puede confirmar el uso comercial ni las condiciones de redistribucion. Es una advertencia critica para produccion.
- Idiomas: no se indica que idiomas soporta el modelo; el benchmark cubre tareas de audio y audio-video, no necesariamente texto multilingue.
- Longitud de contexto: no disponible; el limite de 256 fotogramas de video y 1 fotograma por segundo acota de facto clips de unos cuatro minutos como maximo.
- Riesgo de alucinacion: no existe una evaluacion publica de fiabilidad textual; en tareas abiertas como MMAU-Pro y MER-UniBench el propio autor aclara que las puntuaciones automaticas pueden diferir de las revisadas.
- Puntajes mas bajos en comprension de audio-video abierta: OmniVideoBench (37,60) y WorldSense (45,68) son los puntos mas debiles del desglose; conviene no asumir exactitud alta en tareas de razonamiento audiovisual complejo.
- Equipo pequeno y modelo reciente: 39 descargas y 1 like en el Hub a 30 de diciembre de 2026, con una licencia sin declarar, lo que indica bajo acompanamiento comunitario y falta de senales de mantenimiento prolongado.
- Dependencia del runtime propio: el autor recomienda su loader `neo_omni`; usarlo con ecosistemas estandar (vLLM, TGI, llama.cpp) no esta documentado y puede requerir trabajo de adaptacion.
- Capacidades no documentadas: tool calling, agentes multi-paso, modo de razonamiento extendido y generacion de audio o imagen no se mencionan; no deben asumirse.
- Requisitos de sistema estrictos: Python 3.12, CUDA con BF16 y FFmpeg 6+ para video; un entorno sin FFmpeg no procesa video.
- Sesgos: no hay datos sobre sesgos en la informacion disponible; la evaluacion se limita a benchmarks academicos de audio y video.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nn-wang/Neo-Omni-v1-1226-9B
- Checkpoint 2B: https://huggingface.co/nn-wang/Neo-Omni-v1-1226-2B
- Articulo arXiv: https://arxiv.org/abs/2612.46057
- Repositorio GitHub: https://github.com/BeierLab/NEO-Omni
- Pagina del proyecto: https://beierlab.github.io/NEO-Omni/
- Demo en vivo (9B): https://beierlab.github.io/NEO-Omni/#demo
- Guia de inferencia: https://github.com/BeierLab/NEO-Omni/blob/main/INFERENCE.md
- Guia de evaluacion: https://github.com/BeierLab/NEO-Omni/blob/main/benchmarks/README.md
