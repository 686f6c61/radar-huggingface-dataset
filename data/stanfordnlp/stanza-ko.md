# stanfordnlp/stanza-ko

## Resumen

Stanza-ko es el paquete de modelos lingüísticos de Stanza para el idioma coreano, desarrollado por el Stanford NLP Group. Stanza es una colección de herramientas de análisis lingüístico que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades nombradas, y este repositorio contiene los modelos entrenados específicamente para coreano en la versión 1.16.0 del proyecto.

El modelo se distribuye como un pipeline de procesamiento lingüístico completo (tokenización, etiquetado POS, lematización, análisis de dependencias y NER) y no como un modelo generativo de lenguaje. Su relevancia radica en que ofrece análisis lingüístico de alta precisión para coreano con una licencia permisiva (Apache 2.0) y una integración directa con la librería Stanza, lo que lo hace adecuado para tareas de procesamiento de lenguaje natural estructurado en producción.

El repositorio ocupa 6,0 GB, lo que refleja el conjunto de pesos y recursos necesarios para el pipeline completo de coreano. La información disponible no detalla la arquitectura interna de cada componente ni el número de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline de modelos de etiquetado de tokens y análisis sintáctico; detalles internos no especificados) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (distribuido como paquete de la librería Stanza; el repo ocupa 6,0 GB) |

## Arquitectura y entrenamiento

La información disponible no especifica la arquitectura interna de los componentes del pipeline de Stanza para coreano. Stanza, como proyecto, combina modelos de etiquetado de tokens (token-classification) y análisis sintáctico de dependencias, pero la model card no detalla si se emplean arquitecturas basadas en transformers, BiLSTM o una combinación, ni el número de parámetros de cada componente.

Tampoco se proporcionan datos sobre el corpus de entrenamiento, el número de tokens utilizados, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. La model card únicamente indica que el paquete corresponde a la versión 1.16.0 del proyecto Stanza y que fue preparado automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`.

## Capacidades

- Tokenización de texto en coreano.
- Etiquetado de partes de la oración (POS tagging).
- Lematización.
- Análisis sintáctico de dependencias.
- Reconocimiento de entidades nombradas (NER).
- Procesamiento de texto crudo hasta análisis lingüístico estructurado.
- Integración con la librería Stanza y su pipeline de procesamiento.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.

## Casos de uso

- Análisis lingüístico de corpus en coreano: el pipeline permite procesar textos crudos y obtener tokenización, POS, lematización y dependencias sintácticas para estudios lingüísticos o investigación académica.
- Extracción de entidades nombradas en documentos coreanos: el componente NER permite identificar personas, organizaciones y lugares en textos para tareas de indexación o extracción de información.
- Preprocesamiento para pipelines de NLP: los resultados de tokenización, POS y lematización sirven como entrada para modelos posteriores de clasificación, búsqueda o análisis de sentimiento en coreano.
- Construcción de bases de conocimiento: el análisis de dependencias y el NER facilitan la extracción de relaciones y entidades para alimentar grafos de conocimiento.
- Anonimización y moderación de contenido: el etiquetado de entidades permite localizar y tratar datos sensibles en textos coreanos antes de su publicación o almacenamiento.
- Análisis de opiniones y reseñas: la lematización y el etiquetado POS permiten normalizar texto coreano para tareas de análisis de sentimiento o extracción de aspectos.
- Enriquecimiento de motores de búsqueda: la tokenización y el análisis morfosintáctico mejoran la indexación y la recuperación de documentos en coreano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 6,0 GB, pero no se detalla el desglose por componente ni el consumo en inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la librería Stanza (instalación vía pip y uso del pipeline de coreano). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|
| Stanza-ko | Pipeline de análisis lingüístico (token-classification) | Coreano | Apache 2.0 | Hugging Face / librería Stanza |
| KoNLPy | Librería de procesamiento morfológico | Coreano | Depende del componente | Python / pip |
| Kiwi (kakao) | Analizador morfológico | Coreano | Open source (según componente) | GitHub / pip |
| MeCab-ko | Analizador morfológico | Coreano | Open source | GitHub |

No se dispone de datos de rendimiento comparativo en la información proporcionada. La comparativa se limita a características generales de tipo, idioma y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplica en el mismo sentido que en modelos generativos, pero el pipeline puede producir etiquetados o entidades incorrectas en texto ambiguo o fuera de dominio.
- Limitaciones de contexto o idioma: el modelo está entrenado exclusivamente para coreano; no se documenta soporte multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia.
- Caveats para producción: el repositorio ocupa 6,0 GB, lo que implica requisitos de almacenamiento considerables; no se especifican requisitos de memoria en inferencia. La model card no detalla el rendimiento por componente ni el comportamiento en dominios especializados.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-ko
- Sitio web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos para Hugging Face: https://github.com/stanfordnlp/huggingface-models
