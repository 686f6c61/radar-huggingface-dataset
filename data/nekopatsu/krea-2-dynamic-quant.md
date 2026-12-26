# NekoPatsu/Krea-2-Dynamic-Quant

## Resumen

Krea-2 Dynamic Quant es un conjunto de cuantizaciones de precisión mixta para los checkpoints Krea-2 Turbo y Krea-2 Raw (base), modelos de generación de texto a imagen de 12.200 millones de parámetros y 24,48 GiB en BF16. Lo desarrolla el usuario NekoPatsu como proyecto independiente, no como versión oficial de Krea, y se distribuye en formato safetensors para su uso directo en ComfyUI y Forge-Neo mediante el backend `comfy-kitchen`.

El problema que resuelve es la imposibilidad de ejecutar el modelo nativo en GPUs de consumo de 12 GB: los pesos BF16 no caben y obligan a descarga parcial de capas (offloading) con penalización severa de latencia. Las variantes `int-compact` (7,50 GiB) y `int-compact_plus` (8,90 GiB) reducen el peso al 30,6 % y al 36,4 % del BF16 respectivamente, manteniendo activaciones INT8 completas (A8) y sin ninguna capa W3 ni W4A4.

Su relevancia radica en el método de calibración: rotación Hadamard ConvRot-256, GPTQ calibrado en BF16 y asignación de precisión por sensibilidad de salida (`Δv` / `Δv_cfg`) sobre los 224 lineales de los bloques DiT. Según los datos del autor, `int-compact_plus` alcanza 24,00 dB de PSNR frente al BF16 en Turbo (20,33 dB con `int-compact`) y 26,02 dB en Raw, superando a las alternativas SVDQuant W4A4 de tamaño similar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con atención GQA 4:1 y bloques MLP; detalles internos no disponibles |
| Parámetros totales | 12.200 millones (12,2B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de texto a imagen) |
| Tipos de cuantización | INT8 (W8A8), W6A8(g=64), W5A8(g=64), W4A8(g=32), GPTQ; sin capas W3 ni W4A4 |
| Idiomas soportados | No disponible (prompts de texto; evaluado con 16 prompts en inglés) |
| Licencia | other (heredada de los checkpoints base; términos concretos no disponibles) |
| Formato de pesos | safetensors (`comfy-kitchen` A8) |

## Arquitectura y entrenamiento

La cuantización se aplica sobre la arquitectura DiT de Krea-2, con 224 capas lineales repartidas en los bloques del transformer de difusión. El autor destaca que se preservan a mayor precisión las capas especialmente sensibles: las proyecciones `wk / wv` con GQA 4:1, `wo` y `mlp.down`. La asignación de bits no es uniforme: en Turbo `int-compact` se combinan 1 capa W8A8, 53 W6A8(g=64), 89 W5A8(g=64) y 81 W4A8(g=32); en `int-compact_plus`, 18 W8A8, 100 W6A8(g=64), 74 W5A8(g=64) y 32 W4A8(g=32). En Raw se sigue la misma filosofía con calibración independiente.

El pipeline de cuantización consiste en rotación Hadamard ConvRot-256 (reduce valores atípicos antes de cuantizar), GPTQ calibrado con SafeD008 en BF16 y asignación de sensibilidad mediante replay end-to-end de la cola del denoising: `Δv` en Turbo de 8 pasos y `Δv_cfg` con doble rama en Raw (30 pasos, CFG 4.0). No se emplean ramas de baja categoría SVDQ ni recorte destructivo de activaciones A4. No hay datos sobre el entrenamiento original de Krea-2 Turbo (destilado a 8 pasos) o Raw (base sin destilar): número de tokens, composición del dataset o uso de RLHF son no disponibles.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) en resoluciones alrededor de 1024×1024.
- Dos modos de inferencia: Turbo destilado de 8 pasos con CFG 1.0 y Shift 1.15, y Raw sin destilar de 30 pasos con CFG 4.0.
- Compatible con ComfyUI y Forge-Neo mediante el plugin/backend `comfy-kitchen`.
- Acepta prompts complejos y multitema (la evaluación usa conjuntos "Seen" y "Unseen" de 16 prompts en inglés).
- Inferencia completamente residente en VRAM en GPUs de 12 GB, sin offloading, para la variante `int-compact`.
- No dispone de tool calling, function calling, capacidades de agente, visión ni audio documentadas.

## Casos de uso

- **Generación diaria en GPU de 12 GB**: usar `krea2_turbo-int-compact.safetensors` con 8 pasos en una RTX 4070 o RTX 3060 de 12 GB; el autor reporta ~7,3-7,7 s por imagen con 8,10 GiB de pico y cero offload, lo que permite iteración interactiva.
- **Pipelines de producción en ComfyUI**: integrar los checkpoints en un grafo ComfyUI con `Qwen3-VL-4B-Heretic-int-quality` y `qwen_image_vae` para renderizado automatizado de carátulas o ilustraciones a 1024×1024 en servidores de gama media.
- **Prototipado de máxima fidelidad al BF16 en recursos limitados**: emplear `int-compact_plus` (8,90 GiB, 24,00 dB PSNR en Turbo) cuando la fidelidad al modelo nativo prima sobre el consumo de memoria, por ejemplo en generación de assets finales.
- **Investigación sobre cuantización de modelos de difusión**: el repositorio expone precisiones mixtas y metodología de calibración reproducible (ConvRot-256, SafeD008 GPTQ, sensibilidad `Δv_cfg`), útil como referencia experimental para quienes estudian cuantización sub-8 bits en DiT.
- **Generación sin destilar en equipos de 12 GB**: `krea2_raw-int-compact.safetensors` (7,50 GiB) permite ejecutar el modo Raw de 30 pasos con CFG 4.0 completamente en VRAM, algo inviable con el BF16 de 24,48 GiB.
- **Automatización por lotes en servidores**: desplegar la variante Turbo con `comfy-kitchen` y SDPA para generar lotes de imágenes en colas de trabajo, aprovechando la ventana de ~7 s por imagen reportada en RTX 4070.
- **Evaluación comparativa de calidad**: los ficheros permiten comparar directamente PSNR, coseno latente y MAE frente a SVDQuant W4A4 con los mismos prompts y pasos, útil para decidir la cuantización en función del presupuesto de VRAM (12 GB frente a 16+ GB).

## Benchmarks y rendimiento

Los datos provienen de la model card y comparan PSNR frente al BF16 nativo a 1024×1024, con 16 prompts en inglés (8 vistos, 8 estrictamente no vistos).

Krea-2 Turbo (8 pasos, CFG 1.0, Shift 1.15, RTX 4070, SDPA):

| Variante | Tamaño | PSNR EN-16 | Unseen-8 | Cos. latente | MAE | Pico VRAM | Velocidad |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 nativo | 24,478 GiB | referencia | — | 1,0000 | 0,00 | — | 13,45 s (streamed) |
| SVDQ-Turbo-r64 (W4A4) | 7,904 GiB | 16,13 dB | 15,34 dB | 0,8508 | 25,13 | 7,99 GiB | 6,25 s |
| SVDQ-Turbo-r256-act (W4A4) | 9,104 GiB | 16,77 dB | 16,58 dB | 0,8685 | 22,45 | 9,23 GiB | 6,02 s |
| int-compact | 7,500 GiB | 20,33 dB | 19,29 dB | 0,9328 | 13,01 | 8,10 GiB | 7,26-7,71 s |
| int-compact_plus | 8,900 GiB | 24,00 dB | 22,02 dB | 0,9673 | 8,37 | 9,28-9,51 GiB | 7,22 s |

Krea-2 Raw (30 pasos, CFG 4.0):

| Variante | Tamaño | PSNR EN-16 | Unseen-8 | Cos. latente | MAE | Pico VRAM | Velocidad |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 nativo | 24,478 GiB | referencia | — | 1,0000 | 0,00 | — | 102,9 s (streamed) |
| SVDQ-Base-r256-act | 9,104 GiB | ~20,6 dB (inferido: +4,03 dB menos que compact) | — | — | — | — | — |
| int-compact | 7,499 GiB | 24,62 dB | 23,08 dB | 0,9807 | 8,02 | 8,09 GiB | no disponible |
| int-compact_plus | 8,899 GiB | 26,02 dB | 24,96 dB | 0,9871 | 6,10 | no disponible | no disponible |

No hay resultados de benchmarks estándar (MMLU, FID, CLIP-score, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM mínima**: ~8,1 GiB de pico para `int-compact` (Turbo y Raw) y ~9,3-9,5 GiB para `int-compact_plus` en Turbo, medidos por el autor con el workspace por defecto `COMFY_KITCHEN_INT4_INT8_WEIGHT_CHUNK_N=4096` (reducible ~100 MB con 1024/2048).
- **GPU objetivo**: GPUs consumer de 12 GB como la RTX 4070 (usada en todas las mediciones) o RTX 3060 12 GB; cabe con margen en 12 GB sin offloading.
- **BF16 de referencia**: 24,48 GiB exige GPUs de 24 GB o más (RTX 4090, A100, H100) o descarga por streaming.
- **Despliegue**: ComfyUI y Forge-Neo mediante `comfy-kitchen`; no se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI (son modelos de difusión, no de lenguaje).
- **Latencia y throughput**: ~7,2-7,7 s por imagen de 1024×1024 a 8 pasos en RTX 4070 con SDPA (Turbo); 102,9 s por imagen en BG16 Raw con streaming; velocidad de Raw cuantizado no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño | PSNR vs BF16 (Turbo, EN-16) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Krea-2 Dynamic Quant `int-compact` | 12,2B | 7,500 GiB | 20,33 dB | other | Hugging Face (NekoPatsu) |
| Krea-2 Dynamic Quant `int-compact_plus` | 12,2B | 8,900 GiB | 24,00 dB | other | Hugging Face (NekoPatsu) |
| SVDQuant W4A4 r64 | 12,2B | 7,904 GiB | 16,13 dB | no disponible | no disponible |
| SVDQuant W4A4 r256-act | 12,2B | 9,104 GiB | 16,77 dB | no disponible | no disponible |

Ninguna de las alternativas SVDQ citadas en la model card tiene detalles de licencia o repositorio en la información proporcionada; sus cifras se toman tal cual las reporta el autor de esta cuantización.

## Limitaciones y advertencias

- Cuantización no oficial: es un trabajo de terceros (NekoPatsu) sobre checkpoints de Krea, sin garantías de mantenimiento; el repositorio tiene 0 descargas y 3 likes en el momento de la consulta.
- Licencia "other": hereda términos de `krea/Krea-2-Raw` y `Comfy-Org/Krea-2`; no se dan detalles de uso comercial, por lo que deben revisarse los términos de los modelos base antes de producción.
- Pérdida de calidad medible: `int-compact` pierde ~3,7 dB de PSNR en Turbo y ~1,4 dB en Raw frente al BF16; `int-compact_plus` ~0,5 dB en Turbo y ~0,3 dB en Raw (aproximado por las cifras del autor). Detalles finos y texto en imágenes pueden degradarse más que la métrica media.
- Los benchmarks son PSNR, coseno latente y MAE frente a BF16, no evaluaciones humanas ni métricas de calidad percibida; el autor indica `all_finite = True` en todas las muestras, pero no se documentan fallos posibles en otros prompts.
- No se documenta el soporte multilingüe: la evaluación se hizo con prompts en inglés únicamente.
- Soporte limitado a ComfyUI y Forge-Neo con `comfy-kitchen`; otros runners o formatos (GGUF, diffusers) no están soportados por el autor.
- Riesgo de alucinación no aplica como modelo de texto a imagen, pero sí hay riesgo de artefactos, anatomía incorrecta o mala fidelidad al prompt, como en cualquier modelo de difusión; no se cuantifica.
- El modelo no expone etiquetas ni arquitectura interna de maneras completas (contexto, dataset, detalles GQA): no disponible en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/NekoPatsu/Krea-2-Dynamic-Quant
- Modelo base Turbo/Quant: https://huggingface.co/Comfy-Org/Krea-2
- Modelo base Raw: https://huggingface.co/krea/Krea-2-Raw
- README en chino: https://huggingface.co/NekoPatsu/Krea-2-Dynamic-Quant/blob/main/README_zh.md
