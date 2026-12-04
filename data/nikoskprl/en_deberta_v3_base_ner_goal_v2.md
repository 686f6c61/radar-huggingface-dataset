# NikosKprl/en_deberta_v3_base_ner_goal_v2

## Resumen

`en_deberta_v3_base_ner_goal_v2` es un modelo de reconocimiento de entidades nombradas (NER) en inglés, publicado por el usuario NikosKprl, que identifica un unico tipo de entidad: `GOAL`, es decir, la formulacion del objetivo de una actividad de investigacion (por ejemplo, "test our hypothesis"). El modelo es un fine-tuning de `microsoft/deberta-v3-base` empaquetado como pipeline de spaCy, lo que permite cargarlo directamente con `spacy.load` y obtener entidades sobre texto en bruto.

La version v2 sustituye a una v1 previa y mejora de forma sustancial la precision (de 50,83 a 70,19) manteniendo el recall en niveles similares (de 77,65 a 75,97), lo que eleva el F1 de 61,44 a 72,96 sobre un conjunto de test de 1.895 frases procedentes de articulos no vistos. Es, por tanto, una herramienta de nicho orientada a la anotacion estructurada de literatura cientifica (research spotlight), no un modelo de proposito general.

Por su tamano (base, ~184M parametros) y su licencia MIT, resulta adecuado para integrarse en pipelines de extraccion de informacion sobre corpus academicos, con la salvedad de que solo cubre una etiqueta y un idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base) con cabeza de clasificacion de tokens, empaquetado para spaCy |
| Parametros totales | no disponible (el modelo base DeBERTa-v3-base tiene ~184M; el autor no lo declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no declarada por el autor; DeBERTa-v3-base soporta hasta 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos del pipeline spaCy; inferencia en fp16 por defecto con transformers>=5) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | paquete spaCy instalable (wheel `-2.0.0-py3-none-any.whl`); pesos DeBERTa subyacentes en safetensors |
| Etiquetas NER | 1 (`GOAL`) |
| Tamano del repositorio | 1,4 GB |

## Arquitectura y entrenamiento

El modelo se construye sobre `microsoft/deberta-v3-base`, un encoder transformer con atencion desacoplada y embeddings de posicion relativos, afinado para clasificacion de tokens (token-classification) con una unica etiqueta `GOAL`. El resultado se serializa como pipeline de spaCy mediante `spacy-transformers`, de modo que el tokenizador y el modelo se cargan de forma conjunta.

El autor no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico algun ajuste posterior como RLHF o DPO (no procede en una tarea de etiquetado). La evaluacion se realiza sobre un conjunto held-out de 1.895 frases extraidas de articulos no vistos del corpus "Research Spotlight 15K_M_A_G". Se documenta una nota tecnica relevante: con `transformers>=5`, los pesos DeBERTa se cargan en fp16 por defecto, lo que exige forzar `dtype="float32"` en la llamada a `from_pretrained` de spacy-transformers durante el reentrenamiento; la inferencia funciona sin cambios.

## Capacidades

- Reconocimiento de entidades nombradas de un unico tipo (`GOAL`) sobre texto cientifico en ingles.
- Extraccion de la formulacion del objetivo de una actividad de investigacion dentro de frases como "to test our hypothesis...".
- Integracion nativa con spaCy: permite encadenar el componente NER con otros componentes del pipeline (tokenizador, parser, matcher) y acceder a las entidades via `doc.ents`.
- Procesamiento por lotes de documentos (`nlp.pipe`) para anotacion de corpus a escala.
- No soporta tool calling ni function calling.
- No esta disenado para razonamiento multi-paso ni comportamiento agentico.
- Multilingue: no; solo ingles.
- No dispone de modo de razonamiento (thinking), vision ni audio.

## Casos de uso

- Anotacion de literatura cientifica: procesar articulos completos y extraer automaticamente las frases que declaran el objetivo de un estudio, para construir bases de datos estructuradas de metas de investigacion.
- Revision sistematica asistida: filtrar grandes volumenes de resumenes y detectar que papers explicitan su objetivo, reduciendo el trabajo manual de cribado.
- Construccion de grafos de conocimiento: usar las entidades `GOAL` como nodos que relacionan un articulo con la hipotesis o meta que persigue.
- Enriquecimiento de repositorios academicos: etiquetar automaticamente registros de un repositorio institucional con el objetivo declarado, mejorando la busqueda semantica.
- Analisis bibliometrico: medir la proporcion de articulos que formulan explicitamente su objetivo y estudiar su evolucion por disciplina o ano.
- Preprocesado para modelos generativos: extraer los objetivos como contexto estructurado que alimente resumenes o asistentes de revision de literatura.
- Control de calidad editorial: detectar articulos que no declaran un objetivo claro en la introduccion como senal de alerta para revisores.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto held-out "Research Spotlight 15K_M_A_G" (1.895 frases de articulos no vistos). No verificados de forma independiente.

| Modelo | Precision | Recall | F1 |
|---|---|---|---|
| en_deberta_v3_base_ner_goal_v2 (este modelo) | 70,19 | 75,97 | 72,96 |
| en_deberta_v3_base_ner_goal (v1) | 50,83 | 77,65 | 61,44 |

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1-2 GB en fp16 para un modelo base de ~184M parametros, mas el overhead de spaCy; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema (las GPU de gama alta solo aportan ventaja en procesamiento por lotes a gran escala).
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas, e incluso en CPU para volumenes moderados.
- Opciones de despliegue: pipeline nativo de spaCy (`spacy.load`), servible con FastAPI o similar; al estar basado en DeBERTa, los pesos subyacentes pueden cargarse tambien con `transformers` para token-classification.
- Latencia y throughput: no disponibles (el autor no publica mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | F1 (mismo test) | Licencia |
|---|---|---|---|---|---|
| en_deberta_v3_base_ner_goal_v2 | ~184M (base) | no disponible | NER 1 etiqueta (`GOAL`) | 72,96 | MIT |
| en_deberta_v3_base_ner_goal (v1) | ~184M (base) | no disponible | NER 1 etiqueta (`GOAL`) | 61,44 | MIT |
| microsoft/deberta-v3-base | ~184M | 512 tokens | Modelo base (masked LM) | no aplica | MIT |

No se dispone de comparacion con otros modelos NER de proposito general en la informacion proporcionada; la unica comparativa publicada es frente a la v1 del propio modelo.

## Limitaciones y advertencias

- Modelo de una sola etiqueta (`GOAL`): no reconoce personas, organizaciones, lugares ni otras entidades habituales en NER.
- Solo ingles; no soporta otros idiomas.
- Entrenado sobre literatura cientifica: el rendimiento en dominios fuera del academico es incierto y probablemente inferior.
- Precision moderada (70,19): genera falsos positivos que conviene revisar en flujos de produccion sensibles.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de etiquetado erroneo en frases ambiguas.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false`).
- La licencia MIT permite uso comercial sin restricciones, pero se recomienda validar el modelo sobre el dominio concreto antes de desplegarlo.
- Nota de compatibilidad: con `transformers>=5` es necesario forzar `dtype="float32"` al reentrenar; la inferencia no requiere cambios.
- El repositorio ocupa 1,4 GB, lo que incluye el paquete spaCy completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NikosKprl/en_deberta_v3_base_ner_goal_v2
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Version anterior (v1): https://huggingface.co/NikosKprl/en_deberta_v3_base_ner_goal
- Documentacion de spaCy: https://spacy.io
- Documentacion de spacy-transformers: https://spacy.io/usage/embeddings-transformers
