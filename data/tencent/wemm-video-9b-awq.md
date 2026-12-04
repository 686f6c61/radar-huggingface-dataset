# tencent/WeMM-Video-9B-AWQ

## Resumen

WeMM-Video-9B-AWQ es la variante cuantizada en AWQ W4A16 de WeMM-Video-9B, un modelo multimodal bilingüe chino-inglés desarrollado por Tencent para comprensión y razonamiento conjunto de audio y vídeo. El modelo acepta texto, imágenes, audio y vídeo como entradas y genera respuestas de texto, combinando fotogramas de vídeo con su banda sonora original para describir eventos, transcribir habla y razonar sobre lo que se ve y se oye.

La arquitectura se apoya en un modelo de lenguaje de tipo Qwen3.5 (identificado en los tags como `qwen3_5`) con 10.488.603.384 parámetros totales, al que se conectan encoders de visión y audio independientes que convierten los medios en tokens procesados junto al texto. Los fotogramas de vídeo incorporan marcas temporales. La familia se preentrenó con aproximadamente 1,2 billones de tokens multimodales y se postentrenó con multi-teacher OPD, MrDPO anti-repetición y aprendizaje por refuerzo especializado.

Esta versión AWQ reduce el peso de los ficheros a unos 12,86 GiB mediante cuantización group-128 INT4 en las capas feed-forward del modelo de lenguaje, manteniendo activaciones y pesos de atención en BF16. Es relevante para despliegues de producción que necesitan un modelo audiovisual de ~10B parámetros con licencia Apache 2.0 y soporte en vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5 como modelo de lenguaje + encoders de visión y audio) |
| Parametros totales | 10.488.603.384 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AWQ W4A16 (group-128 INT4 en capas feed-forward; activaciones y atención en BF16) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

WeMM-Video-9B utiliza encoders de visión y audio separados que transforman los medios en tokens; el modelo de lenguaje los procesa junto con el texto. Los fotogramas de vídeo llevan marcas temporales, lo que permite al modelo razonar sobre la secuencia temporal de los eventos. El modelo base se preentrenó con aproximadamente 1,2 billones de tokens multimodales y se postentrenó mediante multi-teacher OPD (destilación de múltiples profesores), MrDPO anti-repetición y aprendizaje por refuerzo con especialistas.

Esta variante AWQ aplica cuantización group-128 INT4 a los pesos feed-forward del modelo de lenguaje en formato compressed-tensors, mientras que las activaciones y los pesos de atención permanecen en BF16. El checkpoint requiere `compressed-tensors==0.13.0` y un override de los targets en memoria para seleccionar los tensores empaquetados; el cargador los descomprime a BF16, por lo que hay que presupuestar memoria para los pesos descomprimidos. La validación oficial cubrió carga completa y generación en una NVIDIA L20 con Transformers 5.2.0 y PyTorch 2.10.0+cu129, incluyendo texto, imagen, audio, fotogramas de vídeo y vídeo con banda sonora.

## Capacidades

- Comprensión conjunta de audio y vídeo: describe eventos combinando fotogramas con la banda sonora original.
- Transcripción de habla a partir del audio del vídeo o de audio independiente.
- Razonamiento sobre lo visto y lo oído (audio-visual reasoning).
- Procesamiento de vídeo silencioso, audio independiente, imágenes y texto.
- Generación de respuestas en chino e inglés.
- Modo thinking configurable (la model card emplea `enable_thinking`; las etiquetas think son opcionales en la plantilla de chat).
- Extracción de características (`feature-extraction` como pipeline secundario).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la información proporcionada.

## Casos de uso

- Descripción automática de vídeo con audio: el modelo recibe el vídeo con su pista de sonido y genera descripciones que integran lo que ocurre en pantalla con lo que se dice, útil para catalogación de archivos audiovisuales.
- Transcripción y resumen de reuniones o clases grabadas: al aceptar vídeo con banda sonora, puede transcribir el habla y resumir los puntos tratados en una sola pasada.
- Moderación de contenido audiovisual: combinando fotogramas y audio puede detectar escenas o comentarios inapropiados en plataformas de vídeo.
- Accesibilidad: generación de subtítulos descriptivos (audio description) para personas con discapacidad visual a partir del vídeo y su audio.
- Análisis de contenido en chino e inglés: su naturaleza bilingüe permite procesar material audiovisual en ambos idiomas sin modelos separados.
- Indexación semántica de vídeo: mediante `feature-extraction` se pueden generar representaciones para búsqueda y recuperación de clips por contenido visual y sonoro.
- Asistencia en producción de medios: revisión de clips para detectar problemas de audio o describir tomas para guiones y notas de edición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Peso de los ficheros AWQ: 12,86 GiB; el cargador de Transformers descomprime a BF16, por lo que hay que presupuestar memoria para los pesos descomprimidos (mayor que el tamaño del checkpoint).
- Validado oficialmente en una NVIDIA L20 con Transformers 5.2.0 y PyTorch 2.10.0+cu129.
- GPU recomendadas: L20 (validada), A100/H100 para mayor throughput; VRAM estimada para inferencia en BF16 descomprimido: no disponible con precisión, pero al tratarse de ~10,5B parámetros se requiere holgura considerable.
- ¿Cabe en GPU de consumo? No confirmado en la información disponible; el tamaño de pesos AWQ (12,86 GiB) sugiere que podría requerir GPUs de 24 GB o más, pero no hay dato oficial.
- Despliegue: Transformers (con `compressed-tensors==0.13.0` y override de targets) y vLLM 0.18.0 parcheado con la configuración compressed-tensors del checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones oficiales con otros modelos audiovisuales en la información proporcionada. Como referencia estructural, WeMM-Video-9B-AWQ se sitúa en la categoría de modelos multimodales de ~10B parámetros con entrada de vídeo y audio, pero no se pueden establecer comparaciones cuantitativas con alternativas concretas sin datos publicados.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WeMM-Video-9B-AWQ | 10,49B | no disponible | apache-2.0 | Hugging Face, ModelScope |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en descripciones de eventos sutiles o audio de baja calidad.
- La cuantización AWQ INT4 puede degradar ligeramente la calidad frente al modelo base en BF16; no se han publicado métricas de esa degradación.
- El cargador de Transformers descomprime los pesos a BF16 en memoria, lo que anula parte del ahorro de VRAM del checkpoint AWQ si se usa esa vía.
- Requiere parche específico de vLLM 0.18.0 y `compressed-tensors==0.13.0`; la integración con otras herramientas (llama.cpp, Ollama, TGI) no está documentada.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base y de los encoders de terceros que pueda incorporar.
- No hay información publicada sobre sesgos específicos del modelo.
- Longitud de contexto no documentada; planificar cargas de vídeo largas con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/tencent/WeMM-Video-9B-AWQ
- Modelo base: https://huggingface.co/tencent/WeMM-Video-9B
- Colección en Hugging Face: https://huggingface.co/collections/tencent/wemm-video
- Informe técnico (arXiv): https://arxiv.org/abs/2611.26409
- Hugging Face Paper: https://huggingface.co/papers/2611.26409
- GitHub: https://github.com/Tencent/WeMM-Video
- Guía de serving: https://github.com/Tencent/WeMM-Video/blob/main/docs/serving.md
- Parche de runtime: https://github.com/Tencent/WeMM-Video/blob/main/patch/README.md
- ModelScope: https://modelscope.cn/collections/WeChat-Vision/WeMM-Video
