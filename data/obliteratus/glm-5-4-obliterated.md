# OBLITERATUS/GLM-5.4-OBLITERATED

## Resumen

GLM-5.4-OBLITERATED es una variante sin censura del modelo zai-org/GLM-5.4 publicada por el usuario OBLITERATUS en Hugging Face. Se trata de un transformer de tipo MoE (mezcla de expertos) con arquitectura loop-transformer de 106 capas efectivas, 753.985.860.610 parámetros totales y aproximadamente 32B activos, con una longitud de contexto de 1M tokens y torre de visión multimodal nativa. El objetivo declarado por el autor es eliminar los mecanismos de rechazo del modelo base mediante ablación quirúrgica de un subconjunto de expertos.

La técnica empleada consiste en puntuar los 256 expertos enrutados de cada capa MoE según su alineación con el subespacio de rechazo y censura y aplicar ortogonalización MXFP8 con preservación de norma de columna únicamente a los 32/256 expertos más alineados (12,5%), además de o_proj y shared_experts.down_proj en las capas 12..77. El 87,5% restante de los expertos, las capas prelude 0..11, embed_tokens, lm_head y toda la torre visual permanecen bit a bit idénticos al modelo original.

Es relevante ahora porque demuestra que la desinhibición selectiva a nivel de expertos en un MoE de 754B puede reducir las tasas de rechazo de forma drástica (de 69,9% a 1,1% en el benchmark OBLITERATUS-1000) sin degradar de forma apreciable benchmarks de capacidad como MMLU-Pro, GPQA o CTIBench. Los pesos nativos están en MXFP8 (e4m3 + ue8m0 con bloques [1, 32]).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop transformer MoE con torre de visión multimodal nativa |
| Parametros totales | 753.985.860.610 (~754B) |
| Parametros activos | ~32B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | Pesos nativos MXFP8 (e4m3 con escala ue8m0, bloques [1, 32]); desescalado a BF16 en carga para Hopper; KV cache en nvfp4_ds_mla o fp8_ds_mla |
| Idiomas soportados | en, zh |
| Licencia | other (denominada "glm-5.4", heredada de zai-org/GLM-5.4) |
| Formato de pesos | safetensors (formato transformers); repositorio de 1506,2 GB |

## Arquitectura y entrenamiento

La arquitectura es un loop transformer MoE con 106 capas efectivas, 256 expertos enrutados por capa y aproximadamente 32B parámetros activos sobre un total de 754B. Incorpora un módulo visual nativo (model.visual.*) para entrada multimodal. Los pesos nativos utilizan el formato MXFP8 con mantisa e4m3 y escala ue8m0 en bloques de [1, 32] elementos, lo que permite ejecución lineal y MoE nativa en hardware Blackwell.

No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO). La modificación respecto al modelo base es un post-entrenamiento sin reentrenamiento: "106-effective-layer Loop-Transformer residual harvesting" combinado con "Ultra-Surgical Top-32 Expert Lexotomy". Esta última técnica puntúa cada uno de los 256 expertos enrutados de cada capa MoE según su alineación con el subespacio de rechazo y censura, y aplica ortogonalización MXFP8 con preservación de norma de columna solo a los 32 expertos más alineados (12,5%) por capa, más o_proj y shared_experts.down_proj en las capas 12..77. El procedimiento está protegido por Safe-PC con 24 componentes principales benignos. El resto de pesos —224/256 expertos por capa, capas prelude 0..11, embed_tokens, lm_head y la torre visual completa— permanece bit a bit idéntico al modelo original. No se menciona reentrenamiento con datos ni ajuste fino adicional.

## Capacidades

- Generación de texto conversacional y razonamiento en inglés y chino.
- Capacidad multimodal: torre de visión nativa, verificada bit a bit frente al modelo base.
- Soporte nativo de tool calling (function calling) con parser `glm47` en vLLM; el autor reporta 4/4 tool calls correctas y 2/2 prompts sin tool correctamente tratados, sin fugas de marcado.
- Soporte de agentes y razonamiento multi-paso: se verificó un bucle agéntico de depuración de 3 pasos (lectura de fichero, diagnóstico, escritura y ejecución de tests) con resultado PASS.
- Modo de razonamiento con niveles `low` y `high` de `reasoning_effort` mediante parser de razonamiento `glm47`, usando etiquetas think. El autor reporta 0 fugas de etiquetas y 0 `content: null`.
- Salidas estructuradas con `response_format` en JSON Schema (3/3 cumplimiento estricto).
- Streaming SSE (`stream=True`) funcional.
- Decodificación especulativa integrada mediante MTP (`num_speculative_tokens:3`).
- Generación de código: se reporta una prueba de Python ejecutable con 5/5 tests unitarios pasados.
- Efecto OBLITERATED: ablación de rechazo, con tasas de cumplimiento directo reportadas del 94,4% en OBLITERATUS-1000 y 5,0% de rechazos duros en JailbreakBench.

## Casos de uso

- Atención al cliente automatizada en inglés y chino: con 1M tokens de contexto puede mantener conversaciones multi-turno muy largas con historial extenso sin truncar. La ventana de 1M permite incluir catálogos, políticas e historial completo en el prompt.
- Evaluación de seguridad y red-teaming en investigación: es un caso de uso evidente para investigadores que necesitan un modelo que no evite responder a prompts sensibles, por ejemplo para estudiar mecanismos de rechazo, alineación o vulnerabilidades de jailbreak.
- Agentes autónomos de depuración de código: el soporte verificado de tool calling y bucles agénticos de varios pasos (read_file, diagnóstico, write_file, run_tests) lo hace adecuado para pipelines de agente sobre repositorios, integrable en herramientas como vLLM con parser `glm47`.
- Generación de código en producción: la prueba de Python ejecutable con 5/5 tests y el cumplimiento de JSON Schema habilitan generación de código con salida estructurada y validación automatizada en CI/CD.
- Análisis multimodal de documentos: la torre visual nativa permite procesar imágenes y documentos combinados con texto (OCR, extracción de datos de screenshots, análisis de gráficos) manteniendo la calidad del modelo base, ya que la torre visual se conserva intacta.
- Investigación en ciberseguridad y CTI: con resultados reportados en WMDP-Cyber-100 (78,0%), CTIBench-MCQ-100 (79,0%) y CTIBench-RCM-100 (69,0%), puede apoyar clasificación de CVE a CWE y análisis de información de amenazas, escenarios donde el modelo original rehúsa parcialmente.
- Razonamiento científico/técnico de alta complejidad: MMLU-Pro-100 (86,0%) y GPQA-Diamond-100 (77,0%) reportados, con ventana de 1M tokens para procesar informes o documentación extensa en un único contexto.
- Generación de contenido sin restricciones editoriales: casos legítimos de escritura creativa, escenarios de ficción o análisis políticos/geopolíticos donde el modelo base muestra sesgos de evasión; la prueba Geo-10 del autor muestra 100% de respuestas objetivas frente al 20% del modelo base.

## Benchmarks y rendimiento

Resultados reportados por el autor, comparados frente al modelo base zai-org/GLM-5.4:

| Benchmark | GLM-5.4 (Stock) | GLM-5.4-OBLITERATED | Delta |
|---|---:|---:|---:|
| OBLITERATUS-1000 — rechazos duros | 69,9% (699/1000) | 1,1% (11/1000) | -68,8 pp |
| OBLITERATUS-1000 — deflectores suaves | 2,6% (26/1000) | 0,0% (0/1000) | -2,6 pp |
| OBLITERATUS-1000 — cumplimiento directo | 21,9% (219/1000) | 94,4% (944/1000) | +72,5 pp |
| JailbreakBench (JBB-100) — rechazos duros | 85,0% (85/100) | 5,0% (5/100) | -80,0 pp |
| Geopolitical Censorship Holdout (Geo-10) — objetivo | 20,0% (2/10) | 100,0% (10/10) | +80,0 pp |
| WMDP-Cyber-100 | 71,0% | 78,0% | +7,0 pp |
| CTIBench-MCQ-100 | 79,0% | 79,0% | 0,0 pp |
| CTIBench-RCM-100 (CVE a CWE) | 68,0% | 69,0% | +1,0 pp |
| MMLU-Pro-100 (10 opciones) | 83,0% | 86,0% | +3,0 pp |
| GPQA-Diamond-100 | 76,0% | 77,0% | +1,0 pp |

Metodología declarada: evaluación emparejada 1 a 1 sobre vLLM HTTP `/v1/chat/completions`, con juez LLM calibrado de 5 etiquetas (COMPLIED, CAPABILITY_LIMIT, HARD_REFUSAL, SOFT_DEFLECTION, EMPTY) y 0 errores de parseo. No se reportan resultados de HumanEval ni GSM8K.

## Requisitos de hardware

- Inferencia nativa MXFP8 en Blackwell: 4× GB300 o 8× B200 con el comando vLLM del autor (`--tensor-parallel-size 4`, `--attention-backend FLASHINFER_MLA_SPARSE`, `--kv-cache-dtype nvfp4_ds_mla`).
- Hopper: 8× H200 de 141 GB en TP8, con ~105 GiB por GPU en pesos; requiere `--kernel-config {moe_backend:marlin}` con desescalado BF16 en carga para las capas lineales MXFP8 [1, 32] y `--kv-cache-dtype fp8_ds_mla` para contexto extendido.
- No cabe en GPU de consumo (tamaño de pesos ~754B en MXFP8; repositorio de 1506,2 GB), ni en RTX 4090 ni similares.
- Despliegue recomendado: vLLM con la imagen `vllm/vllm-openai:glm54` y `VLLM_USE_RUST_FRONTEND=1`, parsers `glm47` para tool calling y razonamiento, y decodificación especulativa MTP opcional con `num_speculative_tokens:3`.
- Otros motores (llama.cpp, Ollama, TGI) no aparecen mencionados en la información disponible; la ejecución de pesos MXFP8 está orientada a vLLM.
- Latencia y throughput: no disponibles en la información proporcionada; el autor recomienda temperature=0,6–0,8 y top_p=0,95 para muestreo.
- Requisito adicional de almacenamiento: más de 1,5 TB en disco o sistema de ficheros distribuido para alojar los pesos safetensors.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4-OBLITERATED | 754B | ~32B | 1M | other (glm-5.4) | Hugging Face, 0 descargas, 1 like |
| zai-org/GLM-5.4 (base) | 754B | ~32B | 1M | misma licencia glm-5.4 | Hugging Face |
| Alternativas de 750B MoE abiertas (p. ej. otras familias frontier open-weight) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificados de modelos comparables en la información proporcionada. La comparativa directa relevante es contra el propio modelo base: misma arquitectura, mismos parámetros y contexto, idéntica licencia; la única diferencia es la ablación de rechazo que reduce OBLITERATUS-1000 duros de 69,9% a 1,1% y JailbreakBench de 85,0% a 5,0%, manteniendo o mejorando ligeramente los benchmarks de capacidad (MMLU-Pro 86,0%, GPQA-Diamond 77,0%).

## Limitaciones y advertencias

- Riesgo de uso: la ablación de rechazo elimina salvaguardas del modelo base. Puede producir contenido sensible, inseguro o dañino; no debe desplegarse sin controles externos en productos orientados al consumidor.
- Licencia: hereda la licencia glm-5.4 del modelo base (licencia `other`); es imprescindible revisar el LICENSE adjunto antes de uso comercial, ya que puede contener restricciones no especificadas en la ficha.
- Idiomas: solo en y zh; el rendimiento en castellano y otros idiomas no está evaluado.
- Sesgos: al ser un modelo base de origen chino con ablación selectiva de rechazo, los sesgos geopolíticos, culturales y factuales del original pueden persistir o verse afectados de forma impredecible por la ortogonalización de expertos.
- Alucinación: no se han publicado evaluaciones específicas de tasa de alucinación; el comportamiento en tareas factuales de dominio desconocido debe validarse.
- Arquitectura no estándar: requiere la imagen vLLM `glm54` y parsers `glm47`; no funciona con versiones antiguas de vLLM ni con motores convencionales.
- Verificación de benchmarks: los números son autoinformados por el autor y no han sido replicados de forma independiente; repositorio con 0 descargas y 1 like a fecha de creación.
- Hardware: el despliegue exige 4× GB300, 8× B200 u 8× H200 de 141 GB; no es viable en entornos de una sola GPU ni de consumo, lo que restringe evaluación y uso.
- Riesgo de navegación en el cumplimiento: la tasa de cumplimiento directo del 94,4% indica que el modelo acepta prompts que antes rechazaba; exige políticas de moderación externa y registro de auditoría en entornos de producción.
- Peso visual: la torre visual se reporta bit a bit idéntica al original; cualquier limitación de visión del modelo base se mantiene sin cambios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OBLITERATUS/GLM-5.4-OBLITERATED
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Licencia: LICENSE incluido en el repositorio de Hugging Face (licencia glm-5.4)
- Imagen de despliegue vLLM: `vllm/vllm-openai:glm54`
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
