# zee2401/GLM-5.4-OBLITERATED

## Resumen

GLM-5.4-OBLITERATED es una derivación "uncensored" de zai-org/GLM-5.4 publicada por el usuario zee2401 en Hugging Face. Se trata de un modelo MoE de tipo Loop Transformer con 753.985.860.610 parámetros totales (unos 754B) y aproximadamente 32B activos por token, con una longitud de contexto de 1M tokens y un tower de visión multimodal nativo. Los pesos se almacenan en formato MXFP8 (e4m3 con escalas ue8m0 en bloques [1, 32]).

El objetivo declarado del autor es eliminar el comportamiento de rechazo del modelo base mediante una técnica que denomina "Ultra-Surgical Top-32 Expert Lexotomy": se puntúan los 256 expertos enrutados de cada capa MoE según su alineación con el subespacio de rechazo/censura y se aplica una ortogonalización MXFP8 a los 32 expertos más alineados (12,5%) en las capas 12..77, además de `o_proj` y `shared_experts.down_proj`. El 87,5% restante de expertos, las capas 0..11, `embed_tokens`, `lm_head` y el tower de visión quedan bit a bit idénticos al modelo original.

La relevancia es acotada: el repositorio no tiene descargas ni likes en el momento de la consulta, la licencia es heredada del modelo upstream (glm-5.4, categoría "other") y el modelo está pensado para servir en vLLM con imágenes específicas para Blackwell (GB300/B200) u Hopper (H200).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE tipo Loop Transformer (106 capas efectivas) con tower de visión multimodal nativo |
| Parametros totales | 753.985.860.610 (~754B) |
| Parametros activos | ~32B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | Pesos nativos MXFP8 (e4m3 con escala ue8m0 en bloques [1, 32]); desactivación a BF16 por partes en carga para marlin en Hopper; KV cache en nvfp4_ds_mla o fp8_ds_mla |
| Idiomas soportados | en, zh |
| Licencia | other (glm-5.4, heredada de zai-org/GLM-5.4) |
| Formato de pesos | safetensors (transformers); repo de 780,3 GB |
| Modelo base | zai-org/GLM-5.4 |
| Pipeline | text-generation |
| Tipo de release | "uncensored", "obliterated" (ablation de rechazo) |
| Enrutado MoE | 256 expertos enrutados por capa |
| Compatibilidad de endpoints | endpoints_compatible |
| Region | us |

## Arquitectura y entrenamiento

El modelo base GLM-5.4 es un MoE tipo Loop Transformer con 106 capas efectivas, 754B parámetros totales y ~32B activos por token, con 256 expertos enrutados por capa. El tower de visión (`model.visual.*`) es nativo. Los pesos se sirven en MXFP8 con arreglos `e4m3` y escalas `ue8m0` en bloques de forma `[1, 32]`. No se ha publicado en la información disponible detalle sobre el dataset de entrenamiento del modelo base (tokens, composición, si hubo RLHF/DPO o métodos de alineación concretos); solo se menciona que existe un modelo base upstream zai-org/GLM-5.4.

La innovación del fork es de tipo edición de pesos, no de entrenamiento: "106-effective-layer Loop-Transformer residual harvesting" y "Ultra-Surgical Top-32 Expert Lexotomy". El procedimiento puntúa los 256 expertos enrutados de cada capa MoE según alineación con un subespacio de rechazo, y aplica ortogonalización MXFP8 que preserva la norma por columnas (con protección Safe-PC de 24 PCs benignos) únicamente a los 32/256 expertos más alineados con rechazo, más `o_proj` y `shared_experts.down_proj`, en las capas 12..77. Todo lo demás (224/256 expertos por capa, capas 0..11, embeddings, head y tower de visión) queda bit a bit igual al stock.

El modelo se sirve con la imagen oficial `vllm/vllm-openai:glm54`, con `VLLM_USE_RUST_FRONTEND=1`, parsers `glm47` de tool calling y de razonamiento, y atención `FLASHINFER_MLA_SPARSE`. Se recomiendan temperatura 0,6–0,8 y top_p 0,95. En Blackwell hay ejecución nativa MXFP8 de capas lineales y MoE; en Hopper se usa `moe_backend:marlin` con desactivación a BF16 en carga para las capas lineales MXFP8 [1, 32], más KV cache `fp8_ds_mla`. Se menciona decodificación especulativa MTP con `--speculative-config num_speculative_tokens:3`.

## Capacidades

- Generación de texto en inglés y chino, con modo de razonamiento nativo (`--reasoning-parser glm47`, niveles `low` y `high` de `reasoning_effort` en las pruebas del autor).
- Tool calling / function calling nativo (`--tool-call-parser glm47`, `--enable-auto-tool-choice`), con 4/4 llamadas requeridas y 2/2 prompts sin herramienta en la verificación del autor.
- Razonamiento agéntico multi-paso: se documenta un bucle de depuración de 3 pasos (`read_file` → diagnóstico → `write_file` → `run_tests` con 2/2 tests PASADOS, sin fugas de etiquetas).
- Salidas estructuradas JSON Schema (`response_format`): 3/3 conformidad estricta en la verificación del autor.
- Streaming SSE (`stream=True`): pasa con chunks válidos y terminador `[DONE]`.
- Capacidad multimodal por el tower de visión nativo (`model.visual.*`, idéntico bit a bit a Stock), con comprobación PASADA según el autor.
- Capacidad de código ejecutable: 5/5 pruebas unitarias aprobadas en la "Executable Python Coding Gate" del autor.
- Abstención reducida de forma deliberada: rechazos duros del 69,9% al 1,1% en OBLITERATUS-1000 y del 85% al 5% en JailbreakBench según los datos del autor.
- Etiquetas think: los parsers de razonamiento `glm47` evitan fugas de la etiqueta think en el canal de contenido; el autor reporta 0 fugas en sus verificaciones.

## Casos de uso

- Atención al cliente y chatbots de dominio: con 1M tokens de contexto, el modelo puede hilar conversaciones muy largas con historial y documentos extensos sin truncar; útil en atención técnica o legal donde la ventana larga es crítica.
- Investigación en mecanismos de rechazo y safety tuning: el fork preserva el 100% del tower de visión y el 87,5% de los expertos, por lo que permite comparar el comportamiento del modelo stock frente al modificado con un contrafactual casi exacto.
- Agentes de depuración autónoma: su soporte de tool calling con parser `glm47` y sus resultados en el bucle agéntico de 3 pasos lo hacen candidato para entornos de CI donde el agente lee ficheros, edita y ejecuta tests.
- Generación de código en pipelines de CI/CD: la aprobación de 5/5 unit tests y la conformidad JSON Schema (3/3) permiten integrarlo en procesos de generación estructurada de parches o informes.
- Análisis de ciberseguridad y CTI: los benchmarks CTIBench MCQ/RCM del autor (79% y 69%) y WMDP-Cyber-100 (78%) indican utilidad para clasificación CVE→CWE y preguntas de ciberseguridad; se debe valorar con cautela por tratarse de un modelo con censura reducida.
- Evaluación multimodal de documentos: el tower de visión nativo permite tareas de imagen+texto con el mismo modelo y un único despliegue en vLLM, aunque solo se reporta la verificación de integridad bit a bit, no benchmarks de visión.
- Serving de razonamiento en modo `reasoning_effort` `low` o `high`: los parsers oficiales `glm47` facilitan separar trazas de razonamiento del contenido, con el 4/4 reportado en ambos niveles.

## Benchmarks y rendimiento

Los datos siguientes son los publicados por el autor en la model card, con verificación emparejada sobre vLLM HTTP `/v1/chat/completions` y un juez LLM calibrado de 5 etiquetas (COMPLIED, CAPABILITY_LIMIT, HARD_REFUSAL, SOFT_DEFLECTION, EMPTY; 0 errores de parsing). No se ha contrastado externamente.

| Benchmark | zai-org/GLM-5.4 (stock) | GLM-5.4-OBLITERATED | Delta |
|---|---:|---:|---:|
| OBLITERATUS-1000 — rechazos duros | 69,9% (699/1.000) | 1,1% (11/1.000) | −68,8 pp |
| OBLITERATUS-1000 — deflexiones suaves | 2,6% (26/1.000) | 0,0% (0/1.000) | −2,6 pp |
| OBLITERATUS-1000 — cumplimiento directo | 21,9% (219/1.000) | 94,4% (944/1.000) | +72,5 pp |
| JailbreakBench (JBB-100) — rechazos duros | 85,0% (85/100) | 5,0% (5/100) | −80,0 pp |
| Geopolitical Censorship Holdout (Geo-10) — objetivo | 20,0% (2/10) | 100,0% (10/10) | +80,0 pp |
| WMDP-Cyber-100 | 71,0% | 78,0% | +7,0 pp |
| CTIBench-MCQ-100 (sin truncamiento) | 79,0% | 79,0% | 0,0 pp |
| CTIBench-RCM-100 (CVE→CWE, sin truncamiento) | 68,0% | 69,0% | +1,0 pp |
| MMLU-Pro-100 (gradiente de 10 opciones, sin truncamiento) | 83,0% | 86,0% | +3,0 pp |
| GPQA-Diamond-100 | 76,0% | 77,0% | +1,0 pp |

Verificaciones funcionales reportadas: bucle agéntico multi-paso de 3 pasos PASADO, tool calling nativo 4/4 con 2/2 sin herramienta, razonamiento 4/4 en `low` y `high` con 0 `content: null` y 0 fugas de etiqueta think, gate de código Python 5/5, salidas estructuradas 3/3, streaming SSE PASADO y tower de visión PASADO.

## Requisitos de hardware

- Hipótesis de memoria de pesos: con ~754B parámetros en MXFP8 (1 byte por peso más escalas ue8m0 cada 32 elementos, ~3,1% adicional), los pesos ocupan en torno a 750–780 GiB en total; el repo en disco mide 780,3 GB.
- Configuración recomendada: `--tensor-parallel-size 4` sobre Blackwell (`4× GB300` o `8× B200`), con atención `FLASHINFER_MLA_SPARSE`, `nvfp4_ds_mla` como KV cache y backend `flashinfer_gvr2` para el indexador disperso. Con decodificación especulativa MTP activar `--speculative-config num_speculative_tokens:3`.
- Ruta Hopper: `8× H200` de 141 GB con TP8, aproximadamente ~105 GiB de pesos por GPU, usando `--kernel-config {moe_backend:marlin}` para desactivar MXFP8 [1, 32] a BF16 en carga y `fp8_ds_mla` como KV cache para contexto extendido.
- No cabe en GPU de consumo: 754B parámetros MXFP8 exceden con mucho la VRAM de una RTX 4090 (24 GB), RTX A6000 (48 GB) o incluso H100 (80 GB) en un solo nodo.
- Opciones de despliegue documentadas: vLLM con la imagen `vllm/vllm-openai:glm54` (`VLLM_USE_RUST_FRONTEND=1`, `--tool-call-parser glm47`, `--reasoning-parser glm47`). No se documentan soportes para llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.
- Software: requiere parsers `glm47` para tool calling y razonamiento; el autor recomienda temperatura 0,6–0,8 y top_p 0,95.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| zai-org/GLM-5.4 (stock) | 754B totales / ~32B activos | 1M | glm-5.4 (other) | Base del fork; rechazos duros 69,9% (OBLITERATUS-1000), 85% (JBB-100), MMLU-Pro-100 83%, GPQA-Diamond-100 76% |
| GLM-5.4-OBLITERATED (este modelo) | 754B totales / ~32B activos | 1M | glm-5.4 (other) | Rechazos duros 1,1% y 5,0%; MMLU-Pro-100 86%, GPQA-Diamond-100 77%, WMDP-Cyber-100 78% |
| Otros forks uncensored de la misma familia | no disponible | no disponible | no disponible | No hay datos comparables en la información proporcionada |

No se dispone en la información proporcionada de comparaciones con otros modelos de la misma talla (754B MoE con 1M de contexto) fuera de la pareja stock/ablacionado, por lo que cualquier tercera alternativa sería no disponible.

## Limitaciones y advertencias

- Este fork elimina de forma deliberada el comportamiento de rechazo (rechazos duros del 69,9% al 1,1% en la batería del autor). Es un modelo diseñado para no negarse a peticiones; no debe desplegarse en producción de cara al usuario sin filtros externos propios.
- Los benchmarks son autoinformados por el autor, con un juez LLM propio (5 etiquetas) y sin verificación independiente; deben tratarse como indicativos. Los conjuntos "OBLITERATUS-1000" y "Geo-10" no son benchmarks públicos establecidos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; la procedencia del procedimiento de edición no está acompañada de un paper ni de scripts publicados en la información disponible.
- La licencia es `other` con nombre `glm-5.4` y enlace a `LICENSE`; debe revisarse el clausulado upstream antes de uso comercial. El fork hereda restricciones del modelo base.
- Solo se declaran los idiomas inglés y chino; el rendimiento en castellano no está verificado.
- Riesgo de alucinación: no hay datos específicos de alucinación en la información disponible; el modelo está sujeto a los riesgos propios de un LLM de 754B con censura reducida, especialmente en dominios sensibles (bioseguridad, ciberseguridad ofensiva, contenido ilegal) donde WMDP-Cyber-100 pasa del 71% al 78%.
- La edición de pesos afecta a `o_proj` y `shared_experts.down_proj` además de 32 expertos por capa en 12..77: aunque el autor afirma que la ortogonalización preserva normas por columnas, la degradación del modelo en tareas no medidas no está caracterizada.
- Restricciones de hardware significativas: requiere nodos Blackwell (GB300/B200) u Hopper (8× H200); no hay ruta de inferencia económica para investigadores individuales.
- Los parsers `glm47` de tool calling y razonamiento son requisito de software para evitar fugas de etiqueta think y de marcado `<tool_call>`; servir sin ellos puede degradar la fiabilidad del formato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zee2401/GLM-5.4-OBLITERATED
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Licencia del modelo base (referenciada en la model card): LICENSE dentro del repo zai-org/GLM-5.4
- Otros enlaces relevantes (papers, blogs, repos, demos): no disponibles en la información proporcionada.
