# Udhay-Adithya/chefai-pantry-reranker-150m

## Resumen

ChefAI Pantry Feasibility Reranker es un cross-encoder de 150 millones de parametros derivado de Ettin (familia de modelos ModernBERT de la organizacion cross-encoder) y afinado por Udhay-Adithya para una tarea muy concreta: puntuar si una receta es cocinable con una despensa dada, en lugar de medir relevancia generica entre consulta y pasaje. Resuelve un fallo conocido de los rerankers entrenados sobre MS MARCO, que tienden a premiar la coincidencia de palabras clave de ingredientes aunque la receta exija diez ingredientes ausentes.

El modelo forma parte del backend ChefAI y se distribuye con licencia Apache 2.0, pesos safetensors y exportacion ONNX FP32. Esta entrenado sobre pares derivados del dataset corbt/all-recipes y solo declara soporte de ingles. Su tamano compacto (149.014.272 parametros) y su naturaleza de cross-encoder lo orientan a la segunda fase de un pipeline de recuperacion, no a la generacion de texto.

Es relevante para quien construya sistemas de recomendacion culinaria o, en general, motores de busqueda donde la condicion de satisfacibilidad (que el usuario pueda ejecutar el resultado con lo que tiene) importa mas que la similitud lexica. Los resultados publicados en la model card muestran mejoras muy marcadas frente al modelo base en zero-shot sobre pares de validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en ModernBERT (Ettin), encoder bidireccional |
| Parametros totales | 149.014.272 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | ONNX FP32 disponible; INT8 exportado pero descartado por perdida de calidad (Spearman 0.882203) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (onnx/model.onnx) |

## Arquitectura y entrenamiento

Se trata de un cross-encoder: recibe el par (despensa, receta) de forma conjunta y produce una puntuacion escalar de factibilidad, en lugar de generar embeddings independientes como haria un bi-encoder. La base es cross-encoder/ettin-reranker-150m-v1, un reranker de la familia Ettin construido sobre ModernBERT, con atencion bidireccional y 149 millones de parametros. El ajuste fino especializa la cabeza de puntuacion para la tarea de cocinabilidad de la despensa.

El entrenamiento se realizo sobre pares derivados del dataset corbt/all-recipes, con etiquetas de factibilidad. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion no esta disponible. Como innovacion destacable, el autor documenta una exportacion ONNX con paridad casi perfecta frente a PyTorch (Spearman 0.998661, MAE 0.013785) y descarta explicitamente la variante INT8 por degradacion de calidad.

## Capacidades

- Puntuacion de factibilidad despensa-receta: estima si una receta se puede cocinar con los ingredientes disponibles.
- Reranking en pipelines de recuperacion: reordena candidatos devueltos por un retriever vectorial (por ejemplo, Qdrant).
- Deteccion de ingredientes faltantes: el diseno del entrenamiento penaliza recetas con ingredientes ausentes aunque compartan palabras clave.
- Inferencia en CPU y GPU mediante sentence-transformers o ONNX Runtime.
- No es un modelo generativo: no produce texto, codigo ni razonamiento multi-step.
- Sin soporte de tool calling ni de agentes.
- Multilingue: limitado a ingles.
- Sin capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Recomendacion de recetas en apps de cocina: dado el inventario del usuario, el modelo reordena las recetas recuperadas por un buscador vectorial y prioriza las que se pueden cocinar sin compras adicionales, usando la puntuacion de factibilidad como criterio principal.
- Reduccion de desperdicio alimentario: integrado en un asistente domestico, sugiere platos que consumen los ingredientes proximos a caducar y descarta los que requeririan compras extra.
- Segunda fase de un motor de busqueda culinario: tras un retriever (nomic, bge-small), el cross-encoder refina el top-k; la model card reporta mejoras de makeable@10 y mean missing@10 en el benchmark end-to-end con Qdrant.
- Planificacion de menus semanales: el sistema puntua combinaciones de recetas contra una despensa fija para maximizar el numero de comidas cocinables con lo disponible.
- Filtrado en marketplaces de ingredientes o kits: el modelo puede clasificar si un kit cubre una receta concreta y descartar combinaciones incompletas antes de mostrarlas.
- Evaluacion de catalogos de recetas: permite medir la cobertura de una despensa estandar frente a un catalogo y detectar recetas con requisitos poco realistas.
- Prototipado rapido en entornos sin GPU: la exportacion ONNX FP32 permite desplegar el reranker en CPU con paridad casi total frente a PyTorch.

## Benchmarks y rendimiento

Resultados de validacion sobre pares de recetas retenidos (n=6000), segun la model card:

| Modelo | MSE (menor mejor) | Spearman (mayor mejor) | NDCG@10 | Top-1 makeable |
|---|---:|---:|---:|---:|
| Base ettin-reranker-150m-v1 (zero-shot) | 0.63300 | 0.82196 | 0.98314 | 0.92244 |
| chefai-pantry-reranker-150m (ajustado) | 0.00027 | 0.92382 | 0.99993 | 0.99917 |

Benchmark end-to-end de recuperacion con Qdrant sobre corpus retenido:

| Pipeline | makeable@10 | mean missing@10 | recipe coverage@10 | recall@10 | NDCG@10 | p50 latencia |
|---|---:|---:|---:|---:|---:|---:|
| legacy bge-small sin rerank | 0.112 | 1.90 | 0.603 | 0.668 | 0.735 | 134 ms |
| nomic minicoil sin rerank | 0.123 | 1.83 | 0.610 | 0.681 | 0.749 | 335 ms |
| MS MARCO rerank | 0.123 | 1.97 | 0.608 | 0.681 | 0.746 | 822 ms |
| ettin ajustado ONNX | 0.123 | 1.80 | 0.611 | 0.681 | 0.752 | 4466 ms |

Paridad ONNX: Spearman 0.998661 y MAE 0.013785 frente a PyTorch en FP32. La variante INT8 no se conserva (Spearman 0.882203).

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,3 GB para los pesos (149 M de parametros), mas overhead de activaciones y batch; en la practica cabe en cualquier GPU con 2 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 no aportan ventaja significativa por el reducido tamano del modelo, salvo por concurrencia.
- Cabe en GPU consumer y tambien en CPU: la exportacion ONNX FP32 esta pensada para despliegue sin GPU.
- Opciones de despliegue: sentence-transformers (CrossEncoder), ONNX Runtime, y potencialmente Text Embeddings Inference o servicios propios basados en transformers; vLLM y llama.cpp no aplican a un cross-encoder de este tipo.
- Latencia: la model card reporta p50 de 4466 ms para el pipeline completo con reranker ONNX sobre Qdrant, frente a 822 ms del pipeline con reranker MS MARCO y 134 ms sin rerank. El coste del cross-encoder es el dominante en ese pipeline.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chefai-pantry-reranker-150m | 149 M | no disponible | Cross-encoder especializado en factibilidad de despensa | Apache 2.0 | Hugging Face |
| cross-encoder/ettin-reranker-150m-v1 | 149 M | no disponible | Cross-encoder generico de relevancia | no disponible en la informacion | Hugging Face |
| Rerankers MS MARCO (p. ej. bge-reranker-base) | variable | no disponible | Cross-encoder generico de pasajes | variable | Hugging Face |

El modelo ajustado supera al base ettin en Spearman (0.92382 frente a 0.82196) y en Top-1 makeable (0.99917 frente a 0.92244) sobre el conjunto de validacion de la model card. Frente a rerankers genericos de MS MARCO, el benchmark end-to-end muestra una mejora modesta en NDCG@10 (0.752 frente a 0.746) y en mean missing@10 (1.80 frente a 1.97), a costa de una latencia notablemente mayor en ese pipeline concreto.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; el rendimiento en otros idiomas no esta documentado.
- Es un cross-encoder de 150 M: no genera texto ni razona; cualquier uso generativo requiere otro modelo.
- La model card no documenta sesgos conocidos, composicion del dataset ni evaluaciones de robustez fuera del dominio culinario.
- Riesgo de sobreajuste al dataset corbt/all-recipes: el comportamiento sobre recetas de otras fuentes o convenciones de ingredientes distintas no esta validado.
- La cuantizacion INT8 degrada la calidad de forma significativa (Spearman 0.882203) y el autor la descarta; en produccion conviene usar FP32 o FP16.
- Latencia elevada en el pipeline end-to-end documentado (p50 de 4466 ms), lo que puede ser problematica en aplicaciones interactivas sin optimizacion adicional.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado y actualizado en diciembre de 2026; no hay evidencia de uso en produccion por terceros.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantia alguna sobre el rendimiento en dominios distintos al de validacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Udhay-Adithya/chefai-pantry-reranker-150m
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-150m-v1
- Repositorio del backend ChefAI: https://github.com/Udhay-Adithya/chefai-backend
- Dataset de entrenamiento: https://huggingface.co/datasets/corbt/all-recipes
