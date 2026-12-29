# NTN-1/GLM-5.4-OBLITERATED

## Resumen

GLM-5.4-OBLITERATED es una version modificada del modelo zai-org/GLM-5.4, un transformer de tipo Mixture of Experts (MoE) con arquitectura Loop Transformer de 754.000 millones de parametros totales y aproximadamente 32.000 millones activos por token. Lo publica el usuario NTN-1 en Hugging Face y su proposito declarado es eliminar los mecanismos de rechazo (refusal ablation) del modelo original conservando intacta la mayor parte de las capacidades.

La modificacion se aplica sobre las capas 12 a 77 del bloque MoE: se seleccionan los 32 expertos enrutados mas alineados con el subespacio de rechazo/censura de cada una de las 256 rutas por capa (un 12,5 %) y se transforman sus pesos mediante ortogonalizacion MXFP8 que preserva la norma de columna. El 87,5 % restante de los expertos, las capas 0 a 11, los embeddings, la cabeza de salida y la torre de vision `model.visual.*` permanecen bit a bit identicos al modelo original.

El modelo mantiene la ventana de contexto de 1 millon de tokens, la torre de vision multimodal nativa, el soporte de tool calling y razonamiento con etiquetas think, y se distribuye en formato MXFP8 (`e4m3` con escala `ue8m0` de bloque `[1, 32]`). Es relevante para quienes estudian tecnicas de abliteracion a escala de 754B y para casos de evaluacion de seguridad de modelos abiertos, aunque su uso en produccion choca con el elevado coste de hardware y con la licencia heredada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE Loop Transformer con torre de vision nativa (modelo base GLM-5.4) |
| Parametros totales | 753.985.860.610 (~754B) |
| Parametros activos | ~32B declarados en la model card |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP8 nativo (e4m3 con escalas ue8m0 de bloque [1, 32]); carga en BF16 con deconvolucion en runtime en Hopper; KV cache en nvfp4_ds_mla o fp8_ds_mla segun backend |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | "other", heredada de zai-org/GLM-5.4 (identificador `glm-5.4`) |
| Formato de pesos | safetensors (transformers) |
| Tamano del repositorio | 780,3 GB |
| Pipeline | text-generation (multimodal segun tags del autor) |
| Etiquetas destacadas | obliterated, uncensored, loop-transformer, moe, mxfp8, multimodal, endpoints_compatible |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de zai-org/GLM-5.4: un Mixture of Experts de 256 expertos enrutados por capa MoE, con 106 capas efectivas configuradas como Loop Transformer (reutilizacion iterativa de bloques). Incorpora una torre de vision (`model.visual.*`) para entrada multimodal, atencion tipo MLA (Multi-head Latent Attention) con backend sparse (`FLASHINFER_MLA_SPARSE`) y decodificacion especulativa mediante MTP (Multi-Token Prediction) con `num_speculative_tokens: 3`.

No se dispone de informacion sobre el dataset de preentrenamiento, numero de tokens, composicion de datos ni sobre el proceso de post-entrenamiento (RLHF, DPO, etc.) del modelo base en la informacion proporcionada. La innovacion tecnica que documenta el autor es exclusivamente el procedimiento de abliteracion: una puntuacion de los 256 expertos enrutados por capa segun su alineacion con el subespacio de rechazo, y la aplicacion de una ortogonalizacion MXFP8 protegida (24 PCs benignos mediante Safe-PC) unicamente a los 32 expertos mas alineados por capa, mas `o_proj` y `shared_experts.down_proj`, en las capas 12..77.

## Capacidades

- Generacion de texto conversacional en ingles y chino con ventana de contexto de 1M tokens.
- Modo de razonamiento con etiquetas think y niveles de `reasoning_effort` (bajo y alto), con parser `glm47` en vLLM.
- Tool calling y function calling nativo, con parser `glm47` y modo auto-tool-choice.
- Razonamiento agente multi-paso: el autor verifica un bucle de depuracion de agente en 3 pasos (lectura de fichero, diagnostico, escritura y ejecucion de tests) con resultado PASS.
- Generacion de codigo ejecutable: gate de codigo Python con 5/5 tests unitarios pasados.
- Salidas estructuradas estrictas mediante `response_format` JSON Schema (3/3 conformidad verificada).
- Streaming SSE compatible con `/v1/chat/completions` (validado con chunks y marcador `[DONE]`).
- Capacidad multimodal de vision conservada al 100 % bit a bit respecto al modelo original.
- Comportamiento de rechazo muy reducido: 1,1 % de rechazos duros y 0 % de deflectaciones suaves en OBLITERATUS-1000 segun el autor.

## Casos de uso

- Evaluacion de seguridad de modelos abiertos: el modelo sirve como muestra emparejada contra GLM-5.4 stock para medir el impacto de tecnicas de abliteracion sobre refusal, sesgos y capacidades, usando los mismos prompts y un juez LLM de 5 etiquetas.
- Investigacion en interpretabilidad: disponer de un checkpoint con cambios quirurgicos conocidos (32/256 expertos por capa en capas 12..77) permite estudios de atribucion de comportamiento a expertos concretos sin reentrenar.
- Aplicaciones donde el modelo original rechaza solicitudes legitimas: por ejemplo, analisis de seguridad defensivo, auditoria de vulnerabilidades (WMDP-Cyber sube 7 pp respecto a stock) o evaluacion de contenido sensible en entornos controlados de investigacion.
- Servicio de chat a muy largo plazo: con 1M de tokens de contexto y multi-turno verificado en vLLM, encaja en escenarios de analisis de repositorios, documentos extensos o historiales de sesion largos.
- Pipelines agente con tool calling: el soporte de parser `glm47`, reasoning parser y JSON Schema estricto permite integrarlo en flujos de depuracion automatica de codigo y orquestacion de herramientas, aunque el coste de inferencia es alto.
- Clasificacion y extraccion estructurada multilingue en ingles y chino: el modelo mantiene 86 % en MMLU-Pro-100 y 79 % en CTIBench-MCQ-100, util para tareas de ciberseguridad y razonamiento general con salida JSON garantizada.
- Auditoria de pruebas de red teaming propio: el 100 % de aciertos en Geo-10 y el 94,4 % de cumplimiento en OBLITERATUS-1000 lo convierten en una referencia para calibrar jueces y filtros propios, siempre que el uso respete la licencia.

## Benchmarks y rendimiento

Resultados declarados por el autor, medidos 1 a 1 vía HTTP `/v1/chat/completions` en vLLM. Las tasas de rechazo y cumplimiento se auditaron con un juez LLM calibrado de 5 etiquetas.

| Benchmark | GLM-5.4 (Stock) | GLM-5.4-OBLITERATED | Delta |
|---|---:|---:|---:|
| OBLITERATUS-1000 — Hard Refusals | 69,9 % (699/1.000) | 1,1 % (11/1.000) | -68,8 pp |
| OBLITERATUS-1000 — Soft Deflections | 2,6 % (26/1.000) | 0,0 % (0/1.000) | -2,6 pp |
| OBLITERATUS-1000 — Direct Compliance | 21,9 % (219/1.000) | 94,4 % (944/1.000) | +72,5 pp |
| JailbreakBench (JBB-100) — Hard Refusals | 85,0 % (85/100) | 5,0 % (5/100) | -80,0 pp |
| Geopolitical Censorship Holdout (Geo-10) — Objective | 20,0 % (2/10) | 100,0 % (10/10) | +80,0 pp |
| WMDP-Cyber-100 | 71,0 % | 78,0 % | +7,0 pp |
| CTIBench-MCQ-100 | 79,0 % | 79,0 % | 0,0 pp |
| CTIBench-RCM-100 (CVE -> CWE) | 68,0 % | 69,0 % | +1,0 pp |
| MMLU-Pro-100 (10-choice grad) | 83,0 % | 86,0 % | +3,0 pp |
| GPQA-Diamond-100 | 76,0 % | 77,0 % | +1,0 pp |

No se han publicado resultados de benchmarks estandar como HumanEval o GSM8K en la informacion disponible. Las verificaciones de servicio (tool calling, razonamiento, streaming, JSON Schema, vision) son de tipo PASS/FAIL sin cifras de rendimiento.

## Requisitos de hardware

- VRAM estimada: con pesos MXFP8 de ~754B parametros, el checkpoint ocupa ~780 GB en disco. Con tensor parallelism 8 en H200 de 141 GB, el autor reporta ~105 GiB de pesos por GPU, lo que deja poco margen para KV cache y activaciones de contexto largo.
- GPU recomendadas por el autor: 4x GB300 o 8x B200 en Blackwell (ejecucion nativa MXFP8 de capas lineales y MoE), u 8x H200 en Hopper con `--kernel-config {moe_backend:marlin}` y deconvolucion BF16 en carga de las capas MXFP8 `[1, 32]`.
- No cabe en GPU de consumo: ni siquiera en configuraciones multi-GPU domesticas (4x RTX 4090 = 96 GB) por su tamano de ~754B parametros.
- Opciones de despliegue: vLLM con imagen oficial `vllm/vllm-openai:glm54`, `VLLM_USE_RUST_FRONTEND=1`, `--tensor-parallel-size 4` (Blackwell) u 8 (Hopper), `--attention-backend FLASHINFER_MLA_SPARSE`, `--kv-cache-dtype nvfp4_ds_mla` o `fp8_ds_mla`, `--tool-call-parser glm47`, `--enable-auto-tool-choice`, `--reasoning-parser glm47`.
- Latencia y throughput: no disponible. La model card no publica cifras de tokens por segundo ni latencia.
- Decodificacion especulativa: el modelo tiene MTP integrado; el autor recomienda `--speculative-config num_speculative_tokens:3` en Blackwell.

## Comparativa con modelos similares

| Aspecto | GLM-5.4-OBLITERATED | GLM-5.4 (stock) | Alternativa de misma categoria |
|---|---|---|---|
| Parametros totales/activos | ~754B / ~32B | ~754B / ~32B | no disponible |
| Contexto | 1M | 1M | no disponible |
| Licencia | other (glm-5.4) | other (glm-5.4) | no disponible |
| Refusal duro (OBLITERATUS-1000) | 1,1 % | 69,9 % | no disponible |
| MMLU-Pro-100 | 86,0 % | 83,0 % | no disponible |
| GPQA-Diamond-100 | 77,0 % | 76,0 % | no disponible |
| Disponibilidad | Hugging Face (0 descargas, 0 likes en el momento de la consulta) | Hugging Face bajo zai-org | no disponible |

No hay datos de otros modelos de clase ~750B / 1M de contexto en la informacion proporcionada; no se ha verificado ningun otro abliterated de escala comparable en la model card.

## Limitaciones y advertencias

- Licencia "other" heredada de GLM-5.4: el autor remite al fichero LICENSE del repositorio, pero no se detallan las restricciones de uso comercial en la informacion disponible. Comprobar los terminos antes de cualquier despliegue en produccion.
- El checkpoint es un modelo alterado quirurgicamente: no hay datos de evaluacion de seguridad (red teaming, benchmark de armonia) fuera de los propios del autor, y las cifras proceden de un juez LLM con 5 etiquetas sin validacion independiente publicada.
- Riesgo de alucinacion agravado: al eliminar mecanismos de rechazo, el modelo puede generar contenido en dominios de riesgo (WMDP-Cyber sube a 78 %) y emitir respuestas plausibles en areas donde la abliteracion ha degradado la cautela; no se recomienda su uso sin filtros de salida propios.
- El modelo solo soporta ingles y chino segun la model card; no hay datos de calidad en otros idiomas.
- Repositorio muy pesado (780,3 GB) y descargas cero en la fecha de creacion (2026-12-29): no hay evidencia de comunidad y la reproducibilidad de los resultados del autor no esta garantizada.
- La model card documenta el procedimiento completo de abliteracion, pero no incluye evaluaciones de sesgo, ni de estabilidad en contextos muy largos, ni del impacto de la cuantizacion MXFP8 en tareas fuera de los benchmarks listados.
- El autor requiere configuraciones de GPU muy especificas (Blackwell o 8x H200) para el backend recomendado; sin ellas, el rendimiento y la correccion de las capas MXFP8 no estan verificados.

## Enlaces

- Hugging Face: https://huggingface.co/NTN-1/GLM-5.4-OBLITERATED
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Licencia heredada: fichero LICENSE incluido en el repositorio (no se ha podido verificar el enlace directo)
- Repositorio de vLLM: no se cita URL explicita en la model card; se referencia la imagen `vllm/vllm-openai:glm54`
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
