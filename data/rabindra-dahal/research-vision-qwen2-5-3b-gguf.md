# rabindra-dahal/research-vision-qwen2.5-3b-gguf

## Resumen

`research-vision-qwen2.5-3b-gguf` es un modelo vision-lenguaje cuantizado en formato GGUF (Q4_K_M) y ajustado con Unsloth por Rabindra Dahal a partir de Qwen2.5-VL-3B-Instruct. Su propósito es ejecutar de forma 100 % offline en LM Studio sobre portátiles de recursos limitados (CPU y 16 GB de RAM) una revisión bibliográfica académica en dos fases: una compuerta de relevancia textual que decide si un manuscrito responde a la pregunta de investigación del usuario mediante salida JSON estricta, y una síntesis multimodal que analiza gráficos y tablas científicas extraídos para producir hallazgos relevantes y direcciones de investigación concretas.

El modelo tiene 3.085.938.688 parámetros (3B) y se distribuye en dos ficheros: el modelo de lenguaje cuantizado (~2,0 GB) y el proyector multimodal en F16 (~600 MB). El repositorio ocupa 3,3 GB. Es relevante porque demuestra que un VLM de 3B puede cubrir tareas de VQA científica y análisis de gráficos en hardware consumer sin GPU, algo poco habitual en pipelines de revisión de literatura.

La ficha se basa exclusivamente en la información publicada en la model card y en los metadatos del Hub; los datos no disponibles se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen2.5-VL-3B-Instruct (transformer multimodal con proyector de visión) |
| Parametros totales | 3.085.938.688 (~3B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8192 tokens (configuración recomendada en LM Studio y Ollama) |
| Tipos de cuantizacion | Q4_K_M (modelo de lenguaje) y F16 (proyector multimodal mmproj) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos ficheros: modelo Q4_K_M y mmproj F16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-VL-3B-Instruct: un transformer de lenguaje de 3B parámetros acoplado a un codificador de visión y a un proyector multimodal que traduce las representaciones visuales al espacio del modelo de lenguaje. Durante el ajuste fino en fp16 sobre una GPU NVIDIA T4, las capas del Vision Transformer de Qwen2.5-VL se mantuvieron congeladas (`finetune_vision_layers=False`) por estabilidad numérica, de modo que el modelo conserva las capacidades visuales preentrenadas y solo adapta el comportamiento lingüístico y de razonamiento sobre gráficos.

El ajuste fino se realizó con Unsloth sobre una mezcla de 3.662 muestras que combina SciVQA (QA sobre figuras científicas, incluyendo ejemplos de rechazo cuando la pregunta no es respondible), SPIQA (razonamiento sobre figuras y tablas de artículos), QASPER (filtrado de relevancia a nivel de artículo, solo texto) y pares destilados de "asesor de investigación" con salidas estructuradas de hallazgos, interpretación de gráficos y direcciones de investigación. La destilación sintética se generó con Google Gemini (gemini-3.5-flash-lite) y el entrenamiento se ejecutó en Kaggle y Google Colaboratory. No se indica el número total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento sobre contenido científico.
- Comprensión de imágenes: lectura de gráficos, diagramas, tablas y figuras científicas (pipeline image-text-to-text).
- Respuesta a preguntas visuales científicas (scientific VQA), incluyendo la capacidad de rechazar preguntas no respondibles con las figuras proporcionadas.
- Salida estructurada en JSON estricto para compuertas de relevancia textual.
- Síntesis estructurada de hallazgos relevantes, análisis de gráficos y direcciones de investigación concretas.
- Procesamiento multimodal en dos etapas: filtrado de texto y análisis de figuras/tablas.
- Integración con LM Studio (soporte de visión mediante el fichero mmproj) y con Ollama mediante Modelfile con ADAPTER.
- Servidor local compatible con la API de OpenAI (`/v1/chat/completions`) para pipelines automatizados de PDF.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Revisión sistemática de literatura en dos fases: la primera fase usa el modelo como compuerta de relevancia que evalúa, con salida JSON estricta, si un manuscrito aborda la pregunta de investigación; la segunda fase analiza las figuras y tablas extraídas del PDF para sintetizar hallazgos. Es adecuado porque el modelo está ajustado específicamente sobre QASPER, SciVQA y SPIQA para estas dos tareas.
- Análisis de gráficos y tablas de artículos científicos: el proyector mmproj en F16 permite adjuntar recortes de figuras y obtener interpretaciones estructuradas de ejes, tendencias y valores, útil para triaje rápido de papers.
- Extracción de direcciones de investigación: a partir de los hallazgos y gráficos de un artículo, el modelo genera sugerencias de próximos pasos experimentales; se usa como herramienta de brainstorming en lugar de como garantía experimental.
- Pipelines automatizados de PDF con el servidor local de LM Studio: exponiendo `http://localhost:1234/v1/chat/completions` se pueden procesar lotes de PDFs de forma offline, con un límite práctico de ~18.000 caracteres de prosa y hasta 4 figuras/tablas recortadas por artículo.
- Uso educativo y formación en lectura crítica de artículos: estudiantes pueden cargar figuras y preguntar por su contenido en un portátil sin GPU, gracias a los ~4,0–4,5 GB de RAM en CPU con contexto de 8192 tokens.
- Despliegue en entornos con requisitos de privacidad o sin conexión: al ejecutarse 100 % offline en LM Studio u Ollama, es apto para instituciones que no pueden enviar manuscritos a servicios en la nube.
- Prototipado de asistentes de investigación especializados: el formato GGUF y la compatibilidad con Ollama permiten integrarlo en flujos locales de automatización documental sin infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~4,0–4,5 GB de RAM en CPU con contexto de 8192 tokens y cuantización Q4_K_M; el fichero del modelo de lenguaje ocupa ~2,0 GB y el proyector mmproj ~600 MB.
- GPU recomendadas: no se especifican en la model card; el ajuste fino se realizó en una NVIDIA T4, pero la inferencia está pensada para CPU.
- Cabe en GPU consumer: sí, por tamaño (3B en Q4_K_M), aunque la model card no detalla GPUs concretas ni requisitos de VRAM en GPU.
- Opciones de despliegue: LM Studio (con adjuntado automático del mmproj y soporte de visión), Ollama (Modelfile con ADAPTER y `num_ctx 8192`), llama.cpp (formato GGUF) y servidor local compatible con la API de OpenAI.
- Latencia y throughput: no disponibles; la model card solo indica que el objetivo es velocidad en CPU con ~4,0–4,5 GB de RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| research-vision-qwen2.5-3b-gguf | 3B | 8192 | GGUF (Q4_K_M + mmproj F16) | Apache-2.0 | Ajustado para revisión de literatura y VQA científica offline |
| Qwen2.5-VL-3B-Instruct (base) | 3B | No disponible en esta ficha | Safetensors / GGUF (según distribución) | Apache-2.0 | Modelo base generalista de visión-lenguaje; sin ajuste específico para literatura científica |
| Modelos VLM de 3B de otros autores | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

La comparación cuantitativa de rendimiento con alternativas no está disponible porque no se publicaron benchmarks.

## Limitaciones y advertencias

- La cuantización Q4_K_M introduce pérdida de precisión que puede afectar a la lectura de tablas numéricas densas de varias columnas o de etiquetas de ejes muy pequeñas.
- El pipeline asociado limita la prosa del artículo a ~18.000 caracteres y procesa como máximo 4 figuras/tablas recortadas por paper; manuscritos o apéndices más largos no se evalúan en una sola pasada.
- El codificador de visión permaneció congelado durante el ajuste fino, por lo que símbolos visuales específicos de dominio fuera de gráficos científicos estándar dependen de las capacidades visuales preentrenadas.
- Las recomendaciones de dirección de investigación son patrones sintetizados a partir de datasets de QA científica y deben tratarse como ideas de brainstorming, no como garantías experimentales.
- Riesgo de alucinación: la propia model card advierte de que el modelo puede inventar valores, malinterpretar gráficos complejos o clasificar erróneamente papers límite; hay que verificar números, afirmaciones estadísticas y conclusiones contra el PDF original antes de citarlos.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; la model card está en inglés y los datasets de entrenamiento son en inglés.
- Licencia Apache-2.0: permite uso comercial con atribución y sin restricciones copyleft, pero el autor declara que el modelo está destinado estrictamente a triaje de literatura académica, uso educativo y asistencia a la investigación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de calidad ni de estabilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/rabindra-dahal/research-vision-qwen2.5-3b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- GitHub del autor: https://github.com/rabindra-dahal
- Perfil de Hugging Face del autor: https://huggingface.co/rabindra-dahal
- LinkedIn del autor: https://linkedin.com/in/rabindra-dahal
- Datasets citados: katebor/SciVQA, google/spiqa, allenai/qasper (disponibles en Hugging Face)
- Herramientas citadas: Unsloth, llama.cpp, LM Studio, Ollama
