# stanfordnlp/stanza-my

## Resumen

Stanza-my es el paquete de modelos de procesamiento del lenguaje natural que el proyecto Stanza (Stanford NLP Group) publica para el idioma birmano (myanmar). No se trata de un modelo generativo ni de un LLM, sino de un conjunto de modelos especializados de etiquetado secuencial (token classification) que cubren el pipeline lingüístico completo de Stanza: tokenización, segmentación de frases, lematización, etiquetado morfosintáctico (POS), análisis de dependencias y reconocimiento de entidades nombradas.

El modelo se distribuye a través de la librería `stanza` y se invoca con la API estándar del proyecto (`stanza.Pipeline("my")`). El repositorio pesa unos 3,0 GB y contiene los pesos de todos los componentes del pipeline para este idioma, empaquetados en el formato propio de Stanza (modelos serializados de PyTorch, no safetensors ni GGUF).

Es relevante para quien necesite análisis lingüístico estructurado de textos en birmano dentro de aplicaciones de NLP clásico (extracción de entidades, parsing sintáctico, anotación de corpus), un idioma con recursos escasos frente a los grandes modelos multilingües. La versión del modelo es la 1.16.0, con licencia Apache 2.0, lo que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos de etiquetado secuencial basados en redes neuronales profundas (BiLSTM y variantes con embeddings contextuales) del pipeline Stanza |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa documento completo mediante segmentación en frases) |
| Tipos de cuantizacion | no disponible (pesos en formato nativo de Stanza/PyTorch) |
| Idiomas soportados | birmano (my) |
| Licencia | Apache 2.0 |
| Formato de pesos | formato propio de Stanza (modelos PyTorch serializados, `.pt`), no safetensors ni GGUF |
| Tamano del repositorio | 3,0 GB |
| Version del modelo | 1.16.0 |
| Libreria | stanza |
| Pipeline HF | token-classification |

## Arquitectura y entrenamiento

Stanza es una colección de herramientas de análisis lingüístico que encadena varios modelos neuronales especializados. Para cada idioma, el pipeline incluye componentes independientes para tokenización, segmentación de frases, lematización, POS tagging, morfología, dependencias y NER. La arquitectura subyacente combina redes recurrentes (BiLSTM) con embeddings de palabras y de caracteres, y en las versiones más recientes incorpora embeddings contextuales de transformers para mejorar la precisión en tareas de etiquetado.

Los detalles concretos de entrenamiento para el paquete birmano (número de tokens, composición del corpus, uso de anotaciones del Universal Dependencies, técnicas de aumento de datos o ajuste fino) no están recogidos en la model card disponible. La model card indica únicamente que el repositorio se generó automáticamente con el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models` y que corresponde a la versión 1.16.0 del proyecto.

## Capacidades

- Tokenización y segmentación de frases en texto birmano.
- Lematización de palabras.
- Etiquetado morfosintáctico (POS) según el esquema Universal Dependencies.
- Análisis de dependencias sintácticas.
- Reconocimiento de entidades nombradas (NER).
- Procesamiento de documentos completos mediante segmentación previa en frases.
- Integración con la API de Stanza en Python para pipelines de anotación.
- No incluye generación de texto, razonamiento, código ni capacidades multimodales.
- No soporta tool calling ni razonamiento agéntico multi-paso.

## Casos de uso

- Anotación de corpus en birmano: permite generar automáticamente capas de POS, dependencias y NER sobre corpus lingüísticos o de investigación, acelerando la creación de datasets anotados.
- Extracción de entidades en documentos: útil para identificar nombres de personas, organizaciones y lugares en textos birmanos, por ejemplo en prensa o documentos administrativos.
- Análisis sintáctico para estudios lingüísticos: el parsing de dependencias facilita investigaciones sobre estructura gramatical del birmano.
- Preprocesado para pipelines de NLP posteriores: la tokenización y segmentación de frases sirven como etapa previa a sistemas de búsqueda, clasificación o traducción.
- Indexación y búsqueda de texto birmano: la lematización y el etiquetado permiten construir índices más robustos que la coincidencia exacta de cadenas.
- Enriquecimiento de bases de datos documentales: anotación automática de metadatos lingüísticos en repositorios de textos birmanos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 3,0 GB, por lo que se recomienda al menos 6-8 GB de RAM libre para cargar todos los componentes en memoria.
- Inferencia en CPU viable para volúmenes moderados; GPU opcional para acelerar el procesamiento por lotes.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM (RTX 3060, RTX 4090, A100, H100) si se procesan lotes grandes.
- Cabe en GPU de consumo (RTX 3060 y superiores) con holgura.
- Despliegue mediante la librería `stanza` en Python; no está pensado para vLLM, llama.cpp, Ollama ni TGI, que requieren formatos de pesos distintos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Idioma | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| Stanza-my | birmano | Pipeline de etiquetado (token classification, parsing, NER) | Apache 2.0 | Hugging Face, librería stanza |
| spaCy (modelos para birmano) | birmano | Pipeline de etiquetado | MIT (librería); modelos variables | No hay modelo oficial entrenado para birmano en el catálogo estándar |
| UDPipe (modelos UD) | multilingüe | Tokenización, POS, parsing | CC BY-NC-SA en muchos modelos | Disponible vía LINDAT |
| Stanza multilingüe (otros paquetes) | varios | Pipeline de etiquetado | Apache 2.0 | Hugging Face |

La comparación cuantitativa de rendimiento con estas alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en análisis lingüístico; no genera texto ni responde preguntas.
- Rendimiento dependiente de la calidad y dominio del corpus de entrenamiento; puede degradarse en registros muy distintos (redes sociales, texto histórico).
- Riesgo de errores en la segmentación de palabras y frases en birmano, idioma sin separadores explícitos claros, lo que puede propagar errores a etapas posteriores del pipeline.
- Posibles sesgos heredados de los corpus de anotación utilizados (dominio, género textual, variedades dialectales).
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los corpus subyacentes si se redistribuyen datos derivados.
- El formato de pesos es específico de Stanza, lo que limita su uso fuera de esa librería.
- No dispone de mecanismos de cuantización estándar ni de despliegue en servidores de inferencia de LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stanfordnlp/stanza-my
- Web del proyecto Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos para Hugging Face: https://github.com/stanfordnlp/huggingface-models
