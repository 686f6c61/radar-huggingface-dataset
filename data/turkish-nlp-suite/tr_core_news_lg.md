# turkish-nlp-suite/tr_core_news_lg

## Resumen
`tr_core_news_lg` es un pipeline de procesamiento del lenguaje natural para turco desarrollado por Duygu Altinok dentro del proyecto turkish-nlp-suite, empaquetado para la librería spaCy (versión del modelo 3.4.2, compatible con spaCy >=3.4.2,<3.5.0). No es un modelo generativo: es un conjunto de componentes de clasificación de tokens (tok2vec, tagger, morphologizer, trainable_lemmatizer, parser y ner) orientado a análisis lingüístico clásico, es decir, etiquetado morfosintáctico, lematización, análisis sintáctico de dependencias y reconocimiento de entidades nombradas.

El modelo combina componentes entrenados sobre Universal Dependencies Turkish BOUN, el Turkish Wiki NER dataset, PANX/WikiANN y vectores de palabra Floret entrenados sobre el corpus MC4 (200.000 vectores únicos de 300 dimensiones). Ocupa 1,0 GB en el repositorio, lo que lo convierte en la variante "large" de la familia TrSpaCy, pensada para cargas de extracción de información donde la precisión por token importa más que la latencia.

Su relevancia reside en que spaCy y buena parte de sus pipelines están muy optimizados para inglés y lenguas europeas, mientras que el turco, con morfología aglutinante y alta productividad flexiva, requiere etiquetas específicas y lematización entrenada (más de 1550 etiquetas repartidas entre los componentes). Este modelo cubre esa necesidad con una licencia abierta (CC-BY-SA-4.0) y una integración directa en spaCy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de spaCy: tok2vec + tagger + morphologizer + trainable_lemmatizer + parser + ner |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limitada por la segmentación en frases del pipeline) |
| Tipos de cuantizacion | no disponible (pesos nativos de spaCy) |
| Idiomas soportados | turco (tr) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | modelo spaCy empaquetado en repositorio de 1,0 GB; vectores Floret de 300 dimensiones |

## Arquitectura y entrenamiento
El pipeline está compuesto por seis componentes entrenables de spaCy: `tok2vec` (codificador de contexto por token), `tagger` (etiquetado con esquema XPOS), `morphologizer` (rasgos morfológicos y POS universal, UPOS), `trainable_lemmatizer` (lematización aprendida), `parser` (análisis de dependencias sintácticas) y `ner` (reconocimiento de entidades nombradas). El pipeline por defecto agrupa `tok2vec`, `tagger`, `morphologizer`, `trainable_lemmatizer` y `parser`; el componente `ner` está disponible en el modelo.

El entrenamiento se apoya en cuatro fuentes declaradas por el autor: UD Turkish BOUN (anotación morfosintáctica y de dependencias), el Turkish Wiki NER dataset de Duygu Altinok (Co-one Istanbul), el corpus PANX/WikiANN y vectores de palabra Floret de tamaño grande entrenados sobre MC4 (200.000 vectores únicos de 300 dimensiones). No se especifica en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset, ni si hubo técnicas de refinamiento como RLHF o DPO (en un modelo no generativo de este tipo, no aplican en el sentido habitual).

## Capacidades
- Etiquetado gramatical de tokens con esquema XPOS (tagger) y POS universal UPOS (morphologizer).
- Predicción de rasgos morfológicos finos (UFeats) del esquema Universal Dependencies.
- Lematización automática mediante un componente entrenable (`trainable_lemmatizer`).
- Segmentación y reconocimiento de entidades nombradas (NER) con el componente `ner`.
- Análisis sintáctico de dependencias (parser), con distinción de dependencias etiquetadas y no etiquetadas.
- Segmentación de frases y tokenización.
- Codificación contextual con vectores Floret de 300 dimensiones y 200.000 entradas.
- Aptitud para procesamiento por lotes (`nlp.pipe`) en cadenas de extracción de información.
- No incluye capacidades generativas, de visión, de audio ni de razonamiento multi-turno.

## Casos de uso
- Extracción de entidades en prensa turca: usar el componente NER para localizar personas, organizaciones y lugares en artículos y volcar los resultados a una base de datos para análisis de cobertura informativa.
- Indexación y búsqueda semántica léxica: aplicar tokenización, lematización y POS tagging antes de construir un índice invertido o un motor de búsqueda sobre corpus turcos, mejorando el recall de consultas con variantes morfológicas.
- Enriquecimiento lingüístico de corpus para investigación: anotar la estructura de dependencias y los rasgos morfológicos de un corpus turco para estudios de tipología, sintaxis o aprendizaje automático supervisado.
- Normalización y limpieza de texto turco: usar el lematizador y el POS tagger para reducir el vocabulario a lemas y filtrar palabras vacías en pipelines de análisis de encuestas o reseñas.
- Sistemas de moderación y matching por patrones: combinar NER y POS tagging para detectar menciones de entidades prohibidas o patrones gramaticales en foros y comentarios.
- Anotación asistida (preetiquetado): el pipeline sirve como primer paso para preetiquetar correos o documentos antes de pasar por revisión humana, reduciendo el coste de crear nuevos datasets turcos.

## Benchmarks y rendimiento
Los resultados declarados por el autor (no verificados) en el model-index son los siguientes:

| Tarea | Metrica | Valor |
|---|---|---|
| NER | Precision | 0,8954 |
| NER | Recall | 0,8828 |
| NER | F-Score | 0,8890 |
| TAG (XPOS) | Accuracy | 0,9119 |
| POS (UPOS) | Accuracy | 0,9068 |
| MORPH (UFeats) | Accuracy | 0,8913 |
| LEMMA | Accuracy | 0,8232 |
| SENT | F-Score | 0,8447 |
| Dependencias no etiquetadas | UAS | 0,7348 |
| Dependencias etiquetadas | LAS | 0,6373 |

No se han publicado en la información disponible tablas comparativas con modelos similares ni resultados de throughput o latencia.

## Requisitos de hardware
- El repositorio ocupa 1,0 GB, con vectores Floret de 200.000 entradas a 300 dimensiones; el espacio en disco estimado para la descarga y descompresión es superior a 1 GB.
- El pipeline es CPU-friendly: los componentes tok2vec y los clasificadores de lexicólogos de spaCy funcionan en CPU con rendimiento razonable para lotes moderados.
- Se recomienda GPU (por ejemplo, RTX 3060 o superior) para volúmenes grandes de documentos, aunque no se dispone de estimaciones concretas de VRAM para este modelo.
- No se dispone de cifras de latencia ni de throughput publicadas; conviene medirlas en el entorno objetivo.
- Opciones de despliegue: la propia librería spaCy (incluyendo `spacy.load` y `nlp.pipe` para procesamiento por lotes), y los bindings de spaCy para C/C++; no se indica en la información disponible compatibilidad con vLLM, Ollama, llama.cpp o TGI (no aplican a este formato).
- Integración con el proveedor `spacy` de Hugging Face o descarga directa del pipeline de TrSpaCy.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Licencia | Datos destacados |
|---|---|---|---|---|
| `turkish-nlp-suite/tr_core_news_lg` | Pipeline spaCy (large) | turco | CC-BY-SA-4.0 | NER F1 0,889; LAS 0,637; 200k vectores Floret de 300d; 1,0 GB |
| Otros pipelines TrSpaCy de la misma suite | Pipeline spaCy (sm/md) | turco | CC-BY-SA-4.0 | no disponible en la información proporcionada |
| Modelos de spaCy para otras lenguas (inglés, español) | Pipeline spaCy | otras | MIT para el código de spaCy; licencias de datos por concretar | no comparable directamente (misma herramienta, distinto idioma) |
| Modelos generativos multilingües (LLM) | Transformer generativo | varios | Variable | no comparable (tarea y arquitectura distintas) |

No se dispone de resultados de benchmarks de modelos alternativos para el turco en la información proporcionada, por lo que la comparativa se limita a la disponibilidad y al formato.

## Limitaciones y advertencias
- Modelo restringido al turco: no está entrenado para otros idiomas y su uso fuera del turco dará resultados pobres.
- No es un modelo generativo: no puede redactar texto, responder preguntas ni razonar; solo anota estructura lingüística.
- Las métricas declaradas no están verificadas por un tercero (campo "verified": false), por lo que deben tomarse con cautela.
- Precisión de lematización y de dependencias significativamente inferior a la de NER y POS: LAS 0,637 y LEMMA 0,823, lo que limita su uso cuando el análisis sintáctico fino es crítico.
- Licencia CC-BY-SA-4.0: el uso comercial es posible, pero cualquier derivado distribuido debe compartirse bajo la misma licencia y con atribución; conviene revisar las obligaciones antes de integrar en productos propietarios.
- Depende de spaCy <3.5.0: si se actualiza la librería a una versión mayor, el modelo puede no cargar.
- Sesgos potenciales derivados de los corpus de entrenamiento (Wikipedia, BOUN, PANX/WikiANN): puede infrarrepresentar variedades del turco menos presentes en estos corpus (por ejemplo, turco coloquial o de redes sociales).
- Riesgo de errores de anotación en entidades poco frecuentes, nombres propios extranjeros y textos cortos o con ruido tipográfico.
- No se conocen restricciones específicas sobre el uso de los vectores o del preetiquetado en producción más allá de la licencia.

## Enlaces
- Hugging Face: https://huggingface.co/turkish-nlp-suite/tr_core_news_lg
- Repositorio de modelos TrSpaCy (autor): https://github.com/turkish-nlp-suite/turkish-spacy-models
- Repositorio de vectores Floret de tamaño grande: https://huggingface.co/turkish-nlp-suite/tr_vectors_web_lg
- UD Turkish BOUN: https://github.com/UniversalDependencies/UD_Turkish-BOUN
- Turkish Wiki NER dataset: https://github.com/turkish-nlp-suite/NER-datasets/tree/main/Turkish-Wiki-NER-Dataset
- PANX/WikiANN: http://hlt.sztaki.hu/resources/hunnerwiki.html
- DOI del modelo: doi:10.57967/hf/0094
