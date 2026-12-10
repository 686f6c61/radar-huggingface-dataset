# stanfordnlp/stanza-gv

## Resumen

Stanza-gv es el paquete de modelos lingüísticos de Stanza para el manés (gaélico de la isla de Man, código ISO `gv`). Stanza es una colección de herramientas desarrollada por el Stanford NLP Group para el análisis lingüístico de más de 70 idiomas, que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades. Este repositorio concreto contiene los pesos de la versión 1.16.0 del pipeline de manés, empaquetados para su uso con la librería `stanza`.

El modelo resuelve el problema del procesamiento del lenguaje natural para una lengua celta minoritaria con recursos limitados: segmentación de frases y palabras, etiquetado morfosintáctico (POS), lematización, análisis de dependencias y reconocimiento de entidades nombradas. No es un modelo generativo ni un LLM, sino un conjunto de clasificadores de tokens y analizadores entrenados específicamente para este idioma.

Su relevancia actual es doble: por un lado, permite incorporar el manés a pipelines de investigación lingüística y de documentación de lenguas minoritarias; por otro, sirve como referencia de cómo se empaquetan y distribuyen modelos de NLP clásico (no neuronales de gran escala) con licencia permisiva Apache 2.0. El repositorio ocupa 2,8 GB, lo que refleja que incluye varios componentes del pipeline (tokenizador, tagger, lematizador, parser y NER) más que un único modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline Stanza (tokenización, POS, lematización, dependencias y NER basados en redes neuronales recurrentes y transductores) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | manés (gv) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos propios de Stanza (serializados con PyTorch), distribuidos vía la librería `stanza`; no se ofrece GGUF ni safetensors estándar |

## Arquitectura y entrenamiento

Stanza emplea una arquitectura de pipeline en la que cada tarea se resuelve con un modelo neuronal independiente: tokenización y segmentación de frases con redes BiLSTM, etiquetado POS y morfológico con BiLSTM sobre representaciones de palabras y caracteres, lematización con un modelo de edición/secuencia, análisis de dependencias con un parser de transiciones o gráfico basado en BiLSTM, y NER con un etiquetador de secuencias. Los detalles exactos de la configuración para manés no se publican en la model card.

El entrenamiento se realizó sobre los corpus anotados disponibles para manés en el ecosistema Universal Dependencies y otros recursos del proyecto Stanza. La model card no especifica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste fino adicionales. El modelo se etiqueta como versión 1.16.0 y el repositorio se actualizó por última vez en diciembre de 2026, lo que indica mantenimiento continuado dentro del ciclo de releases de Stanza.

## Capacidades

- Tokenización y segmentación de frases en texto en manés.
- Etiquetado morfosintáctico (POS) y rasgos morfológicos.
- Lematización de formas flexionadas.
- Análisis de dependencias sintácticas (árboles de dependencias).
- Reconocimiento de entidades nombradas (NER).
- Integración con la librería `stanza` y su API de pipeline.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al manés; no cubre otros idiomas.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Documentación y revitalización del manés: el pipeline permite anotar corpus textuales en manés con POS, lemas y dependencias para construir recursos lingüísticos digitales y diccionarios anotados.
- Investigación en lingüística de lenguas celtas: los árboles de dependencias y el etiquetado morfológico facilitan estudios comparativos sobre sintaxis y morfología del gaélico de Man.
- Preprocesamiento para búsqueda y recuperación: la tokenización y lematización permiten normalizar texto en manés antes de indexarlo en motores de búsqueda o sistemas de recuperación de información.
- Extracción de entidades en textos históricos o literarios: el componente NER identifica nombres propios, lugares y organizaciones en corpus digitalizados en manés.
- Construcción de treebanks y corpus anotados: el modelo puede generar anotaciones automáticas que luego se corrigen manualmente, acelerando la creación de corpus para Universal Dependencies.
- Enseñanza asistida de la lengua: herramientas didácticas que analizan frases en manés y muestran su estructura gramatical, útil para estudiantes y docentes.
- Integración en pipelines de NLP para lenguas minoritarias: sirve como componente de análisis lingüístico dentro de sistemas mayores que procesan texto en manés junto con otros idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; al tratarse de modelos BiLSTM de tamaño moderado, es probable que quepa en GPUs con 4-8 GB de VRAM, pero no se confirma en la documentación.
- GPU recomendadas: no disponible; el pipeline puede ejecutarse en CPU, aunque el rendimiento será menor.
- Cabe en GPU de consumo: probablemente sí (GTX 1660, RTX 3060 o superiores), aunque no hay datos oficiales.
- Opciones de despliegue: librería `stanza` (PyTorch); no se ofrece soporte nativo para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanfordnlp/stanza-gv | Manés (gv) | Tokenización, POS, lemas, dependencias, NER | Apache 2.0 | Hugging Face, librería stanza |
| spaCy (modelos para lenguas celtas) | Varios (gaélico escocés, irlandés) | Tokenización, POS, dependencias, NER | MIT (código) / modelos con licencias variables | pip, Hugging Face |
| UDPipe (modelos Universal Dependencies) | Más de 70 idiomas, incluido manés si existe treebank | Tokenización, POS, lemas, dependencias | Modelos con licencias variables según treebank | LINDAT, GitHub |

La comparación directa con spaCy o UDPipe es aproximada, ya que la cobertura específica para manés varía y no se dispone de métricas comparativas publicadas en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en una única lengua (manés); no es utilizable para otros idiomas.
- No es un modelo generativo: no produce texto libre, no responde a preguntas ni ejecuta instrucciones.
- Riesgo de errores en textos con ortografía no estándar, dialectos o dominio histórico, dado el limitado corpus de entrenamiento disponible para el manés.
- La cobertura del NER puede ser baja por escasez de datos anotados en esta lengua.
- No se documentan sesgos específicos, pero al entrenarse sobre corpus limitados puede reflejar los sesgos de las fuentes utilizadas.
- Licencia Apache 2.0 permite uso comercial y modificación, pero conviene revisar las licencias de los corpus subyacentes si se redistribuyen los pesos.
- El tamaño del repositorio (2,8 GB) puede dificultar su despliegue en entornos con almacenamiento limitado.
- No hay garantías de mantenimiento futuro ni de soporte oficial más allá del ciclo de releases de Stanza.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/stanfordnlp/stanza-gv)
- [Sitio web de Stanza](https://stanfordnlp.github.io/stanza)
- [Repositorio GitHub de Stanza](https://github.com/stanfordnlp/stanza)
- [Repositorio de modelos de Hugging Face de Stanza](https://github.com/stanfordnlp/huggingface-models)
