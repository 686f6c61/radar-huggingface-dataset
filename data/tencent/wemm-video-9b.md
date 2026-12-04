# tencent/WeMM-Video-9B

## Resumen

WeMM-Video-9B es un modelo multimodal denso de aproximadamente 10.490 millones de parametros desarrollado por Tencent, disenado para la comprension y el razonamiento conjunto de audio y video (audio-visual understanding). Forma parte de la familia WeMM-Video, una coleccion bilingue chino-ingles que acepta texto, imagenes, audio y video como entradas y genera respuestas de texto. El modelo se apoya en la arquitectura `qwen3_5` (segun los tags del repositorio) y combina codificadores de vision y audio que convierten los medios en tokens que el modelo de lenguaje procesa junto al texto.

El modelo resuelve el problema de razonar de forma conjunta sobre lo que se ve y lo que se oye en un video: puede describir eventos combinando fotogramas con la banda sonora original, transcribir el habla y razonar sobre la relacion entre imagen y audio. Tambien acepta video silencioso, audio independiente, imagenes y texto. Es relevante porque unifica en un solo checkpoint denso de ~9B tareas que habitualmente requieren pipelines separados de ASR, vision y razonamiento.

El checkpoint se publica en BF16 Safetensors (19,54 GiB de pesos) con variantes cuantizadas oficiales (FP8 Block128, AWQ W4A16, GGUF Q4_K_M y NVFP4 W4A16) y licencia Apache 2.0, lo que facilita su adopcion tanto en investigacion como en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal (codificadores de vision y audio + modelo de lenguaje; base `qwen3_5`) |
| Parametros totales | 10.488.603.384 (~10,49B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, FP8 Block128, AWQ W4A16, GGUF Q4_K_M, NVFP4 W4A16 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16); GGUF; variantes cuantizadas |

## Arquitectura y entrenamiento

WeMM-Video-9B es un modelo denso en el que codificadores independientes de vision y audio transforman los medios en tokens que el modelo de lenguaje procesa junto con el texto. Los fotogramas de video incorporan marcas de tiempo (timestamps), lo que permite al modelo razonar sobre la secuencia temporal de los eventos. El modelo admite modos de chat instruct (respuesta directa) y thinking (respuesta de razonamiento), controlados mediante el parametro `enable_thinking` en la plantilla de chat.

La familia fue preentrenada con aproximadamente 1,2 billones (1.2T) de tokens multimodales y posteriormente sometida a un post-entrenamiento que incluye multi-teacher OPD, anti-repetition MrDPO y aprendizaje por refuerzo especializado (specialist reinforcement learning). El modelo se distribuye con codigo personalizado (`trust_remote_code`) y requiere el parche de runtime de WeMM para su despliegue en servidores.

## Capacidades

- Comprension audio-visual conjunta: describe eventos combinando fotogramas y banda sonora original.
- Transcripcion de habla (ASR) integrada en el analisis de video y audio independiente.
- Razonamiento sobre la relacion entre lo que se ve y lo que se oye.
- Procesamiento de video silencioso, audio independiente, imagenes y texto.
- Generacion de texto y razonamiento aritmetico basico (el ejemplo de la model card resuelve un calculo de horarios).
- Modo thinking opcional para respuestas de razonamiento (etiquetas think gestionadas internamente).
- Respuestas en chino e ingles.
- Procesamiento de video con control de FPS, numero minimo/maximo de fotogramas y presupuesto de pixeles.

## Casos de uso

- Analisis de reuniones y videoconferencias: transcribir el habla y resumir lo que ocurre en pantalla, combinando audio y video en una sola pasada gracias al procesamiento conjunto de ambos flujos.
- Moderacion y descripcion de contenido audiovisual: generar descripciones y metadatos de clips combinando lo visible y lo audible, util para catalogos y plataformas de video.
- Accesibilidad: producir descripciones y transcripciones de material audiovisual para personas con discapacidad visual o auditiva.
- Analisis de clases magistrales o demos tecnicas: el modelo puede describir lo que se muestra en pantalla mientras resume la explicacion hablada, adecuado por su capacidad de razonar sobre imagen y audio simultaneamente.
- Vigilancia y analisis de incidentes: revisar grabaciones con audio (alarmas, voces, avisos) y generar un informe textual de lo ocurrido.
- Asistentes de analisis de medios para investigacion: extraer descripciones estructuradas de conjuntos de videos bilingues (en/zh) para tareas de anotacion o generacion de datasets.
- Procesamiento de audio independiente: transcripcion de grabaciones y respuesta a preguntas sobre su contenido sin necesidad de video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Pesos en BF16: 19,54 GiB de archivos de pesos, por lo que la inferencia en BF16 requiere holgadamente mas de 20 GB de VRAM, mas memoria para entradas multimedia y cache de generacion.
- GPU recomendadas para BF16: A100 (40/80 GB), H100, o GPUs con al menos 24-32 GB de VRAM ajustando el contexto y el tamano de las entradas de video.
- Cuantizaciones: las variantes AWQ W4A16, GGUF Q4_K_M y NVFP4 W4A16 reducen la huella de memoria y permiten acercarse a GPUs de consumo, aunque el dato exacto de VRAM por cuantizacion no esta disponible.
- Despliegue: transformers con `trust_remote_code`, vLLM parcheado (0.18.0 y 0.31.0 para BF16) y runtime WeMM con perfiles de dependencias e imagenes Docker documentados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles y chino; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en transcripciones de audio con ruido o en descripciones de video de baja calidad.
- Requiere codigo personalizado (`trust_remote_code`) y un parche de runtime especifico para servir con vLLM, lo que anade complejidad operativa frente a modelos estandar.
- La longitud de contexto no esta especificada; el ejemplo de servicio usa `--max-model-len 8192`, lo que sugiere limites practicos en el despliegue.
- El procesamiento de video consume memoria proporcional al numero de fotogramas y pixeles; es necesario ajustar `fps`, `min_frames`, `max_frames` y `total_pixels`.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del codigo personalizado y de las dependencias asociadas.
- No se han publicado resultados de benchmarks en la informacion disponible, por lo que la evaluacion comparativa queda pendiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/WeMM-Video-9B
- Coleccion WeMM-Video en Hugging Face: https://huggingface.co/collections/tencent/wemm-video
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.26409
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2611.26409
- Repositorio GitHub: https://github.com/Tencent/WeMM-Video
- Coleccion en ModelScope: https://modelscope.cn/collections/WeChat-Vision/WeMM-Video
- Variante FP8 Block128: https://huggingface.co/tencent/WeMM-Video-9B-FP8
- Variante AWQ W4A16: https://huggingface.co/tencent/WeMM-Video-9B-AWQ
- Variante GGUF Q4_K_M: https://huggingface.co/tencent/WeMM-Video-9B-GGUF
- Variante NVFP4 W4A16: https://huggingface.co/tencent/WeMM-Video-9B-NVFP4
