# wesjos/Mimo-Qwen3.5-9B-Cold

## Resumen

Mimo-Qwen3.5-9B-Cold es un ajuste fino por preferencias del modelo MiMo-V2.6-Distill-Qwen-9B, publicado por el usuario wesjos en Hugging Face. Se trata de un modelo de 9.409.813.744 parámetros (9,4B) construido sobre la arquitectura Qwen3.5, que a su vez es una destilación del modelo MiMo-V2.6 de Xiaomi. El objetivo del ajuste no es mejorar capacidades cognitivas, sino transferir un estilo de respuesta concreto: conciso, decidido y directo, lo que el autor denomina "cold-style".

La técnica empleada es DPO (Direct Preference Optimization) aplicado directamente sobre el modelo base, sin una fase previa de SFT (supervised fine-tuning). El conjunto de datos consiste en 1.027 pares de preferencia de estilo LIMA, modificados para penalizar respuestas largas, dubitativas o con exceso de matices. El entrenamiento se realizó con Unsloth y TRL DPOTrainer en configuración QLoRA de 4 bits, y se distribuyen tres formatos: pesos fusionados en 16 bits (18 GB), el adaptador LoRA y una cuantización GGUF Q8_0 (8,87 GB).

El modelo es relevante para quienes necesitan respuestas cortas y operativas en inglés o chino, con una ventana de contexto nativa de 262.144 tokens. Su licencia Apache 2.0 permite uso comercial sin restricciones adicionales, aunque el autor advierte explícitamente de que se trata de una alineación de estilo ligera (una época sobre 1.027 pares) y que no debe esperarse ninguna mejora de rendimiento respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, familia Qwen3.5 (destilación de MiMo-V2.6) |
| Parametros totales | 9.409.813.744 (9,4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (nativo) |
| Tipos de cuantizacion | GGUF Q8_0 publicado; QLoRA 4 bits usado en entrenamiento; otras cuantizaciones no disponibles |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (merged_16bit), adaptador LoRA, GGUF Q8_0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3.5 en su variante destilada de 9,4B parámetros, un transformer decoder-only denso con atención completa y ventana de contexto de 262.144 tokens. La destilación original procede de MiMo-V2.6, el modelo de Xiaomi que sirve de profesor. El autor no documenta detalles adicionales sobre la composición del corpus de preentrenamiento ni sobre el número de tokens utilizados en la destilación, por lo que esos datos deben considerarse no disponibles en esta ficha.

La innovación del ajuste reside en el método: DPO directo sobre el modelo base, sin SFT intermedio, con 1.027 pares de preferencia construidos a partir del dataset LIMA y modificados para favorecer respuestas breves, asertivas y sin hedging. El entrenamiento se ejecutó con Unsloth y TRL DPOTrainer en QLoRA de 4 bits durante una sola época. El resultado se fusionó a 16 bits para su distribución principal. No se aplicó RLHF con recompensa aprendida ni se reporta ninguna técnica de decodificación especulativa; la plantilla de chat soporta el conmutador `enable_thinking` para activar o desactivar el modo de razonamiento extendido heredado del modelo base.

## Capacidades

- Generación de texto conversacional en inglés y chino, con respuestas deliberadamente concisas y directas.
- Razonamiento multi-paso con modo thinking opcional, controlable mediante la plantilla de chat.
- Generación de código y matemáticas, heredadas del modelo base Qwen3.5.
- Soporte de tool calling y function calling, aunque con una tasa de alucinación de herramientas algo superior a la del base según el propio autor.
- Capacidades de agente y razonamiento multi-turno, apoyadas en la ventana de 262.144 tokens.
- Procesamiento de imagen y texto: la etiqueta de pipeline del repositorio es `image-text-to-text`, lo que indica soporte multimodal heredado, aunque la model card no lo detalla.
- Ajuste de estilo: penaliza respuestas largas, evasivas o excesivamente matizadas.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y despliegue vía llama.cpp con plantilla Jinja.

## Casos de uso

- Asistentes de respuesta rápida en atención al cliente: la alineación "cold" reduce la verbosidad y produce respuestas operativas en un solo turno, lo que disminuye la latencia percibida y el coste por token generado en producción.
- Herramientas CLI y bots de terminal: el estilo directo encaja en interfaces donde el usuario espera una salida breve y accionable, sin explicaciones extensas ni advertencias redundantes.
- Generación de código en pipelines de CI/CD: el soporte de tool calling permite invocar linters, compiladores o APIs de revisión; conviene añadir validación de esquema en la capa de aplicación por la mayor tasa de alucinación de herramientas.
- Procesamiento de documentos largos en chino e inglés: con 262.144 tokens de contexto, el modelo puede resumir contratos, informes técnicos o hilos completos de incidencias en una sola pasada.
- Sistemas de agentes con múltiples pasos: la ventana larga y el modo thinking opcional permiten planificar y ejecutar secuencias de acciones manteniendo el estado de la conversación.
- Clasificación y extracción de información en entornos bilingües: la naturaleza decisiva del ajuste favorece salidas estructuradas sin rodeos, útil para etiquetado y triaje automático.
- Evaluación comparativa de estilos: sirve como referencia para estudiar el efecto de DPO sin SFT sobre la verbosidad y la percepción de utilidad en modelos de 9B.

## Benchmarks y rendimiento

La model card menciona una caída de 2,78 puntos porcentuales en BBH respecto al modelo base, que el autor atribuye a la varianza de muestreo (con límite de 200 preguntas, cada subconjunto contiene unas 4 preguntas) y considera no estadísticamente significativa. No se publican resultados numéricos de MMLU, HumanEval, GSM8K ni de otros benchmarks en la información disponible.

| Benchmark | Este modelo | Base (MiMo-V2.6-Distill-Qwen-9B) | Notas |
|---|---|---|---|
| BBH | no disponible | no disponible | Diferencia reportada: -2,78 pp, no significativa según el autor |
| MMLU | no disponible | no disponible | Sin datos publicados |
| HumanEval | no disponible | no disponible | Sin datos publicados |
| GSM8K | no disponible | no disponible | Sin datos publicados |

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits (bfloat16): aproximadamente 18,8 GB de pesos, más overhead de KV cache; en la práctica requiere 24 GB o más para contexto moderado.
- GGUF Q8_0: 8,87 GB de pesos; cabe en GPUs de consumo con 12 GB o más, ajustando el tamaño de contexto.
- Cuantizaciones de 4 bits (no publicadas, generables a partir del modelo): alrededor de 5-6 GB, viables en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4070.
- GPU recomendadas para 16 bits: RTX 4090 (24 GB), A100 40 GB, H100 80 GB, L40S. Para servicio concurrente con contexto largo, se recomienda A100 o H100.
- Despliegue: llama.cpp y llama-server con plantilla Jinja y `--jinja`; transformers con `device_map="auto"`; vLLM y TGI no están documentados explícitamente en la model card, por lo que su compatibilidad no está confirmada.
- Latencia y throughput: no disponibles. Los parámetros de muestreo recomendados son temperature 0,6, top_p 0,9, top_k 20, repeat_penalty 1,05 y DRY multiplier 0,8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Mimo-Qwen3.5-9B-Cold | 9,4B | 262.144 | Apache 2.0 | DPO de estilo sin SFT sobre MiMo-V2.6-Distill-Qwen-9B |
| MiMo-V2.6-Distill-Qwen-9B | 9,4B | 262.144 (heredado) | no disponible en esta ficha | Modelo base; mayor verbosidad, sin alineación de estilo "cold" |
| Qwen3.5 9B (familia) | ~9B | 262.144 | no disponible en esta ficha | Arquitectura de referencia; el ajuste hereda su conocimiento |
| Modelos de 8-9B con DPO de estilo (genéricos) | 7-9B | variable | variable | No se dispone de comparación numérica publicada |

No se han publicado comparaciones cuantitativas con alternativas en la información disponible; la comparativa anterior es estructural, no de rendimiento.

## Limitaciones y advertencias

- Escala de entrenamiento mínima: una época sobre 1.027 pares. El autor advierte de que no debe esperarse mejora de capacidades, solo transferencia de estilo.
- Mayor tasa de alucinación en tool calling: se recomienda validar el esquema de parámetros en la capa de aplicación antes de ejecutar cualquier función.
- Corte de conocimiento heredado del modelo base (familia Qwen3.5); el ajuste no incorpora conocimiento nuevo.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- La alineación de seguridad se mantiene del modelo base, con rechazo de solicitudes ilegales y alternativas legales, pero no se documenta ninguna auditoría adicional.
- La caída de 2,78 pp en BBH, aunque el autor la considera no significativa por la varianza de muestreo, indica que el ajuste puede degradar ligeramente tareas de razonamiento complejo.
- El estilo "cold" puede resultar demasiado escueto en dominios que requieren matices, advertencias legales o explicaciones graduales.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y sus datos de destilación pueden tener condiciones adicionales no detalladas en esta ficha.
- No hay datos publicados de latencia, throughput ni comportamiento en producción con contexto cercano a 262.144 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wesjos/Mimo-Qwen3.5-9B-Cold
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Paper LIMA (Less Is More for Alignment): no disponible en la información proporcionada
- Paper DPO (Rafailov et al.): no disponible en la información proporcionada
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
- evalscope: https://github.com/modelscope/evalscope
- llama.cpp: https://github.com/ggml-org/llama.cpp
