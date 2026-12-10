# stanfordnlp/stanza-fr

## Resumen

Stanza-fr es el paquete de modelos lingüísticos del proyecto Stanza (Stanford NLP) para el idioma francés. Stanza es una colección de herramientas de análisis lingüístico que cubre el pipeline completo desde texto en bruto hasta análisis sintáctico y reconocimiento de entidades, y este repositorio contiene los pesos concretos para francés en su versión 1.16.0. No es un modelo generativo: es un conjunto de modelos de etiquetado (token classification) que realizan tareas como segmentación de frases, tokenización, lematización, etiquetado morfosintáctico (POS), análisis de dependencias y reconocimiento de entidades nombradas (NER).

El modelo se distribuye a través de la librería Stanza y está pensado para integrarse en pipelines de procesamiento del lenguaje natural clásico, no para generación de texto. Su relevancia radica en que ofrece un análisis lingüístico preciso y listo para producción en francés con una licencia permisiva (Apache 2.0), lo que lo hace adecuado tanto para investigación como para uso comercial.

El repositorio tiene un tamaño de 35,9 GB, lo que refleja que agrupa múltiples modelos (uno por tarea y por combinación de recursos) más que un único checkpoint. La información pública disponible no detalla la arquitectura interna de cada componente, el número de parámetros ni la longitud de contexto, por lo que esos datos se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (pipeline de modelos de etiquetado de Stanza; típicamente redes neuronales recurrentes con embeddings) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa a nivel de frase/oración) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Francés (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de Stanza (no safetensors ni GGUF; se cargan con la librería `stanza`) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna de los componentes ni sobre los datos de entrenamiento (número de tokens, composición del corpus, uso de RLHF/DPO). Stanza, como proyecto, entrena modelos supervisados sobre treebanks y corpus anotados (habitualmente Universal Dependencies para tareas sintácticas y morfosintácticas), pero la información específica para el paquete francés no está publicada en esta ficha.

La versión del modelo es la 1.16.0, etiquetada como `v1.16.0` en el repositorio, y la tarjeta se genera automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`. No se documentan innovaciones técnicas específicas en la información disponible.

## Capacidades

- Tokenización y segmentación de frases en francés.
- Lematización de tokens.
- Etiquetado morfosintáctico (POS tagging) con rasgos morfológicos.
- Análisis de dependencias sintácticas.
- Reconocimiento de entidades nombradas (NER).
- Procesamiento de texto en bruto hasta análisis lingüístico estructurado.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al francés en este paquete.

## Casos de uso

- Análisis lingüístico de corpus en francés: extracción de estructuras sintácticas y morfosintácticas de grandes volúmenes de texto para investigación lingüística o estudios de corpus.
- Extracción de entidades nombradas: identificar personas, organizaciones y lugares en documentos franceses para enriquecer bases de datos o sistemas de búsqueda.
- Preprocesamiento para pipelines de NLP: tokenización y lematización como paso previo a modelos de clasificación, búsqueda o recuperación de información en francés.
- Anonimización y moderación: detección de entidades y estructuras para enmascarar información sensible en textos franceses.
- Análisis de opiniones y reseñas: etiquetado POS y dependencias para extraer sujetos, verbos y objetos en reseñas de productos o servicios.
- Construcción de índices semánticos: lematización y análisis sintáctico para mejorar la calidad de motores de búsqueda en francés.
- Enseñanza de lenguas asistida por ordenador: análisis gramatical automático para herramientas de aprendizaje del francés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio (35,9 GB) incluye múltiples modelos y recursos, no un único checkpoint, por lo que la huella real en memoria depende del componente cargado.
- GPU recomendadas: no disponible. Stanza puede ejecutarse en CPU para muchos componentes, aunque el rendimiento en GPU no está documentado aquí.
- ¿Cabe en GPU de consumo? No disponible.
- Opciones de despliegue: librería `stanza` (Python); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanza-fr | Francés | Tokenización, POS, lematización, dependencias, NER | Apache 2.0 | Hugging Face / Stanza |
| spaCy (modelos fr) | Francés | Tokenización, POS, dependencias, NER | MIT (modelos con licencias variables) | spaCy / Hugging Face |
| CamemBERT | Francés | Representaciones contextuales (fine-tuning para tareas) | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre corpus anotados, puede heredar sesgos de esos datos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero los etiquetados pueden contener errores en textos fuera de dominio o con ortografía no estándar.
- Limitaciones de contexto o idioma: el paquete está limitado al francés; no cubre otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los corpus subyacentes si se redistribuyen los pesos.
- Caveat para producción: el repositorio agrupa múltiples modelos; es necesario seleccionar el componente adecuado y verificar la versión (1.16.0) para reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-fr
- Web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub: https://github.com/stanfordnlp/stanza
- Repositorio de modelos para Hugging Face: https://github.com/stanfordnlp/huggingface-models
