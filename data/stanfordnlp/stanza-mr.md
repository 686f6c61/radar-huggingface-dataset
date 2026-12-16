# stanfordnlp/stanza-mr

## Resumen

Stanza para maratí (mr) es el paquete de modelos lingüísticos del proyecto Stanza de la Universidad de Stanford para el procesamiento del idioma maratí. No es un modelo generativo, sino un conjunto de modelos de etiquetado de tokens y análisis sintáctico que cubre el pipeline clásico de PNL: tokenización, lematización, etiquetado morfosintáctico (POS), análisis de dependencias y reconocimiento de entidades nombradas (NER).

El repositorio corresponde a la versión 1.16.0.1 del modelo, etiquetada como `v1.16.0.1`, y se publica bajo licencia Apache 2.0. El tamaño del repositorio es de 18,3 GB, lo que refleja que agrupa varios modelos y recursos (embeddings, vocabularios y pesos) para las distintas tareas del pipeline, no un único checkpoint.

Su relevancia radica en que ofrece un pipeline lingüístico completo y mantenido para un idioma con recursos limitados como el maratí, integrable directamente mediante la librería Stanza en Python, con modelos entrenados sobre corpus anotados y sin necesidad de entrenamiento adicional por parte del usuario.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelos neuronales de etiquetado de tokens y análisis de dependencias del pipeline Stanza; la model card no detalla la arquitectura interna) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Maratí (mr) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (pesos gestionados por la librería Stanza; el repositorio ocupa 18,3 GB) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna, el número de parámetros ni el proceso de entrenamiento. Stanza, el framework al que pertenece este modelo, es una colección de herramientas de análisis lingüístico que combina modelos neuronales para tokenización, lematización, etiquetado POS, análisis de dependencias y NER. El paquete `stanza-mr` agrupa los modelos específicos para maratí dentro de ese pipeline.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de técnicas de ajuste como RLHF o DPO, ni innovaciones técnicas concretas más allá de lo que documenta el proyecto Stanza a nivel general. Cualquier dato de este tipo debe consultarse en la documentación del proyecto, no en esta ficha.

## Capacidades

- Tokenización de texto en maratí.
- Lematización de palabras.
- Etiquetado morfosintáctico (POS tagging).
- Análisis de dependencias sintácticas.
- Reconocimiento de entidades nombradas (NER).
- Procesamiento de texto crudo hasta análisis sintáctico y reconocimiento de entidades, según la descripción del proyecto.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al maratí en este repositorio concreto.

## Casos de uso

- Análisis lingüístico de corpus en maratí: extracción de estructuras sintácticas y etiquetas POS para investigación en lingüística computacional o estudios de corpus.
- Construcción de pipelines de PNL para maratí: uso de Stanza en Python para tokenizar, lematizar y analizar dependencias en aplicaciones de procesamiento de texto.
- Extracción de entidades nombradas: identificación de personas, organizaciones y lugares en documentos en maratí para indexación o búsqueda.
- Preprocesamiento para otros sistemas: generación de texto lematizado y etiquetado como paso previo a modelos de clasificación o recuperación de información.
- Análisis de documentos administrativos o periodísticos en maratí: segmentación y análisis sintáctico para tareas de resumen extractivo o búsqueda estructurada.
- Enriquecimiento de bases de datos textuales: anotación automática de textos en maratí con etiquetas gramaticales y entidades para su posterior consulta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 18,3 GB, por lo que el almacenamiento en disco necesario es de al menos ese tamaño.
- No se dispone de datos sobre VRAM necesaria para inferencia; los modelos de Stanza suelen ejecutarse en CPU, pero no hay confirmación en la información proporcionada.
- No se especifican GPU recomendadas.
- No se documenta si cabe en GPU de consumo.
- Opciones de despliegue: la librería Stanza (Python), que es la vía principal de uso según la model card.
- No se dispone de datos de latencia ni throughput.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría para maratí.

## Limitaciones y advertencias

- El modelo está restringido al idioma maratí; no cubre otros idiomas.
- Al ser un pipeline de análisis lingüístico y no un modelo generativo, no puede usarse para generación de texto, diálogo ni tareas de razonamiento abierto.
- No se dispone de información sobre sesgos, tasas de alucinación ni precisión en dominios específicos.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia y las de los recursos incluidos en el repositorio.
- El tamaño del repositorio (18,3 GB) puede ser un obstáculo para entornos con almacenamiento limitado.
- La model card indica que el repositorio se actualiza automáticamente; conviene fijar la versión (`v1.16.0.1`) para reproducibilidad en producción.
- No hay información sobre el rendimiento en texto ruidoso, dialectos o dominios especializados.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-mr
- Sitio web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos para Hugging Face: https://github.com/stanfordnlp/huggingface-models
