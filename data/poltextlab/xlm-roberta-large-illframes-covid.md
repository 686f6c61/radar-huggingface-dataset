# poltextlab/xlm-roberta-large-illframes-covid

## Resumen

`poltextlab/xlm-roberta-large-illframes-covid` es un modelo de lenguaje basado en la arquitectura XLM-RoBERTa-large, publicado por el grupo de investigacion PolTextLab. Se trata de un modelo encoder-only afinado para una tarea concreta de clasificacion de texto, presumiblemente orientada a la deteccion de marcos de interpretacion (frames) relacionados con la COVID-19, a juzgar por el sufijo `illframes-covid` del identificador.

El modelo cuenta con 559.897.607 parametros y se distribuye en formato PyTorch y safetensors, con un tamano de repositorio de 17,9 GB. No es un modelo generativo: es un encoder multilingue que produce representaciones y logits de clasificacion, por lo que su uso previsto es el analisis de textos, no la generacion.

Su relevancia radica en que ofrece una solucion especializada y reproducible para investigacion en comunicacion politica y analisis de discurso durante la pandemia, aunque su acceso esta restringido (gated) y la informacion publica disponible sobre licencia, idiomas y datos de entrenamiento es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa-large (transformer encoder-only) |
| Parametros totales | 559.897.607 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (XLM-RoBERTa-large admite hasta 512 tokens, aunque no se confirma en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (XLM-RoBERTa es multilingue por diseno, pero no se especifica en la ficha) |
| Licencia | no disponible |
| Formato de pesos | PyTorch y safetensors |

## Arquitectura y entrenamiento

El modelo se basa en XLM-RoBERTa-large, un transformer encoder-only multilingue con 24 capas y 559,9 millones de parametros. Este tipo de arquitectura produce representaciones contextuales bidireccionales y se utiliza tipicamente para tareas de clasificacion, etiquetado de secuencias y extraccion de caracteristicas, no para generacion de texto.

No se dispone de informacion publica sobre el proceso de afinado: no se indican el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas como RLHF o DPO (poco habituales en modelos encoder-only) ni las metricas de evaluacion. El sufijo `illframes-covid` sugiere un ajuste especifico para clasificar marcos interpretativos en textos sobre COVID-19, pero no hay documentacion que lo confirme.

## Capacidades

- Clasificacion de texto: el modelo esta afinado para una tarea concreta (presumiblemente deteccion de frames en discurso sobre COVID-19).
- Extraccion de representaciones: al ser un encoder, puede utilizarse para obtener embeddings contextuales de textos multilingues.
- Capacidad multilingue potencial: heredada de XLM-RoBERTa, aunque no se confirma en la ficha.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso, vision ni audio.
- No se documentan capacidades especiales como modo de razonamiento o etiquetas think.

## Casos de uso

- Analisis de discurso politico: clasificar articulos de prensa o publicaciones en redes sociales sobre COVID-19 segun el marco interpretativo dominante, aprovechando el afinado especifico del modelo.
- Investigacion en comunicacion: procesar grandes corpus de noticias para medir la presencia de distintos frames durante la pandemia y comparar su evolucion temporal.
- Monitorizacion de medios: integrar el modelo en un pipeline de ingestion de noticias para etiquetar automaticamente piezas informativas y detectar tendencias narrativas.
- Estudios academicos comparados: usar el modelo como baseline reproducible en investigaciones sobre framing, siempre que se acepten las condiciones de acceso restringido.
- Clasificacion de encuestas abiertas: procesar respuestas de texto libre sobre percepciones de la COVID-19 y agruparlas por marcos interpretativos.
- Filtrado y triaje de corpus: preclasificar documentos antes de un analisis cualitativo manual, reduciendo el volumen que revisan los investigadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 2,2 GB solo para pesos, mas memoria para activaciones y batch.
- En FP16/BF16: aproximadamente 1,1 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en precision reducida; RTX 3060, RTX 4090, A100 o H100 son opciones validas segun el tamano del batch.
- Cabe en GPU de consumo: si, en modelos como RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: transformers de Hugging Face, vLLM (para modelos encoder con soporte), ONNX Runtime y TGI con soporte limitado para encoders.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| poltextlab/xlm-roberta-large-illframes-covid | 559,9 M | no disponible | Clasificacion de frames COVID-19 | no disponible | Gated |
| xlm-roberta-large (FacebookAI) | 559,9 M | 512 tokens | Modelo base multilingue | MIT | Abierta |
| roberta-large (FacebookAI) | 355 M | 512 tokens | Modelo base en ingles | MIT | Abierta |
| poltextlab/xlm-roberta-large-illframes (si existe version general) | no disponible | no disponible | Clasificacion de frames | no disponible | no disponible |

La comparativa se limita al modelo base XLM-RoBERTa-large, ya que no se dispone de informacion sobre otros modelos afinados equivalentes de PolTextLab.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo, lo que puede limitar su uso en produccion o en entornos automatizados.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido, por lo que se recomienda precaucion antes de integrarlo en productos.
- Documentacion escasa: no hay model card publica con datos de entrenamiento, metricas ni limitaciones conocidas.
- Sesgos desconocidos: al no documentarse el dataset de afinado, no se pueden evaluar sesgos de dominio, idioma o ideologia.
- Riesgo de sobreajuste a la tarea: al ser un modelo afinado para un dominio concreto (COVID-19), su rendimiento fuera de ese ambito sera limitado.
- Idiomas no confirmados: aunque XLM-RoBERTa es multilingue, no se especifica que idiomas cubre el afinado.
- Contexto limitado: los modelos XLM-RoBERTa tienen una ventana maxima de 512 tokens, lo que restringe el analisis de documentos largos.

## Enlaces

- Hugging Face: https://huggingface.co/poltextlab/xlm-roberta-large-illframes-covid
- No se han encontrado otros enlaces relevantes (papers, blogs, repos, demos) en la informacion disponible.
