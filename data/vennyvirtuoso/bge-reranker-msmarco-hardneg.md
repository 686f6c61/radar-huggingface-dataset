# vennyvirtuoso/bge-reranker-msmarco-hardneg

## Resumen

bge-reranker-msmarco-hardneg es un cross-encoder neuronal para reordenamiento (reranking) de pasajes en pipelines de recuperacion de informacion, desarrollado por el usuario vennyvirtuoso como un ajuste fino del checkpoint BAAI/bge-reranker-base. El modelo resuelve el problema de la segunda etapa de un pipeline RAG: dada una consulta y un conjunto de candidatos recuperados por BM25 o por un bi-encoder denso, asigna una puntuacion de relevancia conjunta (query, pasaje) que permite reordenar los resultados con mayor precision.

El ajuste se ha realizado sobre el dataset sentence-transformers/msmarco-hard-negatives, que contiene tripletas con negativos dificiles, un regimen de entrenamiento especialmente util para que el modelo aprenda a discriminar pasajes tematicamente cercanos pero irrelevantes. El checkpoint resultante mantiene la arquitectura XLM-RoBERTa base del modelo original, con 278 millones de parametros y un tamano de repositorio de 1,1 GB en formato safetensors.

Es relevante por tres motivos: la licencia Apache 2.0 permite uso comercial sin restricciones, la integracion nativa con sentence-transformers y Text Embeddings Inference facilita el despliegue en produccion, y el autor reporta una precision binaria de reordenamiento del 90,90 por ciento en un split de test disjunto. Con solo 121 descargas y 1 like en el momento de la consulta, es un modelo de nicho con validacion comunitaria limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en XLM-RoBERTa (transformer encoder) |
| Parametros totales | 278.044.417 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (XLM-RoBERTa base soporta hasta 512 tokens de entrada) |
| Tipos de cuantizacion | no disponible de forma explicita; al ser safetensors fp32/fp16 es convertible a int8, GGUF y ONNX |
| Idiomas soportados | no disponible (XLM-RoBERTa es multilingue por herencia del backbone, sin evaluacion reportada) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un cross-encoder: recibe como entrada el par (consulta, pasaje) concatenado y produce una unica puntuacion de relevancia mediante la cabeza de clasificacion sobre el token [CLS]. El backbone es XLM-RoBERTa base, heredado de BAAI/bge-reranker-base, lo que implica 12 capas, 768 dimensiones ocultas y aproximadamente 278 millones de parametros. A diferencia de los bi-encoders, el cross-encoder no genera embeddings reutilizables: cada par requiere una pasada completa por el modelo, lo que limita su uso a la segunda etapa de reordenamiento sobre un top-k acotado.

El entrenamiento se realizo durante 3 epocas sobre sentence-transformers/msmarco-hard-negatives, un dataset de tripletas (consulta, pasaje positivo, pasajes negativos dificiles) derivado de MS MARCO. Los negativos dificiles provienen de rankings de modelos de recuperacion, lo que fuerza al cross-encoder a aprender distinciones finas entre pasajes lexicamente y semanticamente proximos. El autor declara precision mixta bfloat16/fp16 durante el ajuste. No se especifica el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables tipicamente a rerankers supervisados). La evaluacion se realizo sobre un split de test disjunto por grupos para evitar fuga de datos.

## Capacidades

- Puntuacion de relevancia (query, pasaje) para reordenamiento de resultados de busqueda.
- Reordenamiento de segundo estadio en pipelines RAG sobre candidatos recuperados por BM25 o bi-encoders densos.
- Clasificacion binaria de relevancia (metrica test_rerank_binary_accuracy reportada por el autor).
- Integracion nativa con sentence-transformers mediante la clase CrossEncoder.
- Compatible con Text Embeddings Inference (TEI) para servir en produccion.
- Compatible con ONNX Runtime para despliegue optimizado en CPU y GPU.
- Capacidad multilingue potencial por herencia del backbone XLM-RoBERTa, sin evaluacion especifica reportada por el autor.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es un modelo discriminativo de clasificacion.

## Casos de uso

- Reordenamiento en pipelines RAG: tras recuperar los 50-100 pasajes mas relevantes con un bi-encoder o BM25, el cross-encoder puntua cada par (consulta, pasaje) y reordena para entregar al LLM generador solo los 5-10 mejores, reduciendo ruido y coste de contexto.
- Busqueda empresarial interna: reordenamiento de resultados sobre documentacion tecnica, contratos o bases de conocimiento, donde la precision en el top-3 es critica para la productividad del usuario.
- Busqueda juridica y legal: filtrado de fragmentos normativos o jurisprudencia por relevancia fina, aprovechando la capacidad del cross-encoder para distinguir pasajes con terminologia compartida pero aplicabilidad distinta.
- Atencion al cliente con base de conocimiento: seleccion de los articulos de ayuda mas pertinentes antes de que un LLM redacte la respuesta, mejorando la fidelidad y reduciendo alucinaciones.
- Filtrado de candidatos en sistemas de recomendacion de contenido textual: puntuacion de articulos, noticias o papers frente a una consulta o perfil de interes.
- Microservicio de reordenamiento de baja latencia: el autor reporta 868,76 muestras por segundo en el benchmark de test, lo que permite desplegarlo como servicio independiente detras de un orquestador de busqueda.
- Evaluacion de calidad de recuperacion: uso como juez de relevancia para medir y comparar sistemas de retrieval en experimentos de investigacion.

## Benchmarks y rendimiento

Resultados reportados por el autor en el split de test oficial (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| test_loss | 0,3905 |
| test_rerank_binary_accuracy | 0,9090 |
| test_runtime | 2,2653 |
| test_samples_per_second | 868,7600 |
| test_steps_per_second | 13,6850 |
| epocas | 3,0000 |

No se han publicado resultados en benchmarks estandar de la comunidad (BEIR, MTEB, MS MARCO dev) en la informacion disponible. La comparacion con el checkpoint base BAAI/bge-reranker-base se describe cualitativamente en la model card pero sin cifras concretas del baseline.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,6 GB de pesos; con overhead de activaciones y batch pequeno, entre 1,5 y 3 GB.
- VRAM estimada en fp32: aproximadamente 1,1 GB de pesos; entre 2 y 4 GB con activaciones.
- Cabe holgadamente en GPUs de consumo: RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070, RTX 4090, e incluso en GPUs con 4-6 GB.
- GPU de datacenter recomendadas para alto throughput: A100, H100, L40S o T4 para servir con TEI en produccion.
- Despliegue: sentence-transformers CrossEncoder (Python), Text Embeddings Inference (TEI), ONNX Runtime, y conversion posible a GGUF para llama.cpp aunque no es un modelo generativo.
- Throughput reportado por el autor: 868,76 muestras por segundo en el entorno de evaluacion (hardware no especificado).
- Latencia: no disponible de forma desagregada; el runtime de test de 2,2653 segundos sobre el split evaluado sugiere decenas de miles de pares procesados en ese intervalo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| vennyvirtuoso/bge-reranker-msmarco-hardneg | 278 M | 512 tokens (heredado) | Apache 2.0 | Ajuste fino sobre hard negatives de MS MARCO; 90,90 % accuracy reportada en test propio |
| BAAI/bge-reranker-base | 278 M | 512 tokens | MIT | Modelo base sin ajuste especifico; referencia de partida del checkpoint |
| BAAI/bge-reranker-large | 560 M | 512 tokens | MIT | Version mayor del mismo linaje, mayor coste computacional |
| cross-encoder/ms-marco-MiniLM-L-6-v2 | 22,7 M | 512 tokens | Apache 2.0 | Alternativa mucho mas ligera para reranking de bajo coste |

No se dispone de comparaciones cuantitativas directas con estos modelos en la informacion proporcionada; la tabla refleja unicamente datos publicos de tamano, contexto y licencia.

## Limitaciones y advertencias

- Modelo de nicho con validacion comunitaria muy limitada: 121 descargas y 1 like en el momento de la consulta.
- Los benchmarks reportados proceden del propio autor y no han sido verificados de forma independiente; la metrica de accuracy binaria en un split propio no es directamente comparable con BEIR o MTEB.
- No es un modelo generativo: no puede usarse para chat, resumen, traduccion ni generacion de codigo.
- Coste computacional cuadratico en el numero de pares: no apto para primera etapa de recuperacion sobre corpus grandes.
- Longitud de contexto limitada al backbone XLM-RoBERTa (512 tokens); pasajes mas largos deben truncarse o dividirse.
- Idiomas soportados no documentados; el backbone es multilingue pero no hay evaluacion por idioma.
- Riesgo de sesgo heredado del dataset MS MARCO, orientado a consultas web en ingles y con posibles sesgos de dominio.
- Riesgo de sobreajuste a la distribucion de negativos dificiles de MS MARCO; el rendimiento puede degradarse en dominios muy alejados (legal, biomedico, codigo).
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar las condiciones del dataset de entrenamiento y del modelo base.
- No se especifica la fecha real de publicacion en el ecosistema ni si habra mantenimiento posterior del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vennyvirtuoso/bge-reranker-msmarco-hardneg
- Modelo base: https://huggingface.co/BAAI/bge-reranker-base
- Dataset de entrenamiento: https://huggingface.co/datasets/sentence-transformers/msmarco-hard-negatives
- Documentacion de CrossEncoder en sentence-transformers: https://www.sbert.net/docs/pretrained_cross-encoders.html
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
- ONNX Runtime: https://github.com/microsoft/onnxruntime
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
