# tkhshtsh0917/torenia-4B

## Resumen

torenia-4B v0.3.0 es un modelo de 4,84 mil millones de parametros derivado por ajuste fino de Qwen/Qwen3.5-4B, desarrollado por el usuario tkhshtsh0917 y publicado bajo licencia Apache 2.0. Su tarea principal es el reranking de pasajes en japones: recibe una pregunta y un pasaje y emite una decision binaria que se interpreta como puntuacion de relevancia, con el objetivo de ordenar resultados de busqueda para revision humana.

El modelo no es un generador de texto al uso: utiliza una interfaz de decision propia (archivo `decision_inference.json`) que las pipelines estandar `text-generation` y `sequence-classification` de Transformers no implementan. Requiere el codigo del repositorio torenia (v0.8.1) para puntuar pares pregunta-pasaje uno a uno, con un limite estricto de 2.048 tokens que incluye prompt y esquema. Ademas de la relevancia, la misma carga de pesos permite una funcion experimental de revision de evidencia (priorizacion de afirmaciones para verificar contra la fuente original).

Es relevante porque plantea un uso acotado y conservador de un LLM de 4B: en lugar de confiar en la generacion para etiquetar respuestas, extrae una senal de ordenacion calibrada para busqueda en japones y deja la decision final al revisor. Solo existe en idioma japones y acumula 235 descargas y 0 likes en el Hub, con el repositorio actualizado el 31 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `qwen3_5_text` (base Qwen/Qwen3.5-4B); no disponible el detalle interno |
| Parametros totales | 4.841.450.496 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 2.048 tokens maximo, incluyendo prompt y esquema |
| Tipos de cuantizacion | BF16 (export de Transformers en este repo); GGUF con Q8_0, BF16 y Q4_K_M en el repo torenia-4B-GGUF |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers, BF16) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un modelo de texto de tipo transformer con 4,84 mil millones de parametros, y ha sido ajustado por el autor para una tarea de decision/ranking de pasajes. La model card describe el resultado como un "decision-model": el modelo no completa texto libre, sino que emite una respuesta binaria de la que se extrae un score que se ordena de forma descendente. El repositorio incluye tokenizer y `decision_inference.json`, y la inferencia debe realizarse con el script `examples/rank_passages.py` del checkout de torenia.

No se publican en la informacion disponible datos como numero de tokens de entrenamiento, composicion del dataset de ajuste, ni si se emplearon tecnicas como RLHF, DPO o preferencias. Tampoco se detalla si la cabecera de decision se construye mediante un prompt estructurado con esquema o mediante pesos adicionales. La card advierte explicitamente de que puede haber habido exposicion previa de los datos de evaluacion durante el preentrenamiento del modelo base.

Existe una variante de pesos en el mismo formato y versión que incorpora una utilidad experimental de revision de evidencia para una sola fuente (priorizacion de afirmaciones por soporte). La card indica que sus puntuaciones no estan calibradas y tienen un significado distinto al de la relevancia de pasajes, y que la revision tambien debe cubrir las afirmaciones con puntuaciones altas.

## Capacidades

- Puntuacion de relevancia pasaje-pregunta en japones, una consulta cada vez, para ordenar resultados de busqueda.
- Interfaz de decision binaria que se traduce en un score continuo; el script de ejemplo ordena por score descendente y preserva IDs y rangos originales.
- Seleccion de evidencia para dos requisitos simultaneos (guide de seleccion).
- Revision de evidencia de una fuente (preview): priorizacion de afirmaciones para verificacion humana contra el texto original.
- Preserva el orden de recuperacion original en caso de empate y conserva todos los IDs.
- Capacidades multilingues: solo japones.
- No soporta tool calling ni generacion de texto libre como funcion principal.

## Casos de uso

- Reranking en busqueda japonesa: se puntuan los pasajes recuperados por el indice inicial (BM25, embeddings) y se presentan al revisor los de mayor score primero; el modelo evalida si el pasaje responde explicitamente a parte de la pregunta, lo que ayuda a filtrar resultados ruidosos sin etiquetar automaticamente.
- Revision humana asistida en dominios sensibles (legal, medico, soporte): el modelo ordena los candidatos y el humano solo inspecciona los primeros puestos; es adecuado porque la card lo disena para "most promising passages to a reviewer first" y admite respuestas parciales.
- Verificacion de afirmaciones en informes: con la utilidad de revision, se introducen pregunta, afirmacion y uno o dos fragmentos de la misma fuente; las puntuaciones mas bajas indican falta de soporte o contradiccion y se revisan primero, manteniendo todas las afirmaciones en la cola.
- Seleccion de evidencia para requisitos multiples: cuando una pregunta tiene dos requisitos, el modelo puede priorizar pasajes que cubren uno u otro, permitiendo que un humano compruebe si ambos estan satisfechos antes de usar el pasaje.
- Evaluacion comparativa de motores de busqueda: al generar scores por par pregunta-pasaje, se pueden construir metricas de ranking (MAP, recall en la mitad superior) para comparar indices o recuperadores antes de desplegar un sistema de RAG.
- Filtrado previo en pipelines de RAG japoneses: como paso de reranking ligero sobre top-K antes de un generador, siempre que se trate el resultado como prioridad de revision y no como etiqueta definitiva.

## Benchmarks y rendimiento

Evaluacion de ranking de pasajes en la particion de desarrollo de Japanese MIRACL (738 preguntas, 7.663 pasajes juzgados, 1.594 positivos, revisiones concretas del corpus y del dataset):

| Modelo | Mean AP | Recall de positivos en la mitad superior |
|---|---:|---:|
| torenia 4B Q8_0 | 0,8324 | 89,02 % |
| Qwen3.5-4B antes del ajuste torenia, misma interfaz de decision | 0,7674 | 84,76 % |
| Ruri v3 310M (similitud de embeddings) | no disponible en la informacion suministrada | no disponible en la informacion suministrada |

Comprobacion exploratoria de revision de evidencia (204 afirmaciones de 135 preguntas, etiquetadas por dos jueces de IA y un tercer adjudicador: 48 insuficientemente soportadas y 3 contradichas). Revisando los 102 scores mas bajos se localizaron 47 de esas 51:

| Formato | Sobresalientes encontradas de 51 |
|---|---:|
| torenia 4B GGUF Q8_0 | 47 |
| torenia 4B GGUF BF16 | 47 |
| torenia 4B GGUF Q4_K_M | 48 |
| Modelo base | 45 |

La card reporta un intervalo de confianza al 95 % emparejado para la diferencia de recall entre Q8_0 y el base de -2,33 a +18,52 puntos porcentuales, y senala que los tres formatos torenia fallaron una de las contradicciones. La propia card califica estos resultados como evidencia exploratoria y no como benchmark de Transformers.

## Requisitos de hardware

- Memoria: la card indica aproximadamente 9 GiB para los pesos mas memoria de inferencia en BF16 con el ejemplo sobre CPU.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; la card menciona `--device cuda` en una GPU compatible.
- Consumidor: cabe en GPU de 12-16 GB en cuantizacion GGUF Q8_0; Q4_K_M reduce aun mas el requisito, aunque no se publican cifras oficiales de VRAM para esos formatos.
- Despliegue: existe repo de GGUF para llama.cpp (tkhshtsh0917/torenia-4B-GGUF, tag v0.3.0) y una ruta Transformers via scripts del checkout torenia con uv; no se menciona soporte de vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| torenia-4B v0.3.0 | 4,84 B | 2.048 tokens | Reranking de pasajes en japones + revision de evidencia | Apache 2.0 | Hugging Face (Transformers BF16 y GGUF) |
| Qwen/Qwen3.5-4B | 4,84 B (estimado, no confirmado en la informacion) | no disponible | Generacion de texto | no disponible en la informacion | Hugging Face |
| torenia-4B-relevance v0.2.0 (ID antiguo) | 4,84 B | 2.048 tokens | Relevancia de pasajes | Apache 2.0 | Hugging Face (pasa a privado el 26 de enero de 2027 a las 09:00 UTC) |
| Ruri v3 310M | 310 M | no disponible | Embeddings para recuperacion en japones | no disponible en la informacion | Hugging Face |

La unica comparacion numerica publicada es la del benchmark MIRACL mostrada arriba; no hay datos del resto de modelos en la informacion suministrada.

## Limitaciones y advertencias

- El modelo solo cubre japones; no se ha evaluado su comportamiento en castellano ni en otras lenguas.
- Limite estricto de 2.048 tokens incluyendo prompt y esquema; la card pide rechazar entradas que lo superen y no recortar evidencia en silencio.
- No usar para etiquetado automatico de respuestas correctas ni para decidir el cierre de una busqueda: la card lo desaconseja expresamente y recomienda revisar tambien los candidatos de baja posicion.
- Las puntuaciones de revision de evidencia no estan calibradas y tienen un significado distinto al de relevancia; no son aptas para aprobacion automatica.
- Riesgo de alucinacion no cuantificado, aunque el diseno restringe la salida a una decision binaria sobre texto aportado por el usuario.
- Posible exposicion previa de datos de evaluacion durante el preentrenamiento del modelo base.
- Los repos con el mismo nombre de archivo cambian segun la version: hay que fijar `--revision v0.3.0` o `v0.1.0` y guardar cada version en directorios distintos. Desde el 27 de diciembre de 2026, una descarga sin pin devuelve el modelo general v0.3.0 y no la version de parada de busqueda v0.1.0, cuyo umbral solo aplica a la configuracion original.
- El ID antiguo tkhshtsh0917/torenia-4B-relevance pasara a privado el 26 de enero de 2027 a las 09:00 UTC; los pesos v0.2.0 ya descargados siguen siendo utilizables.
- La licencia Apache 2.0 permite uso comercial, pero las restricciones operativas de la card (uso como priorizacion para revision humana) deben respetarse igualmente.
- La model card marca `inference: false`: no hay inferencia alojada y las pipelines estandar de Transformers no son compatibles; la integracion requiere el codigo de torenia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tkhshtsh0917/torenia-4B
- Pesos GGUF: https://huggingface.co/tkhshtsh0917/torenia-4B-GGUF/tree/v0.3.0
- Repositorio de codigo torenia (v0.8.1): https://github.com/tkhshtsh0917/torenia/tree/v0.8.1
- Guia de ranking de relevancia: https://github.com/tkhshtsh0917/torenia/blob/v0.8.1/docs/guides/relevance.md
- Guia de seleccion de evidencia: https://github.com/tkhshtsh0917/torenia/blob/v0.8.1/docs/guides/selection.md
- Guia de revision de afirmaciones: https://github.com/tkhshtsh0917/torenia/blob/v0.8.1/docs/guides/review.md
- Guia de la version de parada de busqueda: https://github.com/tkhshtsh0917/torenia/blob/v0.8.1/docs/guides/serve.md
- Version v0.1.0 en el Hub: https://huggingface.co/tkhshtsh0917/torenia-4B/tree/v0.1.0
- Dataset MIRACL (ja): https://huggingface.co/datasets/miracl/miracl/tree/5be20db9509754dadad47689368639fcec739c00/miracl-v1.0-ja
- Corpus MIRACL: https://huggingface.co/datasets/miracl/miracl-corpus/tree/d921ec7e349ce0d28daf30b2da9da5ee698bef0d
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
