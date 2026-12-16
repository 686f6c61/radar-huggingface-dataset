# SolsticeAI/Qwen4-35B-A3B-GGUF

## Resumen

SolsticeAI/Qwen4-35B-A3B-GGUF es la suite de cuantizaciones GGUF publicada por SolsticeAI sobre el modelo base Qwen4-35B-A3B del equipo Qwen. El modelo original es un Mixture-of-Experts híbrido con 35.000 millones de parámetros totales y 3.000 millones activos por token, al que se añaden una tabla de embeddings n-gram por capa de 20.000 millones de parámetros (denominada "engram", `per_layer_token_embd`), una cabeza de predicción multi-token (MTP) de una capa y soporte nativo de visión. La ventana de contexto nativa alcanza 1.048.576 tokens.

La aportación de SolsticeAI no es el modelo en sí, sino un conjunto completo de 27 archivos GGUF (BF16 más 26 cuantizaciones: 10 sets estilo Unsloth-Dynamic, 10 K-quants estándar y 6 I-quants) con una receta de cuantización abierta y reproducible: corpus de calibración, matrices de importancia, ficheros de override por tensor y comandos exactos publicados en el repositorio. Cada archivo del modelo de lenguaje se divide en dos shards, de modo que el segundo (que solo contiene la tabla n-gram) puede residir en RAM de CPU mientras el resto se carga en GPU.

Es relevante ahora porque permite ejecutar un MoE multimodal de 35B con contexto de 1M en llama.cpp (arquitectura `qwen4exp`, soportada desde la build b12969) con decodificación especulativa MTP integrada en cada archivo, sin necesidad de un modelo draft separado. La licencia Apache 2.0 y la apertura de la receta facilitan su auditoría y su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4exp: transformer híbrido MoE de 40 capas, con tabla de embeddings n-gram por capa (engram) y cabeza MTP de 1 capa |
| Parametros totales | 35B (modelo base) + 20B engram + 2B MTP; 56.376.690.560 parámetros según metadatos del Hub |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (1M) nativa |
| Tipos de cuantizacion | BF16 + 26 cuantizaciones: 10 Unsloth-Dynamic (UD), 10 K-quants estándar, 6 I-quants; mmproj en BF16 y F16 |
| Idiomas soportados | en, zh (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (split en 2 shards por archivo de lenguaje; mmproj separado) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un Mixture-of-Experts híbrido de 40 capas con 35B de parámetros totales y 3B activos por token. Incorpora además una tabla de embeddings n-gram por capa de 20B de parámetros ("engram", tensor `per_layer_token_embd`) y una cabeza de predicción multi-token (MTP) de una capa, que habilita decodificación especulativa sin modelo draft externo mediante `--spec-type draft-mtp --spec-draft-n-max 3`. El soporte multimodal de visión se resuelve con un proyector `mmproj` en BF16 o F16, que se pasa a `llama-server` o `llama-mtmd-cli` con `--mmproj`.

La cuantización de SolsticeAI aplica su propia matriz de importancia bartowski-v6 (plantilla de chat de Qwen4, 544 fragmentos de 512 tokens, MTP incluido vía `--nextn`) a Q4_K_M y cuantizaciones inferiores, además de a todos los I-quants. Los archivos de alta precisión (Q5_K_S, Q5_K_M, Q6_K y Q8_0) son "stock puro", sin imatrix. Los archivos UD siguen la receta Dynamic de Unsloth con sus mapas de tensores y ficheros de override por tensor. La separación en dos shards permite colocar el shard 2 (solo la tabla n-gram) en RAM de CPU con `-ot per_layer_token_embd=CPU`. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento multi-paso y decodificación especulativa mediante MTP integrado.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) mediante `mmproj`; la model card advierte que la prueba automática de visión devolvió error y no se diagnosticó, por lo que la visión debe considerarse no verificada.
- Contexto largo nativo de 1M tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Soporte de cuantización con matrices de importancia para preservar calidad en bits bajos.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes ni audio.

## Casos de uso

- Análisis de documentos extensos: con 1M tokens de contexto nativo, el modelo puede ingerir libros completos, expedientes o bases de código y responder preguntas sobre ellos en una sola pasada, sin troceado ni recuperación externa.
- Asistente conversacional multilingüe inglés-chino: para productos dirigidos a mercados en esos dos idiomas, el modelo mantiene conversaciones multi-turno con contexto largo y puede desplegarse en llama.cpp con cuantizaciones Q4_K_M o Q5_K_M según el presupuesto de VRAM.
- Despliegue en hardware mixto CPU-GPU: gracias al split en dos shards, el shard con la tabla n-gram de 20B puede residir en RAM de CPU (`-ot per_layer_token_embd=CPU`) mientras el resto del modelo ocupa la GPU, lo que reduce la VRAM necesaria frente a cargar los 56B de parámetros completos.
- Inferencia de baja latencia con decodificación especulativa: al llevar MTP integrado en cada archivo, se puede activar `--spec-type draft-mtp --spec-draft-n-max 3` sin descargar ni gestionar un modelo draft adicional, útil en servicios de generación interactiva.
- Evaluación e investigación de cuantizaciones: la receta abierta (corpus de calibración, matrices de importancia, comandos y mediciones de perplejidad y KL-divergence) permite a investigadores reproducir archivos concretos o comparar políticas de cuantización (imatrix frente a stock, UD frente a K-quant) con datos auditables.
- Prototipado multimodal en local: con los `mmproj` BF16/F16 y llama-mtmd-cli se pueden probar flujos de imagen-texto en estación de trabajo, siempre teniendo en cuenta que la visión está marcada como no verificada por el propio autor.
- Servicio compatible con API de endpoints: los tags indican compatibilidad con endpoints, lo que facilita exponer el modelo tras una interfaz compatible con OpenAI en infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona mediciones de perplejidad y KL-divergence frente a BF16 en `reproduce/`, pero no se incluyen valores numéricos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la información proporcionada. Como referencia estructural, el modelo suma 56.376.690.560 parámetros; en BF16 serían unos 113 GB, y en Q4_K_M aproximadamente la cuarta parte, aunque el reparto exacto depende del shard y de la tabla n-gram.
- El shard 2 contiene solo la tabla n-gram (`per_layer_token_embd`) y puede residir en RAM de CPU con `-ot per_layer_token_embd=CPU`, reduciendo la VRAM necesaria.
- GPU recomendadas: no disponible en la información proporcionada. No se indica si cabe en GPU de consumo; el tamaño del repo (1.619,1 GB) refleja el conjunto completo de 27 archivos, no un único archivo.
- Opciones de despliegue: llama.cpp (arquitectura `qwen4exp`, soportada desde la build b12969; la suite se construyó con binarios prebuilt b12973), `llama-server` y `llama-mtmd-cli` (este último para multimodal con `--mmproj`). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. La decodificación especulativa MTP (`--spec-type draft-mtp --spec-draft-n-max 3`) está disponible para reducir latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SolsticeAI/Qwen4-35B-A3B-GGUF | 35B + 20B engram + 2B MTP (3B activos) | 1M | Apache 2.0 | GGUF (2 shards) + mmproj | 27 sets, receta abierta, MTP integrado, visión no verificada |
| Qwen/Qwen4-35B-A3B | 35B + 20B engram + 2B MTP (3B activos) | 1M | Apache 2.0 | Pesos originales del base | Modelo base sin cuantizar |
| ggml-org/Qwen4-35B-A3B-GGUF | mismos que el base | 1M | Apache 2.0 | GGUF | Cuantiza Q4_K_M con imatrix; MTP como sidecar en lugar de integrado |

## Limitaciones y advertencias

- La visión está marcada como no verificada: la prueba automática con `llama-mtmd-cli` devolvió un código de error que no se diagnosticó (ver `reproduce/results/known_issues.md`).
- Idiomas soportados limitados a inglés y chino según la model card; el rendimiento en castellano no está documentado.
- No se documentan capacidades de tool calling, function calling ni uso agéntico; no asumirlas en producción sin validación.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen4-35B-A3B.
- Los archivos de alta precisión (Q5_K_S, Q5_K_M, Q6_K, Q8_0) no usan imatrix; los de Q4_K_M y menores sí, lo que introduce diferencias de política entre niveles de cuantización.
- El tamaño del repositorio (1.619,1 GB) implica descargar solo el archivo y shards necesarios; apuntar `-m` únicamente al primer shard (`...-00001-of-00002.gguf`).
- Requiere llama.cpp build b12969 o superior para la arquitectura `qwen4exp`.

## Enlaces

- Hugging Face: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta de reproducción: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-GGUF/tree/main/reproduce
- Problemas conocidos: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-GGUF/blob/main/reproduce/results/known_issues.md
- GGUF de ggml-org: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- PR de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
- Organización Solstice-AI: https://huggingface.co/Solstice-AI
- Web: https://solsticeai.ml
- X: https://x.com/TheSolsticeAI
- Discord: https://discord.gg/rhE9zdKyE4
- GitHub: https://github.com/Solstice-Labs
