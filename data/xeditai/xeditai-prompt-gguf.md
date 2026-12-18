# xeditai/xeditai-prompt-GGUF

## Resumen

`xeditai-prompt` es un modelo de lenguaje open-weight de 27B de parámetros publicado por xeditai, derivado del checkpoint ternario `prism-ml/Ternary-Bonsai-2.5-27B-GGUF` (a su vez basado en la familia Qwen3.8-27B). Su propósito no es la generación de texto generalista, sino actuar como "System 1" delante de un agente de programación ("System 2"): recibe un prompt corto del usuario, consulta herramientas de evidencia aprobadas mediante MCP (workflow_spec, trade_booking_rules, architecture_guidance, prompt_guidance) y emite un *implementation brief* revisado antes de que el agente empiece a editar código.

La propuesta diferencial es triple: privacidad (bloquea la reproducción literal de localizadores, revisiones o pasajes de código fuente privado en el brief), cumplimiento (verifica cláusulas operativas obligatorias como cantidades de relleno parcial, recuperación de replay o fronteras de acknowledgement de Kafka) y trabajo en equipo (enrutado de evidencia con llamadas a herramientas acotadas y peticiones de aclaración cuando falta una decisión bloqueante, en lugar de adivinar).

Técnicamente es un ajuste fino LoRA (r=8, alpha=16) sobre las cuatro proyecciones de atención del bloque 63, fusionado en F32 sobre los 847 tensores ternarios PTQ1_0 del modelo base y distribuido como un único GGUF autónomo (`xeditai-prompt-r7.gguf`) sin adaptadores externos. Se publica con licencia Apache 2.0 y está orientado a inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen35 (transformer denso, 27B), derivada de Qwen/Qwen3.8-27B vía Ternary-Bonsai-2.5-27B |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PTQ1_0 ternario (847 tensores ternarios preservados byte a byte) + 4 tensores de atención fusionados en F32 (851 tensores totales) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero único `xeditai-prompt-r7.gguf`, sin LoRA externo) |
| Metodo de ajuste | LoRA r=8, alpha=16 sobre `blk.63.attn_{q,k,v,output}.weight` |
| Tamano del repo | 6,4 GB |
| Modelo base | prism-ml/Ternary-Bonsai-2.5-27B-GGUF |

## Arquitectura y entrenamiento

El modelo parte de `Ternary-Bonsai-2.5-27B-PTQ1_0.gguf`, un checkpoint ternario de la familia Qwen3.8-27B. Sobre ese base se aplica un LoRA de rango 8 y alpha 16 únicamente en las cuatro proyecciones de atención de la capa 63 (`attn_q`, `attn_k`, `attn_v`, `attn_output`). El entrenamiento supervisado consistió en una pasada de 112 acciones nativas de asistente durante 1 época, con una duración de 2.306,65 s y un pico de VRAM de 9.457 MiB / 8.583 MiB sobre dos RTX 3060 de 12 GB con embeddings en CPU y checkpointing de las últimas 4 capas. La pérdida de evaluación de desarrollo bajó de 0,371058 a 0,355628 en 10 acciones (6 de ellas con disminución).

La innovación técnica más relevante es la fusión Hadamard-alineada del adaptador. El checkpoint base aplica `prism.hadamard` (Walsh-Hadamard normalizado de Sylvester, block_size 1024, sobre la última dimensión, con sign_mode explícito) a los cuatro pesos de atención del bloque 63. Como `llama.cpp-prism` aplica los adaptadores LoRA externos sobre activaciones sin rotar (`cur`) mientras multiplica los pesos base por activaciones rotadas (`cur_mm`), el script `build.py` transforma cada tensor `lora_a` con el vector de signos explícito y la matriz Walsh-Hadamard normalizada de 1024×1024 antes de fusionarlo en F32. El resultado es matemáticamente equivalente a `PTQ1_0 + LoRA` pero ejecutable como un GGUF autónomo con `adapters: []`.

## Capacidades

- Generación de texto en inglés orientada a briefs de implementación técnica.
- Enrutado de evidencia mediante tool calling sobre servidores MCP: `workflow_spec`, `trade_booking_rules`, `architecture_guidance`, `prompt_guidance`.
- Emisión estructurada de `submit_implementation_brief` como acción terminal del bucle System 1.
- Petición de aclaración (`ask_user_to_clarify`) cuando detecta decisiones bloqueantes sin resolver, en lugar de inventar supuestos.
- Omisión de llamadas a herramientas en peticiones autocontenidas (por ejemplo, renombrado simple de etiquetas).
- Guardas deterministas de privacidad (`copied_sources`): bloquea la reproducción literal de `span`, `locator`, `revision` o `id` de fuentes privadas y retira las fuentes copiadas en una pasada de reparación.
- Guardas de cumplimiento (`brief_coverage`): exige cláusulas operativas obligatorias (relleno parcial, recuperación de replay, fronteras de acknowledgement de Kafka) y devuelve `unavailable` si fallan dos comprobaciones.
- Soporte de agentes multi-paso dentro del bucle System 1 (consulta → verificación → brief).
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- **Revisión previa a la edición de código en pipelines agénticos**: el modelo se coloca delante de un agente de programación (System 2) y produce un brief verificado antes de que se toque ningún fichero, reduciendo ediciones erróneas sobre workflows de dominio.
- **Cumplimiento normativo en flujos financieros o de trading**: las cláusulas obligatorias (cantidades de relleno parcial, recuperación de replay, fronteras de acknowledgement de Kafka) se verifican de forma determinista mediante `brief_coverage`, lo que permite integrar el modelo en revisiones de cambio con requisitos regulatorios.
- **Protección de código fuente privado en asistentes de programación**: la guarda `copied_sources` impide que fragmentos, revisiones o localizadores de repositorios privados acaben citados en briefs compartidos con terceros o en registros de conversación.
- **Orquestación de agentes con MCP**: el modelo actúa como router de evidencia consultando proveedores MCP aprobados (`workflow_spec`, `trade_booking_rules`, `architecture_guidance`, `prompt_guidance`) antes de emitir el brief, lo que encaja en arquitecturas de agentes que ya exponen herramientas vía MCP.
- **Atención a desarrolladores internos con prompts cortos**: ante peticiones breves que modifican workflows de dominio, el modelo dispara búsquedas acotadas y pide aclaraciones cuando falta información, evitando suposiciones silenciosas.
- **Integración en herramientas de revisión de cambios (plugins de IDE o CI)**: los repositorios `raycollabs/xeditai-prompt` y `raycollabs/xeditai-prompt-reader` proporcionan el plugin MCP y el lector de ontología; el modelo puede invocarse como paso previo a la apertura de un pull request.
- **Evaluación de regresiones de workflow**: la model card reporta 3/3 workflows listos y 52/52 tests de plugin superados, lo que sugiere su uso como componente verificable en suites de regresión de flujos agénticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas internas de ajuste y evaluación de workflows:

| Metrica | Valor |
|---|---|
| Perdida de evaluacion de desarrollo (media) | 0,371058 → 0,355628 en 10 acciones (6 con mejora) |
| Workflows listos | 3/3 |
| Tests de plugin superados | 52/52 |
| Acciones nativas de entrenamiento | 112 (1 epoca, 2.306,65 s) |
| Pico de VRAM en entrenamiento | 9.457 MiB / 8.583 MiB (2× RTX 3060 12 GB) |

## Requisitos de hardware

- **VRAM estimada para inferencia**: el repo ocupa 6,4 GB en disco en formato GGUF ternario PTQ1_0 con 4 tensores F32; la huella en VRAM es coherente con ese tamaño más la caché KV, aunque no se publica una cifra exacta de VRAM en inferencia.
- **GPU recomendadas**: el entrenamiento se realizó con dos RTX 3060 de 12 GB, lo que indica que el modelo cabe en GPUs de consumo de gama media-alta. Para producción con contexto largo se recomienda A100, H100 o RTX 4090, aunque no hay datos publicados de throughput en esas tarjetas.
- **Cabe en consumer GPU**: sí, según la evidencia de entrenamiento en 2× RTX 3060 12 GB; el GGUF de 6,4 GB sugiere que una única GPU de 12 GB o superior debería poder cargarlo.
- **Opciones de despliegue**: `llama.cpp-prism` (runtime de referencia, con soporte para `prism.hadamard` y `--lora`), `llama.cpp` estándar para el GGUF fusionado, y servidores compatibles con endpoints (la model card indica `endpoints_compatible`). No se documenta soporte explícito de vLLM, TGI u Ollama.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks públicos ni de comparativas oficiales en la información proporcionada. Como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| xeditai-prompt (este) | ~26,9B | no disponible | Apache 2.0 | GGUF ternario PTQ1_0 + F32 | System 1 para briefs con guardas de privacidad y cumplimiento |
| prism-ml/Ternary-Bonsai-2.5-27B-GGUF | ~27B | no disponible | no disponible | GGUF ternario PTQ1_0 | Modelo base sin el ajuste LoRA ni las guardas MCP |
| Qwen/Qwen3.8-27B | ~27B | no disponible | no disponible | safetensors/GGUF | Modelo original de la familia sobre el que se deriva el base |

La comparación cuantitativa de rendimiento entre estos tres modelos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- **Idioma**: la model card declara únicamente inglés (`en`); no hay evidencia de calidad en castellano ni en otros idiomas.
- **Dominio estrecho**: el ajuste LoRA se realizó sobre 112 acciones de asistente en un único epoch, orientadas a briefs de implementación con guardas de privacidad y cumplimiento; el modelo no está pensado para generación abierta ni para tareas fuera de ese flujo.
- **Riesgo de alucinación**: aunque el diseño mitiga suposiciones mediante `ask_user_to_clarify` y consultas MCP, no se publican evaluaciones de tasa de alucinación; en prompts fuera de distribución el comportamiento no está caracterizado.
- **Dependencia de guardas externas**: las comprobaciones de privacidad (`copied_sources`) y cumplimiento (`brief_coverage`) las aplica el servidor MCP `xeditai-prompt`, no el modelo por sí solo; desplegar el GGUF sin ese servidor elimina las garantías.
- **Dependencia de runtime**: la fusión Hadamard-alineada está pensada para `llama.cpp-prism`; otros runtimes pueden no reproducir la equivalencia matemática con `PTQ1_0 + LoRA` si no aplican la misma rotación.
- **Contexto no documentado**: no se especifica la longitud de contexto soportada, lo que impide planificar despliegues con ventanas largas sin validación empírica.
- **Licencia**: Apache 2.0 permite uso comercial, pero el modelo base `prism-ml/Ternary-Bonsai-2.5-27B-GGUF` y `Qwen/Qwen3.8-27B` tienen condiciones propias que deben verificarse antes de producción.
- **Fecha de creación**: el repositorio figura creado el 2026-12-15, lo que conviene contrastar con la versión de `llama.cpp-prism` y del servidor MCP utilizados.
- **Sesgos**: no se documentan análisis de sesgo; al ser un ajuste sobre un modelo base de Qwen, hereda los sesgos del base sin evaluación publicada.

## Enlaces

- Hugging Face: https://huggingface.co/xeditai/xeditai-prompt-GGUF
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Blog técnico: https://xeditai.com/blog/xeditai-prompt-open-weight-llm-privacy-compliance-teamwork
- Repositorio del plugin MCP: https://github.com/raycollabs/xeditai-prompt
- Repositorio del lector de ontología: https://github.com/raycollabs/xeditai-prompt-reader
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
