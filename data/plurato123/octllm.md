# Plurato123/OctLLM

## Resumen

OctLLM es un modelo multimodal desarrollado por investigadores de la Universidad de Pekín (Peking University) junto a un investigador independiente, presentado en el artículo "Octrees as an Explicit 3D Language" (arXiv:2610.02388). Su propuesta central es representar la geometría 3D como una secuencia de tokens de ocupación anclados a coordenadas tridimensionales y a la profundidad del octree, lo que el autor denomina S-Octree (Sparse Octree). De este modo, un mismo modelo unifica la generación de formas 3D a partir de texto e imagen y la comprensión de escenas 3D existentes dentro de un único espacio de lenguaje.

Técnicamente, OctLLM parte del backbone congelado Qwen2.5-VL-7B-Instruct y le añade ramas entrenables específicas para la modalidad 3D. Los tokens de malla y los tokens de texto/imagen se procesan por vías separadas que interactúan mediante self-attention compartida. Los octrees generados se completan después con una U-Net 3D y se decodifican en mallas texturizadas mediante los decodificadores preentrenados de TRELLIS.

El checkpoint publicado ocupa 22,5 GB e incluye, además del modelo principal, los pesos de completado de ocupación. Es relevante porque propone una representación 3D explícita y estructurada, en lugar de depender exclusivamente de representaciones latentes implícitas, lo que facilita conectar la generación geométrica con el razonamiento en lenguaje natural. La licencia es MIT, aunque el uso productivo exige cargar componentes 3D personalizados mediante la implementación oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL-7B-Instruct congelado) con ramas 3D entrenables; representación S-Octree; U-Net 3D y decodificadores TRELLIS para mallas |
| Parametros totales | 11.090.644.992 (11,09 mil millones, segun safetensors) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

OctLLM sigue un diseño de modelo multimodal con backbone congelado. El núcleo lingüístico y visual es Qwen2.5-VL-7B-Instruct, que permanece sin entrenar, mientras que se añaden ramas entrenables para procesar tokens de malla. La representación 3D es una secuencia de tokens de ocupación del S-Octree, cada uno anclado a una coordenada 3D y a un nivel de profundidad del octree. Los tokens de malla y los tokens de texto e imagen circulan por caminos de procesamiento separados pero comparten la self-attention, lo que permite que la información geométrica y la semántica lingüística se condicionen mutuamente.

La generación no termina en la secuencia de octree: los octrees producidos se completan con una U-Net 3D y se decodifican en mallas texturizadas usando decodificadores preentrenados de TRELLIS. El repositorio incluye tanto el checkpoint de OctLLM como los pesos de completado de ocupación. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO, por lo que esos datos deben considerarse no disponibles. La innovación destacable es el uso del octree como "lenguaje 3D explícito", que unifica generación y comprensión en una sola arquitectura.

## Capacidades

- Generación de mallas 3D texturizadas a partir de texto (text-to-3D).
- Generación de mallas 3D a partir de una imagen de entrada (image-to-3D).
- Comprensión 3D: descripción y razonamiento sobre formas y escenas tridimensionales.
- Representación intermedia explícita mediante secuencias de octree disperso.
- Interacción en lenguaje natural combinada con generación y análisis 3D.
- Procesamiento de imagen y texto gracias al backbone Qwen2.5-VL.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión adicional o audio: no disponible; la modalidad extra documentada es 3D.

## Casos de uso

- Prototipado rápido de assets 3D: un artista describe un objeto en texto y OctLLM genera una malla texturizada que sirve como borrador para refinar después en Blender o Maya, gracias a la salida directa en mallas decodificadas por TRELLIS.
- Reconstrucción a partir de una sola imagen: a partir de una fotografía de producto se genera una malla 3D aproximada, útil en catálogos de comercio electrónico o en visualización inmobiliaria.
- Análisis automático de escenas 3D: el modelo puede describir en lenguaje natural la geometría de un modelo CAD o de un escaneo, lo que facilita la indexación y búsqueda semántica de bibliotecas de assets.
- Generación de contenido para videojuegos y realidad aumentada: creación de props y elementos de entorno a partir de descripciones textuales, integrables en pipelines de contenido procedimental.
- Investigación en representaciones 3D explícitas: sirve como base para experimentar con octrees como tokenización geométrica, comparando con representaciones latentes implícitas.
- Educación y divulgación: generación interactiva de modelos 3D a partir de explicaciones textuales, con la posibilidad de preguntar al modelo sobre la geometría generada.
- Automatización de pipelines de diseño industrial: conversión de bocetos o imágenes de referencia en mallas preliminares para revisión temprana, reduciendo el tiempo de modelado manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El checkpoint completo ocupa 22,5 GB en safetensors, con 11,09 mil millones de parámetros; en precisión fp16 se requiere aproximadamente 22 GB solo para los pesos, más memoria para activaciones y para la U-Net 3D y los decodificadores TRELLIS.
- GPU recomendadas: A100 de 40/80 GB o H100 para inferencia cómoda con el pipeline completo; una RTX 4090 de 24 GB puede ser insuficiente para cargar todos los componentes simultáneamente en fp16.
- En GPU de consumo (RTX 3090/4090) sería necesario cuantizar o descargar componentes por etapas, aunque no se documentan tipos de cuantización oficiales.
- Opciones de despliegue: la model card exige usar la implementación oficial del repositorio de GitHub, ya que el código de carga de transformers no cubre los componentes 3D personalizados. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OctLLM | 11,09 mil millones | no disponible | text-to-3D, image-to-3D, comprensión 3D | MIT | Hugging Face, requiere código oficial |
| Qwen2.5-VL-7B-Instruct (modelo base) | 7 mil millones aprox. | no disponible en esta ficha | visión-lenguaje 2D | no disponible en esta ficha | Hugging Face |
| TRELLIS | no disponible | no disponible | image-to-3D | no disponible en esta ficha | repositorio oficial |

La comparación con modelos puramente de generación 3D no puede completarse con datos verificados en la información proporcionada; las alternativas más cercanas son el backbone Qwen2.5-VL y los decodificadores TRELLIS, que OctLLM reutiliza.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al heredar el backbone Qwen2.5-VL, es previsible que arrastre sesgos de ese modelo en texto e imagen.
- Riesgo de alucinación en las descripciones 3D y en la interpretación de escenas, especialmente con geometrías ambiguas o poco representadas en el entrenamiento.
- La longitud de contexto no está documentada, lo que dificulta planificar entradas largas o secuencias de octree extensas.
- Los idiomas soportados no están especificados; el rendimiento multilingüe es incierto.
- La licencia MIT permite uso comercial, pero el despliegue requiere componentes 3D personalizados y la implementación oficial; no basta con cargar el checkpoint en transformers estándar.
- El pipeline completo depende de la U-Net 3D y de los decodificadores TRELLIS, lo que incrementa los requisitos de memoria y la complejidad de integración en producción.
- No se han publicado benchmarks, por lo que la calidad relativa frente a alternativas no puede evaluarse con datos objetivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Plurato123/OctLLM
- Artículo en arXiv: https://arxiv.org/abs/2610.02388
- Repositorio de código: https://github.com/octree-nn/octllm.git
- Página del proyecto: https://plurato.github.io/OctLLM-page/
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
