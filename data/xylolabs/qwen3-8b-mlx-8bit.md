# Xylolabs/Qwen3-8B-MLX-8bit

## Resumen

Qwen3-8B-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo Qwen/Qwen3-8B, publicada por Xylolabs. El modelo base Qwen3-8B es un transformer decoder-only de la familia Qwen3 de Alibaba, con modo de razonamiento activado por defecto (etiquetas think) y capacidad de desactivarlo para respuestas directas. Esta versión está pensada para ejecutarse en Apple Silicon mediante la librería `mlx-lm` sobre el framework MLX.

El repositorio ocupa 8,70 GB y mantiene una fidelidad muy alta respecto al modelo en BF16: la divergencia KL en WikiText-2 es de 0,000602 con un 98,82 % de coincidencia top-1, y en el conjunto de chat la KL baja a 0,000565 con un 99,10 % de top-1. Es una opción práctica para desplegar Qwen3-8B en Macs con memoria unificada suficiente sin renunciar apenas a calidad frente al modelo original.

La licencia es Apache 2.0, heredada del modelo base, lo que permite uso comercial. La cuantización la realiza un tercero (Xylolabs), no el equipo de Qwen, por lo que conviene revisar el archivo NOTICE del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), cuantizado a 8 bits en formato MLX |
| Parametros totales | 8B (modelo base Qwen/Qwen3-8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8 bits (existen variantes de 3, 4 y 6 bits del mismo autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento del Qwen3-8B original. La arquitectura subyacente es un transformer decoder-only denso de 8.000 millones de parámetros, con soporte de modo de razonamiento (etiquetas think) activado por defecto y desactivable mediante configuración de plantilla de chat (`enable_thinking: false`). No se dispone de detalles sobre el proceso de entrenamiento del modelo base en la información proporcionada (número de tokens, composición del dataset, uso de RLHF o DPO).

La innovación de esta publicación concreta es la cuantización a 8 bits en MLX realizada por Xylolabs, con métricas de fidelidad publicadas frente al modelo en BF16. Según la model card, la cuantización preserva prácticamente intacta la distribución de salida: KL de 0,000602 en WikiText-2, 0,000565 en chat y 0,000502 en un conjunto held-out, con coincidencia top-1 superior al 98,8 % en los tres casos. El autor publica además variantes de 3, 4 y 6 bits con sus propias métricas de degradación.

## Capacidades

- Generación de texto conversacional y de propósito general, heredada del modelo base Qwen3-8B.
- Modo de razonamiento (etiquetas think) activado por defecto; puede desactivarse para respuestas directas.
- Razonamiento multi-paso y resolución de problemas, sujeto a las capacidades del modelo base.
- Generación de código y matemáticas, según las capacidades del Qwen3-8B original (no se detallan en la información disponible).
- Soporte de tool calling / function calling: no confirmado en la información proporcionada para esta cuantización.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Ejecución nativa en Apple Silicon mediante `mlx-lm` (versión 0.32.2 recomendada en la model card).

## Casos de uso

- Asistente conversacional local en Mac: ejecutable con `mlx_lm.chat` en equipos Apple Silicon con memoria unificada suficiente (el repo pesa 8,70 GB), sin depender de servicios en la nube.
- Generación de texto por línea de comandos: `mlx_lm.generate` permite integrar el modelo en scripts y pipelines locales de procesamiento de texto.
- Prototipado de aplicaciones de IA en macOS: al usar MLX, se aprovecha la GPU integrada de Apple Silicon para desarrollo e iteración rápida con un modelo de 8B.
- Evaluación comparativa de cuantizaciones: el autor publica métricas KL y top-1 frente a BF16 y frente a sus variantes de 3, 4 y 6 bits, útil para elegir el equilibrio calidad/memoria.
- Investigación sobre fidelidad de cuantización: los datos de KL y top-1 en WikiText-2, chat y held-out sirven como referencia reproducible para estudiar el impacto de la cuantización a 8 bits.
- Razonamiento con modo think en entornos privados: al poder activar o desactivar el razonamiento mediante la plantilla de chat, se puede usar para tareas que requieren cadena de pensamiento sin salir del equipo local.

## Benchmarks y rendimiento

Métricas de fidelidad de la cuantización frente al modelo en BF16, publicadas en la model card:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8,70 GB | 0,000602 | 98,82 % | 0,000565 | 99,10 % | 0,000502 | 99,06 % |
| Xylolabs MLX 6-bit | 6,655 GB | 0,002370 | 97,91 % | - | - | 0,001966 | 98,27 % |
| Xylolabs MLX 4-bit | 4,716887 GB | 0,051408 | 89,490 % | 0,035699 | 93,127 % | 0,041108 | 91,873 % |
| Xylolabs MLX 3-bit | 4,419 GB | 0,115225 | 86,42 % | - | - | 0,096281 | 87,94 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 8,70 GB en disco; en Apple Silicon se usa memoria unificada, por lo que se recomienda un equipo con al menos 16 GB de memoria unificada para dejar margen al contexto y al sistema.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No está pensado para GPUs NVIDIA, ya que el formato es MLX.
- Cabe en consumer hardware: sí, en Macs con memoria unificada de 16 GB o superior; en equipos con 8 GB es ajustado.
- Opciones de despliegue: `mlx-lm` (versión 0.32.2 según la model card), con los comandos `mlx_lm.generate` y `mlx_lm.chat`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-MLX-8bit | 8B | no disponible | MLX, 8 bits | Apache 2.0 | KL 0,000602 en WikiText-2; 98,82 % top-1 |
| Xylolabs/Qwen3-8B-MLX-6bit | 8B | no disponible | MLX, 6 bits | Apache 2.0 | 6,655 GB; KL 0,002370; 97,91 % top-1 |
| Xylolabs/Qwen3-8B-MLX-4bit | 8B | no disponible | MLX, 4 bits | Apache 2.0 | 4,72 GB; KL 0,051408; 89,490 % top-1 |
| Xylolabs/Qwen3-8B-MLX-3bit | 8B | no disponible | MLX, 3 bits | Apache 2.0 | 4,42 GB; KL 0,115225; 86,42 % top-1 |
| Qwen/Qwen3-8B (base) | 8B | no disponible | safetensors BF16 | Apache 2.0 | Modelo de referencia sin cuantizar |

La comparativa se limita a las variantes del mismo autor y al modelo base, que son los datos disponibles. No se dispone de comparación con cuantizaciones GGUF u otras alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización de terceros (Xylolabs) sobre Qwen/Qwen3-8B; la responsabilidad sobre el modelo base recae en el equipo de Qwen.
- La cuantización a 8 bits introduce una degradación mínima pero no nula (KL de 0,000602 en WikiText-2); para tareas sensibles conviene validar frente al modelo en BF16.
- El formato MLX solo es ejecutable en Apple Silicon; no es portable a GPUs NVIDIA ni a entornos Linux con CUDA sin reconversión.
- Riesgo de alucinación y sesgos: no se documentan en la información proporcionada; deben asumirse los del modelo base Qwen3-8B.
- Idiomas soportados: no disponibles en la información proporcionada, por lo que no se puede confirmar el rendimiento multilingüe.
- Longitud de contexto: no disponible en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el archivo NOTICE del repositorio por las condiciones de la conversión y cuantización.
- El modo de razonamiento está activado por defecto; en producción puede aumentar la latencia y el consumo de tokens si no se desactiva explícitamente.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-3bit
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-8b-mlx-8bit/
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Framework MLX: https://github.com/ml-explore/mlx
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
