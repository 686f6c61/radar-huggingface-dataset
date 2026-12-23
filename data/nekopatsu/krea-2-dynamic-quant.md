# NekoPatsu/Krea-2-Dynamic-Quant

## Resumen

Krea-2 Dynamic Quant es un conjunto de cuantizaciones de precisión mixta del modelo de generación de imágenes Krea-2 Turbo (12.2B parámetros, 24.48 GiB en BF16 nativo), publicado por el usuario NekoPatsu. El modelo base es Krea-2, desarrollado por Krea y distribuido en formato ComfyUI por Comfy-Org; esta ficha cubre específicamente las versiones cuantizadas orientadas a inferencia en GPUs de consumo.

La propuesta técnica combina rotación Hadamard ConvRot-256, GPTQ calibrado en BF16 con SafeD008 y una asignación de sensibilidad end-to-end mediante replay de cola sobre 28 bloques (métrica Δv), con layouts nativos A8 de comfy-kitchen. Se ofrecen dos niveles: `int-compact` (7.500 GiB, pensado para GPUs de 12 GB sin offload) e `int-compact_plus` (8.900 GiB, orientado a máxima fidelidad cercana a BF16). Ambos evitan capas W3 y W4A4, manteniendo activaciones INT8 completas en las 224 lineales de los bloques DiT.

Su relevancia actual radica en que permite ejecutar un modelo text-to-image de 12.2B parámetros en tarjetas de 12 GB con tiempos de ~7.3–7.7 s por imagen a 1024×1024 en 8 pasos, con métricas de fidelidad frente a BF16 publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con atención GQA 4:1, bloques con `wk`/`wv`, `wo` y `mlp.down`; cuantización GPTQ con rotación Hadamard ConvRot-256 |
| Parametros totales | 12.2B (modelo base Krea-2 Turbo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image; no se especifica ventana de tokens del text encoder) |
| Tipos de cuantizacion | INT8 (W8A8), W6A8 (g=64), W5A8 (g=64), W4A8 (g=32); sin W3 ni W4A4 |
| Idiomas soportados | No disponible (prompts evaluados en inglés) |
| Licencia | other |
| Formato de pesos | safetensors (compatible con ComfyUI y Forge-Neo) |

Tamaños de los ficheros publicados:

| Fichero | Tamaño | % respecto a BF16 |
|---|---|---|
| `krea2_turbo-int-compact.safetensors` | 7.500 GiB | 30.6% |
| `krea2_turbo-int-compact_plus.safetensors` | 8.900 GiB | 36.4% |
| Referencia BF16 nativa | 24.478 GiB | 100% |

## Arquitectura y entrenamiento

El modelo base es un Diffusion Transformer (DiT) de 12.2B parámetros con atención de tipo GQA en proporción 4:1, con capas especialmente sensibles identificadas como `wk`, `wv`, `wo` y `mlp.down`. La cuantización se construye con GPTQ calibrado en BF16 (SafeD008) y una rotación Hadamard ConvRot-256 aplicada antes de cuantizar, junto con una asignación de precisión por capa basada en sensibilidad Δv medida mediante replay de cola end-to-end sobre 28 bloques. Las capas más sensibles se mantienen en W8A8 y las menos sensibles se comprimen hasta W4A8 con grupo 32.

El reparto de precisión difiere entre los dos niveles: `int-compact` usa 1 capa W8A8, 53 W6A8(g=64), 89 W5A8(g=64) y 81 W4A8(g=32), con `txtfusion`/`tproj` en W8A8; `int-compact_plus` usa 18 W8A8, 100 W6A8(g=64), 74 W5A8(g=64) y 32 W4A8(g=32), con `txtfusion`/`tproj` en BF16. No se emplean ramas SVDQ de bajo rango ni plugins adicionales, y las activaciones permanecen en INT8 (A8) en las 224 lineales de los bloques DiT. No se detallan datos de entrenamiento del modelo base original (número de tokens, composición del dataset ni si hubo RLHF/DPO), ya que esta ficha cubre únicamente la cuantización.

## Capacidades

- Generación de imágenes text-to-image (pipeline `text-to-image`).
- Resolución nativa de trabajo 1024×1024 con 8 pasos de muestreo (Euler, Simple, CFG 1.0, Shift 1.15).
- Compatibilidad con ComfyUI (requiere `comfy-kitchen >= 0.2.43`) y SD WebUI Forge-Neo.
- Integración con text encoder VL externo (Qwen3-VL-4B en variantes cuantizadas del mismo autor) y VAE estándar `qwen_image_vae.safetensors`.
- Soporte opcional de decodificación directa 2K mediante el Pixel Decoder del mismo autor.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multimodalidad de entrada más allá del text encoder VL.

## Casos de uso

- Generación de imágenes en GPUs de 12 GB: `int-compact` (7.500 GiB, 8.10 GiB de pico) permite carga 100% residente sin offload en RTX 3060 12G, RTX 4070 y RTX 4070 Ti, con ~7.3–7.7 s por imagen a 1024×1024 y 8 pasos.
- Producción con fidelidad cercana a BF16: `int-compact_plus` (8.900 GiB) ofrece 24.00 dB de PSNR frente a la referencia BF16 en prompts en inglés, adecuado cuando la fidelidad visual prima sobre el ahorro de VRAM, en GPUs de 16 GB o 24 GB.
- Iteración rápida en ComfyUI: los layouts A8 nativos y la ausencia de plugins adicionales simplifican el flujo de trabajo en ComfyUI con `comfy-kitchen`, reduciendo fricción de instalación frente a alternativas con ramas SVDQ.
- Despliegue en estaciones de trabajo con Forge-Neo: integración directa en SD WebUI Forge-Neo para flujos de generación interactiva con LoRAs adicionales, aprovechando el margen de VRAM de `int-compact`.
- Evaluación comparativa de técnicas de cuantización: los datos publicados (PSNR, latencia, VRAM pico) permiten reproducir la comparación frente a SVDQuant W4A4 (r64 y r256-act) en el mismo hardware.
- Pipeline de generación de imágenes con tipografía en inglés: el autor reporta evaluación en prompts de tipografía inglesa, retratos fotorrealistas, arquitectura y fotografía de producto, ámbitos donde el modelo mantiene métricas de fidelidad publicadas.

## Benchmarks y rendimiento

Datos publicados por el autor, evaluados a 1024×1024, 8 pasos Euler + Simple, CFG 1.0, Shift 1.15, SDPA en PyTorch, sobre 16 prompts en inglés (8 vistos + 8 estrictamente no vistos) frente a BF16 nativo de 24.48 GiB:

| Modelo | Tamaño | Velocidad 8 pasos (RTX 4070) | VRAM pico | PSNR EN-16 vs BF16 | Unseen-8 | Std / Min | Latent Cos | MAE |
|---|---|---|---|---|---|---|---|---|
| BF16 nativo (referencia) | 24.478 GiB | 13.45 s (streamed) | — | ∞ | — | — | 1.0000 | 0.00 |
| SVDQ-r64 (W4A4) | 7.904 GiB | 6.25 s | 7.99 GiB | 16.13 dB | 15.34 | 2.48 / 10.58 | 0.8508 | 25.13 |
| SVDQ-r256-act (W4A4) | 9.104 GiB | 6.02 s | 9.23 GiB | 16.77 dB | 16.58 | 2.00 / 13.25 | 0.8685 | 22.45 |
| `int-compact` | 7.500 GiB | 7.26–7.71 s | 8.10 GiB | 20.33 dB | 19.29 | 3.30 / 15.16 | 0.9328 | 13.01 |
| `int-compact_plus` | 8.900 GiB | 7.22 s (full) | 9.28–9.51 GiB | 24.00 dB | 22.02 | 4.11 / 17.73 | 0.9673 | 8.37 |

El autor indica `all_finite = True` en todas las muestras evaluadas.

## Requisitos de hardware

- GPU NVIDIA Turing (SM 7.5) o superior con CUDA; se recomiendan RTX 30/40. Los kernels INT8 TensorCore requieren CUDA.
- `int-compact` (7.500 GiB): pico de 8.10 GiB, cabe 100% residente en GPUs de 12 GB (RTX 3060 12G, RTX 4070, RTX 4070 Ti) sin offload; ~7.3–7.7 s/imagen a 1024×1024.
- `int-compact_plus` (8.900 GiB): pico de 9.28–9.51 GiB; en 16 GB o 24 GB corre a ~7.22 s/imagen sin offload; en 12 GB Windows con Forge-Neo puede requerir offload de ~230 MB salvo ajuste de `--reserve-vram`.
- Componentes auxiliares: text encoder Qwen3-VL-4B en variantes `int-quality` (4.14 GiB), `int-fast` (3.18 GiB) o `int-compact` (2.74 GiB); VAE `qwen_image_vae.safetensors` (242 MiB) o Pixel Decoder (25–61 MiB).
- Opciones de despliegue: ComfyUI con `comfy-kitchen >= 0.2.43`, SD WebUI Forge-Neo. No se documentan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de difusión).
- Throughput y latencia: ~7.2–7.7 s/imagen a 1024×1024 y 8 pasos en RTX 4070 según los datos del autor.

## Comparativa con modelos similares

| Modelo | Tamaño | PSNR vs BF16 (EN-16) | VRAM pico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `int-compact` (esta ficha) | 7.500 GiB | 20.33 dB | 8.10 GiB | other | Hugging Face (NekoPatsu) |
| `int-compact_plus` (esta ficha) | 8.900 GiB | 24.00 dB | 9.28–9.51 GiB | other | Hugging Face (NekoPatsu) |
| SVDQ-r64 (W4A4) | 7.904 GiB | 16.13 dB | 7.99 GiB | no disponible | referencia citada por el autor |
| SVDQ-r256-act (W4A4) | 9.104 GiB | 16.77 dB | 9.23 GiB | no disponible | referencia citada por el autor |
| Krea-2 Turbo BF16 nativo | 24.478 GiB | ∞ (referencia) | no disponible | other | Comfy-Org/Krea-2 |

No se dispone de comparativas con otros modelos text-to-image de la misma categoría (por ejemplo, FLUX o Qwen-Image) en la información proporcionada.

## Limitaciones y advertencias

- Licencia `other`: no se detallan los términos concretos de uso comercial; es necesario consultar la licencia del modelo base (Krea-2 / Comfy-Org) antes de usarlo en producción.
- La evaluación se realizó únicamente con prompts en inglés; no hay datos de rendimiento con otros idiomas.
- Los datos de fidelidad (PSNR, Latent Cos, MAE) son autoinformados por el autor y no han sido verificados de forma independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.
- Requiere CUDA y GPU NVIDIA Turing o superior; no se documenta soporte para ROCm, Apple Silicon ni CPU.
- Dependencia de `comfy-kitchen >= 0.2.43`; versiones anteriores pueden no cargar los layouts A8.
- En GPUs de 12 GB con Windows y Forge-Neo, `int-compact_plus` puede provocar offload parcial (~230 MB) si no se ajusta `--reserve-vram`.
- No se documentan sesgos conocidos ni tasas de alucinación específicas del modelo cuantizado.
- El modelo es text-to-image; no es adecuado para tareas de razonamiento, código o agentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NekoPatsu/Krea-2-Dynamic-Quant
- Modelo base (ComfyUI): https://huggingface.co/Comfy-Org/Krea-2
- Modelo base raw: krea/Krea-2-Raw (referenciado en metadatos, sin URL directa en la información disponible)
- Text encoder recomendado: https://huggingface.co/NekoPatsu/Qwen3-VL-4B-TextEncoder
- Pixel Decoder opcional: https://huggingface.co/NekoPatsu/QwenVAE-to-PixelDecoder
