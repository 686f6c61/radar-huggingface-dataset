# UMCU/MedRoBERTa.nl_MeSH_biencoder_cosine

## Resumen

MedRoBERTa.nl_MeSH_biencoder_cosine es un modelo de embeddings de frases (sentence transformer) especializado en texto biomedico en neerlandes, desarrollado por el UMCU (University Medical Center Utrecht). Se trata de un fine-tuning del modelo base CLTL/MedRoBERTa.nl, un RoBERTa adaptado al dominio medico neerlandes, entrenado con la perdida CosineSimilarityLoss para producir representaciones densas utiles en tareas de similitud semantica y recuperacion de informacion.

El modelo resuelve el problema de la busqueda semantica y el emparejamiento de conceptos en literatura biomedica en neerlandes, un idioma con menos recursos que el ingles en el ambito clinico. Se ha entrenado sobre un conjunto de datos de aproximadamente 900.000 pares derivados de resumenes de PubMed en neerlandes anotados con terminos MeSH (Medical Subject Headings), lo que lo orienta especificamente al emparejamiento entre texto libre y vocabulario controlado medico.

Con 125.978.112 parametros (aproximadamente 126 millones), arquitectura RoBERTa y pesos en formato safetensors, es un modelo compacto y desplegable en hardware modesto. Su relevancia actual radica en la escasez de modelos de embeddings biomedicos para neerlandes y en su licencia AGPL-3.0, que condiciona su uso en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (transformer encoder, biencoder de sentence-transformers) |
| Parametros totales | 125.978.112 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (RoBERTa base, habitualmente 512 tokens; no confirmado en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | neerlandes (nl); lista completa de idiomas no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura RoBERTa, un transformer encoder bidireccional, configurado como biencoder dentro del ecosistema sentence-transformers. Produce un unico vector denso por frase o pasaje, pensado para similitud semantica y recuperacion. Parte del checkpoint CLTL/MedRoBERTa.nl, ya adaptado al dominio biomedico neerlandes mediante preentrenamiento continuado.

El fine-tuning emplea la perdida CosineSimilarityLoss sobre un conjunto de aproximadamente 900.000 pares (dataset_size:900000), construido a partir del dataset UMCU/PubmedAbstracts_Dutch_v1_with_MeSH. Este dataset vincula resumenes de PubMed traducidos al neerlandes con sus terminos MeSH, de modo que el entrenamiento enseña al modelo a acercar representaciones de texto libre y conceptos controlados. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO; estos datos no estan disponibles. El modelo se genero con la libreria Trainer (tag generated_from_trainer).

## Capacidades

- Generacion de embeddings densos de frases y pasajes en neerlandes biomedico.
- Similitud semantica entre textos (pipeline sentence-similarity).
- Extraccion de caracteristicas (feature-extraction) para tareas downstream.
- Recuperacion de informacion y busqueda semantica sobre literatura medica.
- Emparejamiento entre texto libre y terminos MeSH (vocabulario controlado).
- Agrupamiento y deduplicacion semantica de documentos clinicos.
- Compatible con text-embeddings-inference y endpoints de Hugging Face.
- No soporta generacion de texto, tool calling, agentes ni vision; es un modelo exclusivamente de representacion.

## Casos de uso

- Busqueda semantica en repositorios de literatura biomedica en neerlandes: indexar resumenes de PubMed y recuperar pasajes relevantes mediante similitud coseno de embeddings, superando la busqueda por palabras clave.
- Anotacion automatica con MeSH: dado un resumen clinico, recuperar los terminos MeSH mas proximos en el espacio de embeddings para asistir el etiquetado manual o semi-automatico.
- Sistemas de preguntas y respuestas sobre documentacion medica: usar los embeddings para seleccionar los fragmentos de contexto mas relevantes antes de pasarlos a un modelo generativo.
- Deduplicacion y agrupamiento de articulos: calcular similitudes entre resumenes para detectar publicaciones redundantes o agrupar tematicamente una coleccion.
- Recomendacion de literatura: sugerir articulos relacionados a un investigador a partir de un resumen o titulo de referencia.
- Clasificacion y enrutamiento de documentos clinicos: emplear los embeddings como caracteristicas de entrada en clasificadores de especialidad medica o tipo de estudio.
- Motor de busqueda interno para hospitales o bibliotecas medicas neerlandesas, con despliegue ligero gracias a sus 126 millones de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,5 GB para los pesos; en fp16, alrededor de 0,25 GB.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060 6 GB, RTX 3060, RTX 4090) e incluso en CPU para cargas moderadas.
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir lotes grandes; RTX 4090 para desarrollo y despliegue de pequena escala.
- Opciones de despliegue: sentence-transformers, Hugging Face Text Embeddings Inference (TEI), vLLM con soporte de embeddings, FastAPI con sentence-transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera baja latencia en GPU, pero no hay cifras confirmadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UMCU/MedRoBERTa.nl_MeSH_biencoder_cosine | 125.978.112 | no disponible | Biomedico neerlandes | AGPL-3.0 | Hugging Face |
| CLTL/MedRoBERTa.nl (modelo base) | no disponible en esta informacion | no disponible | Biomedico neerlandes | no disponible | Hugging Face |
| Otros modelos de embeddings biomedicos en neerlandes | no disponible | no disponible | Biomedico | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo ni de alternativas equivalentes documentadas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en neerlandes biomedico; su rendimiento fuera de ese dominio o idioma no esta garantizado.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de sesgo derivado de la distribucion del corpus de PubMed y de los terminos MeSH, que pueden infrarrepresentar areas o poblaciones concretas.
- Posible degradacion en textos clinicos no publicados (notas clinicas, informes) por el sesgo hacia literatura cientifica.
- La licencia AGPL-3.0 impone obligaciones de copyleft: el uso en servicios en red puede requerir la publicacion del codigo modificado; revisar antes de un despliegue comercial.
- La longitud de contexto no esta confirmada; asumir el limite habitual de RoBERTa (512 tokens) hasta verificarlo.
- Con solo 64 descargas y 0 likes, la validacion comunitaria es muy limitada; conviene evaluar el modelo en el caso de uso concreto antes de produccion.
- No se han publicado benchmarks que respalden su calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UMCU/MedRoBERTa.nl_MeSH_biencoder_cosine
- Modelo base: https://huggingface.co/CLTL/MedRoBERTa.nl
- Dataset de entrenamiento: https://huggingface.co/datasets/UMCU/PubmedAbstracts_Dutch_v1_with_MeSH
- Paper de Sentence-BERT (arXiv:1908.10084): https://arxiv.org/abs/1908.10084
