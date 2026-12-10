# stanfordnlp/stanza-fi

## Resumen

Stanza-fi es el paquete de modelos lingüísticos de Stanza para el finés (fi), desarrollado por el Stanford NLP Group. Stanza es una colección de herramientas para el análisis lingüístico de más de 70 idiomas que cubre todo el pipeline, desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades nombradas. Este repositorio concreto contiene los modelos entrenados para finés, empaquetados para su uso con la librería `stanza` de Python.

El modelo no es un modelo generativo de lenguaje, sino un conjunto de modelos de etiquetado (token classification) y análisis estructural: segmentación de frases y palabras, lematización, etiquetado morfosintáctico (POS), análisis de dependencias y reconocimiento de entidades. Está pensado para investigadores y desarrolladores que necesitan procesar texto finlandés con precisión lingüística, no para generar texto.

La versión empaquetada es la 1.16.0 (tag `v1.16.0`), publicada bajo licencia Apache 2.0. El repositorio ocupa 13,0 GB, lo que refleja que incluye varios modelos (tokenización, POS, dependencias, NER, lematización) y sus pesos en distintos formatos. Es relevante para pipelines de PLN en finés, un idioma con morfología aglutinante compleja donde los modelos multilingües genéricos suelen rendir peor que los especializados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales recurrentes (BiLSTM) con embeddings contextuales, pipeline de PLN de Stanza |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa a nivel de frase/oración) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | finés (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos PyTorch empaquetados para la librería `stanza` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

Stanza utiliza un pipeline de modelos neuronales encadenados: tokenización y segmentación de frases, etiquetado POS y rasgos morfológicos, lematización y análisis de dependencias, además de un modelo de reconocimiento de entidades nombradas. La arquitectura se basa en redes BiLSTM con embeddings de palabras contextualizados, siguiendo el diseño descrito en el paper de Stanza (Qi et al., 2020). Cada componente se entrena de forma separada sobre corpus anotados del idioma correspondiente.

Para el finés, los modelos se entrenan sobre treebanks y corpus anotados disponibles para ese idioma (típicamente Universal Dependencies y corpus de NER). No se dispone en la información proporcionada del número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste fino con preferencias, algo que en cualquier caso no aplica a este tipo de modelos de etiquetado. La innovación principal de Stanza es la integración de todo el pipeline en una única librería con API uniforme y la disponibilidad de modelos preentrenados para decenas de idiomas.

## Capacidades

- Tokenización y segmentación de frases en finés.
- Etiquetado morfosintáctico (POS) y rasgos morfológicos (caso, número, persona, etc.).
- Lematización de formas flexionadas, relevante en una lengua aglutinante como el finés.
- Análisis de dependencias sintácticas (árboles de dependencias Universal Dependencies).
- Reconocimiento de entidades nombradas (NER).
- Procesamiento por lotes de texto mediante la API de `stanza`.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-step.
- Capacidad multilingüe limitada al finés en este repositorio (Stanza cubre otros idiomas en repositorios separados).

## Casos de uso

- Análisis lingüístico de corpus finlandeses: investigadores pueden aplicar el pipeline completo (tokenización, POS, dependencias) sobre corpus académicos para estudios morfosintácticos y sintácticos.
- Preprocesamiento para búsqueda y recuperación de información: la lematización y el etiquetado POS permiten normalizar consultas y documentos en finés antes de indexarlos en un motor de búsqueda.
- Extracción de entidades en documentos: el modelo NER identifica nombres de personas, organizaciones y lugares en textos finlandeses para tareas de enriquecimiento de datos.
- Construcción de treebanks y anotación asistida: sirve como anotador automático previo a la revisión humana en proyectos de anotación lingüística.
- Análisis de opiniones y minería de texto: el etiquetado morfológico y sintáctico facilita la extracción de sujetos, objetos y modificadores en reseñas o redes sociales en finés.
- Educación y herramientas lingüísticas: aplicaciones de aprendizaje de finés que muestran análisis gramatical (casos, dependencias) de frases introducidas por el usuario.
- Normalización de texto para TTS/ASR: la lematización y el análisis morfológico ayudan a resolver ambigüedades en pipelines de voz para finés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio de 13,0 GB incluye todos los componentes del pipeline. En ejecución, los modelos BiLSTM son ligeros y suelen caber en GPU de consumo, aunque el tamaño exacto por componente no se detalla.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente para el pipeline en la mayoría de configuraciones; también funciona en CPU.
- Cabe en GPU de consumo (RTX 3060, RTX 4090, etc.) y en CPU para volúmenes moderados.
- Opciones de despliegue: librería `stanza` de Python (PyTorch); no está pensado para vLLM, llama.cpp, Ollama ni TGI, que son para modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del hardware y del volumen de texto.

## Comparativa con modelos similares

| Modelo | Idioma | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanfordnlp/stanza-fi | Finés | Pipeline PLN completo (POS, dependencias, NER, lematización) | Apache 2.0 | Hugging Face, librería stanza |
| TurkuNLP (modelos finlandeses) | Finés | POS, dependencias, NER | Varía según modelo | Hugging Face |
| spaCy (modelos para finés) | Finés | Tokenización, POS, dependencias, NER | MIT (librería) | Disponible vía spaCy |
| Modelos multilingües (p. ej. XLM-R) | Multilingüe | Clasificación, NER, embeddings | Varía | Hugging Face |

La comparación cuantitativa de rendimiento entre estos modelos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en finés: no procesa otros idiomas y no debe usarse para texto en otras lenguas.
- No es un modelo generativo: no produce texto, no responde preguntas ni mantiene conversaciones.
- El rendimiento en dominios muy específicos (jerga, texto histórico, redes sociales) puede degradarse respecto al dominio de entrenamiento.
- Posibles sesgos heredados de los corpus de anotación utilizados (sesgo de dominio, de género o de registro).
- Riesgo de errores de anotación en textos ambiguos o con ortografía no estándar; se recomienda validación en producción.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los corpus subyacentes si se redistribuyen los pesos.
- El repositorio es grande (13,0 GB) por incluir múltiples componentes y formatos; hay que prever espacio en disco y tiempo de descarga.
- Los datos de rendimiento y de arquitectura detallada no están publicados en la model card; para detalles técnicos hay que consultar el paper y el repositorio de Stanza.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-fi
- Web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub: https://github.com/stanfordnlp/stanza
- Repositorio de modelos para Hugging Face: https://github.com/stanfordnlp/huggingface-models
