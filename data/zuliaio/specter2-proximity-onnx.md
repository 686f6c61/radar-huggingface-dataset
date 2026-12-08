# zuliaio/specter2-proximity-onnx

## Resumen

SPECTER2 proximity (ONNX) es una exportación a formato ONNX del modelo SPECTER2 de Allen AI con el adaptador de proximidad activado. SPECTER2 es un encoder basado en BERT entrenado para generar embeddings de documentos científicos a partir de enlaces de citación, de modo que artículos que se citan entre sí quedan próximos en el espacio vectorial. El adaptador de proximidad es la variante optimizada para similitud documento-documento y recuperación por vecinos más cercanos.

Este repositorio, publicado por zuliaio, existe para permitir cargar el modelo con ONNX Runtime sin depender de la librería Python `adapters`. El autor lo utiliza en su motor de búsqueda Zulia como `KnownEmbeddingModel.SPECTER2`. La relevancia práctica es que elimina una dependencia frágil en producción y ofrece un artefacto único y portable, con variantes fp32 y fp16, verificado numéricamente contra la implementación en PyTorch.

El modelo no genera texto: es un extractor de características que devuelve un vector de 768 dimensiones por documento. La arquitectura subyacente es BERT base con un adaptador de cuello de botella Pfeiffer, contexto máximo de 512 tokens y entrenamiento exclusivamente en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base con adaptador Pfeiffer (bottleneck) de proximidad, exportado a ONNX (opset 17) |
| Parametros totales | no disponible (repo de 0,7 GB; base BERT base ~110 M más adaptador) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | float32 (model.onnx) y float16 con entradas/salida float32 (model_fp16.onnx) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.onnx, model_fp16.onnx); tokenizer de Transformers |
| Dimension del embedding | 768 |
| Pooling | CLS (posición 0) + normalización L2, fuera del grafo |
| Entradas del grafo | input_ids, attention_mask, token_type_ids |
| Salida del grafo | last_hidden_state |
| Libreria | onnxruntime |

## Arquitectura y entrenamiento

El modelo base es `allenai/specter2_base`, un transformer encoder tipo BERT. Sobre él se activa el adaptador de proximidad de `allenai/specter2`, un adaptador de cuello de botella Pfeiffer insertado en las capas del encoder. El entrenamiento original de SPECTER2 se realizó con señal de citación: los documentos que se citan mutuamente se atraen en el espacio de embeddings, lo que produce representaciones útiles para recuperación científica. El adaptador de proximidad se especializa en similitud documento-documento y búsqueda por vecinos más cercanos.

La exportación a ONNX traza el forward completo, incluidos los pesos del adaptador, con opset 17 en fp32. No se modificó ningún peso: las salidas coinciden con el modelo PyTorch dentro de la tolerancia de coma flotante. La variante fp16 aplica primero el optimizador de transformers de ONNX Runtime (fusión de SkipLayerNormalization y BiasGelu) y después la conversión a float16 manteniendo entradas y salida en float32, de forma que es un reemplazo directo en el código cliente. El script `export_specter2_onnx.py` reproduce el artefacto y `convert_fp16.py` genera la variante fp16.

## Capacidades

- Generación de embeddings de documentos científicos: devuelve un vector de 768 dimensiones por entrada.
- Similitud documento-documento mediante producto escalar o coseno sobre embeddings normalizados.
- Recuperación por vecinos más cercanos (nearest-neighbor retrieval) en índices vectoriales.
- Extracción de características (pipeline `feature-extraction`) para texto en inglés.
- Procesamiento de pares título y resumen unidos por el token separador: `title[SEP]abstract`.
- Inferencia en CPU y GPU mediante ONNX Runtime, sin la librería `adapters`.
- No soporta generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Búsqueda semántica de literatura científica: indexar títulos y resúmenes como embeddings de 768 dimensiones y recuperar los artículos más próximos a una consulta o a un artículo semilla, aprovechando que el modelo fue entrenado con señal de citación.
- Sistemas de recomendación de papers: calcular la similitud entre el perfil de un investigador (media de embeddings de sus publicaciones) y el corpus disponible para sugerir lecturas afines.
- Deduplicación y agrupación de registros bibliográficos: detectar entradas repetidas en repositorios institucionales comparando embeddings con umbral de coseno, útil porque el adaptador de proximidad está optimizado para similitud directa.
- Construcción de grafos de conocimiento científico: enlazar artículos relacionados por similitud vectorial cuando los metadatos de citación están incompletos, como complemento a los enlaces explícitos.
- Revisión sistemática asistida: agrupar por temática miles de resúmenes recuperados de PubMed o arXiv antes de la criba manual, reduciendo el volumen que revisa el equipo.
- Servicio de embeddings en producción: desplegar `model_fp16.onnx` en GPU para un endpoint de vectorización de documentos; el autor reporta 1,58 veces más velocidad que fp32 en una RTX A6000 con TF32 por defecto, con coseno mínimo de 0,9999986 sobre 2.932 textos.
- Re-ranking en pipelines de búsqueda académica: reordenar los resultados de un motor léxico (BM25) recalculando la similitud semántica con este modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una verificación de equivalencia numérica de la exportación, no métricas de calidad de recuperación:

| Prueba | Resultado |
|---|---|
| Equivalencia fp16 frente a fp32 (2.932 textos en inglés, 512 tokens, batch 2) | Coseno mínimo 0,9999986; coseno medio 0,9999995 |
| Aceleración fp16 frente a fp32 | 1,58x en NVIDIA RTX A6000, ONNX Runtime 1.21.1, TF32 por defecto |
| Reproducibilidad del artefacto fp16 | Byte a byte con onnx 1.23.2 y onnxruntime 1.31.1 |

## Requisitos de hardware

- VRAM estimada: el repo ocupa 0,7 GB, lo que sugiere pesos fp32 de aproximadamente 0,4-0,5 GB; en fp16 la huella se reduce a la mitad. Con batch pequeño la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: RTX A6000 (verificada por el autor), A100 y H100 para alto throughput; RTX 4090, 3090 o 4060 Ti son suficientes para uso interactivo.
- CPU: la variante fp32 funciona en CPU con ONNX Runtime; la fp16 es "mucho más lenta" en CPU según el autor y debe reservarse para CUDA.
- Despliegue: ONNX Runtime (CPU o CUDA), con el tokenizer servido desde Transformers. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un encoder de este tipo.
- Latencia y throughput: no disponible salvo el dato relativo de 1,58x de fp16 frente a fp32 en RTX A6000. El procesamiento es por lotes de 2 en la prueba del autor, lo que no permite extrapolar cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| zuliaio/specter2-proximity-onnx | no disponible (BERT base + adaptador) | 512 | 768 | Apache 2.0 | ONNX | Adaptador de proximidad incluido; sin dependencia de `adapters` |
| allenai/specter2 (original) | BERT base + adaptadores | 512 | 768 | Apache 2.0 | safetensors/PyTorch | Requiere la librería `adapters` y seleccionar el adaptador en tiempo de ejecución |
| allenai/specter2_base | BERT base (~110 M) | 512 | 768 | Apache 2.0 | safetensors/PyTorch | Sin adaptador; embeddings menos especializados en similitud documento-documento |
| Modelos de embeddings generalistas (p. ej. familia sentence-transformers) | variable | variable | variable | variable | múltiples | No entrenados con señal de citación; rendimiento en dominio científico no verificado en esta ficha |

## Limitaciones y advertencias

- Solo inglés: no hay soporte multilingüe declarado, por lo que los documentos en otros idiomas producirán embeddings de baja calidad.
- Límite estricto de 512 tokens: los resúmenes largos se truncan, lo que puede perder información relevante en artículos con abstracts extensos.
- El pooling no forma parte del grafo: es obligatorio aplicar CLS (posición 0) y normalización L2 en el código cliente; omitirlo invalida las comparaciones de similitud.
- Formato de entrada específico: el modelo espera `title[SEP]abstract`; alimentarlo solo con el cuerpo del texto o con el orden invertido degrada los embeddings.
- Es un encoder, no un modelo generativo: no responde preguntas ni produce texto, y no dispone de tool calling ni capacidades de agente.
- Riesgo de sesgo heredado del corpus de entrenamiento (literatura científica en inglés, con la distribución temática y geográfica de las fuentes de citación empleadas).
- No se han publicado evaluaciones de calidad de recuperación en esta ficha; la verificación del autor cubre únicamente la equivalencia numérica de la exportación.
- La variante fp16 solo debe usarse en CUDA; en CPU es considerablemente más lenta que fp32.
- Licencia Apache 2.0: permite uso comercial, pero exige conservar los avisos de atribución a Allen AI y citar los trabajos de SPECTER y SciRepEval.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zuliaio/specter2-proximity-onnx
- Modelo base: https://huggingface.co/allenai/specter2_base
- Repositorio del adaptador SPECTER2: https://huggingface.co/allenai/specter2
- Repositorio SPECTER2 en GitHub: https://github.com/allenai/SPECTER2
- Benchmark SciRepEval: https://github.com/allenai/scirepeval
- Proyecto Zulia: https://github.com/zuliaio/zuliasearch
- Paper SciRepEval (EMNLP 2022): https://api.semanticscholar.org/CorpusID:254018137
