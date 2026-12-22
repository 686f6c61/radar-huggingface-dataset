# stanfordnlp/stanza-fi

## Resumen

Stanza-fi es el paquete de modelos de procesamiento lingüístico para finés (fi) del proyecto Stanza, desarrollado por el Stanford NLP Group. No es un modelo generativo, sino un conjunto de modelos de análisis lingüístico (tokenización, lematización, etiquetado morfosintáctico, análisis de dependencias y reconocimiento de entidades nombradas) entrenados con arquitecturas neuronales basadas en transformers y publicados bajo licencia Apache 2.0.

El repositorio, con un tamaño de 15,2 GB, contiene los pesos de todos los componentes del pipeline de análisis para finés en la versión 1.16.0 del proyecto. La relevancia de este paquete radica en que ofrece un pipeline completo y mantenido para una lengua de morfología rica como el finés, con una interfaz unificada a través de la librería Stanza y modelos preentrenados listos para usar en producción o investigación.

La información disponible no detalla la arquitectura exacta de cada componente ni el número de parámetros, por lo que los apartados correspondientes se marcan como no disponibles cuando procede.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (pipeline neuronal de Stanza; componentes basados en transformers y redes neuronales para etiquetado y parsing) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Finés (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos propietarios de Stanza (cargados mediante la librería `stanza`); no se indica GGUF ni safetensors en la información disponible |

## Arquitectura y entrenamiento

Stanza es una colección de herramientas de análisis lingüístico que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades. El paquete `stanza-fi` agrupa los modelos específicos para finés: tokenizador, lematizador, etiquetador de partes de la oración y rasgos morfológicos, parser de dependencias y reconocedor de entidades nombradas. Los componentes se basan en arquitecturas neuronales (redes recurrentes y transformers según el componente) entrenadas sobre corpus anotados de finés.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO (lo cual es esperable, dado que no es un modelo generativo). El repositorio se actualiza automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`, y la versión actual corresponde a la 1.16.0 del proyecto Stanza.

## Capacidades

- Tokenización de texto en finés.
- Lematización (forma canónica de las palabras).
- Etiquetado de partes de la oración (POS tagging) y rasgos morfológicos.
- Análisis de dependencias sintácticas (dependency parsing).
- Reconocimiento de entidades nombradas (NER).
- Segmentación de oraciones.
- Procesamiento de texto en finés con morfología rica (casos, sufijos, etc.).
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.
- No se indica soporte de tool calling, agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al finés en este paquete concreto (Stanza como proyecto cubre muchos idiomas mediante paquetes separados).

## Casos de uso

- Análisis morfosintáctico de corpus en finés: extracción de lemas, categorías gramaticales y rasgos morfológicos para estudios lingüísticos o construcción de índices léxicos.
- Preprocesamiento para pipelines de NLP: tokenización y segmentación de oraciones como paso previo a modelos de clasificación o extracción de información en finés.
- Reconocimiento de entidades nombradas en documentos finlandeses: identificación de personas, organizaciones y lugares en noticias, contratos o informes.
- Análisis de dependencias para extracción de relaciones: uso del parser para identificar sujetos, objetos y modificadores en textos técnicos o legales.
- Indexación y búsqueda semántica en finés: lematización para normalizar consultas y documentos antes de indexar en motores de búsqueda.
- Construcción de datasets anotados: uso del pipeline para preanotar corpus que luego se revisan manualmente en proyectos de anotación lingüística.
- Análisis de opiniones o reseñas en finés: extracción de entidades y estructura sintáctica para alimentar modelos de clasificación de sentimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 15,2 GB, lo que incluye todos los componentes del pipeline; la memoria necesaria en inferencia depende del componente cargado y del lote.
- GPU recomendadas: no disponible. Stanza puede ejecutarse en CPU y en GPU; no se especifican modelos concretos.
- Cabe en GPU de consumo: no se indica; el pipeline puede ejecutarse en CPU, aunque el rendimiento en GPU no está cuantificado en la información disponible.
- Opciones de despliegue: librería `stanza` (Python); no se indican integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Stanza-fi | Pipeline de análisis lingüístico (tokenización, POS, parsing, NER) | Finés | Apache 2.0 | Hugging Face / GitHub de Stanza |
| TurkuNLP (modelos de finés) | Modelos lingüísticos y de análisis para finés | Finés | Varía según modelo | Hugging Face / TurkuNLP |
| spaCy (modelos para finés) | Pipeline de NLP (POS, NER, parsing) | Finés (según disponibilidad) | MIT (librería) / licencias de modelos | spaCy / GitHub |

La comparación detallada de parámetros, contexto y rendimiento no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un pipeline de análisis lingüístico, no un modelo generativo: no debe esperarse generación de texto ni razonamiento.
- El paquete está limitado al finés; no cubre otros idiomas.
- No se dispone de información sobre sesgos, tasas de alucinación (no aplica en sentido generativo) ni métricas de error por componente.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los corpus de entrenamiento subyacentes, que no se detallan en la información disponible.
- El repositorio tiene 15,2 GB, lo que puede suponer un coste de almacenamiento y descarga considerable en entornos con recursos limitados.
- La información disponible no especifica la longitud máxima de texto procesable ni el comportamiento con textos muy largos.
- El modelo se actualiza automáticamente; conviene fijar la versión (v1.16.0) para reproducibilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-fi
- Web oficial de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos de Hugging Face de Stanza: https://github.com/stanfordnlp/huggingface-models
