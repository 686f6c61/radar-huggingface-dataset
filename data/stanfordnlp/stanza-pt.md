# stanfordnlp/stanza-pt

## Resumen

Stanza-pt es el paquete de modelos lingüísticos de Stanza para portugués, desarrollado por el Stanford NLP Group. Stanza es una colección de herramientas de análisis lingüístico que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades nombradas, con modelos de última generación para múltiples idiomas. En este repositorio se publica la versión 1.16.0 del modelo para portugués, etiquetada como v1.16.0.

El modelo se distribuye a través de la librería `stanza` y se enmarca en la tarea de `token-classification`, aunque el paquete completo de Stanza para un idioma incluye varios componentes (tokenización, POS tagging, lematización, análisis de dependencias y NER) que se descargan y ejecutan de forma conjunta. Es relevante para pipelines de procesamiento del lenguaje natural en portugués que necesiten análisis morfosintáctico y extracción de entidades con una licencia permisiva (Apache 2.0).

El repositorio ocupa 27,2 GB, lo que refleja que contiene los pesos de todos los componentes del pipeline de Stanza para portugués, no un único modelo aislado. La información disponible no detalla la arquitectura interna de cada componente ni el número de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Portugues (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de la libreria Stanza (no se especifica formato alternativo) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura concreta de los componentes de Stanza para portugués. Stanza se describe como una colección de herramientas de análisis lingüístico que cubre desde texto bruto hasta análisis sintáctico y reconocimiento de entidades, lo que implica un pipeline con varios modelos especializados (tokenización, etiquetado morfosintáctico, lematización, análisis de dependencias y NER). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO.

El repositorio corresponde a la versión 1.16.0 del modelo, etiquetada como v1.16.0, y la model card indica que fue preparada automáticamente con `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`. No se mencionan innovaciones técnicas específicas en la información disponible.

## Capacidades

- Análisis lingüístico del portugués: tokenización, etiquetado de partes de la oración (POS), lematización, análisis de dependencias sintácticas y reconocimiento de entidades nombradas (NER).
- Procesamiento de texto bruto hasta representaciones sintácticas estructuradas.
- Tarea declarada en el pipeline: `token-classification`.
- Soporte multilingüe: no; el modelo está específicamente orientado al portugués (pt).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Extracción de entidades nombradas en textos en portugués: el modelo puede identificar personas, organizaciones, lugares y otras entidades en documentos, útil para indexación y búsqueda semántica en corpus portugueses.
- Análisis sintáctico para pipelines de NLP: permite obtener árboles de dependencias y etiquetas POS para tareas posteriores como resumen, traducción o análisis de sentimiento basado en estructura.
- Procesamiento de documentos legales o administrativos en portugués: la tokenización y el etiquetado morfosintáctico facilitan la normalización y el análisis de contratos, sentencias o formularios.
- Construcción de corpus anotados: el pipeline de Stanza puede generar anotaciones automáticas (POS, dependencias, NER) para entrenar o evaluar otros modelos en portugués.
- Análisis de redes sociales y reseñas: la lematización y el POS tagging ayudan a normalizar texto informal y extraer términos clave para análisis de opinión.
- Integración en sistemas de búsqueda y recuperación de información: el análisis lingüístico mejora la tokenización y la expansión de consultas en motores de búsqueda orientados a portugués.
- Preprocesamiento para modelos generativos: la segmentación y el etiquetado pueden alimentar pipelines de generación aumentada por recuperación (RAG) con corpus en portugués.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (27,2 GB) incluye todos los componentes del pipeline y no permite estimar la VRAM necesaria para un componente concreto.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la librería `stanza` (instalación vía pip) es la vía principal; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stanfordnlp/stanza-pt | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (libreria stanza) |
| Modelos comparables de NLP para portugues | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplica de forma directa al ser un pipeline de análisis lingüístico, pero no se dispone de evaluación de errores en la información proporcionada.
- Limitaciones de contexto o idioma: el modelo está orientado exclusivamente al portugués (pt); no se declara soporte para otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia; no se indican restricciones adicionales.
- Caveats para producción: el repositorio ocupa 27,2 GB, lo que implica requisitos de almacenamiento y descarga considerables; la model card indica que el repositorio se prepara automáticamente, por lo que conviene verificar la versión (v1.16.0) antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-pt
- Sitio web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos de Hugging Face: https://github.com/stanfordnlp/huggingface-models
