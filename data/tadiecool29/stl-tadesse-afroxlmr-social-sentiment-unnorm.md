# tadiecool29/STL-Tadesse-AfroXLMR-Social-sentiment-UnNorm

## Resumen

STL-Tadesse-AfroXLMR-Social-sentiment-UnNorm es un modelo de clasificacion de sentimiento obtenido mediante fine-tuning del modelo base Tadesse/AfroXLMR-Social, un encoder multilingue de la familia XLM-R orientado a contenido de redes sociales. Lo desarrolla el usuario tadiecool29 y se distribuye con licencia MIT. El modelo resuelve una tarea concreta: asignar una etiqueta de sentimiento a textos, presumiblemente en contextos sociales y multilingues africanos, aunque la model card no documenta el dataset de entrenamiento.

El modelo tiene 559.893.507 parametros (aproximadamente 560 millones), lo que lo situa en la categoria de encoders de tamano medio, coherente con la arquitectura XLM-R base. El repositorio ocupa 2,3 GB en formato safetensors y es compatible con la libreria transformers y con endpoints de inferencia. Es relevante como ejemplo de adaptacion de un encoder multilingue a una tarea de clasificacion especifica, aunque la documentacion publicada es muy escasa.

La informacion disponible no detalla la composicion del dataset, los idiomas cubiertos ni los casos de uso previstos; la model card indica explicitamente "More information needed" en las secciones de descripcion, usos previstos y datos de entrenamiento. Los resultados declarados en el conjunto de evaluacion son moderados: F1 de 0,7565 y exactitud de 0,7581.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivado de XLM-R / AfroXLMR-Social) |
| Parametros totales | 559.893.507 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posible via herramientas externas) |
| Idiomas soportados | no disponible (modelo base multilingue, sin listado oficial) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Tadesse/AfroXLMR-Social, un encoder basado en la arquitectura XLM-R (transformer bidireccional) adaptado a texto de redes sociales. Sobre esa base se aplico un fine-tuning supervisado para clasificacion de sentimiento, con una cabeza de clasificacion anadida. El entrenamiento se realizo con el Trainer de transformers (version 5.24.0) sobre PyTorch 2.14.1, con AdamW fused, learning rate de 1e-5, batch de 16, scheduler coseno con 300 pasos de warmup, 10 epocas y precision mixta nativa (AMP).

No se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo tecnicas de RLHF o DPO (poco habituales en tareas de clasificacion). El nombre del modelo incluye el sufijo "UnNorm", que podria referirse a un preprocesado de texto sin normalizacion, pero la model card no lo aclara. Tampoco se especifica la funcion de perdida ni el numero de clases de sentimiento.

## Capacidades

- Clasificacion de sentimiento de texto (etiqueta unica por fragmento).
- Procesamiento de texto multilingue heredado del modelo base AfroXLMR-Social.
- Adecuado para textos cortos propios de redes sociales, segun el dominio del modelo base.
- No soporta generacion de texto: es un encoder de clasificacion.
- No dispone de tool calling ni function calling.
- No esta orientado a agentes ni a razonamiento multi-paso.
- No incorpora vision, audio ni modo thinking.
- No se documentan capacidades especiales adicionales.

## Casos de uso

- Monitorizacion de reputacion en redes sociales: clasificar menciones y comentarios en positivo, negativo o neutro para alimentar paneles de marca, aprovechando el dominio social del modelo base.
- Analisis de opinion en comunidades multilingues africanas: el modelo base AfroXLMR-Social esta orientado a idiomas africanos, por lo que puede aplicarse a comentarios en esas lenguas, siempre que se valide el rendimiento real.
- Moderacion de contenido asistida: priorizar mensajes con sentimiento negativo extremo para revision humana en foros o plataformas.
- Enriquecimiento de datasets: etiquetar grandes volumenes de texto social con sentimiento para entrenar modelos posteriores o construir dashboards analiticos.
- Investigacion academica en PLN social: servir como linea base de clasificacion de sentimiento para comparar con otros encoders multilingues.
- Clasificacion por lotes en pipelines de datos: al ser un encoder de 560M, puede ejecutarse en GPU de consumo con throughput alto para procesar miles de documentos por hora.
- Analisis de encuestas abiertas o feedback de usuarios: etiquetar respuestas de texto libre para segmentar por polaridad.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de evaluacion (model-index sin entradas; datos tomados de la model card):

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 1,9891 |
| Precision (sentiment) | 0,7621 |
| Recall (sentiment) | 0,7552 |
| F1 | 0,7565 |
| Exactitud (sentiment) | 0,7581 |

Evolucion durante el entrenamiento (mejor epoca en F1: 4,0 con 0,7590; mejor exactitud: 4,0 con 0,7631):

| Epoca | Validation loss | Precision | Recall | F1 | Exactitud |
|---|---|---|---|---|---|
| 1,0 | 0,6349 | 0,7332 | 0,7233 | 0,7095 | 0,7232 |
| 2,0 | 0,5860 | 0,7454 | 0,7475 | 0,7453 | 0,7531 |
| 3,0 | 0,6843 | 0,7613 | 0,7557 | 0,7569 | 0,7581 |
| 4,0 | 0,9430 | 0,7622 | 0,7575 | 0,7590 | 0,7631 |
| 5,0 | 1,3486 | 0,7423 | 0,7391 | 0,7379 | 0,7469 |
| 6,0 | 1,8634 | 0,7550 | 0,7504 | 0,7517 | 0,7544 |
| 7,0 | 1,9891 | 0,7621 | 0,7552 | 0,7565 | 0,7581 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,2 GB solo para pesos; con activaciones y overhead, entre 3 y 4 GB.
- VRAM estimada en fp16/bf16: aproximadamente 1,1 GB para pesos; entre 2 y 3 GB con overhead.
- Cabe en cualquier GPU de consumo moderna (RTX 3060 12 GB, RTX 4060, RTX 4090) e incluso en GPUs con 4-6 GB.
- Tambien puede ejecutarse en CPU para inferencia por lotes, con throughput menor.
- Despliegue recomendado: transformers con pipeline de clasificacion de texto, o servidores de inferencia como TGI o vLLM (soporte de encoder limitado en vLLM). llama.cpp/Ollama no son la via natural para un encoder de clasificacion, aunque es posible convertirlo a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano, se espera un throughput alto en GPU (miles de documentos por minuto en lotes), pero no hay mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STL-Tadesse-AfroXLMR-Social-sentiment-UnNorm | 559,9M | no disponible | Clasificacion de sentimiento | MIT | Hugging Face |
| Tadesse/AfroXLMR-Social (base) | no disponible | no disponible | Encoder multilingue social (preentrenamiento) | no disponible | Hugging Face |
| xlm-roberta-base | 278M | 512 tokens | Encoder multilingue generico | MIT | Hugging Face |
| cardiffnlp/twitter-xlm-roberta-base-sentiment | ~278M | 512 tokens | Sentimiento multilingue en Twitter | no disponible | Hugging Face |

La comparativa con alternativas especificas de sentimiento multilingue no esta respaldada por datos de rendimiento en la informacion disponible; los modelos citados son referencias de la misma categoria, pero no se han comparado numericamente.

## Limitaciones y advertencias

- Documentacion muy escasa: la model card no describe dataset, idiomas ni usos previstos, lo que dificulta evaluar su validez fuera del conjunto de evaluacion.
- Riesgo de sobreajuste: la loss de validacion aumenta a partir de la epoca 2 y llega a 1,9891 en la epoca 7, mientras la loss de entrenamiento cae a 0,0324; el modelo final puede estar sobreajustado.
- Rendimiento moderado: F1 y exactitud en torno a 0,76, sin comparacion con lineas base ni intervalos de confianza.
- Sesgos desconocidos: al no documentarse el dataset, no se pueden evaluar sesgos demograficos, linguisticos o de dominio.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificaciones erroneas con alta confianza.
- Cobertura idiomatica no verificada: aunque el modelo base es multilingue, no hay lista oficial de idiomas soportados ni evaluacion por idioma.
- Licencia MIT permite uso comercial, pero sin garantias del autor y sin documentacion sobre procedencia de los datos de entrenamiento.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion externa.
- El sufijo "UnNorm" sugiere un preprocesado concreto no documentado; conviene replicar el pipeline de tokenizacion del autor para obtener resultados comparables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tadiecool29/STL-Tadesse-AfroXLMR-Social-sentiment-UnNorm
- Modelo base: https://huggingface.co/Tadesse/AfroXLMR-Social
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
