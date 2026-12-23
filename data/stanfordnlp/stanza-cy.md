# stanfordnlp/stanza-cy

## Resumen

Stanza-cy es el paquete de modelos de procesamiento del lenguaje natural para galés (código ISO `cy`) desarrollado por el Stanford NLP Group dentro del proyecto Stanza. No es un modelo generativo, sino una colección de modelos de etiquetado de tokens y análisis sintáctico (tokenización, lematización, POS tagging, dependencias y reconocimiento de entidades) entrenados específicamente para el galés. Se publica como repositorio de la librería Stanza, que permite encadenar estos componentes sobre texto en bruto para obtener análisis lingüísticos completos.

El modelo se distribuye bajo licencia Apache 2.0 y corresponde a la versión 1.16.0 del proyecto Stanza. El repositorio ocupa 4,9 GB, lo que refleja el conjunto de pesos y recursos asociados al pipeline completo para este idioma. Es relevante para desarrolladores e investigadores que necesitan procesar texto en galés —un idioma con recursos escasos comparado con el inglés— con herramientas de calidad académica y sin restricciones de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de modelos neuronales de etiquetado de tokens y análisis sintáctico (token-classification); arquitectura interna no detallada en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Galés (cy) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos propios de la librería Stanza (no disponible el formato exacto) |

## Arquitectura y entrenamiento

Stanza es una colección de herramientas de análisis lingüístico que cubre desde texto en bruto hasta análisis sintáctico y reconocimiento de entidades. El paquete `stanza-cy` agrupa los modelos entrenados para galés dentro de esa colección, etiquetados como `token-classification` en el repositorio. La información proporcionada no detalla la arquitectura interna concreta de cada componente (tokenizador, etiquetador POS, analizador de dependencias, NER), ni el volumen o composición de los datos de entrenamiento, ni si se emplearon técnicas de ajuste como RLHF o DPO (no aplicables en un modelo discriminativo de este tipo).

La versión publicada es la 1.16.0, etiquetada como `v1.16.0` en el repositorio, y la model card indica que fue generada automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`. La última actualización registrada es del 20 de diciembre de 2026. No se dispone de más detalles técnicos sobre innovaciones de entrenamiento o decodificación.

## Capacidades

- Tokenización de texto en galés.
- Etiquetado de partes de la oración (POS tagging).
- Lematización.
- Análisis de dependencias sintácticas.
- Reconocimiento de entidades nombradas (NER), según el alcance general de Stanza.
- Procesamiento de texto en bruto mediante pipeline encadenado.
- Soporte exclusivo para el idioma galés (cy).
- No es un modelo generativo: no produce texto ni mantiene conversaciones.
- No dispone de tool calling, modo de razonamiento ni capacidades multimodales.

## Casos de uso

- Análisis lingüístico de corpus en galés: investigadores pueden aplicar el pipeline completo de Stanza para obtener tokenización, POS, lemas y dependencias sobre textos gallegos, facilitando estudios morfosintácticos y de variación.
- Construcción de árboles de dependencias para minería de información: el analizador de dependencias permite extraer relaciones entre palabras en documentos en galés, útil para sistemas de extracción de conocimiento.
- Etiquetado de entidades nombradas en documentos administrativos o periodísticos en galés: el componente NER identifica personas, organizaciones y lugares, habilitando indexación y búsqueda estructurada.
- Normalización y lematización para motores de búsqueda: la lematización permite reducir formas flexivas a su lema, mejorando la recuperación de información en un idioma con morfología rica.
- Preprocesamiento para modelos posteriores: el pipeline de Stanza puede servir como etapa previa de tokenización y análisis para alimentar clasificadores o sistemas de extracción en galés.
- Anotación asistida de corpus para entrenamiento: los resultados del modelo pueden usarse como preanotación en proyectos de creación de recursos lingüísticos para galés, reduciendo el esfuerzo manual.
- Análisis de sentimiento o clasificación de textos en galés: las características lingüísticas extraídas (POS, lemas, dependencias) pueden alimentar clasificadores posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 4,9 GB, lo que da una cota superior del espacio en disco necesario para los pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por el tamaño del repositorio y la naturaleza de los modelos de Stanza, es probable que pueda ejecutarse en CPU, pero no se confirma en la información.
- Opciones de despliegue: librería Stanza (Python), con la que se cargan los modelos del repositorio; no se mencionan otros formatos de despliegue como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como alternativas de la misma categoría (análisis lingüístico para galés) podrían considerarse otros pipelines multilingües como spaCy o UDPipe, pero no se incluyen datos comparativos verificables en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stanza-cy | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (stanfordnlp/stanza-cy) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para galés (cy); no debe esperarse un rendimiento adecuado en otros idiomas.
- Al ser un modelo discriminativo de etiquetado, no genera texto y no puede usarse para tareas generativas.
- No se dispone de información sobre sesgos conocidos ni sobre el dominio de los datos de entrenamiento.
- Riesgo de errores en textos con ortografía no estándar, dialectos o dominios muy alejados de los datos de entrenamiento (no cuantificado en la información disponible).
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los recursos y datos subyacentes del proyecto Stanza.
- El repositorio ocupa 4,9 GB, lo que puede ser relevante para entornos con espacio limitado.
- La model card fue generada automáticamente; no incluye detalles técnicos sobre entrenamiento ni evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-cy
- Web oficial de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos de Hugging Face de Stanza: https://github.com/stanfordnlp/huggingface-models
