# tencent/WeMM-Video-4B-NVFP4

## Resumen

WeMM-Video-4B-NVFP4 es la variante cuantizada en NVFP4 (W4A16) del modelo multimodal WeMM-Video-4B desarrollado por Tencent. Se trata de un modelo bilingüe chino-inglés orientado a la comprensión y el razonamiento conjunto de audio y vídeo: acepta texto, imágenes, audio y vídeo como entrada y genera respuestas en texto. La relevancia de este checkpoint concreto reside en su formato de cuantización de 4 bits (NVFP4 con grupo de 16), que reduce el peso de los ficheros a 7,42 GiB y permite desplegar un modelo de 5.611.749.896 parámetros totales en hardware más contenido.

La arquitectura combina codificadores de visión y audio independientes que convierten los medios en tokens, los cuales el modelo de lenguaje procesa junto al texto; los fotogramas de vídeo llevan marcas de tiempo asociadas. El modelo base fue preentrenado con aproximadamente 1,2 billones de tokens multimodales y posteriormente ajustado con técnicas de post-entrenamiento que incluyen OPD multi-profesor, MrDPO anti-repetición y aprendizaje por refuerzo especializado.

Este checkpoint está pensado para servir con una versión parcheada de vLLM 0.31.0 y el backend Marlin (configuración de referencia SM120), no para carga directa con Transformers. Es una opción a considerar cuando se necesita comprensión audiovisual bilingüe en un despliegue con restricciones de memoria, siempre que se asuma la dependencia de un runtime específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de lenguaje con codificadores de visión y audio; tag qwen3_5) |
| Parametros totales | 5.611.749.896 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la receta de servicio usa max-model-len 8192) |
| Tipos de cuantizacion | NVFP4 W4A16 (grupo de 16) en pesos feed-forward del LM; activaciones en BF16; pesos de atención y normas en precisión original |
| Idiomas soportados | inglés, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ModelOpt MIXED_PRECISION) |

## Arquitectura y entrenamiento

WeMM-Video emplea una arquitectura multimodal en la que codificadores separados de visión y audio transforman los medios en tokens que el modelo de lenguaje procesa junto con el texto. Los fotogramas de vídeo incorporan marcas de tiempo, lo que permite razonar sobre la secuencia temporal de los eventos. El modelo base se preentrenó con aproximadamente 1,2 billones de tokens multimodales y después se sometió a un post-entrenamiento con OPD multi-profesor, MrDPO anti-repetición y aprendizaje por refuerzo con especialistas.

La innovación principal de este checkpoint es la cuantización: los pesos feed-forward del modelo de lenguaje usan NVFP4 con grupo de 16 y las activaciones permanecen en BF16 (esquema W4A16). El resto de tensores, incluidos los pesos de atención y las normas, conservan su precisión de origen. El resultado son 7,42 GiB de ficheros de pesos que requieren el runtime parcheado de vLLM 0.31.0 con ModelOpt Mixed Precision y Marlin para funcionar.

## Capacidades

- Comprensión audiovisual conjunta: describe eventos combinando fotogramas de vídeo con la pista de audio original.
- Transcripción de voz dentro de vídeo y de audio independiente.
- Razonamiento sobre lo visto y lo escuchado de forma integrada.
- Entrada de vídeo silencioso, audio suelto, imágenes y texto.
- Generación de respuestas en chino e inglés.
- Modo Thinking activable mediante `chat_template_kwargs.enable_thinking` (etiquetas think).
- Procesamiento de vídeo con control de muestreo mediante `fps` y `max_frames` por petición.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Análisis de reuniones y videoconferencias: el modelo puede procesar el vídeo junto con su audio para transcribir intervenciones y resumir lo tratado, aprovechando que acepta vídeo con pista de sonido en una sola petición.
- Moderación de contenido audiovisual: combinando fotogramas y audio se pueden detectar situaciones que solo uno de los dos canales revelaría, con respuestas en inglés o chino según el mercado.
- Accesibilidad y subtitulado: transcripción de audio y descripción de lo que ocurre en pantalla para generar subtítulos enriquecidos o audiodescripciones.
- Indexación y búsqueda de archivos de vídeo: generar descripciones textuales de clips para alimentar un motor de búsqueda o un sistema de recomendación.
- Atención al cliente con soporte de imágenes: el modelo acepta imágenes y texto, de modo que puede interpretar capturas de pantalla o fotos enviadas por el usuario y responder en el idioma del cliente.
- Análisis de contenido en redes sociales: procesar clips cortos con audio para clasificar, etiquetar o resumir publicaciones de forma automatizada.
- Asistentes de investigación en medios: extraer información estructurada de material audiovisual bilingüe (entrevistas, documentales) combinando transcripción y descripción visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 7,42 GiB; con activaciones en BF16 y cachés de atención y SSM (esta última en float32 según la receta) el consumo total será superior, aunque no se especifica una cifra exacta.
- GPU recomendadas: la configuración de referencia del autor es SM120 con Marlin; no se detallan modelos concretos de GPU.
- Cabe en GPU de consumo: no confirmado en la información disponible; el tamaño de pesos lo haría viable en tarjetas con 16 GB o más, pero el runtime parcheado y la configuración de referencia condicionan el despliegue.
- Opciones de despliegue: vLLM 0.31.0 parcheado con ModelOpt Mixed Precision y Marlin (backend de atención FLASH_ATTN v2). No se menciona soporte de llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles; la receta de servicio usa `--max-num-seqs 1` y `--max-num-batched-tokens 8192`, lo que sugiere un despliegue orientado a baja concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| WeMM-Video-4B-NVFP4 | 5.611.749.896 | no disponible | Apache 2.0 | safetensors NVFP4 W4A16 | Requiere vLLM parcheado |
| WeMM-Video-4B (BF16) | no disponible | no disponible | Apache 2.0 | safetensors BF16 | Carga directa con Transformers |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Solo soporta inglés y chino; no se documenta cobertura de otros idiomas.
- El checkpoint NVFP4 no es cargable directamente con Transformers: requiere el runtime parcheado de vLLM 0.31.0 con ModelOpt Mixed Precision y Marlin, lo que limita la portabilidad del despliegue.
- La receta de servicio fija `--max-num-seqs 1`, lo que restringe la concurrencia y puede afectar al throughput en producción.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en transcripción de audio con ruido o en vídeos de baja calidad.
- La cuantización a 4 bits puede degradar la precisión respecto al checkpoint BF16 original; el autor no publica comparativas de calidad entre ambas variantes.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0, que permite uso comercial, pero conviene revisar las dependencias del runtime parcheado y de ModelOpt.
- Los límites de contexto no se documentan; la receta de servicio emplea 8192 tokens como `max-model-len`, valor que puede no reflejar el máximo del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/WeMM-Video-4B-NVFP4
- Modelo base BF16: https://huggingface.co/tencent/WeMM-Video-4B
- Informe técnico (arXiv): https://arxiv.org/abs/2611.26409
- Página del paper en Hugging Face: https://huggingface.co/papers/2611.26409
- Repositorio GitHub: https://github.com/Tencent/WeMM-Video
- Guía de servicio: https://github.com/Tencent/WeMM-Video/blob/main/docs/serving.md
- Instalación del parche de runtime: https://github.com/Tencent/WeMM-Video/blob/main/patch/README.md
- Colección en Hugging Face: https://huggingface.co/collections/tencent/wemm-video
- Colección en ModelScope: https://modelscope.cn/collections/WeChat-Vision/WeMM-Video
