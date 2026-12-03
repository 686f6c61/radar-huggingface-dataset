# NikosKprl/en_deberta_v3_base_ner_method_v2

## Resumen

`en_deberta_v3_base_ner_method_v2` es un modelo de reconocimiento de entidades nombradas (NER) publicado por NikosKprl, afinado a partir de `microsoft/deberta-v3-base` y empaquetado como pipeline de spaCy. Su cometido es muy concreto: extraer una única etiqueta, `METHOD`, que marca metodos y tecnicas de investigacion (por ejemplo, "radiocarbon dating", "pollen analysis" o "logistic regression") en textos cientificos. No es un NER generico, sino un extractor especializado de metodologia para anotacion de articulos academicos.

El modelo se enmarca en lo que el autor denomina "research-spotlight annotation" y esta pensado para procesar literatura cientifica en ingles. La version 2 corrige un rendimiento muy bajo de la version 1 (F1 de 24,69 frente a 72,27 en el conjunto de test retenido), por lo que representa una mejora sustancial en la misma tarea. El repositorio ocupa 1,4 GB, coherente con los pesos de DeBERTa-v3-base empaquetados para spaCy.

Por su naturaleza, es una herramienta de extraccion de informacion mas que un modelo generativo: no conversa, no razona de forma abierta ni genera texto, sino que clasifica tokens. Su relevancia radica en tareas de mineria de literatura cientifica, construccion de bases de conocimiento metodologico y enriquecimiento de repositorios de papers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base), afinado para token-classification |
| Parametros totales | no disponible (el modelo base DeBERTa-v3-base ronda los 86M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limitada por DeBERTa-v3-base; valor exacto no declarado) |
| Tipos de cuantizacion | no disponible (los pesos se cargan en fp16 por defecto con transformers>=5; el entrenamiento requiere float32) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | paquete de spaCy (wheel `en_deberta_v3_base_ner_method_v2-2.0.0-py3-none-any.whl`); pesos subyacentes de DeBERTa-v3-base |

## Arquitectura y entrenamiento

El modelo se basa en DeBERTa-v3-base, un transformer encoder con atencion disentada y embeddings de posicion relativos mejorados, reutilizado aqui como extractor de caracteristicas para clasificacion de tokens. Sobre esa base, el autor ha realizado un afinamiento supervisado para la tarea NER con una unica etiqueta, `METHOD`, orientada a detectar metodos y tecnicas en texto cientifico. El resultado se ha empaquetado como componente de spaCy mediante spaCy-transformers.

No se detalla en la informacion disponible el volumen de datos de entrenamiento, la composicion exacta del corpus ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en un modelo discriminativo de este tipo). Si se conoce el conjunto de evaluacion: 1.895 frases de articulos no vistos ("held-out papers") del corpus Research Spotlight 15K_M_A_G. Una nota tecnica relevante del autor advierte de que, con `transformers>=5`, los pesos de DeBERTa se cargan en fp16 por defecto y que el reentrenamiento exige `dtype="float32"` en la llamada `from_pretrained` de spaCy-transformers, mientras que la inferencia funciona tal cual.

## Capacidades

- Extraccion de entidades de tipo `METHOD` (metodos y tecnicas de investigacion) en texto cientifico en ingles.
- Reconocimiento de entidades a nivel de token sobre frases y parrafos.
- Integracion nativa con spaCy como componente de pipeline (`spacy.load(...)`).
- Procesamiento por lotes de documentos (uso tipico de spaCy para `nlp.pipe`).
- Capacidad multilingue: limitada al ingles.
- No soporta generacion de texto, razonamiento abierto, codigo, matematicas, vision ni audio.
- No dispone de tool calling, function calling ni comportamiento agentico.
- Etiqueta unica: no cubre otras categorias de NER (personas, organizaciones, lugares, etc.).

## Casos de uso

- Mineria de literatura cientifica: procesar repositorios de papers para extraer automaticamente las tecnicas empleadas en cada estudio y construir indices de metodologia consultables.
- Construccion de bases de conocimiento metodologico: poblar grafos o tablas que relacionen articulos con los metodos que aplican, facilitando busquedas del tipo "que papers usan datacion por radiocarbono".
- Revision sistematica asistida: prefiltrar grandes volumenes de abstracts y textos completos para localizar fragmentos que describen metodologia antes de la lectura manual.
- Enriquecimiento de metadatos editoriales: anadir etiquetas de metodo a articulos en plataformas de publicacion o repositorios institucionales.
- Analisis de tendencias: agregar las etiquetas `METHOD` a lo largo de un corpus y por anos para estudiar la evolucion de tecnicas en una disciplina.
- Anotacion asistida (human-in-the-loop): generar preanotaciones que un experto revise, acelerando el etiquetado de nuevos corpus cientificos.
- Extraccion de informacion en pipelines NLP: usar la salida de spaCy como entrada de etapas posteriores (normalizacion de terminos, deduplicacion, vinculacion a ontologias).

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test retenido (1.895 frases de articulos no vistos, Research Spotlight 15K_M_A_G). No verificados de forma independiente (`verified: false`).

| Modelo | Precision | Recall | F1 |
|---|---|---|---|
| este modelo (v2) | 71,04 | 73,54 | 72,27 |
| en_deberta_v3_base_ner_method (v1) | 20,21 | 31,73 | 24,69 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, CoNLL, etc.) ni comparaciones con otros modelos NER de la misma categoria.

## Requisitos de hardware

- VRAM estimada para inferencia: reducida; un encoder de tamano base como DeBERTa-v3-base cabe con holgura en GPU de consumo (del orden de pocos GB, valor exacto no declarado). El repositorio de 1,4 GB incluye pesos y paquete de spaCy.
- GPU recomendadas: cualquier GPU con suficiente memoria para un modelo base; tarjetas de consumo como RTX 3060/4060 en adelante son suficientes. Para lotes grandes, A100/H100 aportan mayor throughput.
- Cabe en GPU de consumo: si.
- Opciones de despliegue: spaCy (via `spacy.load`), spaCy-transformers; tambien puede servirse con backends de transformers subyacentes, aunque el empaquetado oficial es el wheel de spaCy.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de otros modelos NER comparables (por ejemplo, variantes de SciBERT o BioBERT afinadas para extraccion de metodos) con los que contrastar parametros, contexto o rendimiento. La unica comparacion disponible es con la version anterior del propio modelo:

| Modelo | Tarea | F1 | Licencia | Disponibilidad |
|---|---|---|---|---|
| en_deberta_v3_base_ner_method_v2 | NER `METHOD` | 72,27 | MIT | Hugging Face (spaCy) |
| en_deberta_v3_base_ner_method (v1) | NER `METHOD` | 24,69 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo de etiqueta unica (`METHOD`): no sirve como NER generico ni detecta otras entidades.
- Solo ingles: no soporta otros idiomas.
- Rendimiento moderado: F1 de 72,27 implica una tasa de error apreciable (aprox. 28 puntos porcentuales); conviene validar en el dominio concreto antes de usarlo en produccion.
- Resultados no verificados de forma independiente: las metricas las declara el autor y estan marcadas como `verified: false`.
- Riesgo de falsos positivos y negativos en terminos ambiguos o en contextos donde una palabra tecnica no denote un metodo.
- Sin informacion sobre sesgos especificos, composicion del dataset de entrenamiento ni cobertura disciplinar; el comportamiento puede degradarse fuera del dominio de los papers de origen.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base (`microsoft/deberta-v3-base`) y de los datos de entrenamiento.
- Nota tecnica: con `transformers>=5` los pesos se cargan en fp16; el reentrenamiento requiere `dtype="float32"`.
- No apto para generacion, razonamiento, codigo ni tareas conversacionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NikosKprl/en_deberta_v3_base_ner_method_v2
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Version anterior (v1): https://huggingface.co/NikosKprl/en_deberta_v3_base_ner_method
- Wheel de spaCy: https://huggingface.co/NikosKprl/en_deberta_v3_base_ner_method_v2/resolve/main/en_deberta_v3_base_ner_method_v2-2.0.0-py3-none-any.whl
- spaCy: https://spacy.io
- spaCy-transformers: https://github.com/explosion/spacy-transformers
