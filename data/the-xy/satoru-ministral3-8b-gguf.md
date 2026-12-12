# the-Xy/satoru-ministral3-8b-GGUF

## Resumen

Satoru es un modelo de lenguaje de 8.489.553.920 parámetros (aproximadamente 8,5 mil millones) especializado en la escritura de memorias de agente (agent-memory writer). Lo desarrolla el usuario the-Xy y se distribuye como cuantizaciones GGUF de un adaptador LoRA fusionado sobre la base `mistralai/Ministral-3-8B-Instruct-2512-BF16`. El modelo está entrenado específicamente para una tarea acotada: generar y editar entradas de memoria de agente dentro de un sistema con MCP (Model Context Protocol), en el contexto de la competición White Circle Halo (pista `ft-mistral`).

El modelo parte de la arquitectura Ministral-3 de Mistral AI, un transformer decoder-only de 8B parámetros, y añade un ajuste fino supervisado mediante LoRA orientado a la gestión de memoria persistente de agentes. La relevancia actual reside en que aborda un problema poco cubierto por los modelos generalistas: mantener un almacén de memoria estructurado y coherente para agentes autónomos, con una tasa de ediciones fallidas declarada de alrededor del 7% en la evaluación del autor.

La distribución se ofrece en dos cuantizaciones GGUF (Q8_0 y Q4_K_M) verificadas con llama.cpp y mistral.rs. La licencia es Apache 2.0, lo que facilita su uso comercial, aunque el modelo hereda las limitaciones y sesgos de su base Ministral-3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Ministral-3-8B-Instruct-2512) con adaptador LoRA fusionado |
| Parametros totales | 8.489.553.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (configuracion de servido recomendada por el autor) |
| Tipos de cuantizacion | Q8_0 (8,41 GiB), Q4_K_M (4,84 GiB) |
| Idiomas soportados | no disponible (heredados de Ministral-3, sin confirmacion en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (convertido con llama.cpp build 13186) |

## Arquitectura y entrenamiento

El modelo se construye fusionando el adaptador LoRA `the-Xy/satoru-ministral3-8b-lora` sobre el checkpoint `mistralai/Ministral-3-8B-Instruct-2512-BF16`. Posteriormente se convierte a GGUF con el conversor de llama.cpp (build 13186) y se cuantiza con `llama-quantize`. No se detalla en la model card el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; la información disponible indica únicamente un ajuste fino con LoRA orientado a la tarea de escritura de memoria de agente.

La innovación principal no es arquitectónica sino de propósito: el modelo está especializado en generar y editar entradas de memoria para agentes que operan con MCP, una tarea con requisitos de consistencia y formato estrictos. El autor verifica que el prompt construido por llama.cpp coincide token a token con el de vLLM, y que mistral.rs coincide en el recuento de tokens de prompt, lo que indica un cuidado explícito por la reproducibilidad del template de chat. No se documentan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Ministral-3-8B-Instruct.
- Escritura y edición de entradas de memoria de agente (agent-memory writer): creación, actualización y mantenimiento de un almacén de memoria estructurado.
- Integración con MCP (Model Context Protocol) para agentes que gestionan memoria persistente.
- Soporte de tool calling / function calling (heredado de la base Instruct, aunque no se detalla en la model card).
- Razonamiento multi-paso en el contexto de tareas de agente.
- Capacidades multilingües: no confirmadas explícitamente en la información disponible.
- No se documentan capacidades de visión, audio ni modo thinking.

## Casos de uso

- Memoria persistente de agentes conversacionales: el modelo escribe y actualiza entradas de memoria que un agente recupera entre sesiones, manteniendo coherencia a lo largo de conversaciones multi-turno gracias a su ventana de 16.384 tokens.
- Sistemas de agente con MCP: se integra como writer de memoria dentro de arquitecturas que usan Model Context Protocol, generando registros estructurados que otros componentes del agente consumen.
- Atención al cliente con memoria de cliente: el modelo puede registrar preferencias e historial de cada usuario en un almacén estructurado, reduciendo la repetición de contexto en interacciones posteriores.
- Asistentes personales de larga duración: mantiene un diario de hechos y preferencias del usuario que se actualiza de forma incremental, con una tasa de ediciones fallidas declarada de en torno al 7%.
- Pipelines de agentes autónomos en producción: al servirse con llama.cpp o mistral.rs y licencia Apache 2.0, puede desplegarse en infraestructura propia para tareas de consolidación de memoria sin dependencia de APIs externas.
- Investigación en sistemas de memoria para agentes: sirve como componente evaluable en experimentos sobre recuperación y consolidación de memoria, dado que el autor publica el código y los datos de evaluación en el repositorio `halo`.
- Edición controlada de bases de conocimiento conversacionales: el modelo genera operaciones de edición sobre un almacén existente, útil para mantener wikis o bases de FAQ actualizadas a partir de interacciones.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre semillas de evaluación 0-2, con un lector fijo Qwen4-35B-A3B para todas las filas:

| Modelo / formato | Tamaño | End to end (seeds 0-2) | Ediciones fallidas | Servidor |
|---|---|---|---|---|
| model-Q8_0.gguf | 8,41 GiB | 0,893 | 7,1% | llama.cpp |
| model-Q4_K_M.gguf | 4,84 GiB | 0,885 | 7,5% | llama.cpp |
| model-Q4_K_M.gguf | 4,84 GiB | 0,875 | 7,4% | mistral.rs 0.9.5 |
| Adaptador bf16 (referencia) | no disponible | 0,911 | no disponible | vLLM |
| Modelo base (referencia) | no disponible | 0,535 | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9-10 GiB para Q8_0 y 5,5-6,5 GiB para Q4_K_M, considerando pesos más caché KV para 16.384 tokens.
- GPU recomendadas: A100 o H100 para despliegues de alta concurrencia; RTX 4090 (24 GiB) para Q8_0 con margen amplio; RTX 3090/4080 (16 GiB) para Q8_0 o Q4_K_M.
- Cabe en GPU de consumo: sí, Q4_K_M en GPUs de 8 GiB o más; Q8_0 requiere al menos 12 GiB para contexto completo.
- Opciones de despliegue: llama.cpp (`llama-server -m model-Q4_K_M.gguf --jinja -c 16384`) y mistral.rs 0.9.5 (`mistralrs serve ... --kv-cache 16384tokens`). El autor advierte que mistral.rs necesita `--kv-cache` explícito, ya que de lo contrario llena la GPU con la caché y devuelve 503 por falta de espacio de prefill.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (eval del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Satoru (este modelo) | 8,49B | 16.384 | 0,893 (Q8_0) / 0,885 (Q4_K_M) | Apache 2.0 | GGUF en HF |
| Ministral-3-8B-Instruct-2512 (base) | ~8B | no disponible | 0,535 | no disponible | HF |
| Adaptador Satoru bf16 (vLLM) | ~8B | no disponible | 0,911 | Apache 2.0 | HF |

No se dispone de comparativas con otros modelos especializados en memoria de agente en la información proporcionada.

## Limitaciones y advertencias

- Tasa de ediciones fallidas de aproximadamente el 7% en la evaluación del autor, lo que implica que una de cada catorce ediciones de memoria puede ser incorrecta; conviene validar las escrituras en producción.
- El rendimiento cae ligeramente al cuantizar: 0,893 (Q8_0) frente a 0,911 del adaptador bf16 en vLLM, y 0,885 en Q4_K_M.
- El modelo está especializado en escritura de memoria de agente; su rendimiento en tareas generales de texto o código no está documentado y probablemente herede las limitaciones de Ministral-3-8B.
- Sesgos conocidos: no documentados en la model card; se heredan los del modelo base Ministral-3.
- Riesgo de alucinación: no evaluado específicamente; al tratarse de un modelo de 8B, el riesgo en tareas abiertas es relevante.
- Idiomas soportados: no confirmados; la model card no especifica la cobertura lingüística.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base Ministral-3.
- El template de chat y el tokenizer deben coincidir byte a byte con los del checkpoint entrenado; el autor insiste en servir el tokenizer y el chat template de la release.
- En mistral.rs es obligatorio fijar `--kv-cache`; de lo contrario el servidor falla con 503.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/the-Xy/satoru-ministral3-8b-GGUF
- Adaptador LoRA base: https://huggingface.co/the-Xy/satoru-ministral3-8b-lora
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Código del proyecto Halo: https://github.com/mr-jones123/halo (rama `post-training/memory-ministral3-8b`, carpeta `packages/agent-memory`)
