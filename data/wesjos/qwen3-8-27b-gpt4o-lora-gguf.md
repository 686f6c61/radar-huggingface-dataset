# wesjos/Qwen3.8-27B-gpt4o-LoRA-GGUF

## Resumen

Qwen3.8-27B-gpt4o-LoRA-GGUF es un adaptador LoRA en formato GGUF (f16, 992 tensores) para llama.cpp, publicado por el usuario wesjos, que se aplica sobre el modelo base Qwen/Qwen3.8-27B. El adaptador se entrenó mediante DPO (Direct Preference Optimization) sobre preferencias destiladas de GPT-4o, con el objetivo de transferir el estilo conversacional y el tono humano y cercano del modelo de OpenAI al modelo Qwen.

El repositorio no contiene pesos completos del modelo, sino únicamente el adaptador (0,2 GB), que debe combinarse en tiempo de inferencia con un GGUF del modelo base Qwen3.8-27B, por ejemplo la cuantización UD-Q4_K_M de unsloth (16,5 GB). Cubre las 12 clases objetivo del adaptador, incluidas las proyecciones Gated DeltaNet de la familia Qwen3.5 (`linear_attn.in_proj_qkv/z/b/a`, `out_proj`), lo que indica que el modelo base emplea una arquitectura híbrida con componentes de atención lineal.

Su relevancia radica en que permite ajustar el comportamiento conversacional de un modelo de 27B sin reentrenar pesos completos, aplicando una corrección direccional de bajo rango sobre cuantizaciones GGUF existentes para despliegue local con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer híbrido Qwen3.8-27B (incluye proyecciones Gated DeltaNet / atención lineal) |
| Parametros totales | No disponible (el adaptador tiene 992 tensores en f16; el modelo base es de 27B según su nombre) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador en f16 GGUF; el modelo base admite cuantizaciones GGUF (p. ej. UD-Q4_K_M); entrenado sobre base cuantizada NF4 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (adaptador LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango bajo convertido a GGUF mediante `convert_lora_to_gguf.py` a partir del adaptador PEFT `wesjos/Qwen3.8-27B-gpt4o-LoRA`. Cubre 12 clases objetivo, incluidas las proyecciones específicas de la familia Qwen3.5 Gated DeltaNet (`linear_attn.in_proj_qkv`, `z`, `b`, `a` y `out_proj`), lo que confirma que el modelo base Qwen3.8-27B incorpora mecanismos de atención lineal junto con atención estándar.

El entrenamiento se realizó con DPO sobre preferencias destiladas de GPT-4o, usando el dataset `trentmkelly/gpt-4o-distil`. La precisión de recompensa en test reportada es 0,9966 (Σlogp, 291 pares). El adaptador se entrenó sobre el modelo base cuantizado en NF4; aplicarlo sobre una cuantización Q4_K_M funciona como corrección direccional, pero constituye una aplicación entre cuantizaciones distintas que el autor recomienda verificar en los prompts propios.

## Capacidades

- Generación de texto conversacional en inglés con estilo transferido de GPT-4o (tono humano y cercano).
- Razonamiento con modo de pensamiento: el modelo base puede emitir bloques de etiquetas think; con `enable_thinking=False` el modelo sigue emitiendo el bloque en 19 de 20 generaciones greedy, según el autor.
- Conversaciones multi-turno (heredadas del modelo base).
- Capacidades de código y matemáticas del modelo base: no documentadas específicamente para este adaptador.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Asistente conversacional local con tono cercano: aplicar el adaptador sobre Qwen3.8-27B UD-Q4_K_M en llama-server para obtener respuestas con un estilo más natural y humano que el del modelo base, útil en chatbots de escritorio o prototipos.
- Evaluación de transferencia de estilo: comparar respuestas del modelo base con y sin el adaptador para medir la fidelidad del estilo GPT-4o en tareas de chat abierto.
- Investigación en DPO y destilación de preferencias: el adaptador sirve como referencia reproducible de un pipeline DPO sobre preferencias destiladas de GPT-4o con métrica de recompensa documentada (0,9966 en 291 pares).
- Despliegue en hardware de consumo: al ser un LoRA f16 de 0,2 GB sobre un GGUF Q4_K_M de 16,5 GB, permite ajustar el comportamiento de un modelo de 27B en una única GPU consumer de gama alta sin reentrenar.
- Generación de diálogo en inglés para prototipos de atención al cliente: el tono amigable transferido puede usarse en demos de conversación multi-turno, siempre que el caso de uso sea en inglés.
- Fine-tuning iterativo sobre llama.cpp: el formato GGUF LoRA permite aplicar y retirar el adaptador con `--lora` en llama-server, facilitando experimentos A/B entre variantes de estilo sin duplicar pesos.
- Integración en pipelines de inferencia local con cuantización: usar el adaptador como capa de personalización sobre despliegues existentes de Qwen3.8-27B en llama.cpp, verificando el comportamiento por la aplicación entre cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado por el autor es la precisión de recompensa en test del entrenamiento DPO: 0,9966 (Σlogp, 291 pares).

## Requisitos de hardware

- VRAM estimada: el adaptador f16 ocupa 0,2 GB; el modelo base en UD-Q4_K_M ocupa 16,5 GB, por lo que se necesita aproximadamente 17-19 GB de VRAM para inferencia con contexto moderado (estimación a partir del tamaño del GGUF base).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño del GGUF base (16,5 GB), encaja en GPUs con 24 GB o más (p. ej. RTX 3090/4090) y en A100/H100 para mayor contexto o throughput.
- Cabe en GPU consumer: sí, en GPUs de 24 GB con la cuantización Q4_K_M; en GPUs de 16 GB no cabe el modelo base completo en esa cuantización.
- Opciones de despliegue: llama.cpp (`llama-server` con `--lora`), compatible con el ecosistema llama-cpp; no se documentan otras opciones (vLLM, TGI, Ollama) para este adaptador.
- Latencia y throughput: no disponibles.
- Comando de referencia del autor: `llama-server --model Qwen3.8-27B-UD-Q4_K_M.gguf --lora qwen38-27b-dpo-4o-lora-f16.gguf --host 0.0.0.0 --port 8080 --n-gpu-layers 99 --flash-attn on --jinja`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wesjos/Qwen3.8-27B-gpt4o-LoRA-GGUF | Adaptador LoRA (992 tensores) sobre base 27B | No disponible | Recompensa DPO en test 0,9966 (291 pares) | Apache-2.0 | GGUF LoRA para llama.cpp |
| wesjos/Qwen3.8-27B-gpt4o-LoRA | Adaptador LoRA PEFT sobre base 27B | No disponible | No disponible | Apache-2.0 | PEFT (safetensors) |
| wesjos/Qwen3.8-27B-gpt4o | Pesos completos BF16 del modelo ajustado | No disponible | No disponible | Apache-2.0 | BF16 |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible | No disponible | Apache-2.0 | GGUF, pesos completos |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El adaptador solo cubre inglés; no se documenta soporte multilingüe.
- El modelo puede emitir bloques de etiquetas think aunque se desactive el modo de pensamiento (19 de 20 generaciones greedy según el autor); conviene eliminar el bloque en el cliente si se necesitan respuestas directas.
- Aplicación entre cuantizaciones: el adaptador se entrenó sobre base NF4 y se aplica sobre Q4_K_M; el autor recomienda verificar el comportamiento en los prompts propios.
- Riesgo de alucinación: no evaluado en la información disponible; es una limitación general de los modelos de lenguaje de este tamaño.
- Sesgos conocidos: no documentados; el ajuste con preferencias destiladas de GPT-4o puede heredar sesgos de estilo y contenido del modelo profesor.
- Restricciones de licencia: Apache-2.0 heredada del modelo base; permite uso comercial, pero conviene revisar la licencia del modelo base Qwen3.8-27B y del dataset de destilación.
- El repositorio contiene solo el adaptador (0,2 GB); es imprescindible descargar un GGUF del modelo base Qwen3.8-27B compatible.
- Uso en producción: no hay benchmarks ni evaluaciones de seguridad publicadas; se recomienda validación propia antes de desplegar.

## Enlaces

- Repositorio Hugging Face del adaptador GGUF: https://huggingface.co/wesjos/Qwen3.8-27B-gpt4o-LoRA-GGUF
- Adaptador PEFT: https://huggingface.co/wesjos/Qwen3.8-27B-gpt4o-LoRA
- Pesos completos BF16 y demos: https://huggingface.co/wesjos/Qwen3.8-27B-gpt4o
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de destilación: https://huggingface.co/datasets/trentmkelly/gpt-4o-distil
