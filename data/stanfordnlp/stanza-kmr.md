# stanfordnlp/stanza-kmr

## Resumen

Stanza-kmr es el paquete de modelos de procesamiento del lenguaje natural de la suite Stanza de la Universidad de Stanford, especializado en kurdo del norte (kmr). Incluye los componentes necesarios para el análisis lingüístico completo de este idioma: tokenización, etiquetado morfosintáctico (POS), lematización, análisis de dependencias y reconocimiento de entidades nombradas. El repositorio se publica bajo la etiqueta `token-classification` y la librería `stanza`.

El modelo se distribuye como un paquete de pesos de 3,3 GB que contiene varios modelos neuronales entrenados específicamente para kurdo del norte, un idioma de la familia iraní occidental con recursos limitados en el ecosistema NLP. La versión actual es la 1.16.0 y el repositorio se actualiza periódicamente mediante un proceso automatizado (`hugging_stanza.py`).

Su relevancia radica en que proporciona una cadena de análisis lingüístico lista para usar en un idioma con escasa cobertura en herramientas NLP convencionales, bajo licencia Apache 2.0 y con integración directa en la librería Stanza, lo que facilita su uso en pipelines de investigación y aplicaciones de procesamiento de texto en kurdo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (paquete de modelos neuronales de Stanza; la model card no detalla la arquitectura interna) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Kurdo del norte (kmr) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de la librería Stanza (paquete de 3,3 GB en el repositorio) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna de los modelos que componen el paquete Stanza para kurdo del norte. Stanza es una colección de herramientas de análisis lingüístico que combina modelos neuronales para diferentes tareas (tokenización, POS, lematización, dependencias y NER) dentro de un pipeline unificado. No se especifican en la información disponible el número de parámetros, los datos de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas de ajuste como RLHF o DPO.

El repositorio corresponde a la versión 1.16.0 del modelo, etiquetada como `v1.16.0`, y fue generado automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`. La última actualización registrada es del 10 de diciembre de 2026.

## Capacidades

- Análisis lingüístico completo de texto en kurdo del norte (kmr): tokenización, segmentación de frases y palabras.
- Etiquetado morfosintáctico (POS tagging) y lematización.
- Análisis de dependencias sintácticas.
- Reconocimiento de entidades nombradas (NER), según la clasificación del repositorio como `token-classification`.
- Procesamiento de texto crudo de entrada a análisis estructurado de salida.
- Integración con la librería Stanza y su ecosistema de pipelines.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso ni modos especiales como thinking.

## Casos de uso

- Análisis lingüístico para investigación en kurdo del norte: el paquete permite obtener anotaciones morfosintácticas y sintácticas de corpus en kmr, útil para estudios de lingüística computacional y comparada en un idioma con recursos escasos.
- Construcción de corpus anotados: se puede usar Stanza para generar automáticamente anotaciones POS, lemas y dependencias sobre grandes volúmenes de texto en kurdo, acelerando la creación de recursos lingüísticos.
- Extracción de entidades nombradas en documentos en kurdo: el componente NER permite identificar personas, organizaciones y lugares en textos periodísticos o administrativos en kmr.
- Preprocesamiento para pipelines de búsqueda y recuperación: la tokenización y lematización facilitan la normalización de texto en kurdo antes de indexar documentos en motores de búsqueda.
- Análisis de sentimiento y clasificación de textos en kurdo: las representaciones lingüísticas generadas por Stanza pueden servir como características de entrada para modelos downstream de clasificación.
- Traducción automática asistida: el análisis de dependencias y lematización puede mejorar la calidad de sistemas de traducción en idiomas de bajos recursos al proporcionar estructuras sintácticas explícitas.
- Educación y herramientas de aprendizaje de idiomas: las anotaciones morfosintácticas permiten construir aplicaciones que expliquen la estructura gramatical de frases en kurdo del norte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 3,3 GB, lo que da una referencia del espacio en disco necesario, pero no se especifica la VRAM requerida en ejecución.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la librería Stanza (instalación vía pip) es el mecanismo de uso previsto; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Stanza cubre múltiples idiomas con paquetes específicos por lengua, pero no se han facilitado datos de rendimiento ni comparativas con otras herramientas NLP para kurdo del norte.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluación de sesgos para kurdo del norte.
- Riesgo de alucinación: no aplica en el mismo sentido que en modelos generativos, pero los errores de etiquetado y análisis pueden propagarse en pipelines downstream.
- Cobertura limitada a un único idioma (kmr); no debe usarse con otros idiomas o variantes del kurdo sin verificar el soporte.
- La información sobre arquitectura, parámetros y contexto es inexistente en la documentación disponible, lo que dificulta estimar el rendimiento y los requisitos de recursos.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con las obligaciones habituales de atribución y aviso de licencia.
- El repositorio se actualiza de forma automatizada; conviene fijar la versión (v1.16.0) en entornos de producción para garantizar reproducibilidad.
- No se especifican requisitos de hardware ni latencias, por lo que la planificación de despliegue en producción requiere pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-kmr
- Web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos de Hugging Face de Stanza: https://github.com/stanfordnlp/huggingface-models
