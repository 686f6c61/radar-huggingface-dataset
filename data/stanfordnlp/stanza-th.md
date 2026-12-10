# stanfordnlp/stanza-th

## Resumen

Stanza-th es el paquete de modelos de procesamiento del lenguaje natural para tailandés del proyecto Stanza, desarrollado por el Stanford NLP Group. Stanza es una colección de herramientas de análisis lingüístico que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades nombradas, ofreciendo modelos de última generación para multitud de idiomas. Este repositorio concreto contiene los modelos entrenados para tailandés en la versión 1.16.0 de la librería.

El modelo se distribuye como un pipeline completo de anotación lingüística (tokenización, lematización, etiquetado POS, análisis de dependencias y NER) empaquetado para su uso con la librería Stanza. No se trata de un modelo generativo ni de un LLM, sino de una colección de modelos supervisados de token-classification entrenados específicamente para tailandés, un idioma sin separación explícita de palabras, lo que hace especialmente relevante la calidad de la segmentación.

Su relevancia radica en que proporciona un pipeline lingüístico listo para producción para tailandés con licencia Apache 2.0, integrándose en el ecosistema Stanza y permitiendo análisis morfosintáctico y extracción de entidades sin necesidad de entrenar modelos propios. El repositorio ocupa 4,9 GB, lo que refleja el conjunto completo de pesos y recursos del pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de modelos neuronales de token-classification (tokenizador, lematizador, POS, dependencias y NER) de Stanza |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos completos en el repositorio) |
| Idiomas soportados | tailandés (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos propios de Stanza (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

Stanza combina varios componentes neuronales en un pipeline secuencial: un tokenizador (crítico en tailandés, donde no hay separadores de palabra), un etiquetador de POS, un lematizador, un parser de dependencias y un reconocedor de entidades nombradas. Cada componente se apoya en redes neuronales (típicamente BiLSTM con representaciones contextuales de palabras y caracteres) entrenadas sobre corpus anotados. La model card no detalla el número de tokens de entrenamiento ni la composición exacta de los datasets para tailandés.

El repositorio corresponde a la versión 1.16.0 del modelo (etiquetada v1.16.0) y fue generado automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`. No se documentan innovaciones técnicas específicas como decodificación especulativa ni atención lineal; el valor está en la cobertura lingüística y en la integración con la librería Stanza.

## Capacidades

- Tokenización de texto tailandés, incluyendo segmentación de palabras en un idioma sin espacios entre palabras.
- Etiquetado morfosintáctico (POS tagging) para tailandés.
- Lematización.
- Análisis de dependencias sintácticas.
- Reconocimiento de entidades nombradas (NER).
- Procesamiento de texto crudo de extremo a extremo mediante la API de Stanza.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada a tailandés en este repositorio (Stanza ofrece otros idiomas en repositorios separados).

## Casos de uso

- Preprocesado lingüístico para pipelines de NLP en tailandés: segmentación y anotación POS previas a tareas como clasificación de texto o búsqueda, aprovechando la tokenización específica para un idioma sin separadores.
- Extracción de entidades en documentos tailandeses: uso del componente NER para identificar personas, organizaciones y lugares en noticias o contratos.
- Análisis sintáctico para investigación lingüística: generación de árboles de dependencias sobre corpus tailandeses para estudios morfosintácticos.
- Indexación y búsqueda en tailandés: la tokenización correcta mejora la precisión de motores de búsqueda y sistemas de recuperación de información.
- Construcción de corpus anotados: anotación automática de grandes volúmenes de texto tailandés para entrenar otros modelos supervisados.
- Enriquecimiento de datos para análisis de sentimiento o clasificación: las etiquetas POS y lemas como features adicionales en modelos downstream.
- Localización y análisis de contenido: procesamiento de reseñas o redes sociales en tailandés para monitorización de opinión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el pipeline completo de Stanza para un idioma suele ejecutarse en CPU con requisitos modestos, aunque el repositorio ocupa 4,9 GB en disco.
- GPU recomendadas: no disponible; Stanza puede ejecutarse en CPU y, opcionalmente, en GPU para acelerar el procesamiento por lotes.
- Cabe en GPU de consumo: no disponible; probablemente sí en GPUs con suficiente memoria para cargar los modelos del pipeline, pero no se especifica.
- Opciones de despliegue: librería Stanza (Python) mediante `stanza.Pipeline`; no está pensado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Idioma | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanfordnlp/stanza-th | tailandés | Pipeline lingüístico completo (tokenización, POS, dependencias, NER) | Apache 2.0 | Hugging Face / Stanza |
| PyThaiNLP | tailandés | Tokenización y utilidades NLP | Apache 2.0 | Librería Python |
| spaCy (modelos tailandeses de terceros) | tailandés | Tokenización, POS, NER | Varía según modelo | spaCy |

No se dispone de datos de rendimiento comparativo en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en tailandés; no es multilingüe ni generativo.
- No es un LLM: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- La calidad en dominios muy específicos (jerga, texto informal, redes sociales) puede degradarse respecto al texto estándar.
- Riesgo de errores en la segmentación de palabras en tailandés ante neologismos o términos técnicos.
- La model card no documenta sesgos específicos ni evaluación de robustez.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las dependencias de la librería Stanza.
- El repositorio es grande (4,9 GB) y su carga puede requerir recursos de disco y memoria considerables.
- No se documentan límites de longitud de contexto; el procesamiento es por frases o documentos según la configuración del pipeline.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-th
- Sitio web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de generación de modelos: https://github.com/stanfordnlp/huggingface-models
