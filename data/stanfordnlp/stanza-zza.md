# stanfordnlp/stanza-zza

## Resumen

Stanza-zza es el paquete de modelos de análisis lingüístico que el proyecto Stanza de Stanford NLP publica para el idioma zazaki (código ISO 639-3 `zza`), una lengua iraní noroccidental hablada principalmente en el este de Turquía. El repositorio, alojado en Hugging Face bajo el identificador `stanfordnlp/stanza-zza`, contiene los modelos de la versión 1.16.0 de Stanza empaquetados para su uso con la librería `stanza`, y se etiqueta como `token-classification` con licencia Apache 2.0.

Stanza es una colección de herramientas de procesamiento del lenguaje natural que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades nombradas. Este paquete concreto aporta la cadena de procesamiento para zazaki: tokenización, análisis morfológico y etiquetado de partes de la oración, lematización, dependencias sintácticas y NER, según los componentes disponibles para el idioma en la versión indicada.

Su relevancia radica en que el zazaki es un idioma de bajos recursos, con muy pocos recursos anotados y escasa cobertura en herramientas NLP. Disponer de un pipeline entrenado y mantenido dentro de un proyecto consolidado como Stanza permite incorporar análisis lingüístico de calidad a aplicaciones multilingües sin entrenar modelos propios. El repositorio ocupa 1,0 GB y registra 99 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de Stanza (tokenización, etiquetado y análisis sintáctico); detalles concretos no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa documentos completos mediante segmentación en oraciones) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Zazaki (`zza`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de Stanza empaquetados en el repositorio (1,0 GB); no disponible el detalle de formatos internos |

## Arquitectura y entrenamiento

Stanza es un conjunto de herramientas de análisis lingüístico que encadena modelos neuronales para distintas tareas: segmentación de frases, tokenización, etiquetado de partes de la oración y rasgos morfológicos, lematización, análisis de dependencias y reconocimiento de entidades nombradas. Los modelos se entrenan con datos anotados de treebanks y corpus lingüísticos, y se distribuyen empaquetados para su carga directa con la librería `stanza`.

En el caso de zazaki, el repositorio corresponde a la versión 1.16.0 del proyecto, etiquetada como `v1.16.0`. La model card no detalla el número de tokens de entrenamiento, la composición del dataset, el uso de técnicas de ajuste como RLHF o DPO, ni innovaciones técnicas específicas de este paquete. Tampoco se especifica qué componentes concretos (tokenizador, POS, lematizador, parser, NER) están presentes para `zza` en esta versión. La model card indica que el repositorio se generó automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`.

## Capacidades

- Tokenización y segmentación de texto en zazaki.
- Etiquetado de partes de la oración y rasgos morfológicos (según los componentes disponibles para el idioma).
- Lematización.
- Análisis sintáctico de dependencias.
- Reconocimiento de entidades nombradas (NER), si el paquete incluye el componente correspondiente.
- Procesamiento de documentos completos mediante segmentación en oraciones.
- Integración con la librería `stanza` y su API de pipeline.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.
- No dispone de soporte de tool calling, agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al zazaki en este repositorio.

## Casos de uso

- Análisis lingüístico de corpus en zazaki: investigadores pueden procesar textos en zazaki para obtener tokenización, POS, lemas y dependencias sintácticas, generando corpus anotados que alimenten estudios lingüísticos o el entrenamiento de modelos posteriores.
- Construcción de treebanks y recursos anotados: el pipeline permite preanotar texto en zazaki y revisar manualmente las salidas para crear datasets de referencia, dado que el idioma carece de recursos anotados abundantes.
- Extracción de entidades en documentos: si el paquete incluye NER, se pueden identificar nombres de personas, lugares y organizaciones en textos en zazaki para tareas de indexación o búsqueda.
- Búsqueda y recuperación de información multilingüe: la lematización y el etiquetado morfológico permiten normalizar consultas y documentos en zazaki dentro de sistemas de búsqueda que cubran varias lenguas.
- Análisis de contenido en redes sociales o prensa local: tokenización y POS sobre texto en zazaki para estudios de opinión, seguimiento temático o clasificación posterior con modelos supervisados.
- Integración en pipelines de NLP multilingües: aplicaciones que ya usan Stanza para otros idiomas pueden añadir zazaki al mismo framework sin cambiar de arquitectura ni de API.
- Investigación comparativa entre lenguas iraníes: el análisis de dependencias y morfología en zazaki permite compararlo con otros idiomas iraníes cubiertos por Stanza.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,0 GB en disco; el consumo en memoria durante la inferencia depende de los componentes cargados y no se detalla.
- GPU recomendadas: no disponible. Los modelos de Stanza funcionan tanto en CPU como en GPU; para zazaki, con un paquete de 1,0 GB, una GPU consumer es suficiente en caso de usar aceleración.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos unos pocos GB de VRAM, aunque no se especifica el requisito exacto.
- Opciones de despliegue: librería `stanza` (Python), con soporte de ejecución en CPU y GPU. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| Stanza-zza | Zazaki (`zza`) | Pipeline de análisis lingüístico (token-classification) | Apache 2.0 | Hugging Face (`stanfordnlp/stanza-zza`) |
| Stanza para otros idiomas de bajos recursos | Diversos | Pipeline de análisis lingüístico | Apache 2.0 | Hugging Face (repositorios `stanfordnlp/stanza-*`) |
| spaCy con modelos para idiomas de bajos recursos | Diversos | Pipeline de NLP | MIT (código) / licencias variables en modelos | GitHub y Hugging Face |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada. La comparación se limita a cobertura de idioma, tipo de tarea y licencia.

## Limitaciones y advertencias

- El zazaki es un idioma de bajos recursos; la calidad de los componentes puede ser inferior a la de idiomas con más datos anotados.
- No se especifica qué componentes (POS, lematización, parser, NER) están disponibles para `zza` en esta versión, por lo que conviene verificar el pipeline antes de usarlo en producción.
- Riesgo de errores en la tokenización y el etiquetado de texto con ortografías no normalizadas o variantes dialectales del zazaki.
- El modelo no es generativo y no debe emplearse para tareas de generación de texto, razonamiento o conversación.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones de los datos de entrenamiento subyacentes, no detalladas en la model card.
- El repositorio se genera automáticamente; la model card no incluye información sobre sesgos, evaluación cualitativa ni métricas de error.
- El tamaño del repositorio (1,0 GB) puede ser elevado para despliegues con restricciones de almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-zza
- Web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
