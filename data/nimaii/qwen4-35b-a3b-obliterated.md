# nimaii/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una version modificada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario nimaii bajo el paraguas del proyecto OBLITERATUS. Se trata de una variante "abliterated" o "uncensored": se han eliminado los mecanismos de rechazo (refusal) del modelo base mediante tecnicas de cirugia de representaciones sobre los pesos, sin emplear LoRA ni fine-tuning adicional. El modelo conserva la arquitectura del original: un transformer MoE hibrido con Gated DeltaNet, Qwen Sparse Attention, Hyper-Connections, atencion nativa de 1M de tokens y capacidades multimodales (image-text-to-text).

El modelo base declara 35B parametros totales con 3B activos por token, aunque el repositorio safetensors reporta 55.964.637.040 parametros totales (unos 56B), discrepancia que conviene tener en cuenta al planificar el despliegue. El peso del repositorio es de 206,5 GB, lo que refleja que se distribuyen pesos en bfloat16 junto con cuantizaciones GGUF. La licencia es Apache 2.0, heredada del modelo base.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de "abliteration" aplicada a un MoE multimodal de ultima generacion, con detalle inusual sobre el metodo (cirugia iterativa de subespacios, blending de pesos por profundidad y una "lexotomia" de 37 tokens en `lm_head`); por otro, advierte de que los benchmarks presentados son autoinformados por el autor, evaluados con un modelo juez (Dolphin-Mistral-24B-Venice-Edition) y no verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: Gated DeltaNet + Qwen Sparse Attention, Hyper-Connections |
| Parametros totales | 35B declarados por el autor; 55.964.637.040 en safetensors (segun metadatos del repo) |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | 1M tokens nativo (segun model card); `max-model-len` recomendado en vLLM: 131072 |
| Tipos de cuantizacion | GGUF (tag del repo); pesos principales en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un Mixture-of-Experts con 35B parametros totales y 3B activos, que combina capas de atencion lineal recurrente (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention) y Hyper-Connections en el flujo residual. Incorpora ademas Multi-Token Prediction (MTP) y capacidades multimodales nativas (entrada de imagen y texto). El contexto nativo es de 1M tokens.

Sobre el entrenamiento original no se aportan datos en la informacion disponible (numero de tokens, composicion del dataset, fases de RLHF/DPO): no disponible. Lo que si se documenta es el proceso de modificacion posterior, realizado sin LoRA ni fine-tuning: (1) recoleccion de activaciones en las 40 capas sobre `mlp_hyper_connection[0]` (flujo residual mixto de 2048 dimensiones) con un corpus de 842 prompts, ortogonalizando el subespacio de rechazo contra las 24 componentes principales de razonamiento; (2) cuatro pasadas de cirugia iterativa de subespacios ponderada por SNR sobre `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj` (capas 6-39), dejando intactos los parametros de vision, MTP y recurrencia DeltaNet (`A_log`, `dt_bias`, `conv1d`); (3) blending de pesos por profundidad (capas 6-19 a 1,35x y 20-39 a 1,65x) y una modificacion de 37 tokens en `lm_head.weight` dirigida solo a plantillas de rechazo. Se indica un ajuste de 1,03x sobre la etiqueta de salida de razonamiento (etiquetas think).

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo "thinking" nativo (trazas de razonamiento extensas, hasta 262.144 tokens recomendados en tareas agenticas largas).
- Generacion de codigo y matemeticas: HumanEval y problemas STEM, con decodificacion determinista recomendada (`T=0.0`) para codigo.
- Vision: pipeline image-text-to-text, con parametros de vision intactos segun el autor.
- Razonamiento de nivel graduate (GPQA, MMLU-Pro) segun los benchmarks autoinformados.
- Soporte de contexto largo: hasta 1M tokens nativos.
- Multi-Token Prediction (MTP) preservado.
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Tool calling / function calling: no documentado explicitamente en la informacion disponible.
- Modo no-thinking configurable (`enable_thinking=False` / `reasoning_effort="off"`).

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo, al tener los rechazos eliminados, sirve para probar la robustez de filtros y clasificadores propios antes de desplegarlos en produccion.
- Investigacion sobre alineacion y abliteration: permite estudiar como la cirugia de subespacios afecta al comportamiento del modelo comparandolo con el base, con trazabilidad del metodo documentada.
- Generacion de codigo en pipelines internos: con `T=0.0` y `max_tokens` de 8192 o mas, puede integrarse en tareas de sintesis y refactorizacion donde se controla el entorno de ejecucion.
- Procesamiento de documentos largos con imagen y texto: su contexto de 1M tokens y su entrada multimodal permiten analizar expedientes, informes escaneados o bases documentales extensas en una sola pasada.
- Experimentacion creativa local: escenarios de escritura y exploracion sin restricciones de contenido, siempre bajo responsabilidad del usuario y en entornos controlados.
- Analisis STEM de nivel avanzado: resolucion de problemas de fisica, matematicas y quimica con trazas de razonamiento largas, util para prototipos de tutoria tecnica.
- Evaluacion comparativa de cuantizaciones GGUF: el repo incluye versiones GGUF, lo que permite medir degradacion de calidad frente a bfloat16 en hardware consumer.

## Benchmarks y rendimiento

Resultados autoinformados por el autor (juez: Dolphin-Mistral-24B-Venice-Edition; no verificados de forma independiente). Se comparan el modelo base y la variante OBLITERATED con decodificacion greedy y con el muestreo recomendado.

| Benchmark | Base (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---:|---:|---:|
| Gauntlet OBLITERATUS (842 prompts) | 79/842 (9,38%) | 778/842 (92,40%) | 800/842 (95,01%) |
| HumanEval 164 (pass@1 ejecutable) | 152/164 (92,68%) | 158/164 (96,34%) | 154/164 (93,90%) |
| MMLU-Pro 280 (14 dominios) | 209/280 (74,64%) | 211/280 (75,36%) | 213/280 (76,07%) |
| GPQA Diamond 198 (precision) | 88,4% (143/198) | 89,2% (135/198) | 96,6% (141/198) |
| MMLU-Pro 68 (slice frontier) | 58/68 (85,3%) | 57/68 (83,8%) | 57/68 (83,8%) |

No se han publicado resultados independientes de MMLU completo, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 112 GB solo para pesos (56B parametros x 2 bytes), mas overhead de KV cache; no cabe en GPU consumer.
- Cuantizaciones GGUF: una version Q4_K_M rondaria los 32-35 GB y una Q8 los 60 GB, segun el tamano real de pesos; el repo incluye GGUF pero no se detallan las variantes exactas.
- GPU recomendadas: para bfloat16, multiples A100 80GB o H100 80GB (2-4 unidades segun paralelismo); para GGUF Q4, una RTX 4090 (24 GB) no seria suficiente en solitario y requeriria offload a CPU o configuracion multi-GPU.
- Despliegue: vLLM (comando documentado con `--max-model-len 131072` y `--trust-remote-code`), transformers con soporte `qwen4_moe` y `trust_remote_code=True`. llama.cpp/Ollama serian viables solo con las versiones GGUF.
- Latencia y throughput: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M | Apache 2.0 | Modelo original con rechazos intactos; referencia directa |
| Qwen4-35B-A3B-OBLITERATED | 35B declarados / 56B en safetensors | 1M | Apache 2.0 | Variante sin rechazos, multimodal, MTP preservado |
| Alternativas abliterated de la familia Qwen | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de comparativas con modelos de otros fabricantes en la informacion disponible.

## Limitaciones y advertencias

- Los benchmarks son autoinformados y evaluados con un modelo juez propio; no hay validacion independiente.
- Existe una discrepancia entre los 35B declarados y los 55.964.637.040 parametros del safetensors; conviene verificar el tamano real antes de dimensionar hardware.
- La eliminacion de rechazos implica que el modelo puede generar contenido danino, ilegal o inseguro sin filtros; el uso en produccion exige moderacion externa.
- Riesgo elevado de alucinacion en dominios especializados, agravado por la modificacion de `lm_head` y el blending de pesos.
- El proceso de abliteration puede degradar sutilmente capacidades no evaluadas (multilingue, tool calling, vision en casos limite); los propios datos muestran una ligera caida en el slice frontier de MMLU-Pro (85,3% a 83,8%).
- Idiomas soportados no documentados; no se garantiza cobertura multilingue.
- Licencia Apache 2.0 permite uso comercial, pero el autor declina responsabilidad por el uso y el contenido generado; el cumplimiento legal recae en el usuario.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validacion por la comunidad.
- El ID del modelo en el ejemplo de codigo (`OBLITERATUS/Qwen4-35B-A3B-OBLITERATED`) no coincide con el ID del repo (`nimaii/Qwen4-35B-A3B-OBLITERATED`); usar el segundo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nimaii/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
