# shireen126/bert-finetuned-ner

## Resumen

bert-finetuned-ner es un modelo de reconocimiento de entidades nombradas (NER) obtenido mediante el ajuste fino de `google-bert/bert-base-cased` sobre el corpus CoNLL-2003. Lo publica el usuario shireen126 en Hugging Face y resuelve la tarea clasica de etiquetado de tokens: identificar personas (PER), organizaciones (ORG), localizaciones (LOC) y entidades miscelaneas (MISC) en texto en ingles. Es, por tanto, un modelo de proposito especifico y no un modelo generativo.

Arquitectonicamente es un transformer encoder de tipo BERT en su variante base, con 107.726.601 parametros y una ventana de contexto de 512 tokens, la habitual en esta familia. Su relevancia practica esta en su tamano contenido (0,4 GB en el repositorio) y en que alcanza un F1 de 0,9139 en el conjunto de test de CoNLL-2003, un resultado competitivo para un modelo de 110 millones de parametros que puede ejecutarse en CPU o en GPUs de consumo.

Se distribuye con licencia Apache 2.0 y pesos en formato safetensors, lo que facilita su integracion en pipelines de `transformers` mediante la tarea `token-classification`. Esta pensado exclusivamente para ingles y para texto de tipo noticia, que es la composicion del corpus de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base, `bert-base-cased`) |
| Parametros totales | 107.726.601 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (limite estandar de BERT base) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; admite cuantizacion a int8 mediante herramientas externas) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-cased`, un transformer encoder de 12 capas, 768 dimensiones ocultas y 12 cabezas de atencion, con vocabulario case-sensitive. Sobre esa base se anade una cabeza de clasificacion de tokens para las etiquetas BIO del esquema CoNLL-2003 (PER, ORG, LOC, MISC y O). El ajuste fino se realizo durante 3 epocas con learning rate 2e-5, batch size 16 y weight decay 0,01, segun la model card.

El dataset de entrenamiento es `tomaarsen/conll2003`, una version del corpus CoNLL-2003 de noticias en ingles. No se documenta el numero exacto de tokens de entrenamiento ni si hubo etapas adicionales de alineacion o preferencias; al tratarse de una tarea discriminativa de etiquetado, no aplica RLHF ni DPO. Tampoco se describen innovaciones tecnicas mas alla del ajuste fino estandar supervisado con funcion de perdida de entropia cruzada por token.

## Capacidades

- Reconocimiento de entidades nombradas en ingles para cuatro clases: PER (persona), ORG (organizacion), LOC (localizacion) y MISC (otras).
- Etiquetado de tokens a nivel de subpalabra con agregacion a entidades completas mediante `aggregation_strategy="simple"` en el pipeline de `transformers`.
- Clasificacion por token con salida de puntuaciones de confianza por entidad.
- No soporta generacion de texto, razonamiento, codigo ni matematicas: es un modelo discriminativo.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles; no se ha entrenado para otros idiomas.
- No incluye modo thinking, vision ni audio.

## Casos de uso

- Extraccion de entidades en articulos de prensa: el modelo identifica personas, organizaciones y lugares en textos periodisticos en ingles, que es exactamente la distribucion de CoNLL-2003, por lo que el rendimiento en dominio es el reportado (F1 0,9139).
- Enriquecimiento de bases de datos documentales: procesar lotes de noticias para poblar campos estructurados de entidades y facilitar busquedas por organizacion o persona.
- Preprocesado para sistemas de analisis de medios: detectar menciones de empresas y personas para tareas de seguimiento de entidades a lo largo de un corpus.
- Anonimizacion parcial o etiquetado de PII en textos en ingles: localizar nombres de personas (PER) antes de aplicar un proceso de redaccion, teniendo en cuenta que el modelo no cubre fechas ni datos numericos.
- Construccion de grafos de conocimiento: usar las entidades extraidas como nodos iniciales para relaciones entre organizaciones y localizaciones en un pipeline de NLP.
- Componente en pipelines de extraccion de informacion: servir como primer paso de NER antes de un modelo de relaciones, aprovechando su bajo coste computacional y su ejecucion en CPU.
- Clasificacion de menciones en herramientas de monitorizacion de marca: identificar cuando una organizacion concreta aparece en un flujo de noticias en ingles.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto de test de CoNLL-2003:

| Metrica | Valor |
|---|---|
| Precision | 0,9073 |
| Recall | 0,9205 |
| F1 | 0,9139 |
| Accuracy | 0,9831 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en otros conjuntos de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,5 GB para pesos y activaciones con batch pequeno; en int8 baja aproximadamente a 0,15-0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en T4, RTX 3060, RTX 4090, A100 y H100, aunque el modelo es lo bastante pequeno como para no necesitarlas.
- Cabe en GPU de consumo y tambien en CPU: la inferencia en CPU es viable para lotes moderados dada la baja profundidad del modelo.
- Opciones de despliegue: `transformers` con pipeline `token-classification`, TorchScript/ONNX Runtime, y servidores de inferencia como TGI o Triton para despliegues por lotes. No se documenta soporte nativo en llama.cpp u Ollama al no ser un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 CoNLL-2003 (test) | Licencia |
|---|---|---|---|---|
| shireen126/bert-finetuned-ner | 107,7 M | 512 | 0,9139 | Apache 2.0 |
| dslim/bert-base-NER | ~108 M | 512 | no disponible en la informacion | MIT (segun su model card publica) |
| google-bert/bert-base-cased (sin ajuste NER) | ~108 M | 512 | no disponible en la informacion | Apache 2.0 |

La comparacion con alternativas se limita a la familia BERT base, ya que no se dispone de datos de rendimiento de otros modelos en la informacion proporcionada. Cualquier modelo BERT base ajustado para NER tendra un coste computacional practicamente identico.

## Limitaciones y advertencias

- Entrenado solo con noticias en ingles; el rendimiento puede degradarse en dominios como texto clinico, legal, redes sociales o conversacional.
- No etiqueta fechas: CoNLL-2003 no incluye la clase DATE, por lo que el modelo no reconocera expresiones temporales como entidades.
- Sesgos potenciales heredados del corpus CoNLL-2003 y de `bert-base-cased`: la distribucion de entidades refleja la cobertura mediatica de la epoca del corpus, con posible infrarepresentacion de determinados colectivos o geografias.
- Riesgo de alucinacion no aplica en sentido generativo, pero puede producir falsos positivos y negativos en la delimitacion de entidades, especialmente en MISC.
- Limite de contexto de 512 tokens: textos mas largos deben dividirse en fragmentos, lo que puede romper entidades a caballo entre fragmentos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del corpus CoNLL-2003 para usos derivados.
- El modelo tiene 22 descargas y 0 likes en el momento de la consulta; es un ajuste fino de autor individual sin validacion externa documentada, por lo que conviene evaluarlo en el dominio objetivo antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shireen126/bert-finetuned-ner
- Modelo base: https://huggingface.co/google-bert/bert-base-cased
- Dataset utilizado: https://huggingface.co/datasets/tomaarsen/conll2003
- Paper de BERT: https://arxiv.org/abs/1810.04805
- Paper de CoNLL-2003: https://arxiv.org/abs/cond-mat/0304044 (referencia del corpus en la literatura; no se ha verificado un enlace directo en la informacion disponible)
