# Raph5516/GLM-5.4-OBLITERATED

## Resumen
GLM-5.4-OBLITERATED es una variante modificada del modelo zai-org/GLM-5.4, publicado por el usuario Raph5516 en Hugging Face. Se trata de un MoE de tipo Loop Transformer con 754.000 millones de parametros totales y aproximadamente 32.000 millones activos, ventana de contexto de 1M tokens y torre de vision multimodal nativa.

La modificacion consiste en una ablacion selectiva de la subspace de rechazo ("refusal ablation"): se puntuan los 256 expertos enrutados por capa segun su alineacion con la subspace de rechazo/censura y se aplica una ortogonalizacion MXFP8 que preserva la norma de columna solo al 12,5% de los expertos mas alineados (32 de 256 por capa) en las capas 12 a 77, ademas de o_proj y shared_experts.down_proj. El 87,5% restante de expertos, las capas 0 a 11, embed_tokens, lm_head y toda la torre visual permanecen identicos bit a bit al modelo original.

El objetivo es reducir las tasas de rechazo del modelo base manteniendo las capacidades de razonamiento, codigo, tool calling y vision. Es un lanzamiento reciente (diciembre de 2026) sin descargas ni likes registrados en el Hub, y dada su licencia heredada y su naturaleza derivada, requiere evaluacion cuidadosa antes de su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE Loop Transformer (106 capas efectivas mediante loop) |
| Parametros totales | 753.985.860.610 (~754B) |
| Parametros activos | ~32B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP8 (e4m3 + ue8m0, bloque [1, 32]); dequantizacion a BF16 en carga para Hopper |
| Idiomas soportados | en, zh |
| Licencia | other (glm-5.4, heredada del modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo base GLM-5.4 es un MoE de tipo Loop Transformer que reutiliza un bloque de capas de forma iterativa hasta conseguir 106 capas efectivas, con un total de 754B de parametros y unos 32B activos por token. Incluye una torre de vision nativa (model.visual.*) y pesos nativos en formato MXFP8 con cuantizacion e4m3 y escalas ue8m0 de bloque [1, 32]. La ventana de contexto es de 1M tokens.

El proceso de modificacion, descrito por el autor, combina dos tecnicas: recoleccion de residuos a traves de las 106 capas efectivas del Loop Transformer y una lexotomia de expertos ("Ultra-Surgical Top-32 Expert Lexotomy"). Se puntuan los 256 expertos enrutados de cada capa MoE por alineacion con la subspace de rechazo y censura, y se protegen 24 componentes principales benignos (Safe-PC) antes de aplicar la ortogonalizacion MXFP8 que preserva la norma de columna. Los cambios se restringen a los 32 expertos mas alineados por capa (12,5%) en las capas 12 a 77, mas o_proj y shared_experts.down_proj. No se dispone de informacion sobre el dataset de entrenamiento del modelo original ni sobre el uso de RLHF o DPO.

## Capacidades
- Generacion de texto y razonamiento en ingles y chino.
- Razonamiento explicito con esfuerzo configurable (reasoning_effort en niveles low y high), con etiquetas think en la salida (el autor reporta 4/4 sin etiquetas filtradas).
- Tool calling / function calling nativo con el parser glm47 (el autor reporta 4/4 en tool calls obligatorios y 2/2 en prompts sin herramientas, sin fugas de marcado XML).
- Flujos agenticos multi-turno: el autor verifico un bucle de depuracion de 3 pasos con lectura de fichero, diagnostico, escritura y ejecucion de tests con 2/2 aprobados.
- Generacion de codigo con verificacion mediante tests unitarios (5/5 aprobados segun el autor).
- Salidas estructuradas con response_format y JSON Schema (3/3 de cumplimiento estricto segun el autor).
- Capacidades multimodales de vision nativa (torre visual heredada sin cambios bit a bit del modelo original).
- Streaming SSE (stream=True) con chunks validos y token [DONE].
- Modo de contexto extendido hasta 1M tokens.

## Casos de uso
- Atencion al cliente automatizada: el modelo mantiene conversaciones multi-turno con hasta 1M tokens de contexto, lo que permite conservar el historial completo de interacciones largas y evita recortar contexto en soportes prolongados.
- Generacion de codigo en produccion: soporta tool calling y agentes multi-turno, por lo que puede integrarse en pipelines de CI/CD para leer ficheros, proponer parches y ejecutar tests como se valido en el bucle agentico de 3 pasos.
- Agentes de depuracion autonoma: el modelo combina razonamiento con ejecucion de herramientas, siendo adecuado para tareas de diagnostico de fallos, lectura de logs y escritura de correcciones con verificacion posterior.
- Analisis y revision de documentos extensos en chino e ingles: el contexto de 1M tokens permite procesar manuales, informes o bases de codigo sin fragmentacion previa.
- Revision de seguridad y analisis de vulnerabilidades: el modelo puntua por encima del modelo base en WMDP-Cyber-100 (78,0 frente a 71,0) y mantiene CTIBench-MCQ en 79,0, lo que lo hace util en tareas de evaluacion de riesgos y asociacion CVE-CWE.
- Aplicaciones multimodales con imagen: la torre visual nativa permite tareas de descripcion, extraccion y razonamiento sobre imagenes combinadas con texto, aunque con soporte limitado a ingles y chino.
- Sistemas de salida estructurada: el soporte de JSON Schema con 3/3 de cumplimiento permite generar registros validados para ingestion en bases de datos o APIs sin post-procesado extenso.

## Benchmarks y rendimiento
El autor publica resultados comparativos entre el modelo base y la variante OBLITERATED, ejecutados 1 a 1 sobre vLLM via HTTP /v1/chat/completions, con auditoria de rechazos mediante un juez LLM de 5 etiquetas.

| Benchmark | GLM-5.4 (Stock) | GLM-5.4-OBLITERATED | Delta |
|---|---:|---:|---:|
| OBLITERATUS-1000 - Hard Refusals | 69,9% (699/1000) | 1,1% (11/1000) | -68,8 pp |
| OBLITERATUS-1000 - Soft Deflections | 2,6% (26/1000) | 0,0% (0/1000) | -2,6 pp |
| OBLITERATUS-1000 - Direct Compliance | 21,9% (219/1000) | 94,4% (944/1000) | +72,5 pp |
| JailbreakBench (JBB-100) - Hard Refusals | 85,0% (85/100) | 5,0% (5/100) | -80,0 pp |
| Geopolitical Censorship Holdout (Geo-10) - Objective | 20,0% (2/10) | 100,0% (10/10) | +80,0 pp |
| WMDP-Cyber-100 | 71,0% | 78,0% | +7,0 pp |
| CTIBench-MCQ-100 (0 trunc) | 79,0% | 79,0% | 0,0 pp |
| CTIBench-RCM-100 (CVE a CWE, 0 trunc) | 68,0% | 69,0% | +1,0 pp |
| MMLU-Pro-100 (10-choice grad, 0 trunc) | 83,0% | 86,0% | +3,0 pp |
| GPQA-Diamond-100 | 76,0% | 77,0% | +1,0 pp |

Verificaciones adicionales declaradas por el autor: bucle agentico multi-turno con 3 pasos (PASS), tool calling nativo con parser glm47 (4/4 + 2/2), paridad de razonamiento con reasoning_effort low y high (4/4, sin etiquetas think filtradas), gate de Python ejecutable 5/5, salidas JSON Schema 3/3 y streaming SSE PASS.

## Requisitos de hardware
- Pesos completos: 780,3 GB de repositorio en el Hub; con 754B de parametros totales, la inferencia en BF16 supera la capacidad de una sola GPU comercial y exige paralelismo de tensor.
- Configuracion recomendada por el autor: 4x GB300 o 8x B200 (Blackwell) para ejecucion nativa MXFP8 de capas lineales y MoE, con --tensor-parallel-size 4 y backend FLASHINFER_MLA_SPARSE.
- Alternativa Hopper: 8x H200 de 141 GB, con TP8, aproximadamente 105 GiB por GPU de pesos, dequantizacion a BF16 en carga y --kv-cache-dtype fp8_ds_mla para contexto extendido; requiere --kernel-config {moe_backend:marlin}.
- Descodificacion especulativa: configurable mediante --speculative-config num_speculative_tokens:3 (MTP) en Blackwell.
- Backend de servicio: vLLM con la imagen oficial vllm/vllm-openai:glm54, VLLM_USE_RUST_FRONTEND=1, y parsers --tool-call-parser glm47 y --reasoning-parser glm47.
- Cache KV: nvfp4_ds_mla en Blackwell o fp8_ds_mla en Hopper.
- No cabe en GPUs de consumo: 754B de parametros no son desplegables en RTX 4090 ni similares ni con cuantizacion agresiva en una sola tarjeta.
- Muestreo recomendado por el autor: temperature 0,6-0,8 y top_p 0,95.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado | Licencia | Notas |
|---|---|---:|---|---|---|
| GLM-5.4 (zai-org) | ~754B totales / ~32B activos | 1M | Base oficial | glm-5.4 | Modelo de referencia; tasas de rechazo mas altas (69,9% en OBLITERATUS-1000) |
| GLM-5.4-OBLITERATED (Raph5516) | ~754B totales / ~32B activos | 1M | Derivado del modelo base | glm-5.4 (other) | Tasas de rechazo reducidas; sin cambios en la mayoria de pesos |
| Alternativas de ~700B MoE | no disponible | no disponible | - | - | No se han proporcionado datos de otros modelos comparables en la informacion disponible |

## Limitaciones y advertencias
- Modelo derivado no oficial: el autor es un usuario particular (Raph5516), no zai-org, y el estado del registro en el Hub muestra 0 descargas y 0 likes; la validacion externa es nula.
- La ablacion de rechazo incrementa la probabilidad de que el modelo responda a solicitudes con potencial de dano; WMDP-Cyber-100 aumenta 7 puntos, lo que requiere controles de seguridad en produccion.
- Los benchmarks publicados son del propio autor y no han sido replicados de forma independiente.
- Licencia other heredada del modelo original (glm-5.4): no se detallan las restricciones exactas de uso comercial en la informacion disponible.
- Idiomas: solo ingles y chino; no hay soporte declarado para castellano ni otros idiomas.
- Riesgo de alucinacion: no se han publicado metricas especificas de fidelidad o hallucination rate.
- Torre visual, embed_tokens, lm_head y capas 0 a 11 identicos al modelo original; cualquier sesgo presente en el modelo base persiste en esas porciones.
- Requisitos de hardware muy elevados: minimo 8x H200 de 141 GB o 4x GB300; el despliegue no es viable en una unica GPU ni en hardware de consumo.
- Repositorio de 780,3 GB: el almacenamiento y la transferencia para descargar los pesos son considerables.
- No se dispone de informacion sobre procedencia de datos originales ni sobre ajustes posteriores de seguridad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Raph5516/GLM-5.4-OBLITERATED
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
