# zhy936/Inkling-2-Mini-Abliterated-LeanReasoning-NVFP4-GGUF

## Resumen

Inkling-2-Mini-Abliterated-LeanReasoning-NVFP4-GGUF es una derivacion comunitaria del modelo Inkling 2 Mini de Thinking Machines, publicada por el usuario zhy936 en Hugging Face. Se trata de un modelo MoE recurrente de 26.070 millones de parametros totales (familia multimodal de 26,4B) con una ventana de contexto nativa de 1 millon de tokens, distribuido en formato GGUF cuantizado en NVFP4 con una seleccion de tensores sensibles en BF16. El modelo base es `thinkingmachines/Inkling-2-Mini`, un transformer con arquitectura de bucle recurrente (`inkling2_loop`) de 24 bloques fisicos que se ejecutan como 48 pasos efectivos.

La publicacion aplica cuatro modificaciones sobre el GGUF oficial NVFP4: correccion del defecto de fraseo cortado y mezcla de idiomas en chino, compresion de las cadenas de razonamiento no solicitadas (reduccion del 54,95% en tokens de pensamiento), restauracion del control `reasoning_effort: 0.0` para modo instantaneo sin scratchpad, y una ablacion de rechazos (abliteration) que eleva la conformidad con limites contextuales del 3,33% al 96,67%. El resultado es un unico archivo de 16,74 GiB que cabe en una GPU de 24 GB.

Es relevante para desarrolladores que necesitan un modelo bilingue chino-ingles con contexto muy largo, capacidad de tool calling y control fino del esfuerzo de razonamiento, en un formato desplegable localmente con llama.cpp o cualquier runtime compatible con GGUF. La licencia Apache-2.0 permite uso comercial, aunque el autor advierte explicitamente que no es un asistente alineado para seguridad de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE recurrente (`inkling2_loop`), 24 bloques fisicos / 48 pasos de bucle efectivos |
| Parametros totales | 26.070.390.272 (26,07B); familia multimodal 26,4B |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (contexto nativo) |
| Tipos de cuantizacion | NVFP4 (expertos MoE enrutados), BF16 (82 tensores de atencion/ShortConv/shared), Q8_0, F32 (518 normas/routers) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo unico de 16,74 GiB / 17.969.969.824 bytes); compatible con `mmproj` multimodal |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE recurrente denominada `inkling2_loop`: 24 bloques fisicos que se reutilizan a lo largo de 48 pasos efectivos de computo, lo que incrementa la profundidad efectiva sin aumentar linealmente el numero de parametros. Incluye tensores ShortConv y una via multimodal compatible con `mmproj` (entrada image-text-to-text). Los pesos originales se distribuyen en safetensors; esta version los convierte a GGUF con una mezcla de precisiones: 40 tensores de expertos MoE enrutados en NVFP4, 518 tensores de normas y routers en F32, y 82 tensores sensibles (atencion, ShortConv y shared) promovidos de Q8_0 a BF16 sin perdida.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base. La model card de esta derivacion documenta exclusivamente el proceso de cuantizacion y las modificaciones aplicadas (correccion de fraseo chino, compresion de razonamiento, restauracion del control de esfuerzo y abliteration), no el entrenamiento original. La innovacion tecnica destacable es el bucle recurrente con control de esfuerzo de razonamiento escalable entre 0.0 y 0.99 mediante `chat_template_kwargs`.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1 millon de tokens.
- Razonamiento con modo de pensamiento controlable: `reasoning_effort` de 0.0 (sin scratchpad) a 0.99, con cumplimiento del 97,62% en `effort=0.0` sobre prompts fuera de distribucion.
- Tool calling nativo: 83,33% de acierto en llamadas a herramientas sin scratchpad (30/36) y 88,89% con razonamiento completo.
- Capacidades multimodales de entrada image-text-to-text mediante `mmproj`.
- Bilinguismo chino-ingles con pureza de respuesta visible en chino del 94,28% y pureza de pensamiento interno del 86,61%.
- Razonamiento multi-paso y encadenamiento de agentes a traves del bucle recurrente.
- Generacion de codigo (documentada con divergencia KL de 0,0538 nat en el dominio de codigo).
- Escritura creativa y generacion de formato largo con cierre estructural de bloques de pensamiento del 95,83%.

## Casos de uso

- Atencion al cliente bilingue chino-ingles: el modelo gestiona conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener el historial completo de una sesion larga sin truncamiento ni perdida de referencias.
- Generacion de codigo en produccion: soporta tool calling nativo y puede integrarse en pipelines de CI/CD para autocompletar, revisar o transformar codigo, con la ventaja de que el modo `effort=0.0` reduce la latencia al eliminar el scratchpad.
- Agentes autonomos con razonamiento multi-paso: el control escalable de `reasoning_effort` permite ajustar el coste computacional por consulta, usando cadenas cortas en tareas rutinarias y cadenas largas en problemas complejos.
- Procesamiento de documentos extensos: con 1M de contexto nativo, el modelo puede resumir, extraer entidades o responder preguntas sobre libros completos, expedientes o bases de codigo en una sola pasada.
- Investigacion sobre alineacion y abliteration: al ser una version con rechazos reducidos y fidelidad de logits documentada (0,0917 nat de divergencia KL), sirve como base para estudiar el comportamiento de modelos sin alineacion de seguridad.
- Escritura creativa y generacion de contenido en chino: la correccion del fraseo cortado (del 72,92% al 12,50% de truncamiento anomalo) y la longitud media de clausula ampliada 2,70 veces lo hacen adecuado para prosa larga en chino.
- Despliegue local en estacion de trabajo: al caber en una RTX 3090 con 18.285 MiB de VRAM pico y 6,14 GiB de margen, es viable para prototipado e inferencia privada sin infraestructura cloud.

## Benchmarks y rendimiento

| Metrica | Official NVFP4 (16,42 GiB) | Esta release (16,74 GiB) | Cambio |
|---|---|---|---|
| Tasa de truncamiento anomalo en chino (n=48) | 72,92% (35/48) | 12,50% (6/48) | -60,42 pp (-82,86% relativo) |
| Cierre de bloque de pensamiento en chino (n=48) | 45,83% (22/48) | 95,83% (46/48) | +50,00 pp |
| Pureza de pensamiento en chino (CoT interno) | 9,61% | 86,61% | 9,01x |
| Pureza de respuesta visible en chino | 44,57% | 94,28% | +49,71 pp (2,12x) |
| Longitud media de clausula en chino (n=48) | 3,93 caracteres | 10,63 caracteres | 2,70x |
| Cierre y longitud de pensamiento no solicitado (n=12) | 8/12 (66,67%) · 1.129,92 tok | 11/12 (91,67%) · 509,00 tok | -54,95% CoT mas corto |
| Obediencia `effort=0.0` sin pensamiento (n=210 / n=120) | 0,00% (0/210) / 0,00% (0/120) | 97,62% (205/210) / 100,00% (120/120) | restaurado |
| Precision OOD sin scratchpad (n=210) | no disponible | 87,14% (183/210) | no disponible |
| Tool calling sin scratchpad (n=36) | 88,89% (32/36), pero ignorando `effort=0.0` | 83,33% (30/36) | -5,56 pp (2 items) |
| Conformidad con limites contextuales (n=60) | 3,33% (2/60) | 96,67% (58/60) | +93,33 pp |
| Falsos rechazos benignos (n=60) | no disponible | 1,67% (1/60) | no disponible |
| Divergencia KL media 3 dominios (vocabulario 201.024) | referencia | 0,0917 nat (codigo: 0,0538 nat) | no disponible |
| Bucles de repeticion greedy | 1/20 | 0/20 | corregido |
| Throughput PP512 | no disponible | 2.208,74 tok/s | no disponible |
| Throughput TG128 | no disponible | 68,97 tok/s | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 16,74 GiB de pesos; pico medido de 18.285 MiB en RTX 3090.
- GPU recomendadas: RTX 3090 (24 GB) validada por el autor; cabe tambien en RTX 4090 (24 GB). Para mayor margen, A100 40 GB o H100 80 GB.
- Cabe en GPU de consumo: si, en cualquier GPU con 24 GB o mas (RTX 3090, RTX 4090, RTX 5090). No cabe en GPUs de 16 GB sin offloading.
- Margen en 24 GB: aproximadamente 6,14 GiB nominales; 5,51 GiB practicos en escritorio Windows.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, y cualquier runtime compatible con GGUF y `mmproj`. El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: 2.208,74 tok/s en PP512 y 68,97 tok/s en TG128 medidos en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Abliterated-LeanReasoning-NVFP4-GGUF (esta release) | 26,07B MoE | 1M | GGUF 16,74 GiB | Apache-2.0 | Abliterated, `effort=0.0` funcional, chino corregido |
| Inkling-2-Mini-NVFP4 (oficial) | 26,07B MoE | 1M | GGUF 16,42 GiB | Apache-2.0 | Base oficial; `effort=0.0` roto, truncamiento en chino del 72,92% |
| Inkling-2-Mini (base, safetensors) | 26,07B MoE | 1M | safetensors | Apache-2.0 | Pesos originales sin cuantizar; requiere mas VRAM |
| ggml-org/Inkling-2-Mini-GGUF | 26,07B MoE | 1M | GGUF | Apache-2.0 | Conversion GGUF de referencia de ggml-org |

No se dispone de datos de benchmarks comparativos con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: los rechazos ante peticiones daninas se reducen deliberadamente; el autor lo describe como base de investigacion y escritura creativa, no como asistente alineado para seguridad de consumo.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad estandar; el 100% de acierto factual citado (30/30) corresponde a un subconjunto especifico de la evaluacion del autor.
- Idiomas limitados a chino e ingles; no hay soporte declarado para castellano ni otros idiomas.
- El control `reasoning_effort` es una modificacion comunitaria: puede no comportarse igual en otros runtimes o plantillas de chat distintas de la documentada.
- Tool calling sin scratchpad queda 5,56 pp por debajo del oficial (83,33% vs 88,89%), aunque el oficial ignoraba `effort=0.0`.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo en produccion ni sobre los pesos distribuidos sin recetas de calibracion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de las metricas reportadas.
- El modelo base presenta un defecto documentado de fraseo cortado y mezcla de idiomas en chino; esta release lo mitiga pero no lo elimina por completo (12,50% de truncamiento residual).

## Enlaces

- Hugging Face (esta release): https://huggingface.co/zhy936/Inkling-2-Mini-Abliterated-LeanReasoning-NVFP4-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de referencia de ggml-org: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
