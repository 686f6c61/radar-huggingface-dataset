# Xylolabs/Qwen2.5-Coder-14B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen2.5-Coder-14B-Instruct-NVFP4 es una cuantización NVFP4 de Qwen2.5-Coder-14B-Instruct, el modelo de 14B parámetros de Qwen orientado a generación de código e instrucciones. La versión publicada por Xylolabs mantiene los pesos de los embeddings, la cabeza de salida y las layer norms en BF16, y aplica cuantización NVFP4 (W4A16) al resto de las capas mediante ModelOpt, reduciendo el repositorio a 10,548 GB distribuidos en 3 shards.

El modelo base es un transformer decoder-only de 14B parámetros de la familia Qwen2.5, con contexto declarado por el modelo original de 32.768 tokens y soporte de tool calling. Esta cuantización está pensada para despliegue en GPUs NVIDIA con soporte de FP4 (Blackwell y posteriores), manteniendo una divergencia KL muy baja respecto al modelo BF16 original según las mediciones del autor.

Es relevante porque permite ejecutar un modelo de código de 14B con un consumo de memoria reducido y una degradación de precisión medida y documentada, algo útil para entornos de inferencia con restricciones de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), cuantizado en NVFP4 |
| Parametros totales | 14B (modelo base Qwen2.5-Coder-14B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (según el modelo base Qwen2.5-Coder-14B-Instruct) |
| Tipos de cuantizacion | NVFP4 (W4A16), con embed_tokens, lm_head y layer norms en BF16 |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards, 10,548 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint Qwen/Qwen2.5-Coder-14B-Instruct (revisión `aedcc2d42b622764e023cf882b6652e646b95671`). La arquitectura subyacente es la de Qwen2.5: un transformer decoder-only con atención de tipo GQA, RoPE y capas MLP SwiGLU, entrenado por Qwen para tareas de código e instrucciones. La cuantización se realizó con NVIDIA ModelOpt en formato `W4A16_NVFP4`, aplicando FP4 a los pesos de las capas lineales mientras se mantienen en BF16 los embeddings, la cabeza de salida y las normalizaciones.

El autor reporta mediciones de fidelidad respecto al modelo BF16 en WikiText-2, conversación y texto held-out, con valores de KL muy bajos (0,012107 en WikiText-2, 0,010388 en chat, 0,010525 en held-out) y una tasa de acierto en una prueba de respuestas de 31/33, idéntica al BF16. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO), por lo que esos datos deben consultarse en la model card de Qwen.

## Capacidades

- Generación de texto y código en múltiples lenguajes de programación (heredadas del modelo base Qwen2.5-Coder).
- Razonamiento y resolución de problemas de programación e instrucciones generales.
- Soporte de tool calling y function calling (capacidad del modelo base Qwen2.5-Coder-14B-Instruct).
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno.
- Ejecución en GPUs NVIDIA con soporte NVFP4 mediante vLLM y transformers.
- Capacidades multilingües: no detalladas en la información proporcionada; deben consultarse en la model card del modelo base.

## Casos de uso

- Asistente de programación en IDE: el modelo puede autocompletar y explicar código en un contexto de 32.768 tokens, adecuado para ficheros y proyectos de tamaño medio con la ventaja de menor huella de memoria.
- Generación de código en pipelines de CI/CD: al soportar tool calling, puede integrarse en flujos automatizados de revisión, generación de tests o corrección de errores.
- Atención al cliente técnica: conversaciones multi-turno sobre documentación técnica o errores de software, aprovechando la ventana de contexto del modelo base.
- Despliegue en servidores con VRAM limitada: la cuantización NVFP4 reduce el tamaño a 10,548 GB, permitiendo servir el modelo en GPUs con menos memoria que la requerida por el BF16.
- Evaluación comparativa de cuantizaciones: útil como referencia para medir la degradación de precisión de NVFP4 frente a BF16 en tareas de código.
- Prototipado de agentes de código: el soporte de function calling del modelo base permite construir agentes que invocan herramientas y APIs en entornos de desarrollo.
- Educación y formación en programación: generación de explicaciones y ejemplos de código con un coste de inferencia reducido.

## Benchmarks y rendimiento

El autor publica mediciones de fidelidad de la cuantización frente al modelo BF16 en NVIDIA H200 (PyTorch, transformers 5.27.0, W4A16):

| Metrica | Valor NVFP4 |
|---|---|
| Tamano | 10,548 GB |
| WikiText-2 KL | 0,012107 |
| WikiText-2 top-1 | 94,77 % |
| Chat KL | 0,010388 |
| Chat top-1 | 96,22 % |
| Held-out KL | 0,010525 |
| Held-out top-1 | 95,27 % |
| Answer check | 31/33 (BF16: 31/33) |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta cuantización; deben consultarse en la model card del modelo base Qwen/Qwen2.5-Coder-14B-Instruct.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11-13 GB para los pesos en NVFP4 (10,548 GB de pesos más overhead de activaciones y KV cache).
- GPU recomendadas: NVIDIA H200 (usada por el autor para las mediciones) y GPUs con soporte nativo de FP4 (arquitectura Blackwell y posteriores).
- Compatibilidad con GPU consumer: no disponible; el formato NVFP4 requiere hardware con soporte FP4, por lo que no es directamente ejecutable en GPUs consumer convencionales sin emulación.
- Opciones de despliegue: vLLM (soporte NVFP4), transformers con ModelOpt; llama.cpp y Ollama no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-Coder-14B-Instruct-NVFP4 | 14B | 32.768 | NVFP4 (W4A16) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-Coder-14B-Instruct | 14B | 32.768 | BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | 14B | 32.768 | Diversas | Apache 2.0 | No detalladas en la información disponible |

La ventaja principal de esta versión frente al BF16 es el menor tamaño (10,548 GB) con una divergencia KL medida muy baja; su limitación es la dependencia de hardware NVIDIA con soporte FP4.

## Limitaciones y advertencias

- La cuantización NVFP4 requiere GPUs NVIDIA con soporte FP4; no es portable a hardware sin esa capacidad.
- Aunque la divergencia KL medida es baja, existe degradación respecto al BF16 que puede afectar a tareas sensibles.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones específicas de alucinación para esta cuantización.
- Idiomas soportados no detallados en la información proporcionada; consultar la model card del modelo base.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución correspondientes.
- El repositorio tiene pocas descargas (223) y 0 likes en el momento de la consulta, lo que indica una validación comunitaria limitada.
- No se dispone de datos de latencia, throughput ni benchmarks estándar para esta cuantización concreta.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-Coder-14B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-coder-14b-instruct-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-Coder-14B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen2.5-Coder-14B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
