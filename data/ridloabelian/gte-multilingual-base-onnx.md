# ridloabelian/gte-multilingual-base-ONNX

## Resumen
`ridloabelian/gte-multilingual-base-ONNX` es una exportación verificada a ONNX Runtime del modelo de embeddings `Alibaba-NLP/gte-multilingual-base`, desarrollado originalmente por Alibaba NLP y portado por Ridlo Abelian. Se trata de un modelo de extracción de características (feature-extraction) de 305 millones de parámetros, orientado a generar representaciones vectoriales (embeddings) de frases y documentos en más de 70 idiomas, con licencia Apache-2.0.

El valor diferencial de esta versión es que incluye dos grafos ONNX: uno en FP32 exacto (opset 17) y otro con cuantización dinámica selectiva a INT8. La cuantización selectiva evita degradar la arquitectura GeGLU del MLP: mantiene en FP32 las 36 proyecciones del MLP (`gate_proj`, `up_proj`, `down_proj`) y cuantiza dinámicamente las 72 restantes, reduciendo el tamaño de 1.165,2 MB a 534,9 MB (factor 2,18x) mientras recupera una similitud coseno media de 0,991829 frente a la referencia en PyTorch.

Su relevancia actual radica en que permite ejecutar un modelo multilingüe de embeddings de calidad en CPU y entornos JavaScript (transformers.js) sin GPU, con una fidelidad numérica documentada y una penalización de latencia mínima (63,09 ms frente a 59,27 ms de la referencia en un lote de 12 frases en Apple M4 Pro). Es útil para búsqueda semántica, clustering y sistemas RAG ligeros en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-like) con MLP de estilo GeGLU (gated MLP) |
| Parametros totales | 305 millones (según model card del autor) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | FP32 y dynamic INT8 selectivo (excluye las 36 proyecciones del MLP GeGLU); referencia de INT8 dinámico completo incluida solo a efectos comparativos |
| Idiomas soportados | 70+ idiomas (inglés, indonesio, árabe, CJK y lenguas europeas, según la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17): `onnx/model.onnx` (FP32) y `onnx/model_quantized.onnx` (Selective-INT8) |
| Dimension de embedding | 768 (CLS embeddings L2-normalizados) |
| Libreria | onnxruntime |
| Tamaño del repo | 1,8 GB |

## Arquitectura y entrenamiento
El modelo base `Alibaba-NLP/gte-multilingual-base` es un encoder tipo transformer con 305 millones de parámetros, entrenado por Alibaba NLP para tareas de embeddings multilingües y similitud semántica. La model card del port indica que incorpora un MLP con activación gated de estilo GeGLU, compuesto por las proyecciones `gate_proj`, `up_proj` y `down_proj`, lo que condiciona el esquema de cuantización: las 36 proyecciones del MLP se mantienen en FP32 porque cuantizarlas degradaba la calidad.

La innovación técnica de esta versión es la cuantización dinámica selectiva: sobre las 108 operaciones `MatMul`/`Gemm` del grafo, 36 (las del MLP GeGLU) permanecen en FP32 y las 72 restantes se cuantizan dinámicamente a INT8. Según los datos del autor, una cuantización dinámica INT8 ingenua de las 108 operaciones reduce el tamaño a 292,0 MB pero hace caer la similitud coseno mínima a 0,957605; el esquema selectivo ocupa 534,9 MB y recupera 0,991829 de coseno medio (0,980610 mínimo). No se dispone en la información proporcionada de detalles sobre corpus de entrenamiento, número de tokens, composición del dataset ni uso de RLHF/DPO, ya que esa información corresponde al modelo original y no se incluye aquí.

## Capacidades
- Generación de embeddings de frases y documentos (feature-extraction, 768 dimensiones, CLS L2-normalizado).
- Cálculo de similitud semántica entre textos (sentence-similarity) en más de 70 idiomas.
- Capacidades multilingües, incluyendo inglés, indonesio, árabe, CJK y lengua europeas.
- Inferencia en CPU mediante ONNX Runtime y en entornos web/JS mediante transformers.js.
- Ejecución con dos niveles de precisión seleccionables: FP32 exacto y Selective-INT8 con fidelidad documentada.
- Compatibilidad con Apple Silicon GPU mediante un artefacto MLX 4-bit separado (182 MB) publicado por el mismo autor.
- No es un modelo generativo: no soporta tool calling, function calling, agentes, razonamiento multi-paso ni visión.

## Casos de uso
- Búsqueda semántica multilingüe: el modelo genera embeddings L2-normalizados de 768 dimensiones que pueden indexarse en un motor vectorial (FAISS, Qdrant, pgvector) para recuperar documentos en 70+ idiomas en una única colección sin depender de GPU.
- Sistemas RAG ligeros en CPU: al empaquetarse en ONNX con versión INT8 de 534,9 MB, puede desplegarse en servidores sin GPU para codificar consultas y chunks, con una similitud coseno media de 0,991829 respecto a PyTorch FP32.
- Inferencia en el navegador con transformers.js: la inclusión del tag `transformers.js` permite ejecutar la extracción de características en cliente para aplicaciones web de búsqueda o deduplicación de texto sin enviar datos a servidor.
- Clustering y deduplicación de documentos: agrupar noticias, tickets o registros en varios idiomas comparando embeddings con distancia coseno, aprovechando el soporte multilingüe para colecciones mixtas.
- Clasificación y enrutamiento por similitud de plantillas: asignar consultas entrantes a categorías o colas predefinidas calculando la similitud coseno contra embeddings de ejemplos etiquetados.
- Sistemas de detección de duplicados o reclamaciones en soporte: comparar mensajes de usuario entre idiomas para detectar incidencias repetidas, con un coste de memoria de ~535 MB en modo INT8 en lugar de 1.165 MB en FP32.
- Filtro de recuperación previa a un LLM: usar los embeddings como etapa de recuperación barata en CPU antes de invocar un modelo generativo, reduciendo coste y latencia en pipelines con presupuesto ajustado.

## Benchmarks y rendimiento
La model card no incluye benchmarks académicos estándar (MMLU, HumanEval, GSM8K, MTEB, etc.), pero sí una tabla empírica de paridad numérica y latencia medida en CPU de Apple M4 Pro con un lote de 12 frases multilingües:

| Artefacto | Tamaño (MB) | Latencia mediana | Coseno medio vs PT FP32 | Coseno mínimo |
|---|---|---|---|---|
| PyTorch FP32 (referencia CPU) | 1.165,2 | 59,27 ms | 1,000000 | 1,000000 |
| `onnx/model.onnx` (FP32, opset 17) | 1.165,2 | 69,27 ms | 1,000000 | 1,000000 |
| Dynamic INT8 ingenuo (108 MatMuls, referencia) | 292,0 | 60,51 ms | 0,977251 | 0,957605 |
| `onnx/model_quantized.onnx` (Selective-INT8, excluye 36 del MLP) | 534,9 | 63,09 ms | 0,991829 | 0,980610 |

No se han publicado resultados de benchmarks de tareas (MTEB u otros) en la información disponible.

## Requisitos de hardware
- VRAM/RAM para inferencia: el grafo FP32 ocupa 1.165,2 MB en disco; el grafo Selective-INT8, 534,9 MB. Para CPU se recomienda al menos ~2 GB de RAM libre en FP32 y ~1 GB en INT8, más el overhead de ONNX Runtime.
- GPU recomendadas: no se especifican en la model card; el proveedor de ejecución documentado en el ejemplo es `CPUExecutionProvider`. El artefacto companion en MLX 4-bit (182 MB) está orientado a Apple Silicon GPU.
- Cabe en consumer GPU: por tamaño sí (535 MB en INT8), aunque no se documenta el uso de `CUDAExecutionProvider` ni requisitos de VRAM en GPU en la información proporcionada.
- Opciones de despliegue: ONNX Runtime (Python, `CPUExecutionProvider` en el ejemplo), transformers.js en navegador/Node, y variante MLX 4-bit para Apple Silicon. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible (el modelo es un encoder de embeddings, no generativo).
- Latencia y throughput: la model card reporta latencia mediana de 69,27 ms (FP32 ONNX) y 63,09 ms (Selective-INT8) para un lote de 12 frases en Apple M4 Pro CPU. No se reporta throughput ni mediciones en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `ridloabelian/gte-multilingual-base-ONNX` (este) | 305M | no disponible | ONNX FP32 e INT8 | Apache-2.0 | Port verificado con cuantización selectiva; similitud coseno 0,991829 vs PT |
| `Alibaba-NLP/gte-multilingual-base` | 305M | no disponible | PyTorch | Apache-2.0 | Modelo upstream; referencia FP32 |
| `ridloabelian/gte-multilingual-base-mlx-4bit` | 305M | no disponible | MLX 4-bit (182 MB) | Apache-2.0 | Variante companion para Apple Silicon GPU |
| Dynamic INT8 completo (referencia del autor) | 305M | no disponible | ONNX INT8 (292 MB) | Apache-2.0 | Menor tamaño pero coseno mínimo de 0,957605 |

No se dispone de comparativas con otros modelos de embeddings multilingües de distinto autor (por ejemplo, mE5 o BGE-M3) en la información proporcionada. Las alternativas listadas son variantes del mismo modelo base.

## Limitaciones y advertencias
- No es un modelo generativo: solo produce embeddings; no debe usarse para generación de texto, tool calling, agentes ni razonamiento.
- Tamaño de contexto no documentado en la información disponible; no asumir ventanas largas sin verificar la model card del modelo upstream.
- Riesgo de alucinación semántica en el sentido de que la similitud coseno no garantiza corrección factual de la recuperación; los embeddings pueden agrupar textos no relacionados si el dominio es muy especializado.
- La cuantización selectiva está optimizada y verificada según el autor; los resultados de paridad (coseno 0,991829 medio) provienen de un lote de 12 frases en un único hardware (Apple M4 Pro CPU), por lo que no garantizan el mismo comportamiento en otros dominios o lenguas.
- El artefacto FP32 duplica el tamaño en disco (1.165,2 MB) si se necesita paridad exacta; el repo completo ocupa 1,8 GB.
- Licencia Apache-2.0, permisiva para uso comercial con atribución y avisos correspondientes; no hay restricciones adicionales documentadas.
- El repositorio presenta 0 descargas y 0 likes en el momento del registro, sin evidencia de adopción externa ni mantenimiento continuado.
- Los datos de lenguas (70+) proceden de la model card del port y no se incluye una evaluación por idioma en la información disponible.

## Enlaces
- Hugging Face (port ONNX): https://huggingface.co/ridloabelian/gte-multilingual-base-ONNX
- Modelo upstream: https://huggingface.co/Alibaba-NLP/gte-multilingual-base
- Variante MLX 4-bit: https://huggingface.co/ridloabelian/gte-multilingual-base-mlx-4bit
- Perfil del autor: https://huggingface.co/ridloabelian
