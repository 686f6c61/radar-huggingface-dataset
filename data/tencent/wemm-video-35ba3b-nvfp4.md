# tencent/WeMM-Video-35BA3B-NVFP4

## Resumen

WeMM-Video-35B-A3B es un modelo multimodal bilingüe (chino-inglés) desarrollado por Tencent para la comprensión y el razonamiento conjunto de audio y vídeo. Acepta texto, imágenes, audio y vídeo como entradas, y genera respuestas de texto en chino o inglés. Este repositorio concreto es la variante cuantizada NVFP4 W4A16 del checkpoint BF16 `tencent/WeMM-Video-35BA3B`, publicada con el objetivo de reducir el espacio de pesos y facilitar el despliegue en GPUs con soporte para FP4.

El modelo emplea una arquitectura de mezcla de expertos (MoE) con 36.177.564.536 parámetros totales y una designación A3B que indica aproximadamente 3.000 millones de parámetros activos por token. La familia fue preentrenada con aproximadamente 1,2 billones de tokens multimodales y posteriormente sometida a un post-entrenamiento con multi-teacher OPD, MrDPO anti-repetición y aprendizaje por refuerzo especializado.

La relevancia de esta variante reside en su formato de cuantización: los pesos de las capas feed-forward de expertos enrutados y compartidos usan NVFP4 con grupo de 16, mientras que las activaciones se mantienen en BF16 y el resto de tensores (atención, normas) conservan su precisión original. El repositorio ocupa 25,9 GB y requiere un runtime específico (vLLM 0.31.0 parcheado con ModelOpt Mixed Precision y Marlin) para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal con codificadores de visión y audio separados que alimentan tokens al modelo de lenguaje |
| Parametros totales | 36.177.564.536 |
| Parametros activos | Aproximadamente 3.000 millones (designación A3B) |
| Longitud de contexto | No disponible (el ejemplo de servicio usa `--max-model-len 8192`) |
| Tipos de cuantizacion | NVFP4 W4A16 (grupo de 16 en pesos feed-forward de expertos enrutados y compartidos; activaciones en BF16; atención y normas en precisión original) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (ModelOpt `MIXED_PRECISION`) |

## Arquitectura y entrenamiento

WeMM-Video combina codificadores de visión y audio que convierten los medios en tokens, los cuales el modelo de lenguaje procesa junto al texto. Los fotogramas de vídeo llevan marcas de tiempo asociadas, lo que permite razonar sobre la secuencia temporal de los eventos. La arquitectura es de mezcla de expertos, con expertos enrutados y compartidos en las capas feed-forward, que son precisamente las que se cuantizan a NVFP4 en esta variante.

El preentrenamiento se realizó sobre aproximadamente 1,2 billones de tokens multimodales. El post-entrenamiento incluyó multi-teacher OPD, MrDPO (una variante de DPO orientada a evitar repeticiones) y aprendizaje por refuerzo con especialistas. La cuantización NVFP4 afecta solo a los pesos feed-forward de expertos; las activaciones permanecen en BF16 y los tensores de atención y normas mantienen su precisión de origen, según el manifiesto de cuantización incluido en el repositorio.

## Capacidades

- Comprensión y razonamiento conjunto de audio y vídeo: combina fotogramas con la banda sonora original para describir eventos, transcribir habla y razonar sobre lo visto y lo escuchado.
- Procesamiento de vídeo silencioso, audio independiente, imágenes y texto como entradas individuales.
- Generación de respuestas en chino e inglés.
- Modo Thinking opcional, activable mediante `chat_template_kwargs.enable_thinking=True` en el runtime; por defecto el template usa modo Instruct.
- Transcripción de habla a partir del audio del vídeo o de audio independiente.
- Razonamiento multimodal de múltiples pasos sobre secuencias audiovisuales con marcas de tiempo.
- No se ha documentado soporte explícito de tool calling ni function calling en la información disponible.

## Casos de uso

- Análisis de reuniones y videoconferencias: el modelo puede procesar el vídeo junto con su pista de audio para transcribir intervenciones, identificar hablantes por contexto visual y resumir acuerdos, aprovechando el procesamiento conjunto de fotogramas con marcas de tiempo y banda sonora.
- Moderación de contenido audiovisual: permite describir y razonar sobre lo que ocurre en un clip (acciones, objetos, diálogo) para clasificar contenido y detectar escenas problemáticas combinando señal visual y sonora.
- Accesibilidad y subtitulado enriquecido: a partir de un vídeo con audio, genera descripciones de escenas y transcripciones que pueden alimentar sistemas de subtitulado para personas con discapacidad auditiva o visual.
- Indexación y búsqueda semántica de archivos multimedia: el modelo puede generar descripciones textuales de clips de vídeo y audio que después se indexan en un motor de búsqueda, permitiendo consultas en lenguaje natural sobre una videoteca.
- Análisis de contenido en redes sociales y medios: procesamiento por lotes de vídeos cortos para extraer temas, emociones y mensajes hablados, útil en monitorización de marca o análisis de tendencias.
- Asistentes de soporte técnico con capturas y grabaciones: el usuario envía una imagen o un vídeo de pantalla junto con audio explicativo y el modelo razona sobre el problema mostrado y lo descrito verbalmente, en inglés o chino.
- Investigación en comprensión audiovisual: servir como modelo de referencia para experimentos que requieran razonamiento conjunto de audio y vídeo con pesos cuantizados y despliegue en vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Pesos del repositorio: 25,9 GB en safetensors; el model card indica 24,11 GiB de archivos de pesos, por lo que se necesita al menos esa cantidad de VRAM solo para los pesos.
- Configuración de referencia del model card: GPUs con soporte SM120 (arquitectura Blackwell), usando vLLM 0.31.0 parcheado con ModelOpt Mixed Precision y Marlin.
- El ejemplo de servicio usa `--max-num-seqs 1` y `--max-num-batched-tokens 8192`, lo que sugiere despliegues de baja concurrencia en la configuración de referencia.
- Opciones de despliegue documentadas: vLLM 0.31.0 con el parche de runtime de WeMM; se listan perfiles de dependencias e imágenes Docker en la guía de servicio del repositorio.
- No se documenta compatibilidad con llama.cpp, Ollama ni TGI para esta variante NVFP4.
- Latencia y throughput estimados: no disponibles.
- No se confirma que quepa en GPUs de consumo; el requisito SM120 y el runtime parcheado apuntan a GPUs profesionales o de centro de datos de arquitectura Blackwell.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Formato |
|---|---|---|---|---|---|
| WeMM-Video-35B-A3B NVFP4 (este) | 36,2 B totales / ~3 B activos | No disponible | Texto, imagen, audio, vídeo | Apache 2.0 | Safetensors NVFP4 W4A16 |
| WeMM-Video-35B-A3B (BF16) | 36,2 B totales / ~3 B activos | No disponible | Texto, imagen, audio, vídeo | Apache 2.0 | Safetensors BF16 |
| Otros modelos audiovisuales de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

Solo se dispone de datos del propio modelo y de su checkpoint base BF16 en la información proporcionada; no se han encontrado alternativas comparables documentadas en la búsqueda.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se documenta soporte de castellano ni de otros idiomas.
- Riesgo de alucinación inherente a los modelos generativos multimodales; no se han publicado evaluaciones de fidelidad en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada.
- La variante NVFP4 requiere un runtime específico (vLLM 0.31.0 parcheado, ModelOpt Mixed Precision, Marlin, SM120); no es cargable directamente con Transformers sin el parche correspondiente, a diferencia del checkpoint BF16.
- La cuantización NVFP4 puede degradar la calidad frente al checkpoint BF16; no se han publicado métricas comparativas en la información disponible.
- El ejemplo de servicio limita a 1 secuencia concurrente y 8192 tokens de longitud máxima de modelo, lo que restringe el despliegue en producción de alta concurrencia.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las dependencias del runtime parcheado.
- El procesamiento de vídeo está limitado por los parámetros de muestreo (`fps`, `max_frames`, `total_pixels`), lo que puede afectar a clips largos o de alta resolución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/WeMM-Video-35BA3B-NVFP4
- Modelo base BF16: https://huggingface.co/tencent/WeMM-Video-35BA3B
- Informe técnico (arXiv): https://arxiv.org/abs/2611.26409
- Paper en Hugging Face: https://huggingface.co/papers/2611.26409
- Repositorio GitHub: https://github.com/Tencent/WeMM-Video
- Colección en Hugging Face: https://huggingface.co/collections/tencent/wemm-video
- Colección en ModelScope: https://modelscope.cn/collections/WeChat-Vision/WeMM-Video
- Guía de servicio: https://github.com/Tencent/WeMM-Video/blob/main/docs/serving.md
- Instalación del parche: https://github.com/Tencent/WeMM-Video/blob/main/patch/README.md
- Manifiesto de cuantización: https://huggingface.co/tencent/WeMM-Video-35BA3B-NVFP4/blob/main/quantization_manifest.json
