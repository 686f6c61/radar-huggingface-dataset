# SUSSYEATING/BAGEL-7B-MoT-ConvRot

## Resumen

BAGEL-7B-MoT ConvRot es una familia de checkpoints cuantizados de un solo archivo del modelo multimodal ByteDance-Seed/BAGEL-7B-MoT, publicada por el usuario SUSSYEATING para su uso en ComfyUI. BAGEL-7B-MoT es un modelo any-to-any de ByteDance que combina un transformer Qwen2 para comprensión y razonamiento con una cabeza de difusión para generación de imágenes, bajo una arquitectura Mixture-of-Transformers (MoT). Esta versión cuantizada comprime las 392 capas lineales acopladas del bloque MoT a cuatro anchos de bits distintos (INT8, INT6, INT4 e INT2), manteniendo el codificador visual SigLIP, los conectores, las cabezas VAE y los embeddings en BF16.

La relevancia de esta publicación es práctica: reduce el peso del modelo desde 29,21 GB en BF16 hasta 7,20 GB en INT2, lo que permite ejecutar generación y edición de imágenes con razonamiento textual en GPUs de consumo. La técnica central es ConvRot (rotación de Hadamard por bloques), aplicada de forma transversal a todas las capas cuantizadas para estabilizar la distribución de activaciones, combinada con SmoothQuant, GPTQ y, en el nivel INT2, un proceso de quantización consciente del entrenamiento (QAT) con flow-matching de extremo a extremo.

El checkpoint INT2 se marca explícitamente como trabajo en curso (WIP): preserva el razonamiento con etiquetas think, la comprensión VLM y la edición de imágenes, pero la fidelidad en text-to-image todavía se está mejorando. Los niveles INT8, INT6 e INT4 son funcionales y presentan métricas de similitud cercanas al baseline BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT): Qwen2 + cabeza de difusión, con codificador SigLIP y VAE |
| Parametros totales | 7B (modelo base BAGEL-7B-MoT) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (w8a8 con GPTQ), INT6 (w6a8_int8), INT4 (asym_w4a8_int8 con Lloyd-Max), INT2 (w2a8_int8 QAT) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (single-file para ComfyUI) |

## Arquitectura y entrenamiento

El modelo base BAGEL-7B-MoT emplea una arquitectura Mixture-of-Transformers en la que un transformer Qwen2 y una cabeza de difusión comparten el mismo espacio latente, permitiendo tareas any-to-any (texto a imagen, imagen a texto, edición de imagen). Esta versión cuantizada no reentrena el modelo desde cero, sino que aplica un pipeline de compresión sobre las 392 capas lineales acopladas del bloque MoT, dejando intactos en BF16 el codificador visual SigLIP, los conectores, las cabezas VAE y los embeddings.

La cadena de cuantización combina varias técnicas. ConvRot aplica una rotación de Hadamard por bloques para reducir valores atípicos en las activaciones. SmoothQuant se aplica de forma dividida (Split-MoT) para equilibrar la dificultad de cuantización entre las ramas de comprensión y de difusión. GPTQ con compensación de Hessiana se usa en INT8 e INT6, y en INT4 se añade GPTQ secuencial con refinamiento Lloyd-Max en dos pasadas y descenso de coordenadas con damping en CUDA. El nivel INT2 emplea QAT en dos fases (Block-AP + flow-matching de extremo a extremo), escalas FP8 agrupadas (gs=16), activaciones INT8 dinámicas con ConvRot-256 y códigos Lloyd-Max simétricos de 4 entradas.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) en resolución 1024x1024.
- Edición de imágenes guiada por instrucciones en lenguaje natural.
- Comprensión visual (VLM): descripción y respuesta a preguntas sobre imágenes.
- Razonamiento multimodal con cadena de pensamiento mediante etiquetas think.
- Generación de texto y razonamiento heredados del backbone Qwen2.
- Soporte any-to-any: combinación de entradas y salidas de texto e imagen.
- Integración nativa en ComfyUI mediante el nodo personalizado ComfyUI-BAGEL con cargadores para w6a8_int8, asym_w4a8_int8 y w2a8_int8.
- No se documenta soporte de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Generación de imágenes en estación de trabajo con GPU de consumo: el checkpoint INT4 (10,47 GB) o INT6 (13,73 GB) permite ejecutar text-to-image a 1024x1024 en GPUs con 12-16 GB de VRAM, con tiempos de 26-35 s por imagen a 50 pasos.
- Edición de imágenes por instrucciones en flujos de diseño: el nivel INT8 conserva un PSNR de 32,38 dB en edición, prácticamente idéntico al BF16, lo que lo hace adecuado para retoque iterativo con control de calidad.
- Prototipado rápido de pipelines multimodales en ComfyUI: al cargarse como single-file safetensors con el nodo ComfyUI-BAGEL, se puede integrar en grafos existentes sin reescribir el pipeline.
- Razonamiento visual con cadena de pensamiento: el modelo mantiene las etiquetas think en INT6 e INT8, útil para tareas que requieren explicar el proceso antes de generar o editar una imagen.
- Despliegue en entornos con VRAM limitada: el nivel INT2 (7,20 GB, 8,24 GB de pico en T2I) permite ejecutar el modelo completo en GPUs de 8-10 GB, a costa de una fidelidad de generación reducida.
- Investigación sobre cuantización extrema: los cuatro niveles publicados con métricas de similitud (cos, SSIM, PSNR) frente a BF16 sirven como referencia para estudiar el impacto de la cuantización en modelos de difusión con MoT.
- Automatización de generación de assets: la reducción de VRAM y el aumento de velocidad (28,53 s frente a 36,60 s en INT8 para t2i_cabin) permiten lotes mayores en el mismo hardware.

## Benchmarks y rendimiento

Métricas medidas en GPU G4 con ComfyUI v0.45.3 frente al baseline BF16 (bagel-7b-mot.safetensors). T2I a 1024x1024, 50 pasos, cfg_text_scale=4.0, timestep_shift=3.0.

| Nivel | VRAM pico T2I/Edit | t2i_cabin (tiempo/cos/SSIM/PSNR) | t2i_watch (tiempo/cos/SSIM/PSNR) | t2i_think (tiempo/cos/SSIM/PSNR) | edit_cabin (tiempo/cos/SSIM/PSNR) | understand_cabin |
|---|---|---|---|---|---|---|
| BF16 baseline | 30,30 / 31,32 GB | 36,60 s / ref | 31,58 s / ref | 34,72 s / ref | 40,48 s / ref | 1,59 s |
| INT8 ConvRot | 17,17 / 18,19 GB | 28,53 s / 0,99687 / 0,96509 / 32,21 dB | 25,96 s / 0,99041 / 0,95838 / 26,71 dB | 29,93 s / 0,86022 / 0,65112 / 15,18 dB | 33,97 s / 0,99611 / 0,95728 / 32,38 dB | 1,96 s |
| INT6 ConvRot | 14,74 / 15,76 GB | 29,35 s / 0,99627 / 0,96011 / 31,38 dB | 27,20 s / 0,97862 / 0,91515 / 23,32 dB | 30,86 s / 0,94435 / 0,80724 / 19,53 dB | 35,56 s / 0,99584 / 0,95983 / 32,46 dB | 1,73 s |
| INT4 ConvRot | 11,47 / 12,48 GB | 28,71 s / 0,98822 / 0,92394 / 28,02 dB | 26,78 s / 0,95403 / 0,84440 / 20,30 dB | 35,53 s / 0,71399 / 0,56152 / 12,12 dB | 35,08 s / 0,99254 / 0,94893 / 28,92 dB | 1,71 s |
| INT2 ConvRot QAT (WIP) | 8,24 / 9,25 GB | 29,42 s / 0,39500 / 0,29581 / 9,32 dB | 27,69 s / 0,58873 / 0,31820 / 9,96 dB | 34,71 s / 0,37770 / 0,39292 / 7,95 dB | 36,00 s / 0,89627 / 0,66833 / 16,95 dB | 1,13 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 17-18 GB (INT8), 15-16 GB (INT6), 11-12 GB (INT4), 8-9 GB (INT2), según picos medidos en T2I y edición.
- GPU recomendadas: Ampere, Ada, Hopper o Blackwell con CUDA. Para INT8 se recomienda A100, H100 o RTX 4090; para INT6/INT4, RTX 4080/4090 o superiores; para INT2, GPUs de 8-10 GB como RTX 3060 Ti, 4060 Ti o 3070.
- Cabe en GPU de consumo: sí, desde INT4 en GPUs de 12 GB y desde INT2 en GPUs de 8 GB.
- Opciones de despliegue: ComfyUI >= v0.45.0 con el nodo ComfyUI-BAGEL y comfy-kitchen (kernels Triton nativos). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 26-36 s por imagen de 1024x1024 a 50 pasos según nivel y prompt; comprensión visual en 1,13-1,96 s por imagen. El INT8 es más rápido que el BF16 en todas las tareas medidas (28,53 s frente a 36,60 s en t2i_cabin).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BAGEL-7B-MoT ConvRot (esta ficha) | 7B | no disponible | Ver tabla de benchmarks (PSNR 32,21 dB en INT8) | Apache 2.0 | Hugging Face, ComfyUI |
| ByteDance-Seed/BAGEL-7B-MoT (BF16) | 7B | no disponible | Baseline de referencia | Apache 2.0 | Hugging Face |
| Otros modelos any-to-any de 7B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El checkpoint INT2 está marcado como WIP y no es la versión final: la fidelidad en text-to-image es muy baja (PSNR de 9,32 dB y cos de 0,395 en t2i_cabin), por lo que no es apto para producción de imágenes.
- El razonamiento con etiquetas think degrada notablemente en INT4 (cos de 0,714 y PSNR de 12,12 dB en t2i_think) y en INT2; solo INT8 e INT6 lo preservan con calidad aceptable.
- La cuantización introduce pérdida de fidelidad progresiva: incluso INT8 baja el PSNR de t2i_watch a 26,71 dB frente al BF16, aunque la similitud estructural se mantiene alta.
- Riesgo de alucinación inherente al modelo base en tareas de comprensión visual y generación de texto; no se documentan mitigaciones específicas en esta versión.
- No se documentan sesgos conocidos ni composición del dataset de entrenamiento en la información disponible.
- Idiomas soportados no especificados; el modelo base está orientado principalmente al inglés, aunque no se confirma.
- Requiere ComfyUI >= v0.45.0, comfy-kitchen y GPU CUDA de arquitectura Ampere o superior; no funciona en hardware sin CUDA ni en versiones antiguas de ComfyUI.
- El VAE (ae.safetensors) debe colocarse manualmente en ComfyUI/models/vae/; el checkpoint no lo incluye.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SUSSYEATING/BAGEL-7B-MoT-ConvRot
- Modelo base: https://huggingface.co/ByteDance-Seed/BAGEL-7B-MoT
- Nodo ComfyUI-BAGEL incluido en el repositorio: ./ComfyUI-BAGEL/ y ./ComfyUI-BAGEL-93811c5c5931.tar.gz
- Script de evaluación: ./scripts/eval_bagel_g4.py
- Informes de métricas: ./metrics/g4_bagel_bf16_stats.json, g4_bagel_int8_stats.json, g4_bagel_int6_stats.json, g4_bagel_int4_stats.json, g4_bagel_int2_stats.json
- Comparativas visuales: ./comparisons/t2i_cabin_s42_5way.png, t2i_watch_s1337_5way.png, t2i_think_s42_5way.png, edit_cabin_winter_s42_5way.png
