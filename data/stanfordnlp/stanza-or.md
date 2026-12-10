# stanfordnlp/stanza-or

## Resumen

Stanza-or es el paquete de modelos lingüísticos de Stanza para el odia (oriya), una lengua indoaria hablada principalmente en el estado de Odisha (India) por unos 35 millones de personas. Lo desarrolla el Stanford NLP Group y forma parte de la colección Stanza, una suite de herramientas de análisis lingüístico que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades nombradas. El repositorio se publica bajo licencia Apache 2.0 y la versión empaquetada es la 1.16.0.

No se trata de un modelo generativo ni de un LLM, sino de un conjunto de modelos de etiquetado (token-classification) entrenados específicamente para tareas de procesamiento del lenguaje natural sobre texto en odia. El pipeline declarado en Hugging Face es `token-classification`, y la librería asociada es `stanza`. Su relevancia actual reside en que proporciona una cadena de análisis lingüístico completa para un idioma de bajos recursos, algo poco frecuente en el ecosistema open source.

El tamaño del repositorio es de 1,5 GB, lo que refleja el empaquetado de varios modelos (tokenizador, lematizador, etiquetador POS, parser de dependencias y NER) junto con sus vocabularios y embeddings. La model card es automática y no detalla arquitectura interna ni datos de entrenamiento, por lo que muchos parámetros técnicos deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelos de etiquetado tipo BiLSTM/transformer dentro del pipeline Stanza; la model card no lo especifica) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos PyTorch nativos, sin versiones GGUF publicadas) |
| Idiomas soportados | odia (codigo `or`) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (empaquetado propio de Stanza sobre PyTorch; el repo pesa 1,5 GB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura concreta. Stanza, como framework, utiliza tradicionalmente redes neuronales recurrentes (BiLSTM) con embeddings de palabras y caracteres para sus procesadores, y en versiones recientes incorpora componentes basados en transformers. El repositorio `stanza-or` agrupa los procesadores entrenados para el odia: segmentación de frases, tokenización, lematización, etiquetado morfosintáctico (UPOS/XPOS), análisis de dependencias y reconocimiento de entidades nombradas.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del corpus (probablemente derivado de treebanks como Universal Dependencies y corpus anotados de odia), ni sobre el uso de técnicas de alineación o ajuste fino supervisado. Tampoco se documentan innovaciones técnicas específicas para este paquete. La model card indica únicamente que se generó automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`.

## Capacidades

- Tokenización y segmentación de frases en texto en odia.
- Lematización de formas superficiales a su lema.
- Etiquetado morfosintáctico (part-of-speech tagging) con conjuntos UPOS y XPOS.
- Análisis de dependencias sintácticas (dependency parsing).
- Reconocimiento de entidades nombradas (NER) sobre texto en odia.
- Análisis lingüístico por pipeline completo desde texto crudo.
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No dispone de tool calling ni capacidades de agente.
- No es multimodal (sin visión ni audio).
- Capacidad multilingüe limitada al odia en este paquete concreto.

## Casos de uso

- Preprocesado lingüístico para pipelines de NLP en odia: usar el tokenizador y el etiquetador POS como primer paso antes de tareas downstream como clasificación de texto o análisis de sentimiento, aprovechando que Stanza ofrece una cadena unificada y reproducible.
- Extracción de entidades en documentos administrativos en odia: aplicar el procesador NER para identificar nombres de personas, organizaciones y lugares en textos oficiales, facilitando la indexación y búsqueda.
- Construcción de corpus anotados: emplear el lematizador y el parser de dependencias para generar anotaciones automáticas que sirvan como base para revisión humana o para ampliar treebanks de odia.
- Análisis sintáctico para investigación lingüística: obtener árboles de dependencias sobre corpus en odia para estudios de estructura gramatical, orden de constituyentes o fenómenos morfosintácticos.
- Normalización y enriquecimiento de datos para motores de búsqueda: lematizar y etiquetar consultas y documentos en odia para mejorar la coincidencia semántica en sistemas de recuperación de información.
- Sistemas de traducción asistida: usar la segmentación y el etiquetado morfosintáctico como preprocesado para un traductor neuronal odia-inglés, mejorando la alineación de unidades lingüísticas.
- Accesibilidad y procesamiento de voz a texto: aplicar el pipeline sobre transcripciones en odia para añadir puntuación, lemas y entidades, enriqueciendo el texto transcrito antes de su publicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el paquete completo pesa 1,5 GB en disco, por lo que la inferencia en CPU es viable con unos pocos GB de RAM.
- GPU recomendadas: no se especifican; al tratarse de modelos de etiquetado de tamaño moderado, una GPU consumer como una RTX 3060 o superior es más que suficiente, y la CPU es una opción realista.
- Cabe en GPU consumer: sí, cualquier GPU con 4-8 GB de VRAM es suficiente para el pipeline completo.
- Opciones de despliegue: la librería Stanza (Python) es la vía principal; también es posible cargar los procesadores a través de la integración de Stanza en Hugging Face. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo generativo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Idioma | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanfordnlp/stanza-or | Odia | Pipeline lingüístico completo (POS, dependencias, NER, lema) | Apache 2.0 | Hugging Face |
| spaCy (modelos para lenguas indoarias) | Variable | POS, dependencias, NER | MIT (librería) | Descarga vía pip |
| Stanza para otros idiomas indoarios (p. ej. hindi) | Hindi | Pipeline lingüístico completo | Apache 2.0 | Hugging Face |
| IndicNLP / modelos específicos para odia | Odia | Tareas varias (POS, NER) | Variable | Repositorios académicos |

La comparación directa con alternativas para odia es limitada porque pocos proyectos ofrecen un pipeline tan completo con licencia permisiva. Stanza se distingue por su cobertura de tareas y su integración en un único framework, mientras que spaCy requiere modelos específicos por idioma y su cobertura del odia es menor. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- La model card es automática y no documenta sesgos ni evaluación de calidad; se desconoce el rendimiento real en dominios distintos al corpus de entrenamiento.
- Riesgo de errores en textos informales, con ortografía no estándar o mezcla de lenguas (code-mixing), habitual en redes sociales.
- El modelo está entrenado únicamente para odia; no debe esperarse un comportamiento correcto en otras lenguas.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las licencias de los corpus subyacentes si redistribuye derivados.
- No es un modelo generativo: no puede emplearse para tareas de generación, resumen ni diálogo.
- La longitud de contexto no está documentada; para documentos muy largos conviene segmentar manualmente.
- El repositorio se actualiza con frecuencia (última actualización en diciembre de 2026); conviene fijar la versión 1.16.0 para reproducibilidad.
- No hay garantías de mantenimiento a largo plazo por parte del Stanford NLP Group más allá de las actualizaciones habituales de Stanza.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-or
- Sitio web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos para Hugging Face: https://github.com/stanfordnlp/huggingface-models
