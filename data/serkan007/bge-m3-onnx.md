# Serkan007/BGE-M3-ONNX

## Resumen

BGE-M3-ONNX es una conversión al formato ONNX del modelo BGE-M3 (BAAI General Embedding M3), un modelo de embeddings de texto desarrollado originalmente por el Beijing Academy of Artificial Intelligence (BAAI). Esta versión concreta ha sido publicada por el usuario Serkan007 en Hugging Face bajo licencia MIT, con el objetivo de facilitar su despliegue en entornos de inferencia basados en ONNX Runtime, lo que permite ejecutar el modelo en CPU, GPU o aceleradores específicos sin depender del stack de PyTorch.

BGE-M3 es relevante porque unifica tres funcionalidades de recuperación en un único modelo: búsqueda densa (dense retrieval), búsqueda dispersa (sparse retrieval) y recuperación multi-vectorial (multi-vector / ColBERT-style). Además, soporta más de 100 idiomas y contextos de hasta 8192 tokens, lo que lo convierte en una pieza clave en pipelines de RAG (Retrieval-Augmented Generation), motores de búsqueda semántica y sistemas de recomendación basados en texto.

La ficha se centra en la información disponible sobre esta conversión ONNX; los datos técnicos detallados del modelo base (arquitectura, parámetros, benchmarks) no están incluidos en la model card proporcionada y se indican como no disponibles cuando corresponde.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la model card (el modelo base BGE-M3 es un transformer tipo XLM-RoBERTa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base soporta hasta 8192 tokens) |
| Tipos de cuantizacion | no disponible (formato ONNX; el modelo base admite FP32, FP16, INT8) |
| Idiomas soportados | no disponible en la model card (el modelo base soporta más de 100 idiomas) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card proporcionada no incluye información sobre la arquitectura, el proceso de entrenamiento ni los datos utilizados. El modelo base BGE-M3, del que deriva esta conversión, es un transformer encoder basado en XLM-RoBERTa que produce representaciones densas, dispersas y multi-vectoriales de forma conjunta. Esta versión ONNX mantiene la funcionalidad del modelo original pero exporta los pesos al formato abierto ONNX para su ejecución con ONNX Runtime.

No se dispone de detalles sobre el proceso de conversión (versión de ONNX, opset utilizado, técnicas de cuantización aplicadas, ni si se ha verificado la equivalencia numérica con el modelo original). Tampoco se documenta si el proceso de exportación incluyó validación de rendimiento o comparación de embeddings frente al modelo base.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica y recuperación de información.
- Recuperación densa (dense retrieval) mediante representaciones vectoriales de dimensión fija.
- Recuperación dispersa (sparse retrieval) mediante pesos léxicos aprendidos.
- Recuperación multi-vectorial (multi-vector / ColBERT-style) para matching fino a nivel de token.
- Soporte multilingüe (heredado del modelo base BGE-M3, más de 100 idiomas).
- Manejo de textos largos (hasta 8192 tokens en el modelo base).
- Ejecución mediante ONNX Runtime en CPU, GPU y aceleradores compatibles.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Búsqueda semántica en motores de recuperación: el modelo genera embeddings densos que se indexan en bases vectoriales (FAISS, Qdrant, Milvus) para recuperar documentos relevantes ante consultas en lenguaje natural. La versión ONNX permite desplegar el encoder en servidores sin GPU con ONNX Runtime.
- Pipelines de RAG (Retrieval-Augmented Generation): se utiliza como componente de recuperación para alimentar a un LLM generativo con fragmentos de contexto relevantes. La combinación de recuperación densa y dispersa mejora la cobertura frente a consultas con términos exactos.
- Búsqueda híbrida léxica y semántica: al soportar recuperación sparse y dense en un mismo modelo, permite construir sistemas de búsqueda que combinan coincidencia de palabras clave con similitud semántica sin necesidad de mantener dos modelos separados.
- Clasificación y clustering de documentos: los embeddings generados sirven como entrada para modelos de clasificación, agrupamiento o detección de duplicados en corpus multilingües.
- Sistemas de recomendación basados en contenido: se calculan embeddings de ítems textuales (descripciones, títulos) y se compara la similitud con el perfil del usuario para generar recomendaciones.
- Despliegue en entornos edge o sin GPU: al estar en formato ONNX, el modelo puede ejecutarse en dispositivos con recursos limitados usando ONNX Runtime, lo que facilita su integración en aplicaciones de escritorio o servicios con CPU únicamente.
- Deduplicación y análisis de similitud en grandes corpus: la recuperación multi-vectorial permite detectar near-duplicates con mayor precisión que la similitud coseno sobre un único vector.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El modelo base BGE-M3 tiene aproximadamente 568 millones de parámetros; en FP32 ocuparía en torno a 2,3 GB de memoria, en FP16 alrededor de 1,1 GB y en INT8 aproximadamente 0,6 GB. Estas cifras son estimaciones del modelo base y no están confirmadas para esta conversión ONNX.
- GPU recomendadas: no disponible. Por el tamaño del modelo base, cabría en GPUs consumer como RTX 3060 (12 GB), RTX 4070, RTX 4090, así como en A100, H100 o L4 para despliegues en producción.
- Cabe en consumer GPU: sí, previsiblemente en cualquier GPU con al menos 4 GB de VRAM en FP16, aunque no está confirmado en la documentación disponible.
- Opciones de despliegue: ONNX Runtime (CPU y GPU), y potencialmente servidores compatibles con ONNX como Triton Inference Server. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (estos están orientados a modelos generativos).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| BGE-M3-ONNX (esta versión) | no disponible | no disponible | no disponible | MIT | ONNX |
| BGE-M3 (original, BAAI) | ~568 M | 8192 tokens | >100 | MIT | safetensors / PyTorch |
| Multilingual-E5-large | ~560 M | 512 tokens | ~100 | MIT | safetensors / PyTorch |
| paraphrase-multilingual-MiniLM-L12-v2 | ~118 M | 128 tokens | ~50 | Apache 2.0 | safetensors / PyTorch |

La principal diferencia de esta versión frente al BGE-M3 original es el formato de pesos (ONNX en lugar de safetensors/PyTorch), lo que facilita el despliegue en entornos con ONNX Runtime. Frente a Multilingual-E5-large, BGE-M3 ofrece mayor longitud de contexto (8192 frente a 512 tokens) y recuperación híbrida densa+sparse+multi-vectorial. Frente a MiniLM, BGE-M3 es sustancialmente mayor y más capaz, pero también más costoso en inferencia.

## Limitaciones y advertencias

- La model card no documenta la arquitectura, el proceso de conversión ni la validación de la exportación ONNX; no hay garantía explícita de equivalencia numérica con el modelo base.
- No se indica la versión de opset ONNX ni si se aplicó cuantización, lo que puede afectar a la precisión de los embeddings.
- El modelo no es generativo: no debe usarse para tareas de generación de texto, razonamiento, código o diálogo.
- Al ser una conversión de terceros (usuario Serkan007) y no una publicación oficial de BAAI, no cuenta con el respaldo ni el mantenimiento del equipo original.
- La licencia MIT permite uso comercial sin restricciones significativas, pero conviene verificar la licencia del modelo base BGE-M3 (también MIT) y de los datos de entrenamiento originales.
- No se han publicado evaluaciones de sesgo, robustez ni rendimiento en esta versión concreta.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido ampliamente validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Serkan007/BGE-M3-ONNX
- Modelo base BGE-M3 (BAAI): https://huggingface.co/BAAI/bge-m3
- Repositorio oficial de BGE-M3 (FlagEmbedding): https://github.com/FlagOpen/FlagEmbedding
- Paper BGE M3-Embedding: https://arxiv.org/abs/2402.03216
- ONNX Runtime: https://onnxruntime.ai/
