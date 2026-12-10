# stanfordnlp/stanza-yrl

## Resumen

Stanza-yrl es el paquete de modelos lingüísticos de Stanza para el nheengatu (código ISO 639-3 `yrl`), una lengua tupí-guaraní hablada en la cuenca del río Negro (Amazonas, Brasil, Colombia y Venezuela). Lo desarrolla el Stanford NLP Group dentro del proyecto Stanza, una colección de herramientas de análisis lingüístico que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades. El modelo se publica como un pipeline de `token-classification` empaquetado en la librería Stanza, versión 1.16.0.

El problema que resuelve es la ausencia de herramientas de procesamiento del lenguaje natural para una lengua de bajos recursos: permite segmentar, lematizar, etiquetar morfosintácticamente y analizar dependencias sobre texto en nheengatu sin necesidad de entrenar modelos propios. Es relevante para proyectos de documentación lingüística, revitalización de lenguas indígenas y corpus digitales en la Amazonía.

A diferencia de los modelos generativos, no es un LLM: es un conjunto de modelos supervisados (redes neuronales) empaquetados por tarea, con un tamaño de repositorio de 0,2 GB. No se dispone de información sobre arquitectura interna, número de parámetros ni longitud de contexto en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline Stanza de modelos neuronales por tarea) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | nheengatu (`yrl`) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio Stanza de 0,2 GB) |

## Arquitectura y entrenamiento

Stanza es un conjunto de herramientas que encadena procesadores neuronales para tokenización, lematización, etiquetado POS, morfología y análisis de dependencias, además de reconocimiento de entidades. El modelo `stanza-yrl` corresponde al paquete preentrenado para nheengatu dentro de esta cadena, distribuido con la versión 1.16.0 del proyecto.

No se ha publicado en la información disponible el detalle de la arquitectura concreta (tipo de red, dimensión de embeddings, número de capas), el volumen de tokens de entrenamiento, la composición del corpus ni si se aplicaron técnicas de ajuste como RLHF o DPO. La model card indica únicamente que el repositorio y la tarjeta se generaron automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`.

## Capacidades

- Tokenización y segmentación de texto en nheengatu.
- Lematización y etiquetado morfosintáctico (POS tagging).
- Análisis de dependencias sintácticas.
- Reconocimiento de entidades nombradas (el pipeline se publica como `token-classification`).
- Procesamiento por lotes sobre texto plano mediante la librería Stanza.
- No dispone de generación de texto, razonamiento, código ni matemáticas: no es un modelo generativo.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento extendido.
- Capacidad multilingüe limitada exclusivamente al nheengatu en este paquete.

## Casos de uso

- Documentación lingüística de campo: anotar automáticamente transcripciones en nheengatu con POS y dependencias para acelerar el análisis morfosintáctico manual de corpus recolectados en comunidades.
- Revitalización de lenguas indígenas: generar corpus anotados y materiales didácticos con etiquetado gramatical consistente para escuelas bilingües de la cuenca del río Negro.
- Búsqueda y recuperación en archivos digitales: indexar documentos históricos y contemporáneos en nheengatu usando lemas y entidades extraídas por el pipeline.
- Investigación tipológica: comparar estructuras sintácticas del nheengatu con otras lenguas tupí-guaraníes usando las anotaciones de dependencias producidas por Stanza.
- Construcción de treebanks: preanotar corpus para su revisión y corrección por lingüistas, reduciendo el coste de creación de bancos de árboles anotados manualmente.
- Extracción de entidades en textos etnográficos: identificar topónimos, nombres de personas y términos culturales en publicaciones y archivos sobre la Amazonía.
- Preprocesamiento para pipelines de NLP de bajos recursos: servir como etapa de normalización y etiquetado previa a modelos posteriores (por ejemplo, clasificación de documentos o alineación de corpus paralelos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repositorio (0,2 GB) es previsible que el paquete completo quepa en GPU de gama baja, aunque no se confirma en la documentación.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del repositorio sugiere que podría ejecutarse en CPU sin problema, pero no se especifica.
- Opciones de despliegue: librería Stanza (Python) y el repositorio `stanfordnlp/huggingface-models`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de pipeline).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Idioma | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanza-yrl | Nheengatu (`yrl`) | Pipeline Stanza (tokenización, POS, dependencias, NER) | Apache 2.0 | Hugging Face |
| spaCy (modelos para lenguas de bajos recursos) | Variable | Pipeline NLP (POS, dependencias, NER) | MIT (librería) | GitHub / pip |
| UDPipe (modelos UD) | Variable, según treebank | Tokenización, POS, dependencias | Modelos variables | LINDAT / GitHub |

No se dispone de datos de rendimiento comparativo entre estos sistemas para el nheengatu en la información proporcionada.

## Limitaciones y advertencias

- Cobertura limitada a un único idioma: no procesa otras lenguas aunque compartan familia tupí-guaraní.
- Al ser un modelo entrenado sobre corpus de bajos recursos, la precisión puede ser inferior a la de lenguas con treebanks extensos; no se publican métricas que lo confirmen.
- Riesgo de errores en la anotación de textos con ortografía variable o no normalizada, frecuente en lenguas indígenas.
- No es un modelo generativo: no puede usarse para resumen, traducción ni respuesta a preguntas.
- Licencia Apache 2.0 permite uso comercial y modificación, pero conviene citar el proyecto Stanza y verificar las condiciones del corpus de entrenamiento original.
- La model card y el repositorio se generan automáticamente; la documentación sobre datos de entrenamiento y evaluación es mínima.
- No se documentan sesgos específicos, pero los corpus lingüísticos pueden reflejar desequilibrios de género, registro o variedad dialectal.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-yrl
- Web del proyecto Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos para Hugging Face: https://github.com/stanfordnlp/huggingface-models
