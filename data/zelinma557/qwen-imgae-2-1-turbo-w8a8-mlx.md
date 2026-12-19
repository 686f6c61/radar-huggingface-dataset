# ZelinMa557/Qwen-Imgae-2.1-Turbo-w8a8-mlx

## Resumen

Qwen-Imgae-2.1-Turbo-w8a8-mlx es una conversión cuantizada en formato MLX del modelo de generación y edición de imagen Qwen/Qwen-Image-2.1-Turbo, publicada por el usuario ZelinMa557. No es una versión oficial de Qwen: se trata de un checkpoint derivado, cuantizado a int8 (W8A8) y empaquetado específicamente para Apple Silicon, pensado para ejecutarse con el motor de inferencia MegaQwen en macOS.

El repositorio combina tres componentes: un DiT (Diffusion Transformer) cuantizado a W8A8 int8 con escalas fp32 por canal de salida, un codificador de texto y visión Qwen3-VL en formato nativo de mlx-vlm con cuantización afín agrupada de 8 bits (group_size 64), y un VAE en layout MLX sin cuantizar. El tamaño total del repositorio es de aproximadamente 17,4 GB (unos 16 GiB según la model card).

Es relevante porque permite ejecutar un modelo de generación de imagen de última generación en hardware Apple Silicon con memoria unificada, sin depender de CUDA ni de PyTorch. Sin embargo, no es un checkpoint de Diffusers y requiere el motor MegaQwen, además de una licencia de investigación no comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) cuantizado W8A8 int8 + codificador Qwen3-VL (texto y visión) + VAE |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | DiT: int8 simétrico por canal de salida (W8A8, escalas fp32); text encoder: cuantización afín agrupada de 8 bits (group_size 64); VAE sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Qwen Research License Agreement (uso no comercial en investigación y evaluación) |
| Formato de pesos | safetensors en layout MLX (dit.safetensors, text_encoder/ en 2 shards, vae/) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen-Image-2.1-Turbo, un modelo de difusión para generación y edición de imagen. La conversión realizada por el autor fusiona capas lineales del DiT (q/k/v y gate/up) y las convierte a int8 simétrico por canal con escalas fp32, serializando el resultado en layout MLX. El codificador de texto y visión se re-guarda con mlx-vlm en layout MLX con cuantización afín de 8 bits agrupada (group_size 64, modo affine), repartido en dos shards. El VAE se re-guarda en layout MLX sin modificar los valores de los pesos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo técnicas de alineación como RLHF o DPO en el modelo original. La model card indica explícitamente que estos son pesos derivados cuantizados y que las salidas numéricas no serán idénticas bit a bit al modelo fuente en BF16. El motor MegaQwen incluye un camino rápido MPP que requiere macOS 26 o superior, Metal 4 y Xcode 26.

## Capacidades

- Generación de imagen texto-a-imagen (pipeline text-to-image).
- Edición de imagen (tag image-editing).
- Codificación de texto y visión mediante Qwen3-VL, lo que permite condicionamiento multimodal.
- Ejecución en Apple Silicon con memoria unificada, sin fallback a CPU ni CUDA.
- Inferencia acelerada mediante el motor MegaQwen (CLI, API Python y servicio HTTP local con `megaqwen serve`).
- Generación con número de pasos configurable (el ejemplo de la model card usa 8 pasos a 1024 píxeles).
- No se indica soporte de tool calling, agentes ni modos de razonamiento.

## Casos de uso

- Prototipado de generación de imagen en Mac: un desarrollador puede generar imágenes a 1024 píxeles con 8 pasos usando la CLI de MegaQwen, aprovechando la memoria unificada de un Mac con 32 GB o más.
- Edición de imagen local con privacidad: al ejecutarse íntegramente en Apple Silicon sin servicios en la nube, es adecuado para flujos donde las imágenes no deben salir del equipo.
- Investigación académica en modelos de difusión: la licencia de investigación permite evaluar y comparar el comportamiento de un DiT cuantizado a int8 frente al modelo BF16 original.
- Integración en aplicaciones de escritorio macOS: el servicio HTTP local (`megaqwen serve`) permite exponer la generación de imagen a una app nativa sin dependencias de CUDA.
- Evaluación de cuantización: útil para estudiar la pérdida de calidad de W8A8 int8 en DiT y de la cuantización afín de 8 bits en el codificador Qwen3-VL.
- Generación de recursos visuales en pipelines de diseño asistido por IA en entornos de investigación no comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al menos 32 GB de memoria unificada en Apple Silicon (requisito explícito de la model card). El repositorio ocupa aproximadamente 17,4 GB.
- GPU recomendadas: Apple Silicon (M-series) con macOS, Python ≥ 3.11 y `mlx>=0.32.4,<0.33`. El camino rápido MPP requiere macOS 26+, Metal 4 y Xcode 26.
- No hay fallback a CPU ni a CUDA: no es ejecutable en GPUs NVIDIA ni en entornos Linux.
- Opciones de despliegue: motor MegaQwen (CLI `megaqwen generate`, API Python y servicio HTTP `megaqwen serve`). No es compatible con Diffusers, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantización | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Imgae-2.1-Turbo-w8a8-mlx | Derivado MLX de Qwen-Image-2.1-Turbo | W8A8 int8 (DiT) + 8-bit afín (text encoder) | no disponible | Qwen Research (no comercial) | Hugging Face, requiere MegaQwen |
| Qwen/Qwen-Image-2.1-Turbo | Modelo original BF16 | Sin cuantizar | no disponible | Qwen Research (no comercial) | Hugging Face |
| Otros derivados MLX de modelos de imagen | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia Qwen Research: uso exclusivamente no comercial en investigación y evaluación; el uso comercial requiere licencia separada de Qwen. No debe describirse como modelo open source ni implicar disponibilidad comercial.
- No es un checkpoint de Diffusers: no se puede cargar con `QwenImage21Pipeline.from_pretrained(...)` ni con pipelines PyTorch/CUDA. Los archivos `model_index.json` y `transformer_config.json` son solo metadatos.
- Requiere macOS en Apple Silicon con al menos 32 GB de memoria unificada; no hay soporte para CPU ni CUDA.
- Al ser pesos derivados cuantizados, las salidas numéricas no son idénticas bit a bit al modelo BF16 original, con posible pérdida de calidad.
- El archivo `quant.json` en la raíz es metadato heredado y no lo lee el motor de inferencia.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible.
- Idiomas soportados: no disponibles.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ZelinMa557/Qwen-Imgae-2.1-Turbo-w8a8-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Repositorio fuente de MegaQwen: no disponible en la información proporcionada
- Paper, blog o demo: no disponibles en la información proporcionada
