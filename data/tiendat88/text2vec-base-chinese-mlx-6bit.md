# Tiendat88/text2vec-base-chinese-mlx-6bit

## Resumen

`Tiendat88/text2vec-base-chinese-mlx-6bit` es una conversión comunitaria a 6 bits del modelo de embeddings `shibing624/text2vec-base-chinese`, empaquetada en formato MLX para ejecutarse en Mac con chip Apple mediante la librería `mlx-embeddings`. Su función es generar representaciones vectoriales de frases en chino para búsqueda semántica, similitud entre oraciones y recuperación de información. El autor no está afiliado a los autores originales del modelo.

La arquitectura subyacente es BERT (encoder transformer) ajustada para similitud de oraciones, con *mean pooling* sobre los estados ocultos. La cuantización a 6 bits reduce el peso a unos 83 MB, frente a los 409 MB de la versión original, a cambio de una pérdida mínima de calidad: el nDCG@10 en XQuAD zh baja de 86,0 a 85,7 y la similitud coseno media con el modelo original es de 0,9980.

Es relevante ahora porque permite desplegar búsqueda semántica en chino completamente en local sobre Apple silicon, sin GPU dedicada ni servicios en la nube. La contrapartida principal es el límite de 128 tokens del modelo original, que lo hace más adecuado para frases cortas que para documentos largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) para embeddings de frases |
| Parametros totales | no disponible (el recuento del hub no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens según el modelo original; los benchmarks se midieron a 512 tokens |
| Tipos de cuantizacion | 6 bits (MLX) |
| Idiomas soportados | chino (zh) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (`mlx`, 6-bit) |

## Arquitectura y entrenamiento

El modelo base `shibing624/text2vec-base-chinese` es un BERT fine-tuneado para similitud de oraciones en chino. La conversión aquí presentada aplica cuantización de 6 bits en MLX y genera embeddings mediante *mean pooling* con normalización L2 sobre el estado oculto de la última capa, tal como muestra el código de ejemplo de la model card.

No se detallan en la información disponible los datos de entrenamiento del modelo original (número de tokens, composición del corpus, si hubo DPO o RLHF), ni ningún proceso de calibración específico de la cuantización. Para esos detalles, la model card remite a `shibing624/text2vec-base-chinese`.

## Capacidades

- Generación de embeddings de texto en chino para similitud entre frases y búsqueda semántica.
- *Mean pooling* con normalización L2, listo para usar con producto escalar como métrica de similitud.
- Búsqueda semántica sobre corpus pequeños y medianos (se evaluó con 240 y 2.000 documentos).
- No soporta generación de texto, tool calling, agentes, visión ni audio: es exclusivamente un modelo de embeddings.
- Capacidad multilingüe: solo chino.

## Casos de uso

- **Búsqueda semántica local en Mac**: indexar un corpus de documentos en chino y recuperar los más relevantes para una consulta; el modelo pesa 83 MB y corre en Apple silicon sin GPU dedicada.
- **Deduplicación de textos cortos**: calcular similitud coseno entre titulares, comentarios o entradas de catálogo para detectar duplicados o casi duplicados.
- **Clasificación por similitud**: asignar etiquetas comparando cada documento con prototipos por etiqueta; útil cuando no se quiere entrenar un clasificador.
- **Enrutado de consultas en asistentes**: decidir a qué categoría o base de conocimiento pertenece una pregunta corta del usuario antes de pasarla a un LLM.
- **Recomendación basada en contenido**: representar descripciones de productos en chino y recomendar ítems con mayor similitud vectorial.
- **Detección de FAQs repetidas**: agrupar preguntas de usuarios por cercanía en el espacio de embeddings para consolidar respuestas.
- **Preprocesado de pipelines RAG**: usar el modelo como primera etapa de recuperación cuando los fragmentos son cortos (menos de 128 tokens).

## Benchmarks y rendimiento

Datos publicados en la model card (medidos a 512 tokens, solo chino):

| Modelo | Tamaño | XQuAD zh nDCG@10 ↑ | Ecom nDCG@10 ↑ | Coseno con el original ↑ |
|---|---|---|---|---|
| Original | 409 MB | 86,0 | 72,8 | – |
| MLX 8-bit | 109 MB | 86,0 | 73,0 | 0,9999 |
| MLX 6-bit | 83 MB | 85,7 | 72,3 | 0,9980 |

Nota de la model card: XQuAD zh usa 600 consultas sobre 240 documentos; Ecom usa 400 consultas sobre 2.000 documentos muestreados de un corpus de 100.902. Al estar muestreados, los resultados no son comparables con rankings públicos.

## Requisitos de hardware

- **Plataforma**: Apple silicon exclusivamente; requiere MLX y `mlx-embeddings`. No funciona en CUDA ni en CPU x86 con este formato.
- **Memoria**: el repo ocupa 0,1 GB; el modelo cuantizado pesa 83 MB, por lo que cabe en cualquier Mac con chip Apple, incluidos modelos de 8 GB.
- **VRAM estimada**: no disponible (inferencia en memoria unificada del chip Apple).
- **Despliegue**: `mlx-embeddings` (librería oficial del formato). No hay pesos GGUF, ONNX ni safetensors estándar para vLLM, llama.cpp, Ollama o TGI.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Calidad (nDCG@10 XQuAD zh) | Licencia | Plataforma |
|---|---|---|---|---|---|
| `shibing624/text2vec-base-chinese` | 409 MB | 128 tokens | 86,0 (a 512 tokens) | apache-2.0 | PyTorch / transformers |
| `Tiendat88/text2vec-base-chinese-mlx-8bit` | 109 MB | 128 tokens | 86,0 | apache-2.0 | MLX (Apple silicon) |
| `Tiendat88/text2vec-base-chinese-mlx-6bit` | 83 MB | 128 tokens | 85,7 | apache-2.0 | MLX (Apple silicon) |

La versión 8-bit apenas añade 26 MB y mantiene la calidad del original (coseno 0,9999), por lo que es preferible si el espacio no es crítico. La 6-bit sacrifica 0,3 puntos de nDCG@10 y 2,6 MB menos; la decisión es de compromiso entre tamaño y fidelidad al original.

## Limitaciones y advertencias

- **Límite de contexto**: el modelo original impone 128 tokens; es apto para frases cortas, no para documentos largos, aunque los benchmarks se hayan medido a 512 tokens.
- **Idioma único**: solo chino; el rendimiento en castellano u otros idiomas no está evaluado ni es esperable.
- **Conversión comunitaria**: no está afiliada a los autores originales; no se documentan detalles de la cuantización ni su reproducibilidad.
- **Compatibilidad**: depende de `mlx-embeddings`, que tiene menor ecosistema que `transformers` o `sentence-transformers`; no hay pesos para vLLM, llama.cpp ni Ollama.
- **Evaluación parcial**: los corpus de benchmark están muestreados, por lo que las métricas no son comparables con rankings públicos; solo se ha medido chino.
- **Sesgos**: no se han publicado análisis de sesgos en la información disponible.
- **Licencia**: apache-2.0, heredada del modelo original; revisar los términos completos en la model card de `shibing624/text2vec-base-chinese`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/text2vec-base-chinese-mlx-6bit
- Modelo original: https://huggingface.co/shibing624/text2vec-base-chinese
- Variante 8-bit: https://huggingface.co/Tiendat88/text2vec-base-chinese-mlx-8bit
- Librería `mlx-embeddings`: https://github.com/Blaizzy/mlx-embeddings
