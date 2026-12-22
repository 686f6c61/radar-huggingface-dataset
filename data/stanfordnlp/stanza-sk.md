# stanfordnlp/stanza-sk

## Resumen

Stanza-sk es el paquete de modelos lingüísticos de Stanza para el eslovaco (código ISO `sk`), distribuido por el grupo Stanford NLP. Stanza es una colección de herramientas de análisis lingüístico que cubre el pipeline completo desde texto bruto hasta análisis sintáctico y reconocimiento de entidades nombradas, con modelos de estado del arte para múltiples idiomas.

Este repositorio no contiene un modelo generativo único, sino un conjunto de modelos de etiquetado de tokens y análisis sintáctico (tokenización, lematización, POS tagging, dependencias y NER) entrenados específicamente para eslovaco, empaquetados en la librería Stanza. La versión publicada es la 1.16.0, etiquetada como `v1.16.0` en el repositorio.

Es relevante para desarrolladores e investigadores que necesitan procesamiento lingüístico estructurado en eslovaco (no generación de texto), con licencia Apache 2.0 permisiva y despliegue sencillo mediante la propia librería Stanza, sin necesidad de GPU para la mayoría de usos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de redes neuronales para etiquetado de tokens y análisis sintáctico (token-classification en Hugging Face) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa documentos completos por frases en el pipeline) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Eslovaco (`sk`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos propios de Stanza (repositorio de 5.0 GB con múltiples componentes) |

## Arquitectura y entrenamiento

Stanza emplea una arquitectura de pipeline neuronal en la que cada tarea lingüística (segmentación de frases y tokens, lematización, etiquetado morfosintáctico, análisis de dependencias y reconocimiento de entidades) se resuelve con modelos específicos entrenados sobre corpus anotados del idioma correspondiente. El repositorio de Hugging Face actúa como espejo de los artefactos generados automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO; estos datos no están publicados en la model card. La innovación principal de Stanza frente a alternativas es la unificación de todo el pipeline lingüístico en una sola librería con modelos por idioma y una API coherente.

## Capacidades

- Segmentación de texto en frases y tokens para eslovaco.
- Lematización de formas verbales y nominales.
- Etiquetado de partes de la oración (POS tagging) y rasgos morfológicos.
- Análisis sintáctico de dependencias.
- Reconocimiento de entidades nombradas (NER).
- Procesamiento por lotes de documentos completos mediante la librería Stanza.
- No incluye generación de texto, razonamiento, código ni capacidades multimodales.
- No soporta tool calling ni flujos de agentes.

## Casos de uso

- Análisis morfosintáctico de corpus eslovacos en investigación lingüística: el pipeline permite obtener POS tags, lemas y árboles de dependencias de forma reproducible sobre grandes volúmenes de texto.
- Extracción de entidades nombradas en documentos administrativos eslovacos: útil para indexar nombres de personas, organizaciones y lugares en bases documentales.
- Preprocesamiento para búsqueda y recuperación de información en eslovaco: la lematización y el POS tagging mejoran la normalización de consultas y la construcción de índices.
- Construcción de datasets anotados para entrenar modelos downstream: Stanza actúa como etiquetador automático de referencia para generar anotaciones preliminares.
- Análisis de opiniones y reseñas en eslovaco: la segmentación y el análisis de dependencias permiten extraer relaciones sujeto-predicado en textos de opinión.
- Enriquecimiento de pipelines de NLP multilingües: integración como componente eslovaco dentro de sistemas que ya usan Stanza para otros idiomas.
- Detección de estructuras gramaticales en herramientas educativas de aprendizaje de eslovaco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU viable para la mayoría de tareas del pipeline; Stanza está diseñada para funcionar sin GPU en uso estándar.
- GPU opcional (cualquier GPU con CUDA) para acelerar el procesamiento de grandes volúmenes; no se especifican modelos recomendados.
- El repositorio ocupa 5.0 GB en disco, por lo que se requiere espacio de almacenamiento suficiente para los pesos de todos los componentes.
- Despliegue mediante la librería Stanza (`pip install stanza`) y descarga de modelos por idioma; no se documentan opciones de servidor como vLLM, TGI u Ollama, que no aplican a este tipo de pipeline.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Stanza-sk | Pipeline lingüístico (token-classification) | Eslovaco | Apache 2.0 | Hugging Face / Stanza |
| spaCy (modelos `sk`) | Pipeline lingüístico | Eslovaco (según versión) | MIT (librería) | GitHub / pip |
| UDPipe | Pipeline lingüístico | Múltiples, incluido eslovaco | MIT / modelos con licencias variables | GitHub |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo está restringido al eslovaco; no procesa otros idiomas.
- No es un modelo generativo: no puede responder preguntas ni producir texto libre.
- Los sesgos del modelo dependen de los corpus de entrenamiento subyacentes, no detallados en la model card.
- Riesgo de errores en textos muy informales, con faltas de ortografía o dominios alejados del corpus de entrenamiento.
- Licencia Apache 2.0 permite uso comercial con atribución y sin restricciones copyleft.
- El tamaño del repositorio (5.0 GB) puede ser un inconveniente en entornos con almacenamiento limitado.
- La versión 1.16.0 debe coincidir con la versión de la librería Stanza instalada para evitar incompatibilidades.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-sk
- Web oficial de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos de Hugging Face de Stanza: https://github.com/stanfordnlp/huggingface-models
