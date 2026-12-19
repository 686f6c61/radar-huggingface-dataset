# Xylolabs/Ornith-1.5-35B-A3B-MLX-3bit

## Resumen

Ornith-1.5-35B-A3B-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo ornith-ai/Ornith-1.5-35B-A3B, publicada por Xylolabs para su uso con la librería `mlx-lm` en hardware Apple Silicon. El modelo base es un miembro de tamaño medio de la familia Ornith-1.5, un mixture-of-experts (MoE) que activa aproximadamente 3B parámetros por token sobre un total de 35B, construido sobre Qwen3.5 y orientado a tareas de codificación y agentes.

La cuantización emplea OBS (optimal brain surgeon) y reduce el peso del repositorio a 16,7 GB, lo que permite ejecutar un MoE de 35B en equipos con memoria unificada limitada. Según la model card, mantiene una concordancia top-1 del 86,13 % en WikiText-2 y del 89,66 % en chat respecto al modelo en BF16, con una divergencia KL de 0,109 y 0,082 respectivamente.

Su relevancia radica en que ofrece una alternativa de despliegue local en macOS para un modelo con capacidades agenticas y de programación, con licencia MIT y sin necesidad de GPUs dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, basada en Qwen3.5 (`qwen3_5_moe`) |
| Parametros totales | 35B (según denominación del modelo; recuento no verificado) |
| Parametros activos | ~3B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3 bits (OBS), formato MLX |
| Idiomas soportados | No disponible |
| Licencia | MIT (modelo base construido sobre Qwen3.5, Apache-2.0) |
| Formato de pesos | MLX safetensors (16,7 GB) |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-35B-A3B es un mixture-of-experts derivado de Qwen3.5 y Gemma4, según la model card, con preentrenamiento continuado, mid-training y post-training adicionales. La familia Ornith-1.5 amplía el bucle de auto-mejora de Ornith-1.0 optimizando conjuntamente la generación de tareas, la construcción de scaffolds y los rollouts de soluciones mediante reinforcement learning, en lugar de depender de un conjunto fijo de tareas curadas manualmente.

La versión aquí descrita es una cuantización de 3 bits realizada por Xylolabs con el método OBS sobre el checkpoint `10fbf86fed7e` del modelo base. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni detalles de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés (pipeline `text-generation`, tag `conversational`).
- Codificación y tareas agenticas: la model card indica que supera a Qwen3.6-35B-A3B en todos los benchmarks de coding y agentic evaluados.
- Razonamiento multi-paso y uso de herramientas (scaffolds y rollouts propios del entrenamiento con RL).
- Capacidad multilingüe: no disponible (no se especifican idiomas).
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente de programación local en macOS: con 16,7 GB de pesos en 3 bits, el modelo puede ejecutarse en Macs con memoria unificada de 24-32 GB mediante `mlx-lm`, ofreciendo generación de código y explicaciones sin conexión a la nube.
- Agentes de terminal y automatización de shell: los resultados en Terminal-Bench 2.1 (67,8) sugieren idoneidad para tareas de línea de comandos y scripting multi-paso, integrándose en flujos de trabajo locales con `mlx_lm.generate`.
- Prototipado de agentes con tool calling: el entrenamiento con scaffolds y rollouts RL favorece el razonamiento multi-paso y el uso de herramientas, útil para construir agentes de investigación o automatización de tareas.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas KL y top-1 frente a BF16, útil para estudios de degradación por cuantización en entornos de investigación.
- Desarrollo en entornos con memoria limitada: la variante de 3 bits está pensada explícitamente para configuraciones con poca memoria, permitiendo probar un MoE de 35B donde las versiones de 6 u 8 bits no caben.
- Educación y experimentación: licencia MIT y formato MLX facilitan su uso en docencia e investigación sobre MoE y cuantización en Apple Silicon.

## Benchmarks y rendimiento

Resultados de la cuantización 3 bits frente a BF16 (medidos en NVIDIA H200 con `mlx-lm`):

| Metrica | 3-bit | BF16 |
|---|---|---|
| Tamano (GB) | 16,696 | — |
| WikiText-2 KL | 0,108708 | — |
| WikiText-2 top-1 | 86,13 % | — |
| Chat KL | 0,082174 | — |
| Chat top-1 | 89,66 % | — |
| Held-out KL | 0,114123 | — |
| Held-out top-1 | 86,49 % | — |
| Answer check | 38/40 | 38/40 |

Benchmarks del modelo base (Ornith-1.5-35B-A3B) frente a alternativas, según la model card:

| Benchmark | Ornith-1.5-35B-A3B | Ornith-1.0-35B-A3B | Qwen3.6-35B-A3B |
|---|---|---|---|
| Terminal-Bench 2.1 (Terminus-2) | 67,8 | 64,2 | No disponible en el extracto |

La model card indica además que el modelo supera a Gemma-4-31B y Muse-Glimmer-30B en agentic coding, pero los valores concretos no están incluidos en el extracto disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~16,7 GB de pesos en 3 bits más overhead de contexto y KV cache; se recomienda al menos 24 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada suficiente; la cuantización está orientada a `mlx-lm`. La medición de precisión se realizó en NVIDIA H200, pero el formato MLX está pensado para Apple Silicon.
- Cabe en GPU consumer: sí, en Macs con 24 GB o más de memoria unificada; no está orientado a GPUs NVIDIA/AMD consumer por el formato MLX.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate --model Xylolabs/Ornith-1.5-35B-A3B-MLX-3bit --prompt "Hello"`). Otras herramientas como vLLM, llama.cpp, Ollama o TGI no están soportadas para este formato según la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-MLX-3bit | 35B (3B activos) | No disponible | MIT | MLX 3-bit | 16,7 GB, orientado a Apple Silicon |
| Ornith-1.5-35B-A3B-MLX-4bit | 35B (3B activos) | No disponible | MIT | MLX 4-bit | 21,4 GB, mejor fidelidad (top-1 90,73 % WikiText-2) |
| Ornith-1.5-35B-A3B-MLX-8bit | 35B (3B activos) | No disponible | MIT | MLX 8-bit | 36,8 GB, top-1 93,62 % WikiText-2 |
| Qwen3.6-35B-A3B | 35B (3B activos) | No disponible | No disponible | No disponible | Referencia en benchmarks del modelo base; inferior en coding/agentic según la model card |

## Limitaciones y advertencias

- La cuantización de 3 bits introduce degradación medible: la concordancia top-1 cae a 86,13 % en WikiText-2 y la KL aumenta a 0,109 frente al BF16. La propia model card advierte que está por debajo de 4,5 bpw y destinada a configuraciones con memoria limitada.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni tasas de alucinación en la información disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no especificados; la model card no detalla cobertura multilingüe.
- Restricciones de licencia: MIT para la cuantización, pero el modelo base se construye sobre Qwen3.5 (Apache-2.0); conviene revisar `UPSTREAM_QWEN_LICENSE` y `NOTICE` del repositorio.
- Compatibilidad: el formato MLX limita el despliegue a Apple Silicon; no es directamente utilizable en GPUs NVIDIA/AMD sin conversión.
- Longitud de contexto no disponible: no se puede garantizar el rendimiento en conversaciones o documentos largos.
- El recuento de parámetros no está verificado (según la información de Hugging Face) y no debe usarse para inferir tamaño de pesos o VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-3bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Variante 8-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-4bit
- Blog de Ornith: https://ornith.ai/ornith_1_5.html
- Blog alternativo: https://deep-reinforce.com/ornith.html
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
