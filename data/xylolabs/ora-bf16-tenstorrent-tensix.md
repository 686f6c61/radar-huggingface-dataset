# Xylolabs/Ora-BF16-Tenstorrent-Tensix

## Resumen

Ora-BF16-Tenstorrent-Tensix es un empaquetado cuantizado de los pesos del modelo Amazon-FAR/Ora-BF16 para su ejecución en aceleradores Tenstorrent Tensix (Wormhole y Blackhole) mediante el stack tt-metal y ttnn. Ora es un modelo vision-language-action (VLA) de 9B parámetros, derivado de Qwen3.5-9B, que combina visión y lenguaje con tokens de acción para controlar dos brazos robóticos a 30 Hz. El empaquetado lo realiza el proyecto comunitario Xylolabs.

El problema que resuelve este checkpoint es llevar el modelo de referencia a hardware Tenstorrent, que no acelera de forma nativa FP8 ni NVFP4, usando formatos de bloque flotante propios del silicio Tensix: `bfloat8_b` y `bfloat4_b`. Se publican dos variantes: BFP4 (8,941 GB de pesos) y BFP8 (12,397 GB de pesos), manteniendo intactos los 333 tensores del codificador visual, `embed_tokens`, `lm_head`, las normalizaciones y los ficheros del tokenizador de acciones.

Es relevante porque permite desplegar inferencia de un VLA de 9B en hardware no NVIDIA con una degradación controlada de calidad (KL media de 0,0514 en BFP4 y 0,00123 en BFP8 frente al original en BF16) y con pesos de tamaño reducido, lo que facilita simulaciones robóticas y pipelines de bajo consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, con atención y capas DeltaNet (base Qwen3.5-9B) |
| Parametros totales | 9B (según model card del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b y bfloat8_b (block floating point Tensix); tensores no cuantizados en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados para Tensix (carpetas `bfp4-packed/`, `bfp8-packed/`); descompresión a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo base Ora-BF16 es un VLA de 9B parámetros basado en Qwen3.5-9B. Su arquitectura combina bloques de atención con capas DeltaNet (un mecanismo de estado lineal), un codificador visual con 333 tensores y un tokenizador de acciones que emite comandos de control robótico a 30 Hz para dos brazos. El repositorio original exporta el checkpoint de política en BF16, incluyendo el procesador de cámara y los tokenizadores de texto y acción.

El empaquetado Tensix aplica cuantización de bloque flotante: en BFP4 las capas de atención, DeltaNet (con `in_proj_a`/`in_proj_b` en `bfloat8_b`) y MLP usan `bfloat4_b`, mientras que el resto permanece en BF16/FP32; en BFP8 esas mismas capas usan `bfloat8_b`. No se publican detalles del entrenamiento (número de tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto y razonamiento en inglés y otros idiomas no especificados.
- Comprensión de imagen y texto (pipeline `image-text-to-text`).
- Control robótico de dos brazos mediante tokens de acción dedicados a 30 Hz.
- Condicionamiento a entradas de cámara a través del codificador visual y el procesador de cámara.
- Capacidades conversacionales de Qwen3.5-9B (razonamiento, código, matemáticas) heredadas del modelo base.
- Soporte de tool calling / function calling: no disponible (no se especifica en el repositorio).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de audio o thinking mode: no disponible en la documentación.

## Casos de uso

- Investigación en robótica simulada: usar Ora en simuladores físicos (MuJoCo, Isaac) para generar traysectorias de control de dos brazos; el modelo emite acciones a 30 Hz desde visión y texto.
- Prototipado de manipulación con dos brazos: integrar el modelo en un lazo de control por cámara con hardware Tenstorrent Wormhole/Blackhole sin depender de GPU NVIDIA.
- Evaluación de cuantización: comparar BFP4 frente a BFP8 con la tabla de KL publicada para decidir la variante según coste de memoria y calidad.
- Despliegue en entornos con memoria limitada: la variante BFP4 ocupa 8,941 GB de pesos, apta para placas Tenstorrent con memoria moderada.
- Referencia frente a otros formatos: usar los checkpoints GGUF, NVFP4 y MLX (3/4/6/8 bits) del mismo autor para comparar calidad y consumo entre plataformas.
- Investigación de VLA open source: reproducir experimentos sobre el modelo base Ora-BF16 con pesos empaquetados que preservan codificador visual, `embed_tokens` y `lm_head`.
- Generación de código para control: aprovechar las capacidades de Qwen3.5-9B para escribir scripts de control robótico que luego valida el modelo en modo VLA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card publica métricas de fidelidad de cuantización frente al original en BF16 (KL por conjunto y Top-1):

| Variante | Tamano de pesos | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs BFP4 | 8,941 GB | 0,055200 | 0,055810 | 0,043089 | 0,051366 | 89,31% |
| Xylolabs BFP8 | 12,397 GB | 0,001355 | 0,001091 | 0,001244 | 0,001230 | 98,20% |

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix (Wormhole, Blackhole) con tt-metal y ttnn.
- VRAM/memoria: 8,941 GB (BFP4) o 12,397 GB (BFP8) solo en pesos; el total en memoria debe incluir activaciones y buffers.
- GPU NVIDIA: no es el destino, pero las variantes GGUF y NVFP4 del mismo autor sirven para ese caso.
- Consumer GPU: no aplica para este formato Tenstorrent.
- Despliegue: `tensix-runner` (compilación de kernels en el primer arranque) y descompresión a BF16 con `tensix_bfp.packed unpack`.
- Latencia y throughput: no disponibles; se indica que el primer arranque compila kernels y tarda más, sin cifras de tokens/s ni Hz medidos en el checkpoint empaquetado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Ora-BF16-Tenstorrent-Tensix (BFP4/BFP8) | 9B | no disponible | Tensix tt-metal | Apache 2.0 | HF |
| Amazon-FAR/Ora-BF16 | 9B | no disponible | Safetensors BF16 | Apache 2.0 | HF |
| Xylolabs Ora-BF16-GGUF | 9B | no disponible | GGUF | Apache 2.0 | HF |
| Xylolabs Ora-BF16-NVFP4 | 9B | no disponible | NVFP4 | Apache 2.0 | HF |
| Xylolabs Ora-BF16-MLX (3/4/6/8 bits) | 9B | no disponible | MLX | Apache 2.0 | HF |

No se dispone de comparativas cuantitativas con otros VLA de terceros en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación inherente al modelo base lingüístico; no se han publicado evaluaciones específicas para este checkpoint.
- Sesgos conocidos: no disponibles.
- Longitud de contexto e idiomas soportados no especificados.
- La variante BFP4 reduce la calidad de forma apreciable (Mean KL 0,0514, Top-1 89,31%); usar con precaución en tareas de control robótico sensible.
- El formato requiere el stack tt-metal/ttnn y las herramientas `tensix-runner` y `tensix_bfp`; no es compatible con vLLM, llama.cpp ni Ollama sin conversión previa.
- Es un proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia Apache 2.0: permite uso comercial con atribución; revisar LICENSE y NOTICE del repositorio.
- El primer arranque compila kernels y puede tardar considerablemente; advertencia relevante para pipelines de producción.

## Enlaces

- [Xylolabs/Ora-BF16-Tenstorrent-Tensix (Hugging Face)](https://huggingface.co/Xylolabs/Ora-BF16-Tenstorrent-Tensix)
- [Model Zoo run guide](https://modelzoo.xylolabs.com/m/ora-bf16-tenstorrent-tensix/)
- [Amazon-FAR/Ora-BF16](https://huggingface.co/Amazon-FAR/Ora-BF16)
- [Xylolabs/Ora-BF16-GGUF](https://huggingface.co/Xylolabs/Ora-BF16-GGUF)
- [Xylolabs/Ora-BF16-NVFP4](https://huggingface.co/Xylolabs/Ora-BF16-NVFP4)
- [Xylolabs/Ora-BF16-MLX-8bit](https://huggingface.co/Xylolabs/Ora-BF16-MLX-8bit)
- [Xylolabs/Ora-BF16-MLX-4bit](https://huggingface.co/Xylolabs/Ora-BF16-MLX-4bit)
- [tensix-bfp-gptq (GitHub)](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [Repositorio amazon-far/Ora](https://github.com/amazon-far/Ora)
- [Sitio del proyecto Ora](https://ora-omni.github.io)
- [Demo en Hugging Face Spaces](https://huggingface.co/spaces/Amazon-FAR/Ora)
- [Colección de checkpoints Ora](https://huggingface.co/collections/Amazon-FAR/ora-6b20afcb4bc1fc17457e350c)
- [Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B)
