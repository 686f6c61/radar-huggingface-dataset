# tencent/WeMM-Video-35BA3B

## Resumen

WeMM-Video-35B-A3B es un modelo multimodal de tipo mixture-of-experts (MoE) desarrollado por Tencent, disenado para la comprension y el razonamiento conjunto de audio y video. Forma parte de la familia WeMM-Video, una coleccion bilingue chino-ingles que acepta texto, imagenes, audio y video como entrada y genera respuestas en texto. El checkpoint cuenta con 36.177.564.536 parametros totales (segun los pesos en safetensors) y 3B parametros activos por token, lo que lo situa en la categoria de modelos MoE de gran eficiencia computacional.

El modelo resuelve el problema de la comprension audiovisual unificada: combina fotogramas de video con la pista de sonido original para describir eventos, transcribir voz y razonar sobre lo que se ve y se oye. Tambien acepta video sin sonido, audio independiente, imagenes y texto. Su relevancia actual radica en que integra multiples modalidades en un unico modelo MoE con solo 3B parametros activos, lo que reduce el coste de inferencia frente a alternativas densas de tamano comparable.

La familia fue preentrenada con aproximadamente 1,2 billones de tokens multimodales y posteriormente ajustada con tecnicas de post-entrenamiento como multi-teacher OPD, anti-repetition MrDPO y aprendizaje por refuerzo especializado. El modelo se distribuye bajo licencia Apache 2.0 y esta disponible en BF16, FP8 Block128, AWQ W4A16, GGUF Q4_K_M y NVFP4 W4A16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE (wemm_qwen3_5_moe) con encoders de vision y audio separados |
| Parametros totales | 36.177.564.536 |
| Parametros activos | 3B |
| Longitud de contexto | no disponible (la receta de vLLM sugiere `--max-model-len 8192`) |
| Tipos de cuantizacion | BF16, FP8 Block128, AWQ W4A16, GGUF Q4_K_M, NVFP4 W4A16 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); variantes GGUF y cuantizadas publicadas por separado |

## Arquitectura y entrenamiento

WeMM-Video-35B-A3B es un modelo MoE multimodal. Los encoders de vision y audio convierten el material multimedia en tokens que el modelo de lenguaje procesa junto con el texto. Los fotogramas de video llevan marcas de tiempo (timestamps), lo que permite al modelo razonar sobre la secuencia temporal de los eventos. La arquitectura se etiqueta como `wemm_qwen3_5_moe` y requiere `trust_remote_code=True` para cargarse con Transformers.

El preentrenamiento se realizo sobre aproximadamente 1,2 billones de tokens multimodales. El post-entrenamiento incluye tres fases: multi-teacher OPD (destilacion desde multiples profesores), anti-repetition MrDPO (DPO orientado a evitar repeticiones) y aprendizaje por refuerzo especializado. El modelo soporta dos modos de chat: instruct (respuesta directa, `enable_thinking=False`) y thinking (respuesta de razonamiento, `enable_thinking=True`). Los pesos BF16 ocupan 67,39 GiB y el repositorio completo 72,4 GB.

## Capacidades

- Comprension audiovisual conjunta: combina fotogramas de video con la pista de audio original para describir eventos, transcribir discursos y razonar sobre lo visto y oido.
- Video sin sonido: procesa fotogramas de video de forma independiente (`type: video`).
- Audio independiente: transcripcion y comprension de grabaciones de audio (`type: audio`).
- Comprension de imagenes: descripcion y analisis de contenido visual estatico.
- Generacion de texto y razonamiento: incluye modo thinking opcional para respuestas con razonamiento explicito.
- Procesamiento temporal: los fotogramas llevan timestamps, lo que permite razonar sobre secuencias y eventos ordenados en el tiempo.
- Capacidades multilingues: respuestas en ingles y chino.
- Control de muestreo de video: parametros `fps`, `min_frames`, `max_frames` y `total_pixels` para ajustar el numero de fotogramas procesados.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada (existe modo thinking, pero no se documenta soporte de agentes).

## Casos de uso

- Analisis de reuniones y videoconferencias: el modelo puede procesar la pista de audio y los fotogramas de una grabacion para transcribir intervenciones y describir lo que ocurre en pantalla, aprovechando el procesamiento conjunto de audio y video.
- Accesibilidad audiovisual: generacion de descripciones de escenas y transcripciones de dialogo para contenido de video, util para subtitulado descriptivo y audiodescripcion.
- Moderacion de contenido multimedia: analisis de videos para detectar y describir eventos visuales y sonoros, combinando ambas modalidades en una sola pasada.
- Transcripcion y analisis de audio: procesamiento de grabaciones de voz independientes para transcribir y resumir el contenido, con soporte de ingles y chino.
- Analisis de imagenes tecnicas: descripcion de contenido visual en imagenes (por ejemplo, fotografias o capturas) para tareas de catalogacion o documentacion.
- Investigacion multimodal: evaluacion y experimentacion con modelos MoE audiovisuales en entornos de investigacion, gracias a la licencia Apache 2.0 y a las variantes cuantizadas para distintos presupuestos de hardware.
- Procesamiento por lotes de archivos multimedia: integracion en pipelines que combinan video, audio e imagen en una misma solicitud, con control del muestreo de fotogramas para ajustar coste y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: los pesos ocupan 67,39 GiB, por lo que se necesita aproximadamente esa cantidad mas el espacio para entradas multimedia y cache de generacion; en la practica requiere GPUs de 80 GB (A100 80GB, H100 80GB) o configuraciones multi-GPU con `device_map="auto"`.
- Variantes cuantizadas: FP8 Block128, AWQ W4A16, GGUF Q4_K_M y NVFP4 W4A16 reducen el requisito de memoria; la variante GGUF Q4_K_M esta pensada para despliegues con llama.cpp y la AWQ/NVFP4 para inferencia con menor precision en GPU.
- GPU recomendadas: A100 80GB o H100 para BF16; las variantes cuantizadas pueden permitir despliegues en GPUs de menor memoria, aunque no se especifican requisitos exactos en la informacion disponible.
- Cabe en GPU de consumo: no disponible de forma explicita; la variante GGUF Q4_K_M es la opcion mas plausible para hardware de consumo, pero no se confirma en la informacion proporcionada.
- Opciones de despliegue: vLLM (requiere parche especifico; la receta cita vLLM 0.18.0 parcheado y vLLM 0.31.0 parcheado para BF16), Transformers con `trust_remote_code=True`, llama.cpp via GGUF. Se menciona una guia de serving con perfiles de dependencias e imagenes Docker.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Modalidades |
|---|---|---|---|---|---|
| WeMM-Video-35B-A3B | 36,18B | 3B | no disponible | Apache 2.0 | texto, imagen, audio, video |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas: solo se documenta soporte de ingles y chino; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: como modelo generativo multimodal, puede producir descripciones o transcripciones inexactas, especialmente en audio con ruido o video de baja calidad.
- Contexto: la longitud de contexto no se especifica; la receta de vLLM usa `--max-model-len 8192`, lo que sugiere un limite practico de 8192 tokens en ese despliegue.
- Dependencia de codigo remoto: requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor del modelo; conviene revisarlo y fijar la revision (`--revision`) a un commit concreto.
- Despliegue con vLLM: requiere una version parcheada especifica (0.18.0 o 0.31.0), lo que anade complejidad operativa frente a modelos con soporte nativo.
- Coste de memoria: los pesos BF16 (67,39 GiB) exigen GPUs de 80 GB o multi-GPU; el uso en produccion con hardware limitado depende de las variantes cuantizadas.
- Licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de los componentes y datasets subyacentes, no detallados en la informacion disponible.
- Fecha de publicacion: el modelo figura creado el 2026-11-17, por lo que el ecosistema de herramientas (vLLM parcheado, runtime) puede ser aun inmaduro.

## Enlaces

- Hugging Face: https://huggingface.co/tencent/WeMM-Video-35BA3B
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.26409
- Hugging Face Papers: https://huggingface.co/papers/2611.26409
- GitHub: https://github.com/Tencent/WeMM-Video
- Coleccion Hugging Face: https://huggingface.co/collections/tencent/wemm-video
- ModelScope: https://modelscope.cn/collections/WeChat-Vision/WeMM-Video
- Variante FP8 Block128: https://huggingface.co/tencent/WeMM-Video-35BA3B-FP8
- Variante AWQ W4A16: https://huggingface.co/tencent/WeMM-Video-35BA3B-AWQ
- Variante GGUF Q4_K_M: https://huggingface.co/tencent/WeMM-Video-35BA3B-GGUF
- Variante NVFP4 W4A16: https://huggingface.co/tencent/WeMM-Video-35BA3B-NVFP4
- Guia de serving: https://github.com/Tencent/WeMM-Video/blob/main/docs/serving.md
- Parche de runtime: https://github.com/Tencent/WeMM-Video/blob/main/patch/README.md
