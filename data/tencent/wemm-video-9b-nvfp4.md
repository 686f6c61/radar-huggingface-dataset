# tencent/WeMM-Video-9B-NVFP4

## Resumen

WeMM-Video-9B-NVFP4 es la variante cuantizada en NVFP4 (W4A16) de WeMM-Video-9B, un modelo multimodal bilingüe chino-inglés desarrollado por Tencent para comprensión y razonamiento conjunto de audio y vídeo. Acepta texto, imágenes, audio y vídeo como entrada, y genera respuestas en texto. El checkpoint original pertenece a la familia WeMM-Video, construida sobre una arquitectura de tipo Qwen3.5 (según la etiqueta `qwen3_5`) en la que codificadores de visión y audio independientes transforman los medios en tokens que el modelo de lenguaje procesa junto al texto.

La relevancia de esta variante concreta reside en su compresión: los pesos de las capas feed-forward del modelo de lenguaje se cuantizan a NVFP4 con grupos de 16, mientras que las activaciones se mantienen en BF16 y el resto de tensores (atención, normalizaciones) conservan su precisión original. El repositorio ocupa 14,1 GB en total, con 13,07 GiB de ficheros de pesos, lo que facilita su despliegue en GPUs de gama alta con menos memoria que la versión BF16.

El modelo está pensado para tareas que combinan lo visual y lo sonoro: describir eventos a partir de fotogramas y su banda sonora, transcribir habla y razonar sobre lo que se ve y se oye. Incluye modo Instruct por defecto y modo Thinking opcional, y se distribuye bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (etiqueta `qwen3_5`) con codificadores de visión y audio separados |
| Parámetros totales | 10.488.603.384 (10,5 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de servicio usa `--max-model-len 8192`) |
| Tipos de cuantización | NVFP4 W4A16 (grupo 16) en pesos feed-forward del LLM; activaciones en BF16; atención y normas en precisión original |
| Idiomas soportados | inglés y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ModelOpt `MIXED_PRECISION`) |
| Tamaño del repo | 14,1 GB (13,07 GiB de pesos) |
| Pipeline | video-text-to-text |
| Descargas / likes | 265 / 3 |

## Arquitectura y entrenamiento

WeMM-Video sigue un esquema de modelo multimodal con codificadores dedicados: un codificador de visión y otro de audio convierten los medios en tokens que el modelo de lenguaje procesa junto con el texto. Los fotogramas de vídeo llevan marcas temporales, lo que permite al modelo razonar sobre la secuencia temporal de los eventos. La familia se preentrenó con aproximadamente 1,2 billones de tokens multimodales y después se sometió a un post-entrenamiento con múltiples profesores (OPD), un ajuste anti-repetición denominado MrDPO y aprendizaje por refuerzo especializado.

En esta variante concreta, la innovación técnica principal es la cuantización NVFP4 W4A16 aplicada a los pesos feed-forward del modelo de lenguaje, con grupos de 16 y activaciones en BF16. El resto de tensores, incluidos los de atención y las normalizaciones, mantienen la precisión de origen. El checkpoint usa el formato `MIXED_PRECISION` de ModelOpt y requiere un runtime parcheado: vLLM 0.31.0 con ModelOpt Mixed Precision y backend Marlin (configuración de referencia SM120). No es cargable directamente con Transformers sin ese parche; el checkpoint BF16 correspondiente sí dispone de ejemplo de carga directa.

## Capacidades

- Comprensión conjunta de audio y vídeo: describir eventos combinando fotogramas y banda sonora original.
- Transcripción de habla a partir del audio del vídeo o de audio independiente.
- Razonamiento sobre lo visto y lo oído de forma integrada.
- Entrada de vídeo silencioso (solo fotogramas) y de vídeo con pista de audio.
- Entrada de imágenes y de audio independiente.
- Entrada de texto puro y generación de respuestas en chino o inglés.
- Modo Thinking opcional (activado mediante `enable_thinking=True` en las opciones de plantilla de chat), además del modo Instruct por defecto.
- Control de muestreo de vídeo mediante `fps` y `max_frames` en la petición.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Análisis de reuniones y videoconferencias: el modelo puede procesar el vídeo junto con su audio para transcribir intervenciones y resumir lo tratado, aprovechando su capacidad de transcripción y de razonamiento audiovisual conjunto.
- Moderación de contenido audiovisual: analizar fotogramas y sonido de clips para detectar eventos descritos verbalmente o visualmente, combinando ambas modalidades en una sola pasada.
- Indexación y búsqueda de archivos de vídeo: generar descripciones textuales de clips con marcas temporales que permitan construir índices semánticos sobre los que buscar.
- Accesibilidad: transcribir el habla de vídeos y describir lo que ocurre en pantalla para generar subtítulos y audiodescripciones.
- Análisis de contenido multimedia para medios y editoriales: extraer resúmenes de material audiovisual en inglés o chino para flujos de publicación.
- Asistentes de atención al cliente sobre material grabado: responder preguntas sobre vídeos o audios aportados por el usuario (por ejemplo, incidencias grabadas con el móvil) combinando lo visual y lo sonoro.
- Procesamiento de audio independiente: transcripción y análisis de notas de voz o grabaciones sin componente visual.
- Despliegue en infraestructura con memoria limitada: al ocupar 13,07 GiB de pesos, la variante NVFP4 permite servir el modelo en GPUs de gama alta con menos VRAM que la versión BF16, siempre con el runtime parcheado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 13,07 GiB; hay que sumar la memoria del runtime, las cachés de KV y los buffers del procesador multimodal. El ejemplo de servicio limita a `--max-model-len 8192`, `--max-num-seqs 1` y desactiva la caché de prefijos y la caché del procesador multimodal (`--mm-processor-cache-gb 0`), lo que sugiere un perfil de memoria ajustado.
- GPU recomendadas: la configuración de referencia del autor es SM120 (arquitectura Blackwell) con backend Marlin; no se detallan otros modelos de GPU en la información disponible.
- ¿Cabe en GPU de consumo? No disponible en la información proporcionada; el requisito de SM120 y del runtime parcheado condiciona el despliegue.
- Opciones de despliegue: vLLM 0.31.0 parcheado con ModelOpt Mixed Precision y Marlin. No se mencionan llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles. La configuración de ejemplo usa `--max-num-seqs 1`, lo que apunta a un despliegue de baja concurrencia.
- Dependencias: es necesario instalar el parche de runtime de WeMM y elegir uno de los perfiles de dependencias o imágenes Docker descritos en la guía de servicio del proyecto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| WeMM-Video-9B-NVFP4 | 10,5 mil millones | no disponible | en, zh | Apache 2.0 | safetensors NVFP4 | Variante cuantizada W4A16, requiere vLLM parcheado |
| WeMM-Video-9B (BF16) | no disponible | no disponible | en, zh | Apache 2.0 | safetensors BF16 | Checkpoint base, carga directa con Transformers |
| Otras alternativas multimodales audio-vídeo | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Solo admite inglés y chino; no se declara soporte de otros idiomas.
- No se han publicado resultados de benchmarks, por lo que no es posible evaluar su rendimiento frente a alternativas con datos objetivos.
- La cuantización NVFP4 puede degradar la calidad respecto al checkpoint BF16; el autor no documenta en la información disponible una comparación de precisión entre ambas variantes.
- El checkpoint requiere un runtime específico (vLLM 0.31.0 parcheado con ModelOpt Mixed Precision y Marlin) y no es cargable directamente con Transformers, lo que añade complejidad operativa y dependencia de una configuración concreta de hardware (SM120).
- La configuración de servicio de referencia usa `--max-num-seqs 1` y desactiva caché de prefijos, lo que limita la concurrencia y el throughput en producción.
- La longitud de contexto no está especificada; el ejemplo de servicio fija 8192 tokens, por lo que no debe asumirse una ventana mayor.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; como en todo modelo generativo, deben validarse las salidas en aplicaciones críticas.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las dependencias del runtime parcheado y los términos del proyecto en GitHub.
- El número de descargas (265) y de likes (3) es bajo, lo que indica una adopción todavía limitada y menos validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/WeMM-Video-9B-NVFP4
- Checkpoint base BF16: https://huggingface.co/tencent/WeMM-Video-9B
- Colección WeMM-Video en Hugging Face: https://huggingface.co/collections/tencent/wemm-video
- Informe técnico (arXiv): https://arxiv.org/abs/2611.26409
- Página del paper en Hugging Face: https://huggingface.co/papers/2611.26409
- Repositorio GitHub: https://github.com/Tencent/WeMM-Video
- Guía de servicio: https://github.com/Tencent/WeMM-Video/blob/main/docs/serving.md
- Instalación del parche de runtime: https://github.com/Tencent/WeMM-Video/blob/main/patch/README.md
- Colección en ModelScope: https://modelscope.cn/collections/WeChat-Vision/WeMM-Video
