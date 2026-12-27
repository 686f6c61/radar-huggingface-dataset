# Xylolabs/Mistral-7B-v0.3-MLX-6bit

## Resumen

Xylolabs/Mistral-7B-v0.3-MLX-6bit es una conversión cuantizada a 6 bits en formato MLX del modelo base mistralai/Mistral-7B-v0.3, publicada por Xylolabs el 8 de diciembre de 2026 y actualizada el 26 de diciembre de 2026. Está pensada para ejecutarse con la librería mlx-lm en hardware de Apple Silicon, donde el framework MLX aprovecha la memoria unificada de los chips M-series. El repositorio ocupa 6,1 GB y el archivo cuantizado principal 6,07 GB.

El modelo hereda la arquitectura transformer decoder-only de 7B parámetros de Mistral-7B-v0.3, con vocabulario ampliado a 32.768 tokens respecto a la v0.2 y una ventana de contexto de 32.768 tokens. Al ser una cuantización, su utilidad principal es reducir el peso en memoria del modelo BF16 original manteniendo una fidelidad alta: según la model card, la KL media frente a la referencia BF16 en WikiText-2 es de 0,001082 con un 98,26 % de acuerdo top-1.

Es relevante ahora para desarrolladores que quieren ejecutar localmente un modelo de 7B en Macs con memoria limitada sin recurrir a cuantizaciones más agresivas (4 o 3 bits) que degradan notablemente la calidad. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Mistral-7B-v0.3) |
| Parámetros totales | ~7,3B (modelo base Mistral-7B; dato no verificado en esta ficha) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantización | 6-bit (MLX); el autor publica también variantes de 3, 4 y 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors cuantizados (librería mlx) |

## Arquitectura y entrenamiento

La arquitectura es la del transformer decoder-only denso de Mistral-7B-v0.3, que a su vez es Mistral-7B-v0.2 con el vocabulario extendido a 32.768 tokens. Incluye atención con ventana deslizante (sliding window attention) y grouped-query attention (GQA), características estándar de la familia Mistral 7B. La cuantización a 6 bits se ha aplicado mediante el pipeline de MLX y el peso resultante ocupa 6,07 GB, frente a los 7,70 GB de la variante de 8 bits y los 4,20 GB de la de 4 bits.

No se detalla en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset, ni si hubo etapas de RLHF o DPO. Mistral-7B-v0.3 es un modelo base, no un modelo instruct, por lo que no se ha afinado para seguimiento de instrucciones ni para conversación con roles. La model card original de Mistral AI indica que el modelo no dispone de mecanismos de moderación.

## Capacidades

- Generación de texto autoregresiva: el modelo es un LM base, por lo que completa secuencias a partir de un prompt.
- Contexto largo de 32.768 tokens, útil para documentos extensos y tareas de recuperación dentro del prompt.
- Capacidades multilingües: no disponibles en la información proporcionada (la model card no lista idiomas).
- Tool calling / function calling: no disponible de forma nativa en el modelo base.
- Uso como agente y razonamiento multi-paso: no disponible sin afinar; el modelo base puede usarse para few-shot o fine-tuning.
- Razonamiento y código: no documentado específicamente para esta cuantización; se espera el comportamiento del modelo base.
- Ejecución local en Apple Silicon vía mlx-lm, con un CLI de un solo comando.

## Casos de uso

- Ejecución local en Macs Apple Silicon: con mlx_lm.generate --model Xylolabs/Mistral-7B-v0.3-MLX-6bit --prompt "Hello" se lanza inferencia en un portátil con 16-24 GB de memoria unificada, sin GPU discreta.
- Prototipado de aplicaciones de generación de texto en macOS: MLX es el framework nativo de Apple y esta cuantización permite iterar rápido en local antes de mover a producción.
- Completado de documentos largos: la ventana de 32.768 tokens permite pasar informes o artículos extensos y pedir resúmenes o continuaciones.
- Fine-tuning posterior: al ser un modelo base con pesos en safetensors y licencia Apache 2.0, se puede partir de él para ajustes con LoRA en tareas específicas (clasificación, extracción, generación de código) sobre hardware Apple.
- Evaluación de calidad de cuantizaciones: investigadores que comparan 6 bits frente a 4 y 8 bits disponen de métricas KL y top-1 en la model card para decidir el punto de equilibrio entre tamaño y fidelidad.
- Despliegue en entornos sin GPU NVIDIA: Apple Silicon es la alternativa en oficinas y entornos de desarrollo; el modelo corre íntegramente en mlx-lm sin necesidad de CUDA.
- Integración en pipelines de texto para preprocesado o generación de borradores en macOS: el modelo puede usarse como primer eslabón de una cadena que después revise un humano, dado su coste cero de inferencia local.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad frente a la referencia BF16 (no benchmarks estándar como MMLU o HumanEval):

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 6,07 GB | 0,001082 | 98,26 % | 0,000843 | 98,76 % | 0,000899 | 98,35 % | 6/7 |
| Xylolabs MLX 8-bit | 7,70 GB | 0,000534 | 98,74 % | 0,000475 | 99,06 % | 0,000659 | 98,86 % | - |
| Xylolabs MLX 4-bit | 4,20 GB | 0,017594 | 93,20 % | 0,012895 | 94,82 % | 0,016213 | 93,12 % | - |
| Xylolabs MLX 3-bit | 3,528 GB | 0,057627 | 89,64 % | 0,044853 | 90,94 % | 0,040110 | 90,55 % | 7/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el archivo cuantizado ocupa 6,07 GB; con el overhead de mlx-lm y la caché KV para contexto largo, se recomienda al menos 8-12 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon M1/M2/M3/M4 con 16 GB o más de memoria unificada; el modelo no está pensado para GPU NVIDIA con CUDA (usa MLX).
- ¿Cabe en GPU consumer?: sí, en cualquier Mac Apple Silicon con 16 GB o más; en GPUs NVIDIA consumer no aplica el formato MLX.
- Opciones de despliegue: mlx-lm (CLI y librería Python) es el mecanismo principal. No hay soporte estándar para vLLM, TGI, llama.cpp u Ollama, que esperan otros formatos (GGUF, safetensors con transformers).
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Cuantización | Tamaño repo | Contexto | Licencia | Framework |
|---|---|---:|---:|---|---|
| Xylolabs/Mistral-7B-v0.3-MLX-6bit | 6-bit | 6,07 GB | 32.768 | Apache 2.0 | mlx |
| Xylolabs/Mistral-7B-v0.3-MLX-8bit | 8-bit | 7,70 GB | 32.768 | Apache 2.0 | mlx |
| Xylolabs/Mistral-7B-v0.3-MLX-4bit | 4-bit | 4,20 GB | 32.768 | Apache 2.0 | mlx |
| mistralai/Mistral-7B-v0.3 | BF16 | no disponible | 32.768 | Apache 2.0 | transformers / mistral-inference |

Los tres cuantizados de Xylolabs comparten arquitectura, contexto y licencia; se diferencian en tamaño y fidelidad (ver tabla de benchmarks). El modelo base BF16 es el origen de todos ellos.

## Limitaciones y advertencias

- Es un modelo base, no instruct: no sigue instrucciones de forma natural ni responde con formato de chat; requiere few-shot, prompting cuidadoso o fine-tuning.
- Sin mecanismos de moderación: la model card original advierte que Mistral-7B no incluye guardrails, por lo que los filtros deben añadirse en la capa de aplicación.
- Riesgo de alucinación intrínseco a un LM de 7B; conviene anclar respuestas a fuentes externas en producción.
- Idioma: no hay información sobre idiomas soportados; el comportamiento multilingüe debe validarse empíricamente.
- Restricción de plataforma: el formato MLX solo se ejecuta en Apple Silicon con mlx-lm; no es directamente portable a CUDA ni a llama.cpp.
- La cuantización a 6 bits introduce una pérdida de fidelidad medible (KL 0,001082 en WikiText-2, top-1 98,26 %); para aplicaciones muy sensibles puede requerirse la variante de 8 bits.
- Si se desea usar en producción, la licencia Apache 2.0 permite uso comercial, pero no hay garantías de soporte del autor de la cuantización.

## Enlaces

- [Xylolabs/Mistral-7B-v0.3-MLX-6bit en Hugging Face](https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-6bit)
- [modelo base mistralai/Mistral-7B-v0.3](https://huggingface.co/mistralai/Mistral-7B-v0.3)
- [ml-explore/mlx-lm](https://github.com/ml-explore/mlx-lm)
- [Model Zoo run guide](https://modelzoo.xylolabs.com/m/mistral-7b-v0.3-mlx-6bit/)
- [Xylolabs/Mistral-7B-v0.3-MLX-8bit](https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-8bit)
- [Xylolabs/Mistral-7B-v0.3-MLX-4bit](https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-4bit)
- [Xylolabs/Mistral-7B-v0.3-MLX-3bit](https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-3bit)
- [mistral-inference](https://github.com/mistralai/mistral-inference)
- [Mistral-7B-v0.2](https://huggingface.co/mistralai/Mistral-7B-v0.2)
