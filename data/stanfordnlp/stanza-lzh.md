# stanfordnlp/stanza-lzh

## Resumen

Stanza-lzh es el paquete de modelos lingüísticos de Stanza para chino clásico (código ISO 639-3 `lzh`), desarrollado por el Stanford NLP Group. Stanza es una colección de herramientas de análisis lingüístico que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades, y este repositorio contiene los pesos entrenados específicamente para el chino clásico. El modelo se publica bajo licencia Apache 2.0 y se distribuye a través de la librería Stanza, con pipeline declarado como `token-classification`.

El modelo resuelve el problema del procesamiento automático de textos en chino clásico, una lengua histórica sin separadores explícitos de palabras y con una sintaxis y un léxico muy distintos del chino moderno. Esto lo hace relevante para proyectos de humanidades digitales, filología, análisis de corpus históricos y digitalización de textos clásicos, donde las herramientas entrenadas en chino moderno rinden de forma deficiente.

El repositorio ocupa 3,0 GB e incluye los distintos componentes del pipeline de Stanza (segmentación de frases y palabras, etiquetado POS, análisis de dependencias y NER, según la configuración estándar de Stanza). La información disponible no detalla la arquitectura interna ni el número de parámetros de cada componente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline de Stanza basado en redes neuronales; componentes concretos no detallados) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino clásico (`lzh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (distribuido mediante la librería `stanza`) |

## Arquitectura y entrenamiento

No se proporciona en la información disponible detalle sobre la arquitectura interna de los componentes (tipo de red, capas, dimensiones de embeddings) ni sobre el volumen o la composición del corpus de entrenamiento. Stanza emplea habitualmente modelos neuronales para tokenización, etiquetado morfosintáctico, análisis de dependencias y reconocimiento de entidades, pero la model card de este repositorio no desglosa estos extremos para el caso del chino clásico.

Tampoco se documentan en la información disponible procesos de ajuste como RLHF o DPO, ni innovaciones técnicas específicas. La model card indica únicamente que el repositorio y la tarjeta se generaron automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`, con fecha de última actualización del 6 de diciembre de 2026.

## Capacidades

- Análisis lingüístico de texto en chino clásico dentro del pipeline de Stanza.
- Segmentación de frases y de palabras (tokenización), relevante en una lengua sin separadores explícitos.
- Etiquetado de partes de la oración (POS) y rasgos morfológicos, según los componentes incluidos en el paquete.
- Análisis de dependencias sintácticas, según la configuración estándar de Stanza.
- Reconocimiento de entidades nombradas (NER), si el paquete incluye ese componente para `lzh`.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido.
- Capacidades multilingües: limitadas al chino clásico; no se declaran otros idiomas.

## Casos de uso

- Filología y humanidades digitales: procesar corpus de textos clásicos chinos para obtener segmentación, POS y dependencias que faciliten el estudio lingüístico y la anotación asistida.
- Digitalización de textos históricos: aplicar el pipeline sobre transcripciones OCR de obras clásicas para estructurar el texto en frases y palabras y habilitar búsquedas léxicas.
- Construcción de corpus anotados: generar anotaciones automáticas de POS y dependencias como punto de partida para revisión manual en proyectos de investigación.
- Análisis de entidades en textos históricos: extraer nombres de personas, lugares y obras citadas en corpus clásicos para construir índices onomásticos.
- Enseñanza del chino clásico: proporcionar análisis gramatical automático que apoye materiales didácticos o herramientas de lectura asistida.
- Investigación comparativa diacrónica: contrastar estructuras sintácticas entre chino clásico y chino moderno usando pipelines de Stanza para ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (3,0 GB) incluye todos los componentes y no equivale a la memoria necesaria en ejecución.
- GPU recomendadas: no disponible en la información proporcionada; Stanza puede ejecutarse tanto en CPU como en GPU.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: la vía documentada es la librería `stanza` (Python); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato de paquete.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanfordnlp/stanza-lzh | chino clásico (`lzh`) | Pipeline lingüístico Stanza | Apache 2.0 | Hugging Face, librería `stanza` |
| stanfordnlp/stanza-lzh-hant | chino clásico (variante tradicional, si existe en el catálogo) | Pipeline lingüístico Stanza | Apache 2.0 | No confirmado en la información disponible |
| stanfordnlp/stanza-zh-hans | chino moderno simplificado | Pipeline lingüístico Stanza | Apache 2.0 | No confirmado en la información disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre corpus históricos, puede reflejar las convenciones y sesgos de las fuentes utilizadas.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las anotaciones automáticas pueden contener errores que requieran revisión humana, especialmente en textos con ortografía o grafías poco frecuentes.
- Limitaciones de idioma: el modelo está entrenado únicamente para chino clásico; no debe esperarse buen rendimiento en chino moderno ni en otras lenguas.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación con atribución; conviene revisar los términos de los corpus de entrenamiento subyacentes, no detallados aquí.
- Caveats para producción: la model card se genera automáticamente y no incluye métricas de calidad; conviene validar el pipeline sobre una muestra representativa del dominio antes de desplegarlo. El tamaño del repositorio (3,0 GB) implica costes de descarga y almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stanfordnlp/stanza-lzh
- Sitio web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos para Hugging Face: https://github.com/stanfordnlp/huggingface-models
