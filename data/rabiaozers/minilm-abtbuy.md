# rabiaozers/minilm-abtbuy

## Resumen

`minilm-abtbuy` es un modelo de embeddings de frases derivado de `sentence-transformers/all-MiniLM-L6-v2`, afinado por rabiaozers para una tarea concreta de resolucion de entidades en comercio electronico: decidir si dos titulos de producto describen el mismo articulo. El problema subyacente es el de la deduplicacion de catalogos y la comparacion de precios entre tiendas, donde un mismo producto aparece descrito con orden de palabras, abreviaturas y codigos de modelo distintos.

El modelo mantiene la arquitectura MiniLM original (transformer encoder de tipo BERT, 22,7 millones de parametros) y se entrena con un objetivo de similitud coseno supervisada sobre el conjunto de datos Abt-Buy en su version DeepMatcher. No es un modelo generativo: produce vectores de 384 dimensiones que se comparan por similitud coseno, con un umbral de decision que el autor fija en 0,41 para este conjunto de datos.

Su relevancia es practica y acotada: demuestra que un ajuste fino ligero (tres epocas, unos 25 minutos en CPU de portatil) mejora de forma sustancial a la base preentrenada en esta tarea (F1 de 0,703 frente a 0,469) y supera a una linea base TF-IDF de caracteres (F1 0,647). Es un modelo pequeno, con licencia Apache 2.0 y pensado para integrarse en pipelines de matching junto a otras senales, no como solucion aislada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (MiniLM), derivado de `all-MiniLM-L6-v2` |
| Parametros totales | 22.713.216 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base MiniLM admite hasta 256 tokens; el autor no lo especifica) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de sentence-transformers) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `sentence-transformers/all-MiniLM-L6-v2`, un encoder MiniLM de 6 capas y 384 dimensiones de embedding que genera representaciones de frase mediante pooling. Sobre esa base se aplica un ajuste fino supervisado: para cada par de titulos de producto se calcula la similitud coseno de sus embeddings y se empuja hacia la etiqueta binaria (1 = mismo producto, 0 = distinto) con una perdida de error cuadratico medio, equivalente a `CosineSimilarityLoss`. El entrenamiento se implementa como un bucle PyTorch plano, sin decodificacion especulativa ni mecanismos de atencion alternativos.

Los datos provienen de Abt-Buy (version DeepMatcher): 5.743 pares de entrenamiento, 1.916 de validacion y 1.916 de prueba, con titulos de producto de dos tiendas y aproximadamente un 11% de pares positivos. Solo se usan titulos, no descripciones. Los hiperparametros son AdamW, tasa de aprendizaje 2e-5, tamano de lote 16 y 3 epocas, con un coste aproximado de 25 minutos en CPU de portatil. No se menciona RLHF, DPO ni datos adicionales.

## Capacidades

- Generacion de embeddings de frases para similitud semantica entre titulos de producto.
- Resolucion de entidades (entity resolution) y deduplicacion de catalogos.
- Matching de productos entre tiendas para comparacion de precios.
- Busqueda por similitud en catalogos mediante indices vectoriales (el autor documenta uso con FAISS).
- Deteccion de pares que describen el mismo producto pese a diferencias de orden, abreviaturas y codigos de modelo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de embeddings, no generativo.
- Capacidad multilingue limitada al ingles; otros idiomas no estan medidos.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Deduplicacion de catalogos: se codifican todos los titulos de producto de un catalogo y se agrupan los vectores con similitud coseno por encima de un umbral calibrado, reduciendo fichas duplicadas antes de publicar el catalogo.
- Comparacion de precios entre tiendas: se emparejan titulos de la tienda A con titulos de la tienda B mediante busqueda vectorial (FAISS) y se valida el par con el umbral; el autor reporta recall@1 de 0,641 en solitario y 0,883 combinado con TF-IDF.
- Enriquecimiento de fichas de producto: al detectar que dos registros son el mismo articulo, se pueden fusionar atributos (precio, stock, especificaciones) de ambas fuentes.
- Busqueda interna de catalogo: dado un titulo o consulta, recuperar los productos mas similares del inventario usando el indice vectorial, con recall@10 de 0,825 en el conjunto de prueba.
- Control de calidad de feeds de proveedores: detectar entradas que corresponden a productos ya existentes antes de insertarlas en el sistema, evitando duplicados en la base de datos.
- Senal auxiliar en un pipeline hibrido: combinado con TF-IDF (0,6 TF-IDF + 0,4 modelo) eleva el F1 a 0,745 y el recall@5 a 0,990, por lo que encaja como componente de un sistema de matching mas amplio.
- Verificacion de coincidencias en reclamaciones o devoluciones: comprobar si el producto devuelto por el cliente coincide con el registrado en el pedido a partir de los titulos.

## Benchmarks y rendimiento

Resultados sobre el conjunto de prueba de Abt-Buy, con umbrales elegidos en validacion:

| Metodo | Umbral | Precision | Recall | F1 |
|---|---|---|---|---|
| TF-IDF, 3-gramas de caracteres (linea base) | 0,60 | 0,658 | 0,636 | 0,647 |
| `all-MiniLM-L6-v2` preentrenado | 0,85 | 0,500 | 0,442 | 0,469 |
| **Este modelo** | 0,41 | 0,632 | 0,791 | **0,703** |
| Hibrido: 0,6 · TF-IDF + 0,4 · este modelo | 0,53 | 0,752 | 0,738 | 0,745 |

Busqueda en catalogo con FAISS, recall@k sobre las 206 coincidencias reales del conjunto de prueba:

| Vectores | recall@1 | recall@5 | recall@10 |
|---|---|---|---|
| **Este modelo** | **0,641** | 0,772 | 0,825 |
| Hibrido (TF-IDF + este modelo) | 0,883 | 0,990 | 0,995 |

El autor cita como referencia que Ditto, un modelo publicado mas potente, reporta F1 = 0,89 en este conjunto de datos. No se reporta exactitud porque solo un 11% de pares son coincidencias, de modo que un clasificador trivial que siempre responda "distinto" alcanzaria un 89% de exactitud sin encontrar nada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (22,7 millones de parametros); en FP16 aproximadamente 50 MB, mas el overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo base se ejecuta sin problema en GTX 1650, RTX 3060, RTX 4090, A100 o H100. Para lotes grandes conviene una GPU con mas memoria, pero no es necesario para uso individual.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU. El autor entrena en CPU de portatil en unos 25 minutos.
- Opciones de despliegue: `sentence-transformers` (biblioteca nativa), Text Embeddings Inference (el repo incluye la etiqueta `text-embeddings-inference`), endpoints compatibles, y exportacion a ONNX u otros formatos soportados por sentence-transformers. No se documenta soporte de llama.cpp ni Ollama (no aplica a embeddings de este tipo en la informacion disponible).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 en Abt-Buy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rabiaozers/minilm-abtbuy` | 22,7 M | no disponible | 0,703 | Apache 2.0 | Hugging Face |
| `sentence-transformers/all-MiniLM-L6-v2` (base) | 22,7 M | 256 tokens | 0,469 | Apache 2.0 | Hugging Face |
| Ditto (referencia del autor) | no disponible | no disponible | 0,89 | no disponible | no disponible en la informacion |

El modelo base sin ajustar obtiene un F1 claramente inferior (0,469 frente a 0,703), lo que justifica el ajuste fino. Ditto, citado por el autor como referencia, supera a este modelo en F1 pero no se dispone de sus especificaciones en la informacion proporcionada. La linea base TF-IDF de caracteres queda por debajo en F1 (0,647) pero el hibrido con este modelo la supera (0,745), lo que sugiere que ambos enfoques son complementarios.

## Limitaciones y advertencias

- Codigos de modelo casi identicos que difieren en un solo digito (`nnsd797s` frente a `nnsd767s`) se emparejan con frecuencia incorrectamente.
- Ceguera de categoria en busqueda: usado en solitario, el modelo se centra en codigos de modelo y puede clasificar en primer lugar un producto no relacionado (el autor cita el caso de una cafetera `delonghi dc50b` para un home theater Sony `davis50b`), porque los negativos de entrenamiento eran todos productos similares. Combinarlo con TF-IDF corrige la mayor parte de este problema.
- Dominio e idioma: entrenado con titulos de electronica de consumo en ingles de dos tiendas; otros dominios e idiomas no estan medidos.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si hay riesgo de falsos positivos en el matching, especialmente con codigos de modelo parecidos.
- Sesgos conocidos: no documentados por el autor; el conjunto de datos procede de dos tiendas concretas y puede no representar otros catalogos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y del conjunto de datos Abt-Buy para usos derivados.
- El umbral de 0,41 no es una propiedad del modelo: se calibro en la particion de validacion de Abt-Buy y debe recalibrarse sobre datos propios.
- Fuga de datos potencial: aproximadamente el 90% de los productos de prueba tambien aparecen en pares de entrenamiento; en el subconjunto de 128 pares con al menos un producto no visto, el modelo sigue superando a TF-IDF (F1 0,868 frente a 0,739), pero ese grupo es pequeno y tiene una tasa de coincidencia mucho mayor, por lo que las comparaciones deben hacerse dentro del mismo grupo.
- Solo se usan titulos, no descripciones: la calidad del matching depende de la informatividad del titulo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rabiaozers/minilm-abtbuy
- Codigo, API, tests y resultados completos: https://github.com/rabiaozers/product-matching
- Demo en vivo: https://rabiaozers-item-matching.streamlit.app/
- Conjunto de datos Abt-Buy (benchmark de entity resolution, Universidad de Leipzig): https://dbs.uni-leipzig.de/research/projects/benchmark-datasets-for-entity-resolution
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
