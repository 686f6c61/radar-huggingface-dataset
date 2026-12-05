# tencent/WeMM-Decision-4B

## Resumen

WeMM-Decision-4B es un modelo multimodal de la familia WeMM publicado por Tencent en Hugging Face bajo licencia Apache 2.0. Con 4.539.265.536 parámetros totales (aproximadamente 4,5 mil millones), se distribuye en formato safetensors y está pensado para tareas de extracción de características y de conversión imagen-texto a texto (image-text-to-text), según declara su pipeline en el hub. La arquitectura se etiqueta como `qwen3_5`, lo que sugiere una base derivada de la familia Qwen 3.5 adaptada con componentes multimodales y código personalizado (`custom_code`), aunque la model card no detalla la composición exacta.

El modelo resuelve el problema de procesar de forma conjunta entradas visuales y textuales para producir respuestas o representaciones, y su nombre ("Decision") apunta a un uso orientado a toma de decisiones o razonamiento multimodal. Es relevante porque combina un tamaño moderado (4,5 B) con soporte multimodal y una licencia permisiva, lo que facilita su despliegue en infraestructura de gama media.

La información pública disponible es muy limitada: el repositorio está restringido (gated), no acumula descargas ni likes y la búsqueda web no aporta documentación técnica específica del modelo. Por tanto, varios apartados de esta ficha se marcan como "no disponible" conforme a la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5` (transformer multimodal con `custom_code`; detalles internos no disponibles) |
| Parametros totales | 4.539.265.536 (~4,5 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 9,1 GB) |

## Arquitectura y entrenamiento

La etiqueta de arquitectura `qwen3_5` y la presencia de `custom_code` indican que el modelo parte de una base de la familia Qwen 3.5 e incorpora módulos personalizados, presumiblemente para el tratamiento de entradas de imagen junto con texto. El pipeline declarado (`image-text-to-text`) y la tarea secundaria (`feature-extraction`) confirman que el modelo acepta pares imagen-texto y puede devolver tanto texto generado como representaciones vectoriales. No obstante, la información proporcionada no especifica el número de capas, la dimensión oculta, el mecanismo de atención ni el codificador visual empleado.

Tampoco se dispone de datos sobre el volumen de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron etapas de ajuste supervisado, RLHF o DPO. Cualquier afirmación sobre estos puntos sería especulativa y, por tanto, se omite. La única innovación técnica constatable es la combinación de extracción de características y generación multimodal en un mismo checkpoint de 4,5 B.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text), según el pipeline declarado.
- Extracción de características (feature-extraction), útil para embeddings multimodales.
- Conversación multi-turno (tag `conversational`).
- Procesamiento conjunto de imagen y texto como entrada.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita su despliegue mediante la infraestructura de Hugging Face.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Búsqueda visual y recuperación multimodal: usar la tarea de extracción de características para generar embeddings de imágenes y texto y alimentar un índice vectorial, aprovechando que el modelo expone representaciones además de generación.
- Asistencia en atención al cliente con capturas de pantalla: el modelo puede recibir una imagen (por ejemplo, un error en pantalla) junto con la consulta del usuario y devolver una explicación textual, gracias a su pipeline image-text-to-text.
- Moderación de contenido visual: clasificar o describir imágenes enviadas por usuarios y derivar la decisión a un flujo automático, apoyándose en el nombre "Decision" y en la capacidad conversacional.
- Accesibilidad: generar descripciones textuales de imágenes para lectores de pantalla o resúmenes de documentos escaneados en un pipeline de conversión imagen-texto a texto.
- Automatización de documentación técnica: procesar diagramas o capturas y producir texto explicativo que se integre en wikis o manuales, con un modelo de 4,5 B desplegable en una sola GPU de gama media.
- Prototipado de asistentes multimodales: al ser Apache 2.0 y compatible con endpoints, sirve para validar productos que requieran entrada de imagen y salida de texto antes de escalar a modelos mayores.
- Extracción de características para clustering de imágenes: usar las representaciones del modelo para agrupar catálogos visuales sin necesidad de un codificador dedicado adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4,539 mil millones de parámetros, en precisión FP16 se requieren aproximadamente 9,1 GB solo para los pesos (coincide con el tamaño del repo); en BF16, similar. En cuantización de 8 bits, en torno a 4,5-5 GB, y en 4 bits, unos 2,5-3 GB, más el overhead de activaciones y del codificador visual (no cuantificado en la información disponible).
- GPU recomendadas: para FP16, una GPU con 16-24 GB (RTX 4090, A10G, L4 con margen limitado); para cuantización 8/4 bits, GPU consumer de 8-12 GB (RTX 3060 12 GB, RTX 4070).
- Cabe en GPU consumer: sí, en configuraciones cuantizadas; en FP16 requiere al menos 12-16 GB efectivos.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles de Hugging Face; vLLM, llama.cpp, Ollama y TGI no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente sobre modelos comparables de la misma familia o categoría en la documentación proporcionada. Se indica "no disponible".

## Limitaciones y advertencias

- El repositorio está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede retrasar la integración en producción.
- La información técnica pública es mínima: no hay model card detallada, ni datos de entrenamiento, ni benchmarks, lo que dificulta evaluar su fiabilidad antes de desplegarlo.
- Riesgo de alucinación: inherente a los modelos generativos; no hay evaluación publicada que lo cuantifique.
- Sesgos conocidos: no disponible; al no documentarse la composición del dataset, no puede evaluarse el sesgo.
- Limitaciones de contexto e idioma: no disponible; se desconoce la ventana de contexto y los idiomas soportados.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene revisar las condiciones adicionales del acceso gated y las obligaciones de atribución.
- El uso de `custom_code` implica que la carga requiere `trust_remote_code=True`, con el consiguiente riesgo de ejecutar código no auditado.
- El tamaño del repo (9,1 GB) y la falta de variantes cuantizadas oficiales obligan a cuantizar manualmente para despliegues en GPU de gama baja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/WeMM-Decision-4B
- Sitio corporativo de Tencent: https://www.tencent.com/
- Página "Who we are" de Tencent: https://www.tencent.com/who-we-are/
- Wikipedia (EN) sobre Tencent: https://en.wikipedia.org/wiki/Tencent
- Wikipedia (FR) sobre Tencent: https://fr.wikipedia.org/wiki/Tencent
- Artículo de LeBigData sobre Tencent: https://www.lebigdata.fr/tencent-tout-savoir
