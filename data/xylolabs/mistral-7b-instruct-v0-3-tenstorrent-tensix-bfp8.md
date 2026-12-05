# Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix-BFP8

## Resumen

Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix-BFP8 es una cuantización del modelo Mistral-7B-Instruct-v0.3 de Mistral AI, adaptada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo conserva la arquitectura y el comportamiento del original, pero sus pesos de atención y MLP se almacenan en formato de coma flotante por bloques bfloat8_b (BFP8), lo que reduce el tamaño de 14,50 GB en BF16 a 7,953 GB empaquetados, con una divergencia media de KL de 0,00070 frente al modelo de referencia.

La relevancia de esta ficha radica en que no se trata de una cuantización genérica para GPU, sino de un formato específico para el stack tt-metal/ttnn de Tenstorrent, incluyendo scripts de empaquetado y verificación (pack_tensix.py, verify_grid.py) y compatibilidad con tt-transformers. Para desarrolladores que evalúan hardware alternativo a NVIDIA, este checkpoint permite ejecutar un modelo de 7B con contexto de 32K sobre NPUs Tensix sin reentrenamiento ni recalibración manual.

El repositorio incluye tanto BFP8 como BFP4 en carpetas separadas (bfp8/ y bfp4/), aunque el identificador del modelo hace referencia explícita a BFP8. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-Instruct-v0.3), pesos en block floating point |
| Parametros totales | 7.248.023.552 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada de Mistral-7B-Instruct-v0.3) |
| Tipos de cuantizacion | BFP8 (bfloat8_b) en atención y MLP; BFP4 (bfloat4_b) en carpeta alternativa; resto en BF16 |
| Idiomas soportados | No disponible en la model card; el modelo base soporta principalmente inglés, francés, alemán, español e italiano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos quant4.json e índice de shards) |

## Arquitectura y entrenamiento

El modelo subyacente es Mistral-7B-Instruct-v0.3, un transformer decoder-only denso de 7.248 millones de parámetros con atención de ventana deslizante (sliding window attention), RoPE y activación SwiGLU. La versión v0.3 amplía el vocabulario respecto a v0.2 e incorpora soporte de tool calling en el chat template. El entrenamiento original de Mistral AI incluyó instrucción tuning y alineación, aunque los detalles de composición del dataset no se incluyen en la información disponible.

La innovación de este checkpoint es la cuantización por bloques en formato BFP8/BFP4 para el hardware Tensix. En lugar de usar escalas por tensor o por canal, se agrupan valores en bloques con un exponente compartido y mantisa de 8 o 4 bits, lo que encaja con la unidad de cómputo matricial de los NPUs Tenstorrent. La model card reporta la divergencia media de KL frente a BF16 medida sobre 16.288 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como aplicando el chat template: 0,00070 para BFP8 y 0,03221 para BFP4, con un límite de 1,5 veces la KL de la referencia Q4_K_M de llama.cpp (0,02242). No se especifica si hubo calibración con datos adicionales más allá de la evaluación de KL.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat (apply_chat_template).
- Razonamiento general, respuesta a preguntas y resumen de documentos.
- Generación de código y matemáticas a nivel de modelo de 7B (capacidad moderada, no especializada).
- Soporte de tool calling y function calling, heredado de Mistral-7B-Instruct-v0.3.
- Capacidad multilingüe limitada a los idiomas cubiertos por el modelo base (inglés, francés, alemán, español, italiano, entre otros).
- No incluye visión, audio ni modo de razonamiento extendido (thinking mode).
- Ejecución en NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante ttnn y tt-metal v0.81.1.
- Compatibilidad con transformers estándar cargando la carpeta bfp8/ con dtype bfloat16.

## Casos de uso

- Despliegue en hardware Tenstorrent: ejecutar un asistente conversacional de 7B sobre NPUs Wormhole o Blackhole en entornos donde no se dispone de GPUs NVIDIA, aprovechando el formato BFP8 nativo de Tensix.
- Investigación en cuantización por bloques: usar el checkpoint como referencia para estudiar el impacto de BFP8 frente a Q4_K_M y BF16 con la métrica de KL ya publicada.
- Prototipado de asistentes con contexto largo: los 32K tokens permiten procesar documentos técnicos completos o conversaciones extensas en una sola pasada.
- Generación de código en pipelines internos: integrar el modelo en herramientas de autocompletado o revisión de código donde el hardware disponible sea Tensix y el volumen no requiera modelos de mayor tamaño.
- Atención al cliente automatizada: gestionar conversaciones multi-turno con contexto de hasta 32K tokens para mantener el historial de la sesión, con licencia Apache 2.0 que permite uso comercial.
- Evaluación comparativa de hardware: medir throughput y latencia de un 7B en Tensix frente a GPU consumer, usando los scripts pack_tensix.py y verify_grid.py para validar la integridad de los pesos empaquetados.
- Docencia y experimentación: reproducir el flujo completo de cuantización BFP8 y verificación sobre un modelo abierto con licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente reporta métricas de fidelidad de cuantización:

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| bfp4/ | 4,463 | 0,03221 |
| bfp8/ | 7,953 | 0,00070 |
| BF16 (original) | 14,50 | 0 |
| Q4_K_M (llama.cpp) | 4,373 | 0,02242 |

La KL se calcula sobre 16.288 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con chat template, con un límite de 1,5 veces la KL de Q4_K_M como referencia.

## Requisitos de hardware

- VRAM/DRAM estimada: 7,953 GB para BFP8 empaquetado y 4,463 GB para BFP4; el modelo completo en BF16 requiere 14,50 GB.
- Hardware objetivo: NPUs Tenstorrent Tensix (Wormhole, Blackhole), no GPUs convencionales.
- Ejecución en GPU: posible cargando la carpeta bfp8/ con transformers en bfloat16, aunque en ese caso se pierde la ventaja del formato BFP8 y se requiere memoria equivalente a un 7B en BF16 (aproximadamente 15 GB, cabe en RTX 4090 de 24 GB, A100 40 GB, H100 80 GB).
- Despliegue en Tensix: tt-metal v0.81.1, tt-transformers, ttnn, con la opción --use_hf_rope; la demo simple_text_demo.py permite ejecutar pruebas de rendimiento batch-1.
- Despliegue en GPU: transformers, vLLM o llama.cpp (este último solo con la versión Q4_K_M, no con BFP8).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix-BFP8 | 7,25B | 32K | BFP8 / BFP4 para Tensix | Apache 2.0 | Hugging Face (Xylolabs) |
| Mistral-7B-Instruct-v0.3 (original) | 7,25B | 32K | BF16 | Apache 2.0 | Hugging Face (Mistral AI) |
| Mistral-7B-Instruct-v0.3 Q4_K_M (llama.cpp) | 7,25B | 32K | Q4_K_M (4 bits) | Apache 2.0 | Hugging Face (varios) |
| Llama 3.1 8B Instruct | 8,03B | 128K | BF16, GGUF, AWQ, GPTQ | Llama 3.1 Community License | Hugging Face (Meta) |

La comparativa se limita a parámetros, contexto y licencia porque no hay benchmarks de tareas publicados para este checkpoint. Frente a Q4_K_M, BFP8 ofrece menor divergencia de KL (0,00070 frente a 0,02242) a costa de mayor tamaño (7,953 GB frente a 4,373 GB). Frente a Llama 3.1 8B, Mistral-7B-Instruct-v0.3 tiene menor contexto nativo (32K frente a 128K) pero licencia Apache 2.0 más permisiva.

## Limitaciones y advertencias

- Específico de hardware: el formato BFP8/BFP4 está diseñado para NPUs Tensix; fuera de ese stack pierde su ventaja y se comporta como un 7B en BF16.
- Idiomas: la model card no documenta los idiomas soportados; la cobertura multilingüe depende del modelo base y es limitada fuera de inglés y lenguas europeas principales.
- Riesgo de alucinación: inherente a los modelos de 7B, especialmente en tareas de razonamiento complejo, matemáticas avanzadas y conocimiento factual actualizado.
- Contexto: 32K tokens es menor que el de modelos contemporáneos como Llama 3.1 8B (128K), lo que limita casos de uso con documentos muy extensos.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la información disponible; se heredan los del modelo base.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar el archivo NOTICE y las condiciones del modelo base Mistral-7B-Instruct-v0.3.
- Mantenimiento: el repositorio es de un tercero (Xylolabs), no de Mistral AI ni de Tenstorrent; la versión de tt-metal requerida (v0.81.1) puede quedar desactualizada respecto a releases posteriores.
- Tool calling: aunque el modelo base lo soporta, no se documenta una validación específica del comportamiento de tool calling tras la cuantización BFP8.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Repositorio tt-metal: https://github.com/tenstorrent/tt-metal
- Licencia del checkpoint: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix/blob/main/LICENSE
