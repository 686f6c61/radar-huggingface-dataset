# OShapovalov/frida-onnx-int8

## Resumen

FRIDA ONNX INT8 es una exportación a formato ONNX del modelo de embeddings `ai-forever/FRIDA`, publicada por el usuario OShapovalov. El modelo original es un encoder T5 de 823 millones de parámetros desarrollado por el equipo ai-forever (Sber), diseñado para generar embeddings de frases y documentos con soporte para ruso e inglés. Esta versión concreta cuantiza dinámicamente los pesos a INT8 y los empaqueta en un grafo ONNX opset 18 ejecutable con ONNX Runtime, sin dependencia de PyTorch ni de Transformers.

La relevancia de esta ficha radica en que no se trata de un checkpoint estándar de SentenceTransformers: el autor preserva un contrato de embedding concreto (prefijo `search_document: `, pooling de media enmascarada por atención y normalización L2 dentro del grafo) que difiere del recomendado por el modelo original (pooling CLS). Esta decisión, documentada explícitamente, implica que los vectores generados no son intercambiables con los del FRIDA original y que los índices vectoriales existentes deben tratarse como espacios distintos.

El modelo está pensado para inferencia offline en CPU, con un tamaño de repositorio de 1,3 GB y una ventana de entrada limitada a 512 tokens (incluyendo prefijo y tokens especiales), con rechazo explícito de entradas que excedan ese límite en lugar de truncarlas silenciosamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-only T5 (transformer) |
| Parámetros totales | 823.401.216 (pesos FP32 del modelo base) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens, incluyendo prefijo y tokens especiales |
| Tipos de cuantización | INT8 dinámica per-channel en pesos de MatMul; tabla de embeddings sin cuantizar |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 18) con tensores externos en `.onnx.data`; tokenizer en `tokenizer.json` |
| Dimensión del embedding | 1536 |
| Pooling | Media enmascarada por atención, dentro del grafo ONNX |
| Normalización | L2, dentro del grafo ONNX |
| Prefijo de entrada | `search_document: ` (aplicado por el loader) |
| Runtime probado | ONNX Runtime 1.19.2, CPUExecutionProvider, macOS arm64 |
| Tamaño del repositorio | 1,3 GB |

## Arquitectura y entrenamiento

El modelo subyacente es un encoder T5 de 823 millones de parámetros en precisión FP32, publicado originalmente por ai-forever. Esta exportación no reclama entrenamiento adicional alguno: se limita a convertir los pesos del modelo base (fijados a la revisión `850455b605544a944739b25f81ddf812b6e3d0d5`) a un grafo ONNX con cuantización dinámica INT8 per-channel sobre las matrices de MatMul, manteniendo la tabla de embeddings en mayor precisión. El tokenizer incluido es el canónico del modelo base.

La innovación técnica de esta ficha no reside en el entrenamiento sino en el contrato de inferencia. El autor fija un identificador de contrato (`frida-850455b6-document-mean-l2-frida512-overlap20-v2`) que determina el prefijo de entrada, el tipo de pooling y la normalización, todo ello ejecutado dentro del grafo para garantizar reproducibilidad. El sufijo `overlap20` hace referencia al chunking que debe realizar el llamador, no a ninguna funcionalidad implementada por el modelo. El autor documenta que el modelo original recomienda pooling CLS y prefijos específicos por tarea, pero esta exportación conserva deliberadamente media enmascarada con prefijo de documento para no romper un contrato ya instalado.

## Capacidades

- Generación de embeddings de frases y documentos de 1536 dimensiones, normalizados L2.
- Extracción de características (`feature-extraction`) para búsqueda semántica y recuperación de información.
- Soporte bilingüe ruso-inglés en el mismo espacio vectorial.
- Pooling de media enmascarada por atención, robusto ante padding en lotes.
- Inferencia completamente offline: sin llamadas de red una vez instalados los archivos y dependencias.
- Ejecución sin PyTorch ni Transformers, únicamente con ONNX Runtime.
- Verificación de integridad mediante `SHA256SUMS`, `manifest.json` y `verify_checksums.py`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un encoder de embeddings, no un modelo generativo.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Búsqueda semántica en documentación técnica bilingüe ruso-inglés: el modelo genera vectores de 1536 dimensiones para pasajes y consultas, permitiendo recuperación por similitud coseno en bases vectoriales como FAISS, Qdrant o Milvus. Adecuado por su soporte nativo de ambos idiomas y su ventana de 512 tokens.
- Deduplicación de documentos en pipelines de ingesta: al normalizar L2 dentro del grafo, la similitud coseno es directamente el producto escalar, lo que simplifica el cálculo de umbrales de duplicados en lotes grandes.
- Clasificación de tickets de soporte por similitud: se indexan embeddings de categorías conocidas y se asigna cada ticket nuevo a la categoría más cercana. La validación del autor muestra un margen de 0,298 en ruso y 0,250 en inglés entre textos relacionados y no relacionados, suficiente para umbrales de decisión claros.
- Despliegue en entornos sin GPU ni PyTorch: al ejecutarse con ONNX Runtime en CPUExecutionProvider, encaja en contenedores ligeros, appliances on-premise o entornos aislados con requisitos de reproducibilidad estricta.
- Chunking y recuperación en RAG sobre corpus rusos: el llamador divide documentos en fragmentos de hasta 512 tokens con solapamiento del 20 % (según el sufijo `overlap20` del contrato) y el modelo embebe cada fragmento con el prefijo `search_document: `.
- Filtrado de contenido duplicado en foros o bases de conocimiento: la inferencia por lotes con un límite de seguridad de 16 textos por llamada en el loader de ejemplo permite procesar volúmenes moderados con latencia predecible.
- Verificación de integridad en producción regulada: los hashes SHA-256 por archivo y el verificador de árbol de publicación permiten auditar que el artefacto desplegado coincide exactamente con el publicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MTEB) en la información disponible. El autor sí documenta una validación acotada con seis textos sintéticos fijos en ruso e inglés, de 14 a 20 tokens incluyendo prefijo y tokens especiales, con lote de tamaño 6:

| Puerta de validación | Resultado real |
|---|---|
| Forma / finitud / normalización | `[6,1536]`; todos finitos; normas entre 0,99999970 y 1,00000048 |
| Repetición del mismo lote | diferencia absoluta máxima 0 |
| Artefacto empaquetado vs servicio HTTP en vivo | diferencia absoluta máxima 0; los seis vectores idénticos |
| Ruso: relacionado vs no relacionado | coseno 0,778704 vs 0,480693; margen 0,298010 |
| Inglés: relacionado vs no relacionado | coseno 0,717106 vs 0,467378; margen 0,249728 |
| INT8 vs FP32 fijado con contrato de media | no disponible en el extracto disponible |

Estos datos proceden de la validación del propio autor con aserciones y umbrales declarados antes de la ejecución; no constituyen un benchmark comparativo con otros modelos.

## Requisitos de hardware

- VRAM: no aplica para el despliegue probado; el modelo se ejecuta en CPU con ONNX Runtime.
- Tamaño en disco: aproximadamente 1,3 GB (grafo de 2,85 MB más tensores externos de 1,25 GB).
- GPU recomendadas: no disponibles; el único proveedor de ejecución probado es CPUExecutionProvider. No se ha validado CUDAExecutionProvider ni otros proveedores.
- Cabe en cualquier equipo consumer con suficiente RAM para cargar los tensores (del orden de 1,3 GB más overhead del runtime); no se especifican requisitos mínimos de RAM.
- Opciones de despliegue: ONNX Runtime 1.19.2 o superior con el loader `embed.py` incluido; también es posible la inferencia directa sobre el grafo ONNX aplicando manualmente el prefijo y la tokenización. No se ha probado compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el autor advierte que no es un checkpoint drop-in de SentenceTransformers ni de AutoModel.
- Latencia y throughput: no disponibles. La validación se ejecutó en macOS arm64 con Python 3.12.13 y 4 hilos, pero no se publican métricas de latencia ni de textos por segundo en el extracto disponible.
- El loader de ejemplo impone un tope de seguridad de 16 textos por llamada, que no es una limitación heredada del servicio HTTP en vivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| FRIDA ONNX INT8 (esta ficha) | 823 M (FP32 base) | 512 tokens | ru, en | MIT | ONNX INT8 | Pooling de media, prefijo `search_document: `, sin PyTorch |
| ai-forever/FRIDA (original) | 823 M | 512 tokens | ru, en | MIT | safetensors / Transformers | Pooling CLS recomendado, prefijos por tarea |
| Otros modelos de embeddings bilingües ruso-inglés | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

La comparación directa con alternativas de la misma categoría no está disponible en la información proporcionada. La diferencia clave frente al FRIDA original es el contrato de embedding: los vectores de esta exportación no son compatibles con índices construidos a partir del modelo base con pooling CLS.

## Limitaciones y advertencias

- No es un checkpoint drop-in de SentenceTransformers ni de AutoModel; requiere el loader incluido o inferencia ONNX directa con el prefijo y la tokenización aplicados exactamente una vez.
- El espacio de embeddings difiere del FRIDA original (media enmascarada frente a CLS); los índices vectoriales existentes no deben reutilizarse sin reindexar.
- La ventana de 512 tokens incluye prefijo y tokens especiales; las entradas que la exceden se rechazan antes de la inferencia y nunca se truncan en silencio, por lo que el llamador debe implementar el chunking.
- El soporte de la API de inferencia alojada de Hugging Face y la compatibilidad con pipelines de Transformers no han sido probados ni prometidos.
- Solo se ha validado CPUExecutionProvider con ONNX Runtime 1.19.2 en macOS arm64; otros proveedores de ejecución y plataformas no están probados.
- La validación publicada se limita a seis textos sintéticos; no hay evidencia de rendimiento en corpus reales ni en dominios especializados.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la similitud coseno puede producir falsos positivos en textos cortos o ambiguos; los umbrales deben calibrarse por dominio.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del artefacto cuantizado en producción.
- Para despliegues reproducibles debe descargarse una revisión inmutable del Hub, no una rama flotante, y verificarse con `shasum -a 256 -c SHA256SUMS`.
- El archivo de checksums no puede verificarse a sí mismo; debe fijarse mediante el commit final del Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OShapovalov/frida-onnx-int8
- Modelo base: https://huggingface.co/ai-forever/FRIDA
- Paper de referencia citado en los tags (arXiv:2309.10931): https://arxiv.org/abs/2309.10931
- Paper de referencia citado en los tags (arXiv:2408.12503): https://arxiv.org/abs/2408.12503
