# omkar334/reranker-ModernBERT-base-gooaq-lora

## Resumen

`omkar334/reranker-ModernBERT-base-gooaq-lora` es un reranker de tipo cross-encoder construido mediante un adaptador LoRA sobre el modelo base `answerdotai/ModernBERT-base` (159 M de parametros). Lo desarrolla el usuario omkar334 y su proposito es reordenar candidatos recuperados por un sistema de busqueda (por ejemplo, los 100 primeros resultados de BM25) en tareas de respuesta a preguntas y recuperacion de informacion en ingles. El adaptador entrenable son 9,8 M de parametros (el 6,1 % del total) y el repositorio solo almacena el adaptador y la cabeza de clasificacion (39 MB), descargando el backbone al cargar.

El modelo se entreno exclusivamente sobre los primeros 100.000 pares del dataset GooAQ, con cinco negativos duros minados por pregunta y perdida `BinaryCrossEntropyLoss(pos_weight=5)`. Su relevancia es metodologica: demuestra que un ajuste fino con LoRA iguala en recuperacion a un ajuste fino completo sobre el mismo backbone con solo un 6 % de parametros entrenables, aunque pierde aproximadamente 0,01 nDCG@10 en el conjunto de desarrollo de GooAQ.

Conviene leerlo como una receta reproducible y un punto de partida, no como un reranker de proposito general: mejora a BM25 en los tres conjuntos de NanoBEIR usados en la receta (MSMARCO, NFCorpus, NQ), pero es peor que BM25 en la media de los 11 conjuntos de NanoBEIR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en ModernBERT-base con adaptador LoRA y cabeza de clasificacion |
| Parametros totales | 159 M (backbone ModernBERT-base) |
| Parametros activos | 9,8 M entrenables en el adaptador LoRA (6,1 %) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de ModernBERT-base) |
| Tipos de cuantizacion | No disponible (el checkpoint se evalua en fp32; entrenamiento en bf16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT + cabeza de clasificacion) |
| Libreria | sentence-transformers (CrossEncoder) |
| Tamano del repositorio | 0,1 GB (39 MB de adaptador y cabeza) |
| Modelo base | answerdotai/ModernBERT-base |
| Requisito de carga | transformers >= 5.18.0 |

## Arquitectura y entrenamiento

El modelo es un cross-encoder: recibe un par (consulta, documento) y produce una puntuacion de relevancia mediante una cabeza de clasificacion. El backbone es ModernBERT-base, un transformer encoder de 159 M de parametros. Sobre el se aplica un adaptador LoRA con `r=64`, `lora_alpha=128`, `lora_dropout=0.1` y modulos objetivo `Wqkv` y `Wo`, dejando entrenables tambien `classifier` y `head` via `modules_to_save`. El resultado son 9,8 M de parametros entrenables.

El entrenamiento usa los primeros 100.000 pares de `sentence-transformers/gooaq` (1.000 reservados para desarrollo), con cinco negativos duros minados por pregunta mediante `static-retrieval-mrl-en-v1` y perdida `BinaryCrossEntropyLoss(pos_weight=5)`. Se entrena 1 epoca con batch size 64, precision bf16, learning rate 2e-4 y semilla 3. Los scripts de entrenamiento son `examples/cross_encoder/training/peft/training_gooaq_lora.py` (LoRA) y `examples/cross_encoder/training/rerankers/training_gooaq_bce.py` (ajuste completo) del repositorio de sentence-transformers.

## Capacidades

- Puntuacion de relevancia de pares (consulta, documento) para reordenamiento en pipelines de recuperacion.
- Integracion directa con `sentence_transformers.CrossEncoder` mediante `model.predict([(query, doc), ...])`.
- Uso como segunda etapa de un pipeline retrieve-then-rerank sobre candidatos BM25.
- Entrenamiento en ingles para tareas de respuesta a preguntas y busqueda documental.
- Soporte de carga via PEFT: requiere `transformers>=5.18.0`.
- No dispone de generacion de texto, tool calling, modo de razonamiento ni capacidades multimodales: es un modelo discriminativo de ranking.

## Casos de uso

- Reordenamiento de resultados de busqueda interna: recuperar los 100 primeros candidatos con BM25 o un retriever disperso y reordenarlos con el cross-encoder para mejorar el top-10 en consultas en ingles; es el escenario exacto para el que se entreno.
- Preguntas frecuentes en ingles: dado un banco de respuestas, puntuar cada par pregunta-respuesta y devolver la mas relevante, aprovechando el entrenamiento sobre GooAQ, un dataset de pares pregunta-respuesta.
- Filtrado previo en pipelines RAG: descartar pasajes poco relevantes antes de pasarlos a un modelo generador, reduciendo el contexto enviado y el coste de inferencia.
- Evaluacion comparativa de tecnicas de ajuste: servir como referencia reproducible para medir LoRA frente a ajuste completo con el mismo backbone y los mismos datos.
- Clasificacion de pares en anotacion asistida: priorizar pares candidatos para revision humana en tareas de construccion de datasets de QA.
- Base para adaptacion a dominio: partir del adaptador y reentrenarlo con datos propios en ingles para un dominio concreto (soporte tecnico, documentacion legal, catalogos), manteniendo el coste de entrenamiento bajo.
- Prototipado en entornos con recursos limitados: el repositorio ocupa 0,1 GB y el adaptador se puede cargar sobre una GPU consumer para experimentos rapidos.

## Benchmarks y rendimiento

Resultados publicados en la model card. Las cifras de recuperacion son nDCG@10 reordenando los 100 primeros candidatos de BM25 de NanoBEIR, con el checkpoint guardado recargado en fp32. La media se calcula sobre 5 semillas; este checkpoint es la semilla mediana de su configuracion.

| Modelo | GooAQ dev | NanoBEIR, 3 datasets | NanoBEIR, 11 datasets |
|---|---|---|---|
| BM25 sin reranker | - | 0,455 | 0,572 |
| Ajuste completo, lr 2e-5 | 0,7736 ± 0,0019 | 0,447 ± 0,063 | 0,456 ± 0,064 |
| Ajuste completo, lr 5e-5 | 0,7760 ± 0,0029 | 0,498 ± 0,038 | 0,501 ± 0,039 |
| LoRA, lr 2e-4 (este checkpoint) | 0,7663 ± 0,0019 | 0,498 ± 0,029 | 0,508 ± 0,022 |

Rendimiento de este checkpoint concreto: GooAQ dev 0,7646; NanoBEIR 3 datasets 0,510 (MSMARCO 0,596, NFCorpus 0,366, NQ 0,570); NanoBEIR 11 datasets 0,506. Los tres conjuntos de la receta son NanoMSMARCO, NanoNFCorpus y NanoNQ.

## Requisitos de hardware

- Inferencia en fp32 sobre 159 M de parametros: aproximadamente 0,6-0,7 GB de pesos mas overhead de activaciones; cabe holgadamente en cualquier GPU consumer con 4 GB o mas de VRAM.
- Tambien es viable en CPU para lotes pequenos, aunque con mayor latencia.
- GPU recomendadas: cualquier RTX 3060/4060 o superior para uso interactivo; A100/H100 solo tienen sentido para procesar lotes muy grandes.
- Despliegue: `sentence-transformers` (CrossEncoder) es la via documentada. No hay informacion sobre soporte en vLLM, TGI, llama.cpp u Ollama; al ser un cross-encoder de ranking, las opciones habituales son sentence-transformers o un servidor de inferencia de embeddings/reranking.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GooAQ dev | NanoBEIR 11 datasets | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (LoRA sobre ModernBERT-base) | 159 M (9,8 M entrenables) | No disponible | 0,7646 (checkpoint) | 0,506 (checkpoint) | Apache 2.0 | Hugging Face |
| reranker-ModernBERT-base-gooaq-bce (ajuste completo, lr 5e-5) | 159 M | No disponible | 0,7760 ± 0,0029 | 0,501 ± 0,039 | Apache 2.0 | Hugging Face |
| Ajuste completo, lr 2e-5 (repo default) | 159 M | No disponible | 0,7736 ± 0,0019 | 0,456 ± 0,064 | Apache 2.0 | Hugging Face |
| BM25 sin reranker (linea base) | No aplica | No aplica | - | 0,572 | No aplica | No aplica |

Frente al ajuste completo con lr 5e-5, el LoRA iguala en recuperacion (0,498 en los 3 datasets, 0,508 frente a 0,501 en los 11) con un 6 % de parametros entrenables, pero pierde unos 0,01 nDCG@10 en GooAQ dev. No se han proporcionado comparaciones con otros rerankers de terceros (por ejemplo, modelos de la familia BGE o MiniLM) en la informacion disponible.

## Limitaciones y advertencias

- Entrenado solo con GooAQ y un unico backbone; no es un reranker de proposito general.
- Es peor que BM25 en la media de los 11 conjuntos de NanoBEIR (0,506 frente a 0,572), incluidos SciFact, ClimateFEVER y HotpotQA.
- Solo ingles; no hay soporte multilingue.
- El checkpoint publicado es la semilla mediana de su configuracion, no la mejor; la variabilidad entre semillas es del orden de 0,02-0,06 nDCG@10 segun el conjunto.
- Riesgo de sobreajuste al dominio de preguntas y respuestas de GooAQ; el rendimiento en dominios tecnicos o legales puede degradarse.
- La carga del adaptador exige `transformers>=5.18.0`; versiones anteriores fallaran.
- Licencia Apache 2.0: uso comercial permitido con las obligaciones habituales de atribucion y aviso de cambios.
- Al ser un cross-encoder, el coste de inferencia escala con el numero de pares a puntuar; para catalogos grandes conviene limitar la etapa de reranking a los 50-100 primeros candidatos.
- No se han publicado datos de sesgos, tasas de alucinacion (no aplica a un modelo discriminativo) ni evaluaciones de robustez fuera de los conjuntos citados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omkar334/reranker-ModernBERT-base-gooaq-lora
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Variante de ajuste completo (lr 5e-5): https://huggingface.co/omkar334/reranker-ModernBERT-base-gooaq-bce
- Dataset de entrenamiento: https://huggingface.co/datasets/sentence-transformers/gooaq
- Documentacion de CrossEncoder: https://sbert.net/docs/cross_encoder/usage/usage.html
