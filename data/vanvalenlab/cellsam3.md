# vanvalenlab/cellsam3

## Resumen

CellSAM3 es un modelo de segmentación de imágenes de microscopía celular desarrollado por vanvalenlab (Van Valen Lab), construido sobre la arquitectura SAM3 (Segment Anything Model 3) y adaptado al dominio de biología celular. Resuelve el problema de la segmentación automática de células en imágenes de microscopía, una tarea fundamental en análisis de imagen biológica que tradicionalmente requiere anotación manual o modelos especializados por tipo celular y modalidad de imagen.

El modelo se distribuye como un repositorio de 17,8 GB en formato PyTorch a través de Hugging Face, con acceso restringido (gated) que obliga a aceptar condiciones antes de la descarga. Su licencia es una versión modificada de Apache 2.0 con restricción de uso no comercial, lo que condiciona su aplicabilidad en entornos productivos o comerciales. La información pública disponible sobre arquitectura interna, número de parámetros y datos de entrenamiento es limitada.

La relevancia actual del modelo radica en la combinación de un modelo fundacional de segmentación de propósito general (SAM3) con ajuste específico para microscopía celular, incluyendo capacidades de seguimiento celular (cell-tracking) y trazado de linaje (lineage-tracing) que van más allá de la segmentación estática por fotograma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en SAM3 (Segment Anything Model 3); detalles internos no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de imagen); no disponibles |
| Licencia | modified-apache-2.0-noncommercial |
| Formato de pesos | PyTorch (repositorio de 17,8 GB) |

## Arquitectura y entrenamiento

CellSAM3 se presenta como una adaptación de SAM3, el modelo de segmentación de propósito general de Meta, al dominio de la microscopía celular. Los tags del repositorio indican capacidades de segmentación de imagen, segmentación celular, seguimiento celular y trazado de linaje, lo que sugiere que el modelo extiende la segmentación por instancia hacia tareas temporales sobre secuencias de imágenes de microscopía. No se dispone de información pública sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens o imágenes procesadas, ni sobre si se emplearon técnicas de ajuste fino supervisado, aprendizaje por refuerzo o destilación.

La innovación técnica destacable, según la información disponible, es la combinación de segmentación con seguimiento y trazado de linaje en un único modelo, lo que permite analizar dinámica celular en vídeo de microscopía. No hay datos publicados sobre mecanismos concretos de atención, decodificación o entrenamiento en la información proporcionada.

## Capacidades

- Segmentación de imágenes de microscopía celular (pipeline `image-segmentation`).
- Segmentación de instancias celulares (tag `cell-segmentation`).
- Seguimiento de células a lo largo del tiempo (tag `cell-tracking`).
- Trazado de linaje celular (tag `lineage-tracing`).
- Segmentación de propósito general heredada de SAM3 (tag `sam3`).
- Procesamiento de imágenes biológicas y de microscopía (tags `biology`, `microscopy`).
- No se indica soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no aplica a un modelo de visión).
- No se indica soporte de visión general fuera del dominio de microscopía, ni de audio.

## Casos de uso

- Segmentación automática de células en imágenes de microscopía de fluorescencia: el modelo puede identificar y delimitar instancias celulares individuales, sustituyendo la anotación manual en flujos de análisis de imagen biológica.
- Seguimiento celular en vídeo de microscopía time-lapse: gracias a las capacidades de cell-tracking, permite reconstruir trayectorias de células individuales a lo largo de secuencias temporales, útil en estudios de migración y proliferación.
- Trazado de linaje en experimentos de desarrollo o cáncer: la capacidad de lineage-tracing permite reconstruir relaciones progenitor-descendiente en poblaciones celulares monitorizadas en el tiempo.
- Análisis de alto contenido (high-content screening): integrado en pipelines de cribado de fármacos donde se procesan miles de imágenes de microscopía y se requiere segmentación consistente y reproducible.
- Cuantificación morfológica celular: extracción de métricas de área, forma y número de células por campo a partir de las máscaras generadas, para estudios de fenotipado.
- Investigación académica en biología celular: uso en laboratorios que necesitan un modelo fundacional ajustado al dominio sin entrenar un segmentador desde cero.
- Preprocesado para modelos downstream: las máscaras de segmentación y las trayectorias generadas pueden alimentar clasificadores de estado celular o modelos de análisis de dinámica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio de pesos ocupa 17,8 GB, lo que implica requisitos de almacenamiento y de VRAM considerables para cargar el modelo completo en precisión nativa.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio (17,8 GB) se requiere al menos una GPU con esa capacidad de memoria para carga completa, o cuantización/particionado no documentados.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cabría esperar GPUs de datacenter (A100, H100) o GPUs de consumo de gama alta con suficiente VRAM, pero no se confirma.
- No se indica si cabe en GPU de consumo (RTX 4090, etc.) ni en cuáles.
- Opciones de despliegue: el repositorio es PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CellSAM3 (vanvalenlab) | Segmentación celular sobre SAM3 | No disponible | No aplica | modified-apache-2.0-noncommercial | Gated en Hugging Face |
| SAM3 (Meta) | Segmentación de propósito general | No disponible en la informacion | No aplica | No disponible en la informacion | No disponible en la informacion |
| Cellpose | Segmentación celular | No disponible en la informacion | No aplica | No disponible en la informacion | No disponible en la informacion |

No se dispone de datos comparativos de rendimiento entre CellSAM3 y alternativas en la información proporcionada.

## Limitaciones y advertencias

- Licencia modified-apache-2.0-noncommercial: restringe el uso comercial; cualquier despliegue en producto o servicio comercial requiere revisión legal y probablemente autorización.
- Acceso restringido (gated): la descarga exige aceptar condiciones en Hugging Face, lo que añade fricción a la adopción y puede limitar la reproducibilidad.
- Información técnica muy escasa: no hay datos públicos sobre parámetros, dataset de entrenamiento, métricas ni benchmarks, lo que dificulta evaluar su calidad frente a alternativas.
- Riesgo de alucinación de máscaras: como todo modelo de segmentación, puede producir segmentaciones incorrectas en imágenes fuera de distribución (modalidades de microscopía no vistas, tinciones atípicas, baja relación señal-ruido).
- Sesgos potenciales hacia los tipos celulares, modalidades y condiciones de imagen presentes en su dataset de entrenamiento, que no se documenta.
- El tamaño del repositorio (17,8 GB) y la ausencia de cuantizaciones documentadas limitan su despliegue en entornos con recursos modestos.
- No se documentan limitaciones de contexto ni de idioma porque no aplican a un modelo de visión, pero tampoco se documenta el rango de resoluciones de imagen soportadas.
- Para producción en biología, se recomienda validación con anotaciones ground truth del dominio concreto antes de confiar en las segmentaciones.

## Enlaces

- Hugging Face: https://huggingface.co/vanvalenlab/cellsam3
- Organización en Hugging Face: https://huggingface.co/vanvalenlab
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
