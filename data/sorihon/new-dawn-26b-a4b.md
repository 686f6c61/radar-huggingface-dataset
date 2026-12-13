# Sorihon/New-Dawn-26B-A4B

## Resumen

New-Dawn-26B-A4B es un modelo de lenguaje multimodal de tipo image-text-to-text resultado de la fusión de tres modelos preentrenados mediante la técnica DARE TIES, implementada con la herramienta mergekit. Lo desarrolla el usuario Sorihon y se publica en Hugging Face bajo la arquitectura etiquetada como gemma4, con un total de 25.999.063.326 parámetros (aproximadamente 26B) y pesos en formato safetensors de precisión bfloat16. El repositorio ocupa 52,0 GB.

El modelo parte como base de Sorihon/Recovered-Fragments-26B-A4B y fusiona además 26B-Suite/Gemory-26B-A4B-SOMPOA y Sorihon/Lunar-Memories-26B-A4B. La nomenclatura "A4B" sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 4B de parámetros activos, si bien el dato exacto de parámetros activos no se explicita en la información disponible. Al tratarse de una fusión de pesos, su relevancia radica en combinar capacidades de varios modelos afinados sin reentrenamiento adicional.

La ficha se basa exclusivamente en los metadatos del repositorio y en la model card del autor, que se limita a documentar la configuración del merge. No hay información publicada sobre datos de entrenamiento, benchmarks, licencia ni idiomas soportados, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (etiqueta gemma4), presumiblemente MoE por la nomenclatura A4B; detalles no disponibles |
| Parametros totales | 25.999.063.326 (aprox. 26B) |
| Parametros activos | no disponible (la nomenclatura A4B sugiere ~4B, sin confirmación oficial) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Tamano del repositorio | 52,0 GB |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es una fusión de pesos de tres modelos preentrenados mediante el método DARE TIES, que combina la poda DARE (eliminación de deltas de bajo impacto con remuestreo) con la estrategia TIES (trim, elect sign, merge) para reducir interferencias entre tareas al integrar los deltas de cada modelo respecto a la base. La configuración YAML documentada aplica densidades de 0,4, 0,5 y 0,4 y pesos de 0,64, 0,32 y 0,4 sobre la base Recovered-Fragments-26B-A4B, sin normalización y en dtype bfloat16.

La etiqueta gemma4 y el pipeline image-text-to-text indican una arquitectura derivada de la familia Gemma con capacidad de procesar imágenes y texto, aunque la información disponible no detalla la composición del dataset original, el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO en los modelos de origen. La innovación técnica destacable es el propio procedimiento de fusión: permite agregar capacidades de varios modelos afinados en un único conjunto de pesos sin coste de reentrenamiento, a cambio de un posible compromiso en el rendimiento específico de cada tarea.

## Capacidades

- Generación de texto conversacional, según las etiquetas del repositorio (conversational).
- Procesamiento conjunto de imagen y texto (pipeline image-text-to-text), lo que habilita tareas de descripción de imágenes, respuesta visual a preguntas y conversación multimodal.
- Razonamiento y generación de código: presumible por herencia de los modelos base, aunque no confirmado en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, audio, etc.): no disponibles.

## Casos de uso

- Asistente conversacional multimodal: el modelo puede mantener diálogos multi-turno en los que el usuario adjunta imágenes junto al texto, gracias a su pipeline image-text-to-text, adecuado para interfaces de chat con soporte visual.
- Descripción y etiquetado automático de imágenes: generación de descripciones textuales de fotografías o capturas para sistemas de accesibilidad, catalogación de archivos multimedia o generación de metadatos.
- Respuesta visual a preguntas (VQA): extracción de información concreta de una imagen a partir de una pregunta en lenguaje natural, útil en herramientas de soporte técnico o análisis documental.
- Prototipado e investigación en fusiones de modelos: al ser un merge documentado con configuración YAML reproducible, sirve como caso de estudio para investigadores que evalúan el impacto de DARE TIES en modelos multimodales de ~26B.
- Generación de contenido asistida por imagen: redacción de pies de foto, resúmenes de infografías o descripciones de productos a partir de imágenes en flujos editoriales o de comercio electrónico.
- Experimentación en entornos de investigación con transformers: integración directa mediante la librería transformers para tareas de evaluación comparativa de capacidades multimodales frente a los modelos de origen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 52 GB solo para los pesos, más memoria para el contexto y las activaciones; en la práctica se recomienda un mínimo de 60-70 GB de VRAM para inferencia completa sin cuantizar.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU (por ejemplo, 2x A100 40 GB con tensor parallelism). Si la arquitectura es MoE con ~4B activos, el throughput puede ser superior al de un modelo denso de 26B, aunque la memoria requerida sigue siendo la del total de parámetros.
- GPU de consumo: no cabe en tarjetas de 24 GB (RTX 4090) en bfloat16; sería necesario cuantizar a 4 bits (aproximadamente 13-15 GB) para intentar su ejecución, aunque no se han publicado cuantizaciones oficiales.
- Opciones de despliegue: transformers es la vía documentada; vLLM, TGI o llama.cpp no están confirmados para esta arquitectura concreta y requerirían verificación previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| New-Dawn-26B-A4B | ~26B (MoE, ~4B activos presumibles) | no disponible | no disponible | Hugging Face (0 descargas) |
| Modelos de origen (Recovered-Fragments-26B-A4B, Gemory-26B-A4B-SOMPOA, Lunar-Memories-26B-A4B) | ~26B | no disponible | no disponible | Hugging Face |
| Alternativas comparables de ~26B multimodales | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Licencia no especificada: no puede confirmarse el uso comercial; es imprescindible contactar con el autor o revisar el repositorio antes de cualquier despliegue en producción.
- Modelo sin adopción: 0 descargas y 0 likes en el momento de la consulta, sin validación por parte de la comunidad.
- Al ser una fusión DARE TIES, puede heredar interferencias entre los modelos de origen y degradar capacidades específicas de cada uno; el rendimiento real no está documentado.
- Riesgo de alucinación inherente a los modelos generativos; sin benchmarks publicados no puede acotarse su fiabilidad.
- Idiomas soportados no confirmados: el comportamiento en castellano no está verificado.
- Longitud de contexto desconocida: no se puede garantizar el manejo de conversaciones o documentos largos.
- Fecha de creación futura (2026-12-12) en los metadatos: conviene verificar la integridad y procedencia del repositorio.
- Sin cuantizaciones oficiales publicadas, el despliegue en hardware de consumo requiere trabajo adicional de conversión y validación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sorihon/New-Dawn-26B-A4B
- Modelo base: https://huggingface.co/Sorihon/Recovered-Fragments-26B-A4B
- Modelo fusionado: https://huggingface.co/26B-Suite/Gemory-26B-A4B-SOMPOA
- Modelo fusionado: https://huggingface.co/Sorihon/Lunar-Memories-26B-A4B
- Paper DARE TIES: https://arxiv.org/abs/2311.03099
- Repositorio mergekit: https://github.com/cg123/mergekit
