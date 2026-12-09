# Ozankj/MoganBERT-Embed-ONNX

## Resumen

MoganBERT-Embed-ONNX es una exportación no oficial a formato ONNX del modelo de embeddings moganai/MoganBERT-Embed, desarrollado originalmente por MoganAI (Furkan Yilmaz, Habibe Aleyna Tasdemir y Muhammed Faruk Gozay). El modelo base es un encoder ModernBERT especializado en turco que genera representaciones vectoriales de frases (embeddings) de 768 dimensiones, pensadas para tareas de similitud semántica, búsqueda y recuperación de información. Esta versión la publica el usuario Ozankj y su valor añadido es triple: ofrece pesos en FP32, FP16 e int8 en un único repositorio, lo que permite elegir entre fidelidad numérica y tamaño reducido.

El modelo resuelve el problema de desplegar embeddings en turco en entornos de producción donde PyTorch no es viable o resulta demasiado pesado: ONNX Runtime permite inferencia en CPU con una huella de memoria mucho menor (165 MB en la variante int8 frente a los 568 MB del export FP32). La variante cuantizada emplea una gráfica mixta int8/uint8 personalizada, con pesos MatMul de 8 bits mediante `MatMulNBits` y una tabla de embeddings con cuantización asimétrica por grupos.

Es relevante ahora porque el ecosistema ONNX y Text Embeddings Inference permite servir embeddings ligeros sin GPU, y porque el turco es un idioma con cobertura relativamente escasa en modelos de embeddings de alta calidad. La licencia Apache 2.0 facilita su adopción comercial, aunque conviene tener presente que se trata de una conversión no oficial no mantenida por los autores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), exportado a ONNX |
| Parametros totales | no disponible (dimension de embedding de 768) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncación indicada en la evaluación del autor) |
| Tipos de cuantizacion | FP32, FP16, int8/uint8 mixta personalizada |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx` FP32, `model_fp16.onnx`, `model_quantized.onnx`) |

## Arquitectura y entrenamiento

El modelo base es un ModernBERT, una arquitectura de encoder transformer que incorpora mejoras de eficiencia respecto a BERT clásico (atención con rotación posicional y capas optimizadas para secuencias largas). La exportación conserva el pooling por media y la normalización L2 originales, de modo que la salida `sentence_embedding` (forma `batch, 768`) es directamente utilizable para similitud coseno. El repositorio expone además `token_embeddings` con forma `batch, seq_len, 768`.

No se dispone en la información proporcionada de detalles sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si hubo fases de ajuste con RLHF o DPO; esos datos pertenecen a la model card del modelo original y no se incluyen aquí. La innovación técnica de esta ficha es la propia conversión: la variante cuantizada usa `MatMulNBits` para los pesos de las matrices y cuantización asimétrica uint8 por grupos para la tabla de embeddings, con filas de excepción desquantizadas en tiempo de inferencia. Según el autor, la variante int8 alcanza una similitud coseno media de 0,999806 frente al export FP32 sobre 120 ejemplos de validación de Wiki40B turco con truncación a 512 tokens.

## Capacidades

- Generación de embeddings de frase de 768 dimensiones, con pooling por media y normalización L2.
- Similitud semántica entre pares de frases (pipeline `sentence-similarity`).
- Extracción de características (`feature-extraction`) a nivel de token y de secuencia.
- Búsqueda y recuperación de información en turco (retrieval denso).
- Agrupamiento y deduplicación semántica de documentos.
- Compatibilidad con `sentence-transformers` mediante backend ONNX.
- Compatible con Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento: es un encoder puro de embeddings.

## Casos de uso

- Búsqueda semántica en turco: indexar un corpus de documentos turcos con los embeddings normalizados y recuperar por similitud coseno; el modelo está entrenado específicamente para este idioma y el export int8 reduce el coste de indexación masiva.
- Motor de preguntas frecuentes: comparar la consulta del usuario con una base de respuestas precalculadas y devolver la más cercana, desplegando la variante FP16 en CPU con ONNX Runtime sin necesidad de GPU.
- Deduplicación de catálogos: calcular embeddings de títulos o descripciones de productos y agrupar los que superen un umbral de similitud, usando el modelo int8 para procesar grandes volúmenes con memoria contenida.
- Clasificación de textos por vecindad: entrenar un clasificador ligero (regresión logística, k-NN) sobre los embeddings congelados para moderación o etiquetado de contenido turco.
- Reranking ligero: usar las puntuaciones de similitud del modelo como segunda fase de un pipeline de recuperación, aprovechando que el export FP16 mantiene una diferencia máxima de 8,3e-04 frente a PyTorch.
- Servicio de embeddings en contenedores: desplegar con Text Embeddings Inference u ONNX Runtime en entornos sin GPU, eligiendo FP16 para máxima compatibilidad o int8 para minimizar huella de memoria.
- Análisis de similitud entre documentos legales o académicos en turco, donde la ventana de 512 tokens cubre párrafos y secciones cortas.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las comprobaciones de fidelidad de la conversión, no evaluaciones MTEB completas:

| Comparación | Resultado |
|---|---|
| ONNX FP32 vs PyTorch | coseno ~1,0 (diferencia absoluta máxima ~1e-05) |
| ONNX FP16 vs PyTorch | coseno ~1,0 (diferencia absoluta máxima 8,3e-04) |
| int8 personalizado vs ONNX FP32 (Wiki40B turco, 120 ejemplos, 512 tokens) | coseno medio 0,999806; mínimo 0,999694; P1 0,999702; ≥0,999 en el 100% |
| Retrieval sobre los mismos 120 ejemplos | Top-1 98,3%; Top-5 98,5% |
| Deriva en similitud por pares | máxima 0,00824; media ≈ +0,00078 |

El propio autor advierte que se trata de comprobaciones sobre un conjunto fijo en CPU con ONNX Runtime, no de una evaluación MTEB completa ni de una prueba de producción de extremo a extremo. No se han publicado resultados de benchmarks estándar (MMLU, MTEB, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; en CPU la huella de pesos es de ~568 MB (FP32), ~298 MB (FP16) y ~165 MB (int8).
- GPU recomendadas: cualquiera con soporte de ONNX Runtime (por ejemplo RTX 4090, A100, H100) si se busca aceleración, aunque el modelo está pensado para CPU.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU; el repo completo ocupa 1,0 GB.
- Opciones de despliegue: `sentence-transformers` con backend ONNX, ONNX Runtime directo, Text Embeddings Inference (tag `text-embeddings-inference`).
- La variante int8 requiere una build de ONNX Runtime y un execution provider con soporte de `MatMulNBits`; no debe asumirse compatibilidad con runtimes web o móviles sin probarla.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| MoganBERT-Embed-ONNX (esta ficha) | no disponible | 512 tokens | turco | Apache 2.0 | ONNX (FP32/FP16/int8) |
| moganai/MoganBERT-Embed (original) | no disponible | no disponible | turco | Apache 2.0 | safetensors (PyTorch) |
| Otros modelos de embeddings multilingües (p. ej. familia BGE-M3) | no disponible | no disponible | multilingüe | no disponible | no disponible |

La comparación con alternativas de la misma categoría no está disponible en la información proporcionada; solo se conoce con certeza el modelo original del que deriva esta conversión.

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada, respaldada ni mantenida por MoganAI; para pesos y benchmarks oficiales debe consultarse el repositorio original.
- Solo turco: no cubre otros idiomas, por lo que no sirve como modelo multilingüe.
- Ventana de 512 tokens: los textos más largos se truncan, lo que puede degradar la recuperación en documentos extensos.
- La evaluación de precisión se limita a 120 ejemplos de Wiki40B turco y a comprobaciones en CPU con ONNX Runtime; no sustituye a una evaluación MTEB ni a pruebas sobre el corpus real del usuario.
- La variante int8 es una gráfica personalizada que exige `MatMulNBits`; puede fallar en runtimes no compatibles y su paridad en producción no está garantizada.
- Riesgo de alucinación no aplica en sentido generativo (es un encoder), pero sí existe riesgo de similitudes espurias en dominios muy alejados del corpus de entrenamiento.
- Sesgos: no disponibles en la información proporcionada; al ser un modelo entrenado en turco puede reflejar sesgos del corpus original.
- Licencia Apache 2.0 permite uso comercial, pero conviene conservar los avisos `LICENSE` y `NOTICE` del repositorio.
- El autor recomienda FP16 como opción de máxima compatibilidad; el uso de int8 debe validarse con pruebas propias antes de llevarlo a producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ozankj/MoganBERT-Embed-ONNX
- Modelo original: https://huggingface.co/moganai/MoganBERT-Embed
- Paper: https://huggingface.co/papers/2608.25768
- Notas de cuantización: https://huggingface.co/Ozankj/MoganBERT-Embed-ONNX/blob/main/QUANTIZATION.md
