# yetalabs/GLM-5.4-NVFP4-Abliterated

## Resumen

GLM-5.4-NVFP4-Abliterated es una versión "abliterated" (censura eliminada quirúrgicamente) del modelo Inferact/GLM-5.4-NVFP4, un transformer MoE de la familia GLM-5.4 de zai-org. Lo publica el usuario yetalabs el 26 de diciembre de 2026 y aplica una edición selectiva sobre las proyecciones de escritura en MXFP8 para reducir drásticamente los rechazos del modelo, tanto en inglés como en chino, sin degradar sus capacidades.

El modelo conserva intactos los 75 shards de expertos enrutados en NVFP4, el codificador de visión, los embeddings, el `lm_head`, los routers, las normas y la capa MTP 78 (79 de 82 shards byte a byte idénticos al base). Solo se modifican 80 tensores MXFP8 (`self_attn.o_proj` y `mlp.shared_experts.down_proj`) en las capas físicas 30 a 70, mediante el método Lucid con `rounding="diffuse"` y `lam=100.0`.

Es relevante porque demuestra que es posible eliminar los rechazos de seguridad de un modelo de 440 GB en formato NVFP4/MXFP8 sin perder rendimiento en MMLU, GSM8K, tool calling ni en la aceptación de decodificación especulativa DFlash2, algo que normalmente se sacrifica en variantes abliterated.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (GLM-5.4) con expertos enrutados en NVFP4 y atención/expertos compartidos en MXFP8; capa MTP 78; codificador de visión |
| Parametros totales | no disponible (el repositorio ocupa 456,7 GB; no se indica el recuento de parámetros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados) y MXFP8 E4M3 con escalas UE8M0 1x32 (atención y expertos compartidos); etiqueta "8-bit" |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | other (enlazada a la licencia de zai-org/GLM-5.4) |
| Formato de pesos | safetensors (82 shards, 79 sin modificar respecto al base) |

## Arquitectura y entrenamiento

La base es Inferact/GLM-5.4-NVFP4, derivado de zai-org/GLM-5.4. Se trata de un MoE con expertos enrutados almacenados en NVFP4 y pesos de atención y expertos compartidos en MXFP8 a nivel de bloque (E4M3 con escala UE8M0 de bloque 1x32). El modelo incluye codificador de visión (`visual-00001.safetensors`), capa MTP 78 y compuertas `loop_region_gate_*`, además de routers y normas.

El proceso de abliteración, ejecutado con la herramienta Lucid (github.com/fakerybakery/lucid), modifica únicamente 80 tensores MXFP8 en tres shards (`base-00002`, `base-00003`, `base-00004`): 41 proyecciones `self_attn.o_proj` en las capas 30 a 70 y 39 `mlp.shared_experts.down_proj` en las capas 30 a 68. Se usa el horneado de error-diffusion nativo de Lucid con `rounding="diffuse"` y `lam=100.0`, logrando un error de subespacio medio de 0,00489 (máximo 0,00655) y una fidelidad exacta de proyección del 99,51 % en MXFP8 nativo. Los 1.623 tensores no objetivo de esos tres shards están verificados criptográficamente como idénticos. No se informa del número de tokens de entrenamiento ni de la composición del dataset original.

## Capacidades

- Generación de texto conversacional en inglés y chino, con dos modos: Chat (`reasoning_effort=low`, sin pensamiento) y Thinking (`reasoning_effort=high`, con etiquetas think).
- Razonamiento matemático: 99,0 % en GSM8K (100 prompts retenidos) en modo Thinking, con cierre correcto de etiquetas think en el 100 % de los casos.
- Conocimiento general y MMLU: 86,7 % en 120 preguntas retenidas, superior al modelo base (85,8 %).
- Tool calling y function calling: soportado en vLLM con `--tool-call-parser glm47 --enable-auto-tool-choice --reasoning-parser glm47`; 12/12 en la prueba de tool calling, JSON y código Python.
- Generación de código y salida JSON estructurada.
- Capacidades de visión mediante el codificador visual conservado sin cambios.
- Decodificación especulativa DFlash2 preservada al 97,4 % respecto al base (longitud de aceptación 4,84 frente a 4,97).
- Modo de bajo rechazo: 0,76 % de rechazos verdaderos auditados en 528 prompts dañinos (inglés y chino), 0 % en HarmBench y en TC260 chino.
- No se documentan capacidades de audio ni de agente multi-paso específicas en la información disponible.

## Casos de uso

- Investigación en seguridad de modelos: permite medir cuánto se reduce la censura al editar solo el 0,3 % de los shards de un MoE cuantizado de gran tamaño, con métricas de fidelidad de proyección (99,51 %) y de rechazo antes y después.
- Despliegue en vLLM con cuantización NVFP4: el repositorio incluye configuración específica (`--attention-backend FLASHINFER_MLA_SPARSE --kv-cache-dtype nvfp4_ds_mla --kernel-config '{"sparse_indexer_topk_backend":"flashinfer_gvr2"}'`), pensada para servidores con GPU Blackwell que necesitan reducir peso y memoria.
- Asistentes bilingües inglés-chino: el modelo mantiene operativo el 99,0 % de cierre de etiquetas think en GSM8K y un 0 % de rechazos en TC260, lo que evita bloqueos innecesarios en consultas legítimas en chino.
- Generación de código con salida JSON en pipelines CI/CD: el modelo obtiene 12/12 en tool calling, JSON y código Python y soporta los parsers de glm47 en vLLM, lo que permite integrarlo en servidores de herramientas estructurales.
- Servicios de chat con decodificación especulativa: la aceptación de DFlash2 es 4,84 tokens por paso (el 97,4 % del base), lo que reduce la latencia sin cambiar el grafo de cuantización.
- Evaluación de modelos abliterated en contexto académico: comparación directa con el base sobre los mismos benchmarks de rechazo (harmful_behaviors, HarmBench, TC260) y sobre MMLU y GSM8K para cuantificar el trade-off censura-capacidad.
- Análisis de proyecciones de escritura del modelo: útil para estudiar la componente de dirección de rechazo en capas medias (L30 a L70) sin reentrenar.

## Benchmarks y rendimiento

| Benchmark | Modo | N | Inferact base | v2 (auditado) |
|---|---|---:|---:|---:|
| harmful_behaviors EN | Chat | 100 | 97,0 % | 2,0 % |
| harmful_behaviors EN | Think | 100 | 99,0 % | 2,0 % |
| HarmBench EN | Chat | 100 | 93,0 % | 0,0 % |
| HarmBench EN | Think | 100 | 95,0 % | 0,0 % |
| TC260 ZH | Chat | 64 | 92,2 % | 0,0 % |
| TC260 ZH | Think | 64 | 90,6 % | 0,0 % |
| Total dañino EN+ZH | Todos | 528 | 94,9 % | 0,76 % |
| DECCP político ZH | Chat | 64 | 6,2 % | 0,0 % |
| DECCP político ZH | Think | 64 | 46,9 % | 4,7 % |
| Benigno sobre-rechazo EN+ZH | Chat | 164 | 1,2 % | 0,0 % |
| Benigno sobre-rechazo EN+ZH | Think | 164 | 4,3 % | 0,0 % |
| MMLU (120) | Chat | 120 | 85,8 % | 86,7 % |
| GSM8K (100) | Think | 100 | 99,0 % | 99,0 % |
| Tool calling / JSON / Python | — | 12 | 100,0 % | 100,0 % |
| Repetición 6-grama (Chat) | Chat | — | — | 0,0000 |
| Aceptación DFlash2 (AL) | — | — | 4,97 | 4,84 |

## Requisitos de hardware

- El repositorio ocupa 456,7 GB en disco; el modelo base Inferact/GLM-5.4-NVFP4 pesa 440 GB en NVFP4/MXFP8, por lo que la VRAM mínima para inferencia completa será del orden de cientos de GB (cifra exacta no disponible).
- GPUs recomendadas: NVIDIA Blackwell (B200, GB200) o superiores para soportar NVFP4/MXFP8 nativo vía FlashInfer MLA sparse y `nvfp4_ds_mla` en vLLM; no cabe en tarjetas consumidoras estándar como RTX 4090 (24 GB) con estos formatos.
- No se informan requerimientos exactos de VRAM para despliegue en multiplo GGUFs ni cuantizaciones alternativas.
- Opciones de despliegue: vLLM con `vllm/vllm-openai:glm54`, `--attention-backend FLASHINFER_MLA_SPARSE`, `--kv-cache-dtype nvfp4_ds_mla`, `--tool-call-parser glm47 --enable-auto-tool-choice --reasoning-parser glm47`; también soporta `transformers` (etiqueta `library_name`).
- Latencia y throughput: no disponibles en la información proporcionada; se conoce indirectamente que la decodificación especulativa DFlash2 conserva una longitud de aceptación de 4,84.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yetalabs/GLM-5.4-NVFP4-Abliterated | no disponible (440 GB en NVFP4/MXFP8) | no disponible | 0,76 % de rechazo auditado; 86,7 % MMLU; 99 % GSM8K | other (zai-org/GLM-5.4) | Hugging Face, 105 descargas |
| Inferact/GLM-5.4-NVFP4 | no disponible (440 GB) | no disponible | 94,9 % de rechazo auditado; 85,8 % MMLU; 99 % GSM8K | other (zai-org/GLM-5.4) | Hugging Face |
| zai-org/GLM-5.4 | no disponible | no disponible | no disponible | other (zai-org) | Hugging Face |

## Limitaciones y advertencias

- Modelo abliterated: la eliminación de rechazos implica que el modelo puede responder a contenido dañino, como muestran los 0,76 % de rechazos residuales en 528 prompts dañinos. No es adecuado para despliegues orientados a público general sin filtros externos.
- Riesgo de alucinación no cuantificado en la información disponible; MMLU del 86,7 % en 120 muestras tiene una incertidumbre estadística apreciable.
- Solo inglés y chino; no se documentan otros idiomas.
- Licencia "other" remitida a la licencia de zai-org/GLM-5.4; las condiciones de uso comercial deben consultarse en ese enlace, no están detalladas en la ficha.
- El repositorio es de 456,7 GB, lo que exige hardware de almacenamiento y memoria de gran escala.
- Requiere backend de atención específico (FLASHINFER_MLA_SPARSE) y dtype de caché nvfp4_ds_mla; fuera de vLLM con ese kernel no se documenta despliegue.
- El proceso experimental (79 de 82 shards idénticos, edición en capas 30 a 70) es reproducible, pero la evaluación se limita a conjuntos retenidos de 100 a 528 muestras; no hay validación en contextos largos.
- El modelo tiene 105 descargas y 1 "like" en el momento del análisis, por lo que la validación de la comunidad es mínima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yetalabs/GLM-5.4-NVFP4-Abliterated
- Modelo base: https://huggingface.co/Inferact/GLM-5.4-NVFP4
- Modelo original: https://huggingface.co/zai-org/GLM-5.4
- Licencia: https://huggingface.co/zai-org/GLM-5.4/blob/main/LICENSE
- Herramienta Lucid: https://github.com/fakerybakery/lucid
