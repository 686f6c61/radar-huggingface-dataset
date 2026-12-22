# stanfordnlp/stanza-sq

## Resumen

Stanza es una colección de herramientas de análisis lingüístico para múltiples lenguas desarrollada por el Stanford NLP Group. Este repositorio concreto, `stanfordnlp/stanza-sq`, contiene el paquete de modelos de Stanza para el albanés (código ISO `sq`), orientado a tareas de procesamiento del lenguaje natural como tokenización, etiquetado morfosintáctico, lematización, análisis de dependencias y reconocimiento de entidades nombradas.

El repositorio se etiqueta en Hugging Face con el pipeline `token-classification` y la librería `stanza`, con licencia Apache 2.0, un tamaño aproximado de 2,5 GB y la versión 1.16.0 del paquete de modelos. No se trata de un modelo generativo de lenguaje, sino de un conjunto de modelos discriminativos especializados en análisis lingüístico, por lo que su utilidad principal es construir pipelines de NLP estructurado sobre texto en albanés.

Su relevancia radica en que el albanés es un idioma con recursos limitados en NLP; disponer de un paquete de análisis lingüístico completo, mantenido y con licencia permisiva facilita su uso en investigación y en producción para tareas de extracción de información, análisis sintáctico y anotación lingüística.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (paquete de modelos de Stanza para análisis lingüístico; la model card no detalla la arquitectura interna de cada componente) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Albanés (`sq`) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repositorio de la librería Stanza; tamaño aproximado de 2,5 GB) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna de los componentes del paquete. Stanza se describe como una colección de herramientas para el análisis lingüístico que abarca desde texto bruto hasta análisis sintáctico y reconocimiento de entidades. El repositorio corresponde a la versión 1.16.0 del paquete de modelos para albanés, etiquetado como `v1.16.0`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición de los datasets, el uso de técnicas de ajuste como RLHF o DPO, ni innovaciones técnicas específicas. La model card indica que el repositorio se generó automáticamente mediante `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`, con última actualización el 20 de diciembre de 2026.

## Capacidades

- Análisis lingüístico de texto en albanés: tokenización, segmentación de frases, etiquetado de partes de la oración y análisis morfológico.
- Lematización de palabras en albanés.
- Análisis de dependencias sintácticas.
- Reconocimiento de entidades nombradas (NER), coherente con la etiqueta `token-classification` del repositorio.
- Procesamiento por lotes de documentos de texto mediante la librería Stanza.
- Integración con el ecosistema Stanza y con Hugging Face a través de la librería `stanza`.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, modo de pensamiento ni capacidades multimodales (visión, audio).

## Casos de uso

- Extracción de entidades en documentos en albanés: usar el componente NER del paquete para identificar personas, organizaciones y lugares en noticias, contratos o informes, aprovechando que el modelo está entrenado específicamente para `sq`.
- Análisis sintáctico para investigación lingüística: aplicar el analizador de dependencias sobre corpus en albanés para estudiar estructuras gramaticales y construir treebanks anotados.
- Preprocesamiento para pipelines de NLP: tokenizar y lematizar texto en albanés antes de alimentar modelos de clasificación, búsqueda o recuperación de información, reduciendo el ruido morfológico.
- Indexación y búsqueda semántica en albanés: combinar la lematización con motores de búsqueda para normalizar variantes flexivas y mejorar la recuperación de documentos.
- Anotación automática de corpus: generar etiquetas morfosintácticas y de dependencias para entrenar o validar modelos posteriores en un idioma con recursos escasos.
- Análisis de opiniones y contenido en redes sociales en albanés: segmentar y etiquetar textos informales para tareas posteriores de clasificación de sentimiento o detección de temas.
- Enriquecimiento de bases de datos documentales: extraer entidades y relaciones sintácticas de archivos en albanés para poblar grafos de conocimiento o sistemas de gestión documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa aproximadamente 2,5 GB, lo que da una referencia del espacio en disco necesario, pero no de la VRAM en tiempo de ejecución.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; al tratarse de modelos de análisis lingüístico de tamaño moderado, es habitual que puedan ejecutarse en CPU, pero no se confirma en la información disponible.
- Opciones de despliegue: librería Stanza (Python) y carga desde Hugging Face mediante la librería `stanza`. No se dispone de información sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Idioma | Tipo de tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanfordnlp/stanza-sq | Albanés (`sq`) | Análisis lingüístico completo (tokenización, POS, lematización, dependencias, NER) | Apache 2.0 | Hugging Face y librería Stanza |
| Otros paquetes de Stanza para lenguas eslavas o romance | Otros idiomas | Análisis lingüístico completo | Apache 2.0 | Hugging Face y librería Stanza |
| Modelos NER específicos para albanés | Albanés (`sq`) | Reconocimiento de entidades | No disponible | No disponible |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al estar entrenado sobre datos en albanés, puede reflejar sesgos presentes en las fuentes utilizadas.
- No se dispone de información sobre tasas de alucinación ni sobre métricas de precisión por tarea.
- El paquete está limitado al albanés (`sq`); no cubre otros idiomas.
- La licencia Apache 2.0 permite uso comercial con atribución, pero se recomienda revisar los términos completos antes de integrarlo en productos.
- No se dispone de información sobre el contexto máximo procesable ni sobre el rendimiento en dominios especializados (jurídico, médico, técnico).
- El repositorio se genera automáticamente; conviene verificar la versión (`v1.16.0`) y la fecha de actualización antes de fijar una dependencia en producción.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-sq
- Web oficial de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos para Hugging Face: https://github.com/stanfordnlp/huggingface-models
