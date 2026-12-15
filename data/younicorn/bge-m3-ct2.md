# Younicorn/bge-m3-CT2

## Resumen

bge-m3-CT2 es una conversión a CTranslate2 del modelo de embeddings BAAI/bge-m3, publicada por el usuario Younicorn bajo licencia MIT. No es un modelo generativo nuevo, sino un paquete de pesos optimizados para inferencia de alto rendimiento con la librería CTranslate2, orientado a tareas de recuperación de información (retrieval), búsqueda semántica y generación aumentada por recuperación (RAG). El repositorio incluye dos carpetas con precisiones distintas (`float16/` e `int8_float16/`), de modo que el tipo de cómputo se elige en tiempo de carga.

El modelo base, BAAI/bge-m3, es un encoder multilingüe de la familia BGE desarrollado por el Beijing Academy of Artificial Intelligence, conocido por soportar recuperación densa, dispersa y multi-vector en un único modelo y por cubrir más de 100 idiomas con una ventana de contexto de 8192 tokens. Esta conversión mantiene esas capacidades semánticas pero las empaqueta para despliegue en producción con CTranslate2, reduciendo el tamaño en disco (606 MB en int8_float16 frente a 1,7 GB del repo completo) y aumentando el throughput en GPU.

Es relevante ahora porque permite servir embeddings de calidad multilingüe en GPUs de consumo (probado en una RTX 4070 Ti de 12 GB) con más de 2800 consultas por segundo en la variante cuantizada, lo que lo hace adecuado para sistemas RAG y motores de búsqueda semántica con requisitos de latencia estrictos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer (modelo de embeddings derivado de BAAI/bge-m3) |
| Parámetros totales | no disponible (el repo ocupa 1,7 GB en total; `float16/` pesa 1.163 MB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base BAAI/bge-m3 soporta 8192 tokens) |
| Tipos de cuantización | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 e int16 (este último para CPU Intel) |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (carpetas `float16/` e `int8_float16/`) |

## Arquitectura y entrenamiento

bge-m3-CT2 es una conversión de formato, no un reentrenamiento: los pesos provienen de BAAI/bge-m3 y se han transformado al formato de CTranslate2 para optimizar la inferencia. La model card no documenta detalles del entrenamiento original (número de tokens, composición del dataset, uso de RLHF o DPO), por lo que esos datos deben consultarse en la ficha del modelo base.

La innovación técnica de esta publicación es la doble precisión almacenada: la carpeta `float16/` puede cargarse con ocho tipos de cómputo distintos (float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 e int16 para CPUs Intel), mientras que `int8_float16/` ocupa la mitad del espacio y se carga con los tipos int8. Según las mediciones del autor en una RTX 4070 Ti, la variante int8_float16 alcanza 2868,2 queries/s con 857 MB de memoria, frente a 2336,6 queries/s y 1401 MB de la variante float16.

## Capacidades

- Generación de embeddings de texto para recuperación densa, dispersa y multi-vector (capacidades heredadas de BAAI/bge-m3).
- Búsqueda semántica y recuperación de pasajes (retrieval) en escenarios bitext y SQuAD, según las métricas reportadas.
- Soporte multilingüe heredado del modelo base (más de 100 idiomas según la documentación de BAAI/bge-m3, aunque la model card de esta conversión no lo detalla).
- Inferencia en GPU CUDA y en CPU.
- Selección flexible del tipo de cómputo en tiempo de carga sin necesidad de descargar pesos distintos.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio: es exclusivamente un modelo de embeddings.

## Casos de uso

- Sistemas RAG en producción: el modelo genera embeddings de documentos y consultas con latencia muy baja (más de 2800 queries/s en GPU), lo que permite indexar y recuperar pasajes en pipelines de generación aumentada por recuperación con miles de peticiones concurrentes.
- Búsqueda semántica multilingüe: al heredar el soporte multilingüe de bge-m3, puede indexar un corpus en varios idiomas y recuperar resultados relevantes entre idiomas distintos, útil en bases de conocimiento corporativas internacionales.
- Re-ranking y recuperación híbrida: las capacidades densa, dispersa y multi-vector del modelo base permiten combinar puntuaciones léxicas y semánticas en un mismo motor de búsqueda, mejorando la precisión en dominios con jerga técnica.
- Despliegue en hardware de consumo: la variante int8_float16 (606 MB) cabe en GPUs de gama media y en CPU, lo que facilita servir un motor de búsqueda semántica en entornos con presupuesto limitado o en el borde.
- Clasificación y agrupamiento de documentos por similitud: los embeddings generados permiten detectar duplicados, agrupar tickets de soporte o etiquetar contenido automáticamente sin necesidad de un modelo generativo.
- Deduplicación y filtrado de datasets: en pipelines de curación de datos, el modelo puede calcular similitud entre registros a gran velocidad para eliminar contenido redundante antes del entrenamiento.
- Motores de recomendación basados en contenido: representar ítems y perfiles de usuario como vectores y recuperar los más cercanos con la latencia que ofrece CTranslate2.

## Benchmarks y rendimiento

Datos reportados por el autor en una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA:

| Carpeta | Tamaño | Retrieval bitext-fr-en (ndcg10) | Retrieval squad-en (ndcg10) | Velocidad (GPU) | Memoria |
|---|---|---|---|---|---|
| `float16/` | 1.163 MB | 100,00 % | 86,83 % | 2336,6 queries/s | 1.401 MB |
| `int8_float16/` | 606 MB | 99,88 % | 87,10 % | 2868,2 queries/s | 857 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada: 1401 MB para `float16/` y 857 MB para `int8_float16/` en carga ligera; lotes mayores incrementan el consumo.
- GPU recomendadas: el autor ha validado el modelo en una NVIDIA RTX 4070 Ti (12 GB); cualquier GPU CUDA con al menos 2 GB de VRAM libre debería poder ejecutar la variante cuantizada.
- Cabe en GPU de consumo: sí, en tarjetas de gama media y alta (RTX 4070 Ti y superiores con holgura; también en GPUs con 4-8 GB para la variante int8_float16).
- Opciones de despliegue: CTranslate2 (librería nativa del repo), con soporte de CUDA y CPU; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2336,6 queries/s en `float16/` y 2868,2 queries/s en `int8_float16/` sobre RTX 4070 Ti, según el autor.
- CPU: la carpeta `float16/` admite el tipo int16 para CPUs Intel, lo que permite ejecución sin GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|---|
| bge-m3-CT2 (este) | Embeddings | 1,7 GB repo (606 MB int8) | no disponible (base: 8192) | MIT | CTranslate2 | 2868,2 queries/s (RTX 4070 Ti) |
| BAAI/bge-m3 | Embeddings | ~2,3 GB (aprox.) | 8192 tokens | MIT | safetensors / PyTorch | no disponible en la información proporcionada |
| Alternativas de embeddings multilingües | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa más relevante es con el modelo base BAAI/bge-m3: esta conversión no cambia la calidad semántica (ndcg10 de 100,00 % y 86,83-87,10 % en los conjuntos evaluados) pero reduce el tamaño y acelera la inferencia gracias a CTranslate2. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- La model card no documenta sesgos, composición del dataset ni evaluación de idiomas; los sesgos heredados de BAAI/bge-m3 no están cuantificados en esta publicación.
- Riesgo de alucinación no aplica en el sentido generativo, pero la calidad de la recuperación depende del corpus y de la métrica; los ndcg10 reportados corresponden a conjuntos concretos (bitext-fr-en y squad-en) y no garantizan el rendimiento en otros dominios.
- La longitud de contexto no se especifica en la ficha de esta conversión; debe verificarse en la documentación de BAAI/bge-m3 antes de usarla con documentos largos.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base BAAI/bge-m3 por si impone requisitos adicionales de atribución.
- El repositorio tiene muy poca tracción (30 descargas, 0 likes) y no hay pipeline declarado en Hugging Face; la integración requiere cargar manualmente con CTranslate2.
- Las mediciones de rendimiento provienen de un único entorno (RTX 4070 Ti, carga ligera); el throughput real variará con el lote, la longitud de las secuencias y el hardware.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/bge-m3-CT2
- Modelo base BAAI/bge-m3: https://huggingface.co/BAAI/bge-m3
- Librería CTranslate2: no disponible en la información proporcionada (referencia habitual: https://github.com/OpenNMT/CTranslate2)
