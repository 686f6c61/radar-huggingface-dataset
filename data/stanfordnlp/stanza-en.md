# stanfordnlp/stanza-en

## Resumen

Stanza es la suite de procesamiento lingüístico del grupo Stanford NLP, y `stanfordnlp/stanza-en` es el paquete de modelos entrenados para inglés dentro de esa suite. No es un modelo generativo ni un LLM: es un conjunto de modelos de etiquetado de tokens y análisis sintáctico (tokenización, lematización, POS tagging, dependencias, NER y análisis de constituency) que se cargan a través de la librería Python `stanza` y se aplican sobre texto plano.

El repositorio se publica bajo licencia Apache 2.0, con 80,9 GB de tamaño total, lo que refleja que agrupa múltiples checkpoints y recursos lingüísticos (incluido un diccionario de lematización con entradas derivadas del SPECIALIST Lexicon de la National Library of Medicine). La versión documentada en la model card es la 1.16.0, etiquetada como `v1.16.0` en el repositorio, con actualización de diciembre de 2026.

Su relevancia práctica radica en que ofrece un pipeline lingüístico completo y reproducible para inglés con una API uniforme, sin necesidad de GPU ni de infraestructura de inferencia de LLMs. Es una pieza habitual en pipelines de preprocesado, anotación de corpus, extracción de entidades y análisis gramatical en investigación y producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (pipeline de modelos neuronales de etiquetado de tokens y parsing; la model card no detalla la arquitectura interna de cada componente) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (procesa documentos completos por segmentación en unidades de análisis; no se especifica ventana) |
| Tipos de cuantizacion | No disponible (los modelos se distribuyen en el formato propio de Stanza; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 (con condiciones adicionales para entradas del SPECIALIST Lexicon) |
| Formato de pesos | Formato de checkpoint propio de Stanza (cargado mediante `stanza.download('en')`); no se indica safetensors ni GGUF |
| Tamano del repositorio | 80,9 GB |
| Libreria | `stanza` |
| Pipeline HF | `token-classification` |
| Version del modelo | 1.16.0 (tag `v1.16.0`) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna de los componentes (tipo de red, número de capas, dimensión de embeddings) ni sobre el corpus de entrenamiento, el número de tokens utilizados o si se aplicaron técnicas de ajuste como RLHF o DPO. Lo que sí se documenta es que Stanza es una colección de herramientas de análisis lingüístico que cubre desde texto bruto hasta análisis sintáctico y reconocimiento de entidades, con modelos de "última generación" para cada lengua soportada.

Un elemento técnico destacable es la inclusión, en el lematizador inglés, de entradas derivadas del SPECIALIST Lexicon (SPECIALIST NLP Tools, release 2026), un producto del gobierno de Estados Unidos de la National Library of Medicine. Esas entradas están sujetas a los términos y condiciones de SPECIALIST NLP Tools, con una descripción de las modificaciones publicada en la documentación de Stanza sobre modelos combinados. El repositorio se prepara automáticamente con el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`.

## Capacidades

- Tokenización y segmentación de oraciones en inglés.
- Lematización, con diccionario que incorpora entradas del SPECIALIST Lexicon.
- Etiquetado de partes de la oración (POS tagging) y rasgos morfológicos.
- Análisis de dependencias sintácticas (dependency parsing).
- Análisis de constituyentes (constituency parsing), según los componentes incluidos en el paquete.
- Reconocimiento de entidades nombradas (NER) como tarea de etiquetado de tokens.
- Procesamiento de documentos completos mediante la API de `stanza`, con salida estructurada por token, oración y documento.
- No es un modelo generativo: no soporta tool calling, function calling, razonamiento multi-paso ni modos de pensamiento.
- Capacidad multilingüe limitada a inglés en este repositorio concreto (Stanza como suite cubre muchas lenguas, pero este paquete es solo para `en`).

## Casos de uso

- Preprocesado de corpus para entrenamiento de modelos: tokenización, lematización y POS tagging de grandes volúmenes de texto en inglés antes de construir datasets o calcular estadísticas lingüísticas.
- Extracción de entidades en documentos: usar el componente NER para identificar personas, organizaciones y lugares en textos legales, clínicos o periodísticos, con salida estructurada por token.
- Análisis gramatical en investigación lingüística: obtener árboles de dependencias y constituyentes para estudios de sintaxis, anotación de corpus o validación de hipótesis gramaticales.
- Enriquecimiento de índices de búsqueda: añadir lemas y etiquetas POS a documentos para mejorar la recuperación léxica y el filtrado por categoría gramatical.
- Normalización de texto para pipelines de NLP clásico: lematizar y segmentar consultas o documentos antes de alimentar clasificadores, sistemas de reglas o motores de búsqueda.
- Anotación asistida de datasets: generar anotaciones preliminares de POS, dependencias y NER que luego se revisan manualmente, reduciendo el coste de etiquetado.
- Análisis de opiniones y reseñas a nivel de oración: segmentar y analizar sintácticamente reseñas para extraer sujetos, predicados y entidades asociadas antes de un análisis de sentimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Al tratarse de modelos de etiquetado de tokens y parsing, el consumo es muy inferior al de un LLM, pero no se documentan cifras concretas.
- GPU recomendadas: no disponible. La model card no especifica GPU objetivo; el pipeline de Stanza puede ejecutarse en CPU y, opcionalmente, en GPU.
- Cabe en GPU consumer: no se documenta, pero por la naturaleza de los modelos (etiquetado y parsing) es esperable que quepa en GPUs consumer; no hay confirmación en la información disponible.
- Opciones de despliegue: la vía documentada es la librería `stanza` (`stanza.download('en')` y `stanza.Pipeline('en')`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| stanfordnlp/stanza-en | Pipeline lingüístico (token-classification, parsing, NER) | Inglés | Apache 2.0 (con condiciones para SPECIALIST Lexicon) | Hugging Face, librería `stanza` | 80,9 GB de repo, versión 1.16.0 |
| spaCy `en_core_web_*` | Pipeline lingüístico (tokenización, POS, dependencias, NER) | Inglés | MIT (código) / licencias específicas de modelos | GitHub, pip | No disponible comparación de rendimiento en la información proporcionada |
| NLTK | Toolkit lingüístico clásico | Múltiples | Apache 2.0 | pip | No disponible comparación de rendimiento en la información proporcionada |

No se dispone de datos de benchmarks que permitan comparar rendimiento numérico con estas alternativas.

## Limitaciones y advertencias

- Solo soporta inglés en este repositorio; no debe usarse para otras lenguas sin descargar el paquete correspondiente.
- No es un modelo generativo: no sirve para generación de texto, razonamiento, código ni diálogo.
- La model card no documenta sesgos conocidos ni tasas de error; el riesgo de alucinación no aplica en el sentido de un LLM, pero sí existe riesgo de anotaciones incorrectas en POS, dependencias y NER.
- Restricciones de licencia: el modelo es Apache 2.0, pero las entradas del lematizador derivadas del SPECIALIST Lexicon están sujetas a los términos y condiciones de SPECIALIST NLP Tools; conviene revisar esa cláusula antes de uso comercial.
- El tamaño del repositorio (80,9 GB) implica un coste de descarga y almacenamiento considerable; no se documenta una versión reducida.
- No se documentan límites de longitud de contexto ni comportamiento con documentos muy largos más allá de la segmentación interna de Stanza.
- La información sobre arquitectura, parámetros y entrenamiento es escasa; para evaluaciones de producción conviene consultar la documentación de Stanza y el repositorio de GitHub.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-en
- Web oficial de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub: https://github.com/stanfordnlp/stanza
- Documentación sobre modelos combinados y SPECIALIST Lexicon: https://stanfordnlp.github.io/stanza/combined_models.html#specialist-lexicon
- SPECIALIST Lexicon (release 2026): https://lhncbc.nlm.nih.gov/LSG/Projects/lexicon/current/web/release/2026.html
