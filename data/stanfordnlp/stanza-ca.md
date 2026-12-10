# stanfordnlp/stanza-ca

## Resumen

Stanza-ca es el paquete de modelos lingüísticos del proyecto Stanza (Stanford NLP) para el catalán. No se trata de un modelo generativo único, sino de una colección de modelos de análisis lingüístico que cubren el pipeline completo: tokenización, lematización, etiquetado POS, análisis morfológico, dependencias sintácticas y reconocimiento de entidades nombradas (NER). El repositorio corresponde a la versión 1.16.0 del proyecto.

Stanza es una librería de código abierto desarrollada por el Stanford NLP Group que proporciona herramientas de análisis lingüístico para más de 70 idiomas. Cada idioma se distribuye como un repositorio independiente en Hugging Face con los pesos de los modelos neuronales entrenados específicamente para ese idioma. El paquete catalán incluye modelos basados en redes neuronales (BiLSTM y transformers) para las tareas del pipeline.

La relevancia de este paquete radica en que ofrece un pipeline de NLP clásico completo y listo para usar en catalán, con licencia Apache 2.0, lo que lo hace adecuado tanto para investigación como para producción. Es especialmente útil para tareas de procesamiento lingüístico estructurado (análisis sintáctico, NER, lematización) donde no se necesita generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline neuronal multi-modelo (BiLSTM y transformers por tarea) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa a nivel de frase/oración) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | catalán (ca) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (pt), gestionado por la librería Stanza |
| Tamano del repositorio | 5.0 GB |

## Arquitectura y entrenamiento

Stanza utiliza un pipeline de modelos neuronales encadenados. Para el catalán, el paquete incluye modelos de tokenización y segmentación de frases, etiquetado POS y rasgos morfológicos, lematización, análisis de dependencias y NER. Los modelos se basan en arquitecturas BiLSTM con embeddings de palabras y, en versiones recientes, en modelos transformer preentrenados ajustados para cada tarea. El pipeline se ejecuta de forma secuencial: cada componente consume la salida del anterior.

Los detalles concretos sobre el número de tokens de entrenamiento, la composición del corpus catalán (probablemente basado en treebanks como Universal Dependencies y AnCora) y si se aplicaron técnicas de ajuste fino específicas no están disponibles en la información proporcionada. La model card indica que los modelos se generan automáticamente mediante el script `hugging_stanza.py`, lo que sugiere un proceso de empaquetado reproducible a partir de los modelos oficiales del proyecto Stanza.

## Capacidades

- Tokenización y segmentación de frases en catalán.
- Etiquetado de partes de la oración (POS) y rasgos morfológicos (género, número, tiempo verbal, etc.).
- Lematización de formas superficiales a lemas.
- Análisis de dependencias sintácticas (árboles de dependencias).
- Reconocimiento de entidades nombradas (NER): personas, organizaciones, lugares, etc.
- Procesamiento por lotes de texto mediante la API de Stanza.
- Integración con la librería Stanza para pipelines multilingües.
- No soporta generación de texto, razonamiento, código ni tool calling (no es un modelo generativo).

## Casos de uso

- Análisis sintáctico de corpus catalanes: permite obtener árboles de dependencias y etiquetas POS para investigación lingüística o construcción de treebanks anotados automáticamente.
- Extracción de entidades nombradas en documentos: útil para indexar noticias, informes o textos legales en catalán identificando personas, organizaciones y localizaciones.
- Preprocesamiento para pipelines de NLP downstream: la lematización y el etiquetado POS sirven como entrada para sistemas de búsqueda, clasificación o sistemas de preguntas y respuestas basados en reglas.
- Normalización y enriquecimiento de datos textuales: en la construcción de bases de datos documentales en catalán, el pipeline permite anotar y estructurar el contenido.
- Análisis de opiniones y reseñas: combinado con modelos de sentimiento, el etiquetado POS y las dependencias facilitan la extracción de aspectos y opiniones en catalán.
- Herramientas educativas de análisis gramatical: el pipeline puede alimentar aplicaciones que muestren la estructura gramatical de frases catalanas a estudiantes.
- Procesamiento de documentos administrativos catalanes: para tareas de extracción de información estructurada en el sector público, donde el catalán es idioma oficial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 5.0 GB, pero el consumo en memoria depende de los modelos cargados simultáneamente. En CPU es viable para procesamiento por lotes.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM puede ejecutar el pipeline completo; para alto throughput se recomienda una GPU moderna (RTX 3090, A100, etc.).
- Cabe en GPU de consumo: sí, en la mayoría de GPU consumer con suficiente VRAM (por ejemplo, RTX 3060 en adelante), aunque también funciona en CPU.
- Opciones de despliegue: la librería Stanza (Python) es la vía principal; se puede integrar en servicios mediante FastAPI o similar. No está pensado para vLLM, llama.cpp u Ollama (no es un modelo generativo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Tareas | Licencia | Contexto | Disponibilidad |
|---|---|---|---|---|---|
| Stanza-ca | Catalán | Pipeline completo (POS, dependencias, NER, lematización) | Apache 2.0 | Nivel de frase | Hugging Face / Stanza |
| spaCy ca | Catalán | Pipeline completo (POS, dependencias, NER) | MIT (modelos) | Nivel de documento | spaCy models |
| FreeLing | Catalán (entre otros) | Análisis lingüístico completo | GPL/LGPL | Nivel de frase | FreeLing |
| UDPipe | Catalán (entre otros) | Tokenización, POS, dependencias | MPL 2.0 | Nivel de frase | LINDAT |

Stanza-ca se distingue por su integración con el ecosistema de Stanford NLP y su licencia permisiva Apache 2.0, aunque su rendimiento concreto frente a spaCy o UDPipe no está documentado en la información disponible.

## Limitaciones y advertencias

- Modelo especializado en análisis lingüístico, no en generación de texto ni razonamiento; no debe usarse para tareas generativas.
- El rendimiento en catalán depende de la calidad y dominio de los datos de entrenamiento; puede degradarse en textos muy informales, dialectales o con errores ortográficos.
- Riesgo de errores en la anotación (POS, dependencias, NER) en frases ambiguas o largas; se recomienda validación en el dominio de aplicación.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribución.
- El repositorio tiene 5.0 GB, lo que puede ser un inconveniente para despliegues con restricciones de almacenamiento.
- No se proporcionan datos sobre sesgos específicos del corpus catalán utilizado.
- La model card indica que el repositorio se genera automáticamente; la documentación sobre hiperparámetros y datos de entrenamiento es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-ca
- Web oficial de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos para Hugging Face: https://github.com/stanfordnlp/huggingface-models
