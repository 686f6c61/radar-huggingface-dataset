# Privoid-ai/Privoid-Potion-Tamil-8M

## Resumen

Privoid-Potion-Tamil-8M es un modelo de embeddings estáticos (static embeddings) desarrollado por Privoid-ai, derivado del modelo base `intfloat/multilingual-e5-small` mediante la técnica model2vec. Convierte texto en vectores de 256 dimensiones sin ejecutar ninguna capa de transformer en inferencia: cada token se mapea a un vector precalculado y la representación de la frase se obtiene por agregación. El resultado es un modelo de 8,19 millones de parámetros que pesa 7,81 MB en int8 y 15,63 MB en fp16.

Está especializado en recuperación y similitud semántica bilingüe tamil-inglés, un nicho poco cubierto por los modelos de embeddings habituales. Su relevancia radica en que ofrece velocidades de codificación de dos a tres órdenes de magnitud superiores a las de un transformer pequeño (decenas de miles de frases por segundo en CPU frente a unas 200 del profesor), lo que lo hace apto para RAG en dispositivos de borde, búsqueda semántica en tiempo real y pipelines de clasificación con presupuesto de cómputo muy ajustado.

La licencia es Apache-2.0 y el modelo se distribuye en formatos safetensors (model2vec) y ONNX cuantizado, con soporte directo para `model2vec`, `sentence-transformers` y `transformers.js`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Embeddings estáticos (model2vec, destilación de `intfloat/multilingual-e5-small`) |
| Parámetros totales | 8.192.000 (vocabulario de 32.000 tokens × 256 dimensiones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de atención; al ser bolsa de tokens, la longitud efectiva depende del truncado del tokenizador |
| Tipos de cuantización | fp16 (model2vec) e int8 (ONNX) |
| Idiomas soportados | Inglés (en) y tamil (ta) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (model_quantized.onnx), tokenizer.json |

## Arquitectura y entrenamiento

El modelo sigue el paradigma model2vec: se destila un transformer sentence encoder (`intfloat/multilingual-e5-small`) en una tabla de embeddings estáticos de 32.000 × 256. En inferencia no hay atención ni capas profundas; la frase se representa agregando los vectores de sus tokens (bolsa de tokens), lo que elimina el coste cuadrático del transformer y permite codificar decenas de miles de frases por segundo en CPU.

El entrenamiento se realizó sobre pares tamil-inglés procedentes de OPUS-100 y de SIB-200, con un protocolo de limpieza explícito: los pares de test se separaron por hash antes del entrenamiento, se usó el split de test oficial de OPUS-100 y se eliminaron 6.165 pares de entrenamiento cuyo texto aparecía en cualquier conjunto de test o en SIB-200. El profesor y las líneas base se evaluaron en modo zero-shot, mientras que este modelo vio otros pares de las mismas fuentes. No se documenta en la información disponible el uso de RLHF, DPO ni fases de ajuste adicionales.

## Capacidades

- Generación de embeddings de frase para similitud semántica y recuperación (pipeline `sentence-similarity`).
- Recuperación bilingüe tamil-inglés: una consulta en inglés puede recuperar documentos en tamil y viceversa.
- Búsqueda semántica y generación aumentada por recuperación (RAG) sobre corpus en tamil o inglés.
- Extracción de características (`feature-extraction`) para clasificación mediante sondas lineales (regresión logística).
- Clustering y deduplicación de textos por similitud coseno.
- Integración con `sentence-transformers`, LangChain, LlamaIndex, Chroma y Qdrant como drop-in.
- Ejecución en el navegador y en el borde mediante `transformers.js` y ONNX Runtime (sin PyTorch).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo puramente de representación.

## Casos de uso

- Búsqueda semántica bilingüe en atención al cliente: el modelo permite que una consulta en inglés recupere respuestas o artículos de ayuda escritos en tamil (y al revés) con MRR@10 de 0,807 en OPUS-100, suficiente para un primer nivel de recuperación en un chatbot de soporte.
- RAG en dispositivos de borde: con 7,81 MB en int8 y 14.546 frases por segundo en CPU, puede indexar y consultar miles de fragmentos en un móvil o un Raspberry Pi sin GPU ni conexión a la nube.
- Clasificación de temas en tamil: la sonda de regresión logística sobre los embeddings alcanza 0,799 de accuracy en SIB-200, por lo que sirve como extractor de características para enrutar tickets o noticias por categoría con un clasificador ligero encima.
- Deduplicación y clustering de corpus tamil: la codificación masiva a decenas de miles de frases por segundo permite agrupar noticias, reseñas o documentos por similitud coseno en minutos sobre CPU.
- Generación de candidatos en pipelines de recuperación de dos etapas: al ser extremadamente rápido, se usa como retriever de primera fase que filtra miles de documentos antes de un reranker más costoso.
- Búsqueda en el navegador con `transformers.js`: el formato ONNX int8 permite incrustar el modelo en una aplicación web para búsqueda semántica local sin servidor, útil en portales de documentación o bases de conocimiento offline.
- Indexación de archivos de soporte técnico multilingües: permite construir un índice vectorial de manuales y FAQ en tamil e inglés con un coste de almacenamiento mínimo (256 dimensiones por vector).

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Tarea | Potion-Tamil fp16 | Potion-Tamil int8 ONNX | intfloat/multilingual-e5-small | minishlab/potion-multilingual-128M |
|---|---:|---:|---:|---:|
| ta-en retrieval (opus-100), MRR@10 (n=1463) | 0,809 | 0,807 | 0,668 | 0,281 |
| SIB-200 tam_Taml -> eng_Latn retrieval, MRR@10 (n=204) | 0,990 | 0,993 | 0,997 | 0,814 |
| SIB-200 topic classification, accuracy (n=204) | 0,804 | 0,799 | 0,824 | 0,755 |

| Modelo | Tamaño | Frases/s en CPU |
|---|---:|---:|
| Potion-Tamil int8 ONNX | 7,82 MB | 14.546 |
| Potion-Tamil fp16 (model2vec) | 15,63 MB | 42.509 |
| intfloat/multilingual-e5-small (profesor) | no disponible | 203 |

La concordancia entre formatos es alta: el coseno medio frente a fp16 es de 0,9995 tanto para int8 como para int8 ONNX. Las cifras de velocidad se midieron en la CPU de la máquina del autor con codificación por lotes de frases de Wikipedia.

## Requisitos de hardware

- VRAM para inferencia: no requiere GPU; el modelo ocupa 7,81 MB en int8 y 15,63 MB en fp16 en memoria.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente. En GPU solo tendría sentido para procesar lotes masivos, y no aporta la aceleración típica de un transformer.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) y también en dispositivos sin GPU.
- Opciones de despliegue: `model2vec` (StaticModel), `sentence-transformers`, ONNX Runtime (`onnx/model_quantized.onnx`), `transformers.js` para navegador, y como backend de vectores en LangChain, LlamaIndex, Chroma y Qdrant.
- Latencia y throughput: 14.546 frases/s en int8 ONNX y 42.509 frases/s en fp16 model2vec en CPU, frente a 203 frases/s del profesor `intfloat/multilingual-e5-small`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MRR@10 ta-en (opus-100) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Privoid-Potion-Tamil-8M | 8,19 M | bolsa de tokens | 0,807 (int8) / 0,809 (fp16) | Apache-2.0 | Hugging Face, ONNX, transformers.js |
| intfloat/multilingual-e5-small | ~118 M | 512 tokens | 0,668 | MIT | Hugging Face |
| minishlab/potion-multilingual-128M | ~128 M | bolsa de tokens | 0,281 | MIT | Hugging Face |

Frente al profesor `multilingual-e5-small`, el modelo gana 14 puntos de MRR@10 en recuperación tamil-inglés de OPUS-100 con una huella 15 veces menor y una velocidad unas 70 veces superior en int8, aunque pierde ligeramente en clasificación de temas (0,799 frente a 0,824) y en recuperación SIB-200 (0,993 frente a 0,997). Frente a `potion-multilingual-128M`, la mejora es muy amplia en el par tamil-inglés (0,807 frente a 0,281), a costa de especializarse en dos idiomas en lugar de cubrir un conjunto multilingüe amplio.

## Limitaciones y advertencias

- Modelo de bolsa de tokens: ignora el orden de las palabras, por lo que "dog bites man" y "man bites dog" producen el mismo vector. No es adecuado para tareas que dependan de sintaxis o negación.
- Cobertura lingüística limitada a tamil e inglés: otros idiomas caen a piezas de subpalabras y funcionan mal.
- No es un modelo generativo: no produce texto, no hace razonamiento ni tool calling.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de recuperación incorrecta en consultas ambiguas o muy cortas.
- Los benchmarks son declarados por el autor y no están verificados (`verified: false`); además, el modelo se entrenó con pares de las mismas fuentes que los conjuntos de test (aunque con separación por hash y eliminación de solapamientos), lo que puede favorecer ligeramente sus métricas frente a las líneas base zero-shot.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; conviene conservar el aviso de licencia y el archivo NOTICE si se redistribuye.
- En producción, la calidad de los embeddings depende del tokenizador y del truncado; textos muy largos se agregan como bolsa de tokens sin modelar relaciones de largo alcance.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Privoid-ai/Privoid-Potion-Tamil-8M
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Librería model2vec: https://github.com/MinishLab/model2vec
- Línea base potion-multilingual-128M: https://huggingface.co/minishlab/potion-multilingual-128M
- Dataset OPUS-100: https://huggingface.co/datasets/Helsinki-NLP/opus-100
- Dataset SIB-200: https://huggingface.co/datasets/Davlan/sib200
- Perfil del autor: https://huggingface.co/Privoid-ai
