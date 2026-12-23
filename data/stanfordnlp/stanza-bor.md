# stanfordnlp/stanza-bor

## Resumen

Stanza-bor es el paquete de modelos lingüísticos de la suite Stanza de Stanford NLP para el idioma bororo (código ISO 639-3 `bor`), una lengua indígena hablada en Brasil. El repositorio contiene los modelos de etiquetado de tokens y análisis lingüístico (tokenización, lematización, POS tagging, análisis de dependencias y reconocimiento de entidades) entrenados específicamente para bororo dentro del pipeline `token-classification` de Stanza. Lo desarrolla el grupo Stanford NLP y se distribuye bajo licencia Apache 2.0.

El modelo es relevante porque el bororo es una lengua de bajos recursos con muy pocas herramientas de procesamiento del lenguaje natural disponibles; Stanza cubre más de 70 idiomas y este paquete permite integrar análisis morfosintáctico y NER en aplicaciones de documentación lingüística, preservación de lenguas indígenas o investigación tipológica. La versión publicada corresponde a la release 1.16.0 de Stanza, con un tamaño de repositorio de 0,4 GB y un total de 93 descargas en Hugging Face.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de Stanza (BiLSTM/transformer según pipeline) para tokenización, POS, dependencias y NER; no disponible el detalle exacto por componente |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa por frases/oraciones) |
| Tipos de cuantizacion | no disponible (pesos PyTorch del paquete Stanza) |
| Idiomas soportados | bororo (`bor`) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos Stanza (PyTorch `.pt`), empaquetados en el repositorio de 0,4 GB |

## Arquitectura y entrenamiento

Stanza es una colección de herramientas de análisis lingüístico que combina tokenización, lematización, etiquetado de partes de la oración, análisis sintáctico de dependencias y reconocimiento de entidades nombradas. Sus pipelines se basan en redes neuronales (arquitecturas BiLSTM y, en versiones más recientes, componentes transformer) entrenadas sobre corpus anotados por idioma. Para el bororo, el paquete `stanza-bor` incluye los modelos específicos entrenados sobre datos anotados de esa lengua dentro del proyecto Universal Dependencies y corpus propios de Stanford NLP.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO (no aplicables en un modelo de etiquetado). La versión del paquete es 1.16.0, etiquetada como `v1.16.0` en el repositorio, y el card se generó automáticamente mediante `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`.

## Capacidades

- Tokenización y segmentación de texto en bororo.
- Etiquetado de partes de la oración (POS tagging).
- Lematización.
- Análisis sintáctico de dependencias (dependency parsing).
- Reconocimiento de entidades nombradas (NER), según los componentes incluidos en el pipeline `token-classification`.
- Procesamiento por frases u oraciones dentro del pipeline estándar de Stanza.
- Integración con la librería Python `stanza` y con la interfaz de pipelines multilingües de Stanford NLP.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al bororo en este repositorio concreto (Stanza como suite cubre muchos idiomas, pero este paquete es monolingüe).

## Casos de uso

- Documentación y preservación de lenguas indígenas: uso de Stanza para anotar corpus de bororo con POS, dependencias y NER, facilitando la creación de corpus anotados y diccionarios.
- Investigación tipológica y lingüística de campo: extracción automática de estructuras sintácticas y entidades en textos bororo para estudios comparativos.
- Búsqueda y recuperación de información en corpus bororo: indexación de documentos con etiquetas morfosintácticas para búsquedas más precisas.
- Educación y materiales didácticos: generación de anotaciones gramaticales automáticas para materiales de enseñanza del bororo.
- Integración en pipelines de NLP multilingües: uso de Stanza como componente de análisis para el bororo dentro de flujos que procesan varios idiomas.
- Evaluación de modelos multilingües: banco de pruebas para medir el rendimiento de modelos de NLP en lenguas de bajos recursos.
- Anonimización o extracción de entidades en textos bororo: detección de nombres propios y lugares mediante NER en documentos históricos o etnográficos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio ocupa 0,4 GB, por lo que la inferencia en CPU es viable y en GPU el consumo es reducido (por debajo de 1-2 GB en la mayoría de configuraciones).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es más que suficiente; también funciona en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM, y en CPU sin problemas.
- Opciones de despliegue: librería Python `stanza` (PyTorch); no está pensado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo de pesos GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un pipeline de etiquetado sobre modelos pequeños, la latencia por frase es baja en CPU y muy baja en GPU.

## Comparativa con modelos similares

| Modelo | Idioma | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanza-bor | bororo | Token classification, POS, dependencias, NER | Apache 2.0 | Hugging Face (stanfordnlp/stanza-bor) |
| spaCy pipelines para lenguas de bajos recursos | variable | POS, dependencias, NER | MIT (spaCy) / variable por modelo | GitHub / Hugging Face |
| UDPipe (Universal Dependencies) | multilingüe, según UD | Tokenización, POS, dependencias | variable (MIT en herramientas) | GitHub / LINDAT |
| Stanza otros idiomas (p. ej. stanza-es) | español y otros | Pipeline completo | Apache 2.0 | Hugging Face |

No se dispone de comparativas cuantitativas de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo monolingüe para bororo; no debe usarse con otros idiomas.
- Al ser un modelo de etiquetado y no generativo, no produce texto ni responde preguntas.
- Riesgo de errores en tokenización, POS, dependencias y NER, especialmente en dominios distintos al corpus de entrenamiento.
- El bororo es una lengua de bajos recursos, por lo que la cobertura y calidad pueden ser inferiores a las de idiomas con más datos anotados.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías.
- El modelo card se generó automáticamente; no incluye detalles sobre composición del dataset ni métricas de evaluación.
- No se especifican sesgos conocidos en la información disponible.
- El repositorio tiene un tamaño de 0,4 GB, lo que incluye todos los componentes del pipeline; verificar los componentes realmente incluidos antes de integrarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-bor
- Sitio web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos de Hugging Face de Stanza: https://github.com/stanfordnlp/huggingface-models
