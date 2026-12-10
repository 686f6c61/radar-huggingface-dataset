# stanfordnlp/stanza-he

## Resumen

Stanza-he es el paquete de modelos lingüísticos de Stanza para hebreo (código ISO `he`), desarrollado por el Stanford NLP Group. Stanza es una colección de herramientas para el análisis lingüístico de texto en crudo que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades nombradas, pasando por el etiquetado morfosintáctico y la lematización. Este repositorio concreto contiene los pesos del pipeline entrenado para hebreo, empaquetados con la librería `stanza` y publicados con el tag `token-classification`.

El modelo resuelve la tarea de anotación lingüística completa sobre texto hebreo: segmentación de oraciones y tokens, asignación de etiquetas POS y rasgos morfológicos, lematización, análisis de dependencias y reconocimiento de entidades. Es relevante para quien necesite procesar hebreo con un pipeline preentrenado y mantenido, sin tener que entrenar modelos propios, y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial.

La versión publicada corresponde a Stanza 1.16.0 (tag `v1.16.0`), con un tamaño de repositorio de 18,4 GB, lo que refleja que incluye varios modelos neuronales (tokenizador, etiquetador, lematizador, parser y NER) más embeddings asociados. La model card es generada automáticamente por el script `hugging_stanza.py` y no detalla arquitecturas ni hiperparámetros concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline Stanza basado en redes neuronales; la model card no especifica la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (he) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (pesos gestionados por la libreria `stanza`; el repo no documenta safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del pipeline. Stanza, como framework, emplea habitualmente redes neuronales recurrentes y basadas en grafos para las distintas tareas del pipeline (tokenización, POS, lematización, dependencias y NER), pero esta información no se detalla en el repositorio de `stanza-he`. Tampoco se especifican el volumen de tokens de entrenamiento, la composición del corpus hebreo utilizado ni si se aplicaron técnicas de RLHF o DPO, algo esperable en un modelo de análisis lingüístico y no de generación.

El repositorio se etiqueta como versión 1.16.0 y fue generado automáticamente mediante `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`. No se documentan innovaciones técnicas específicas para este paquete.

## Capacidades

- Tokenización y segmentación de oraciones en hebreo.
- Etiquetado morfosintáctico (POS) y rasgos morfológicos.
- Lematización de tokens hebreos.
- Análisis de dependencias sintácticas.
- Reconocimiento de entidades nombradas (NER).
- Procesamiento de texto en crudo de extremo a extremo mediante la librería Stanza.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni modo de razonamiento explícito.

## Casos de uso

- Análisis lingüístico de corpus hebreos: permite anotar automáticamente textos con POS, lemas y dependencias para investigación lingüística o construcción de corpus anotados.
- Extracción de entidades en documentos hebreos: el componente NER facilita identificar personas, organizaciones y lugares en noticias o informes.
- Preprocesamiento para pipelines de NLP en hebreo: la tokenización y lematización sirven como paso previo para búsqueda, indexación o clasificación de documentos.
- Normalización y enriquecimiento de textos legales o administrativos en hebreo: la lematización y el etiquetado morfológico ayudan a estructurar documentos.
- Análisis de sentimiento o topic modeling sobre redes sociales en hebreo: el pipeline aporta la base lingüística necesaria antes de aplicar modelos de clasificación.
- Construcción de asistentes de búsqueda en hebreo: la segmentación y el análisis de dependencias mejoran la coincidencia entre consultas y documentos.
- Docencia y evaluación de herramientas de NLP para hebreo: sirve como referencia para comparar con otros analizadores morfosintácticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repo (18,4 GB) incluye todos los componentes del pipeline, pero no se desglosa el consumo en memoria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la librería oficial es `stanza` (Python); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Idioma | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanfordnlp/stanza-he | Hebreo | Tokenización, POS, lematización, dependencias, NER | Apache 2.0 | Hugging Face, librería Stanza |
| Otros paquetes Stanza por idioma (p. ej. stanza-es, stanza-ar) | Distintos idiomas | Mismo pipeline | Apache 2.0 | Hugging Face |
| No disponible | — | — | — | — |

No se dispone de información sobre alternativas específicas para hebreo en la documentación proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluación de sesgos para hebreo.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí posible en errores de etiquetado o entidades mal clasificadas.
- El modelo está entrenado únicamente para hebreo; no cubre otros idiomas.
- No se especifican limitaciones de longitud de contexto; el rendimiento puede degradarse en documentos muy largos.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las dependencias de la librería Stanza y los corpus de entrenamiento subyacentes.
- La model card es automática y carece de detalles sobre datos de entrenamiento, métricas y arquitectura, lo que dificulta evaluar su calidad de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-he
- Web oficial de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos para Hugging Face: https://github.com/stanfordnlp/huggingface-models
