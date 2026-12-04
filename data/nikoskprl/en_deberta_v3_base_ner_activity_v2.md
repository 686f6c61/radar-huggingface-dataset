# NikosKprl/en_deberta_v3_base_ner_activity_v2

## Resumen

`en_deberta_v3_base_ner_activity_v2` es un modelo de reconocimiento de entidades nombradas (NER) especializado en la anotacion de actividades de investigacion en textos cientificos. Lo desarrolla NikosKprl como un pipeline de spaCy construido sobre el encoder `microsoft/deberta-v3-base`, y resuelve un problema muy concreto: extraer automaticamente las descripciones de lo que hicieron los investigadores ("Several multivariate analyses were employed", "we collected sediment cores and applied radiocarbon dating") de articulos academicos.

El modelo emplea una unica etiqueta, `ACTIVITY`, lo que lo convierte en una herramienta de extraccion de eventos cientificos mas que en un NER generico de personas, organizaciones y lugares. Esta version v2 corrige el bajo rendimiento de la v1: el F1 pasa de 57,5 a 77,26 sobre un conjunto de test de 1.895 frases procedentes de articulos no vistos durante el entrenamiento.

Es relevante para proyectos de mineria de literatura cientifica, construccion de bases de datos de metodologias y pipelines de anotacion semantica, donde se necesita identificar de forma estructurada las actividades descritas en publicaciones. La distribucion se realiza como wheel instalable de spaCy (2.0.0), con licencia MIT y un repositorio de 1,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base) envuelto en pipeline NER de spaCy |
| Parametros totales | no disponible (heredados de microsoft/deberta-v3-base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limitada por DeBERTa-v3-base) |
| Tipos de cuantizacion | no disponible (pesos en fp16 por defecto con transformers>=5) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | wheel de spaCy (`.whl`) con pesos del pipeline; repo de 1,4 GB |

## Arquitectura y entrenamiento

El modelo es un clasificador de tokens basado en el encoder DeBERTa-v3-base (arquitectura transformer con disentangled attention y embedding de posiciones relativas), integrado en un pipeline de spaCy mediante `spacy-transformers`. La tarea es token-classification con una sola etiqueta, `ACTIVITY`, orientada a marcar spans que describen acciones o metodos de investigacion.

El fine-tuning se realizo sobre un corpus denominado "Research Spotlight 15K_M_A_G", del que no se detalla composicion ni numero de tokens. La evaluacion se hizo sobre un held-out de 1.895 frases de articulos no vistos. La model card no documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa; es un fine-tuning supervisado estandar de NER. Una nota tecnica relevante: con `transformers>=5` los pesos de DeBERTa se cargan en fp16 por defecto, y el reentrenamiento requiere forzar `dtype="float32"` en `from_pretrained` de spacy-transformers; la inferencia funciona sin cambios.

## Capacidades

- Extraccion de entidades de tipo `ACTIVITY` en texto cientifico en ingles: identifica spans que describen metodos, analisis y acciones de investigacion.
- Procesamiento a nivel de frase y documento mediante el pipeline de spaCy (`nlp(texto).ents`).
- Anotacion semantica de literatura academica orientada a la construccion de bases de conocimiento de metodologias.
- Integracion con el ecosistema spaCy: permite componer el pipeline con otros componentes (tokenizador, lematizador, matcher) y desplegarlo via `spacy.load`.
- Capacidad multilingue: no, solo ingles.
- Tool calling / function calling: no disponible.
- Soporte de agentes o razonamiento multi-step: no disponible (es un modelo discriminativo de etiquetado, no generativo).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Mineria de literatura cientifica: procesar lotes de PDFs convertidos a texto y extraer automaticamente las actividades metodologicas de cada articulo, alimentando una base de datos estructurada de tecnicas empleadas por publicacion.
- Construccion de taxonomias de metodos: agrupar los spans `ACTIVITY` extraidos para descubrir que tipos de analisis (estadisticos, de laboratorio, computacionales) predominan en un corpus o en una disciplina concreta.
- Revisiones sistematicas asistidas: pre-anotar secciones de metodos para que revisores humanos validen y aceleren la extraccion de datos en estudios de sintesis.
- Indexacion semantica de repositorios academicos: enriquecer el indice de buscadores cientificos con etiquetas de actividad para permitir consultas del tipo "articulos que aplicaron datacion por radiocarbono".
- Enriquecimiento de grafos de conocimiento: conectar papers, autores y actividades para construir grafos de metodologias reutilizables en recomendadores de literatura.
- Preprocesado para pipelines de extraccion de relaciones: usar los spans `ACTIVITY` como entrada de un segundo modelo que relacione la actividad con el material, el instrumento o el resultado, en tareas de information extraction cientifica.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados), sobre held-out de 1.895 frases de articulos no vistos:

| Modelo | Precision | Recall | F1 |
|---|---|---|---|
| en_deberta_v3_base_ner_activity_v2 (este modelo) | 76,36 | 78,19 | 77,26 |
| en_deberta_v3_base_ner_activity (v1) | 48,57 | 70,45 | 57,50 |

La mejora respecto a la v1 es de casi 20 puntos de F1, impulsada principalmente por la precision (de 48,57 a 76,36). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no aplican a un modelo discriminativo de NER.

## Requisitos de hardware

- VRAM estimada para inferencia: el encoder base de DeBERTa-v3 es de tamano moderado; con los pesos en fp16 (comportamiento por defecto con `transformers>=5`) cabe holgadamente en GPUs de consumo, aunque el repo completo ocupa 1,4 GB.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia en lote; RTX 3060/4060 en adelante son suficientes. Para procesar grandes corpus en paralelo, A100 o H100 aportan throughput adicional.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas modernas con 4 GB o mas.
- Opciones de despliegue: spaCy (`spacy.load`) es la via oficial; tambien puede servirse con el runtime de spaCy o exportarse a ONNX para inferencia optimizada. vLLM, llama.cpp, Ollama o TGI no aplican (no es un modelo generativo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (F1 NER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| en_deberta_v3_base_ner_activity_v2 | no disponible (base DeBERTa-v3) | no disponible | 77,26 (dataset propio) | MIT | Hugging Face (spaCy wheel) |
| en_deberta_v3_base_ner_activity (v1) | no disponible | no disponible | 57,50 (mismo dataset) | MIT | Hugging Face |
| NER generico sobre DeBERTa-v3-base | no disponible | no disponible | no disponible | MIT | Hugging Face |

No se dispone de datos de benchmarks comparables con otros modelos de NER cientifico en la informacion proporcionada; la comparacion con la v1 es la unica directa y usa el mismo conjunto de evaluacion.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; no soporta otros idiomas.
- Una sola etiqueta (`ACTIVITY`): no detecta personas, organizaciones, lugares ni otras entidades, por lo que no sustituye a un NER generico.
- Dominio restringido a texto cientifico; el rendimiento puede degradarse en otros generos (prensa, redes sociales, documentacion tecnica).
- Metricas declaradas por el autor y marcadas como no verificadas (`verified: false`); conviene validarlas en el propio corpus antes de usarlas en produccion.
- Riesgo de falsos positivos y negativos en frases ambiguas: la precision del 76,36 % implica que aproximadamente una de cada cuatro predicciones positivas puede ser incorrecta.
- Sesgos: no documentados en la model card; al entrenarse sobre un corpus academico concreto puede heredar sesgos de disciplina, idioma y estilo de redaccion de ese corpus.
- Restricciones de licencia: MIT permite uso comercial, pero se recomienda revisar las condiciones del modelo base `microsoft/deberta-v3-base` (licencia MIT) y del corpus de entrenamiento, no detallado.
- Caveat de produccion: con `transformers>=5` los pesos se cargan en fp16; si se reentrena, forzar `dtype="float32"` para evitar problemas de estabilidad numerica.
- El repositorio incluye un wheel especifico de spaCy (version 2.0.0); la compatibilidad con versiones futuras de spaCy y transformers no esta garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NikosKprl/en_deberta_v3_base_ner_activity_v2
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Version anterior: https://huggingface.co/NikosKprl/en_deberta_v3_base_ner_activity
- Paper de DeBERTa-v3: https://arxiv.org/abs/2111.09543
- Documentacion de spaCy: https://spacy.io/
- Repositorio de spacy-transformers: https://github.com/explosion/spacy-transformers
