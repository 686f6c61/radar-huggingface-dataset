# tencent/WeMM-Video-2B-NVFP4

## Resumen

WeMM-Video-2B-NVFP4 es la variante cuantizada en NVFP4 (W4A16) del modelo multimodal WeMM-Video-2B desarrollado por Tencent. Se trata de un modelo bilingüe chino-inglés disenado para comprensión y razonamiento conjunto de audio y vídeo: acepta texto, imágenes, audio y vídeo como entrada y genera respuestas en texto. El checkpoint base se construye sobre la arquitectura qwen3_5 (según los tags del repositorio) e incorpora codificadores separados de visión y audio que convierten los medios en tokens que el modelo de lenguaje procesa junto al texto.

La relevancia de esta variante concreta reside en su cuantización: los pesos de las capas feed-forward del modelo de lenguaje usan NVFP4 con grupos de 16, mientras que las activaciones se mantienen en BF16 y el resto de tensores (atención, normas) conservan su precisión original. Esto reduce el peso de los ficheros a 4,90 GiB para un modelo de 3.283.624.264 parámetros totales, lo que facilita su despliegue en hardware con memoria limitada.

El modelo forma parte de la familia WeMM-Video de Tencent, preentrenada con aproximadamente 1,2 billones de tokens multimodales y ajustada posteriormente con técnicas de multi-teacher OPD, anti-repetición MrDPO y aprendizaje por refuerzo especializado. Está publicado bajo licencia Apache 2.0 y su uso en producción requiere un runtime parcheado (vLLM 0.31.0 con ModelOpt Mixed Precision y Marlin).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer multimodal con codificadores de visión y audio separados) |
| Parametros totales | 3.283.624.264 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de servicio usa `--max-model-len 8192`) |
| Tipos de cuantizacion | NVFP4 W4A16 (grupo 16 en pesos feed-forward; activaciones BF16) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (ModelOpt MIXED_PRECISION) |

## Arquitectura y entrenamiento

WeMM-Video emplea una arquitectura multimodal en la que codificadores de visión y audio independientes transforman los medios en tokens que el modelo de lenguaje procesa junto con el texto. Los fotogramas de vídeo llevan marcas de tiempo asociadas, lo que permite al modelo razonar sobre la secuencia temporal de los eventos. El checkpoint está etiquetado con la arquitectura qwen3_5 y usa `custom_code`, por lo que requiere `trust-remote-code` en el runtime.

El preentrenamiento se realizó sobre aproximadamente 1,2 billones de tokens multimodales. La fase de post-entrenamiento combinó multi-teacher OPD (destilación desde múltiples profesores), MrDPO orientado a evitar repeticiones y aprendizaje por refuerzo con especialistas. La cuantización NVFP4 se aplica únicamente a los pesos de las capas feed-forward del modelo de lenguaje con grupos de 16, manteniendo las activaciones en BF16 y el resto de tensores (atención y normas) en su precisión de origen; el manifiesto de cuantización del repositorio documenta el alcance por tensor y las comprobaciones de exportación.

## Capacidades

- Comprensión conjunta de audio y vídeo: describe eventos combinando fotogramas y banda sonora original.
- Transcripción de voz presente en el audio del vídeo.
- Razonamiento sobre lo que se ve y se oye de forma simultánea.
- Procesamiento de vídeo sin audio (silent video).
- Procesamiento de audio independiente.
- Comprensión de imágenes.
- Generación de texto y razonamiento en modo Instruct y modo Thinking (activable mediante `chat_template_kwargs.enable_thinking`).
- Respuestas en chino e inglés.
- Entrada de hasta 4 imágenes, 2 vídeos y 2 audios por prompt según la configuración de servicio de referencia.
- Control de muestreo de vídeo mediante `fps` y `max_frames` dentro de `video_url`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Análisis de reuniones y videoconferencias: el modelo puede procesar el vídeo junto con la pista de audio para transcribir intervenciones y describir eventos visuales (compartición de pantalla, gestos), aprovechando su capacidad de combinar fotogramas con marca de tiempo y banda sonora.
- Moderación de contenido audiovisual: permite detectar y describir de forma conjunta lo que aparece en pantalla y lo que se dice, útil para pipelines de revisión automática de vídeo subido por usuarios.
- Accesibilidad y subtitulado enriquecido: generación de descripciones de audio para vídeo sin audio o con audio, transcribiendo el habla y describiendo la escena visual para audiencias con discapacidad.
- Indexación y búsqueda semántica de archivos multimedia: al generar descripciones textuales de vídeo y audio, el modelo alimenta bases de datos de búsqueda sobre catálogos de vídeo en chino e inglés.
- Asistencia en análisis de contenido deportivo o de vigilancia: descripción de secuencias de vídeo con razonamiento temporal sobre los fotogramas muestreados y el audio ambiente.
- Procesamiento de audio independiente: transcripción y análisis de grabaciones de voz o llamadas sin necesidad de vídeo, útil en pipelines de atención al cliente o análisis de llamadas.
- Despliegue en entornos con GPU de memoria limitada: gracias a la cuantización NVFP4 (4,90 GiB de pesos), puede servirse en configuraciones de una sola GPU que no admitirían el checkpoint BF16 equivalente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 4,90 GiB; el consumo total dependerá de las activaciones en BF16, la caché KV y el procesamiento multimodal. No se dispone de una cifra oficial de VRAM total.
- GPU recomendadas: la configuración de referencia del autor es SM120 (arquitectura Blackwell) con vLLM 0.31.0 parcheado, ModelOpt Mixed Precision y Marlin.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; la referencia a SM120 sugiere GPUs de la generación Blackwell (por ejemplo, RTX 50xx), pero no se detalla.
- Opciones de despliegue: vLLM 0.31.0 parcheado con el runtime WeMM (perfil SM120 y Marlin). No se menciona soporte de llama.cpp, Ollama ni TGI.
- El ejemplo de servicio limita a `--max-num-seqs 1` y `--max-num-batched-tokens 8192`, lo que indica un throughput moderado en la configuración de referencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| WeMM-Video-2B-NVFP4 | 3.283.624.264 | no disponible | apache-2.0 | safetensors NVFP4 | Cuantizado W4A16, requiere vLLM parcheado |
| WeMM-Video-2B (BF16) | no disponible | no disponible | apache-2.0 | safetensors | Checkpoint base, carga directa en Transformers |
| Otros modelos multimodales audio-vídeo | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Solo soporta inglés y chino; no se garantiza un rendimiento adecuado en otros idiomas.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en descripciones de eventos visuales o transcripciones ambiguas.
- El checkpoint NVFP4 requiere un runtime específico (vLLM 0.31.0 parcheado con ModelOpt Mixed Precision y Marlin); no es cargable directamente con Transformers estándar, a diferencia del checkpoint BF16.
- La cuantización NVFP4 puede introducir una degradación de calidad frente al modelo base BF16; no se han publicado métricas que cuantifiquen esa pérdida.
- El ejemplo de servicio de referencia limita la concurrencia a una secuencia (`--max-num-seqs 1`) y desactiva la caché de prefijos, lo que restringe el throughput en producción.
- La configuración de referencia apunta a SM120; el rendimiento en otras arquitecturas de GPU no está documentado.
- Aunque la licencia es Apache 2.0, conviene revisar las dependencias del runtime parcheado y las licencias de los componentes de vLLM y ModelOpt antes de un despliegue comercial.
- No hay información publicada sobre sesgos específicos del modelo.

## Enlaces

- [Hugging Face: tencent/WeMM-Video-2B-NVFP4](https://huggingface.co/tencent/WeMM-Video-2B-NVFP4)
- [Checkpoint base BF16: tencent/WeMM-Video-2B](https://huggingface.co/tencent/WeMM-Video-2B)
- [Colección WeMM-Video en Hugging Face](https://huggingface.co/collections/tencent/wemm-video)
- [Informe técnico (arXiv 2611.26409)](https://arxiv.org/abs/2611.26409)
- [Paper en Hugging Face](https://huggingface.co/papers/2611.26409)
- [Repositorio GitHub: Tencent/WeMM-Video](https://github.com/Tencent/WeMM-Video)
- [Guía de servicio](https://github.com/Tencent/WeMM-Video/blob/main/docs/serving.md)
- [Instalación y parche del runtime](https://github.com/Tencent/WeMM-Video/blob/main/patch/README.md)
- [Colección en ModelScope](https://modelscope.cn/collections/WeChat-Vision/WeMM-Video)
