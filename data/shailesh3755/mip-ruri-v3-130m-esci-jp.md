# shailesh3755/mip-ruri-v3-130m-esci-jp

## Resumen

mip-ruri-v3-130m-esci-jp es un modelo de embeddings de frases (sentence transformer) obtenido por ajuste fino del modelo japonés cl-nagoya/ruri-v3-130m sobre la partición japonesa del Amazon Shopping Queries Dataset (ESCI) en su split de entrenamiento. Lo desarrolla el usuario shailesh3755 y su propósito es la recuperación de productos en comercio electrónico para consultas en japonés, un dominio donde los embeddings genéricos suelen fallar al no capturar la semántica específica de catálogo (marcas, atributos, sinónimos de producto).

El modelo parte de una arquitectura ModernBERT de 132.140.544 parámetros (aproximadamente 130M), con licencia Apache 2.0, y se distribuye en formato safetensors a través de la librería sentence-transformers. Incorpora representaciones Matryoshka, lo que permite truncar los embeddings a 512, 256 o 128 dimensiones con una degradación controlada del rendimiento, algo útil para indexación a gran escala con costes de almacenamiento y latencia reducidos.

Es relevante ahora porque el ajuste fino específico de dominio sobre datos ESCI mejora de forma medible la recuperación frente al modelo base: el NDCG@10 en el conjunto de desarrollo pasa de 0,6509 a 0,7027 con 512 dimensiones, de 0,6256 a 0,6959 con 256 y de 0,535 a 0,6751 con 128. Es un modelo pequeño, entrenado en una única Tesla T4, pensado para búsqueda de productos en japonés en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), ajustado como sentence transformer |
| Parametros totales | 132.140.544 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimensiones de embedding | 512, 256 y 128 (Matryoshka) |
| Modelo base | cl-nagoya/ruri-v3-130m |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de unos 130M de parámetros adaptado a la generación de embeddings de frases mediante la librería sentence-transformers. Sobre esa base se aplicó un ajuste fino con la pérdida MatryoshkaLoss envolviendo CachedMultipleNegativesRankingLoss, con dimensiones de truncado [512, 256, 128], de modo que un mismo modelo produce representaciones utilizables a tres granularidades distintas. Los textos se normalizan con NFKC antes de la codificación.

El entrenamiento utilizó 182.766 filas (consulta, producto con coincidencia exacta) de la parte japonesa del Amazon Shopping Queries Dataset (ESCI), añadiendo hasta 3 productos irrelevantes de la misma consulta como negativos duros. El conjunto de desarrollo se separó tomando el 5 % de las consultas de entrenamiento mediante un hash de query_id. Se realizaron 1.428 pasos durante 1,0 época en una Tesla T4, con un tiempo total de 13.827,3 segundos. El modelo emplea prefijos específicos: las consultas se codifican con el prefijo "検索クエリ: " y los productos con "検索文書: ", un detalle crítico para reproducir el comportamiento esperado en inferencia.

## Capacidades

- Generación de embeddings de texto para recuperación semántica y búsqueda densa (dense retrieval).
- Codificación asimétrica consulta-documento mediante prefijos diferenciados para consultas y productos.
- Representaciones Matryoshka truncables a 512, 256 y 128 dimensiones sin reentrenamiento.
- Búsqueda de productos en japonés en catálogos de comercio electrónico, incluyendo coincidencia semántica más allá de la coincidencia léxica.
- Similitud semántica y ranking de candidatos mediante producto escalar o similitud coseno.
- Manejo de negativos duros aprendidos durante el ajuste, lo que mejora la discriminación entre productos similares de la misma consulta.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento; es exclusivamente un modelo de embeddings.
- Capacidad multilingüe limitada al japonés según la model card.

## Casos de uso

- Búsqueda de productos en una tienda online japonesa: se codifican las consultas de los usuarios con el prefijo "検索クエリ: " y el catálogo con "検索文書: ", y se recuperan los vecinos más cercanos mediante un índice vectorial. El ajuste sobre ESCI lo hace adecuado para consultas con vocabulario de compra real.
- Indexación a gran escala con embeddings de 128 dimensiones: gracias a Matryoshka, se puede almacenar el índice a 128 dimensiones para reducir memoria y latencia, reservando 512 dimensiones para una segunda fase de reordenación (reranking) sobre los candidatos recuperados.
- Reranking de resultados de un motor léxico: se combinan los candidatos de un motor BM25 con la similitud del modelo para reordenar, aprovechando su capacidad de distinguir productos relevantes de negativos duros de la misma consulta.
- Búsqueda por similitud de fichas de producto: para recomendaciones de "productos similares", se codifican las fichas del catálogo y se buscan vecinos cercanos en el espacio de embeddings.
- Clasificación y agrupación de consultas: los embeddings permiten agrupar consultas por intención o temática para analítica de catálogo y detección de consultas sin resultados.
- Deduplicación y normalización de catálogo: la similitud entre fichas permite detectar productos duplicados o casi duplicados en el catálogo japonés.
- Evaluación de motores de búsqueda: sirve como componente de referencia para medir NDCG@10 en experimentos de recuperación sobre datos ESCI en japonés.

## Benchmarks y rendimiento

El autor publica NDCG@10 en el conjunto de desarrollo (E = relevante), comparando el modelo base preentrenado con el ajustado:

| Dimension | Preentrenado | Ajustado |
|---|---|---|
| 512 | 0,6509 | 0,7027 |
| 256 | 0,6256 | 0,6959 |
| 128 | 0,535 | 0,6751 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, lo cual es esperable al tratarse de un modelo de embeddings y no de generación.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 132M de parámetros en precisión fp32 ocupa aproximadamente 0,53 GB de pesos; en fp16 unos 0,26 GB. Con overhead de activaciones y tokenizador, cabe holgadamente en menos de 2 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el autor lo entrenó en una Tesla T4, lo que indica que es viable en hardware modesto. Funciona también en A100, H100, RTX 4090, RTX 3090 y similares.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, GTX 1660 o incluso en CPU para volúmenes moderados.
- Opciones de despliegue: sentence-transformers (nativo), Hugging Face Text Embeddings Inference (TEI), vLLM con soporte de embeddings, o exportación a ONNX para inferencia en CPU. No se documenta soporte GGUF ni llama.cpp en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un encoder de 130M, se espera un throughput alto en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| mip-ruri-v3-130m-esci-jp | 132M | no disponible | ja | Apache 2.0 | Ajustado a ESCI japonés; NDCG@10 0,7027 a 512 dim |
| cl-nagoya/ruri-v3-130m | ~130M | no disponible | ja | Apache 2.0 | Modelo base; NDCG@10 0,6509 a 512 dim en el mismo dev |
| Otros modelos de embeddings japoneses de tamano similar | no disponible | no disponible | ja | no disponible | No se dispone de datos comparativos en la información proporcionada |

La comparación directa más fiable es contra su propio modelo base, ya que el autor reporta ambos sobre el mismo conjunto de desarrollo. Para alternativas de terceros no hay datos en la información disponible.

## Limitaciones y advertencias

- Sesgos: al entrenarse sobre el Amazon Shopping Queries Dataset, hereda los sesgos de dominio, idioma y distribución de productos de ese corpus; puede rendir peor en catálogos de otros sectores o con vocabulario fuera de distribución.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede producir similitudes engañosas entre productos distintos si comparten atributos superficiales; conviene validar con métricas de recuperación propias.
- Limitaciones de idioma: la model card declara únicamente japonés; su uso en otros idiomas no está validado y probablemente degrade el rendimiento.
- Dependencia de prefijos: es imprescindible usar los prefijos "検索クエリ: " para consultas y "検索文書: " para productos, además de la normalización NFKC; omitirlos altera los embeddings y el rendimiento.
- Longitud de contexto: no documentada; textos largos pueden truncarse y perder información.
- Licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y verificar las condiciones del dataset ESCI (también Apache 2.0 según el autor).
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa; conviene evaluarlo en el dominio propio antes de producción.
- No es un modelo generativo: no sirve para chat, resumen ni generación de texto; solo produce embeddings.

## Enlaces

- Hugging Face: https://huggingface.co/shailesh3755/mip-ruri-v3-130m-esci-jp
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-130m
- Amazon Shopping Queries Dataset (ESCI): no disponible enlace directo en la información proporcionada.
