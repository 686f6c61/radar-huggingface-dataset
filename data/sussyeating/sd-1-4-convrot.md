# SUSSYEATING/SD-1.4-ConvRot

## Resumen

SD-1.4-ConvRot es una cuantización del modelo de difusión text-to-image CompVis/stable-diffusion-v1-4, publicada por el usuario SUSSYEATING en formato de checkpoint único (single-file) para ComfyUI. Se ofrecen tres variantes de precisión —INT8, INT6 (`w6a8_int8`) e INT4 (`asym_w4a8_int8`)— con un tamaño de fichero de entre 1,75 GB y 1,87 GB, frente a los 2,13 GB de la versión FP16 original (reducción de entre el 12,5 % y el 18 %).

La cuantización ConvRot mantiene las capas Conv2d, el codificador de texto CLIP y el VAE en FP16, y empaqueta cada tier en un único ancho de bits sin capas de respaldo en INT8. Los checkpoints se cargan directamente con el nodo nativo `Load Checkpoint` de ComfyUI (a partir de v0.45.0) mediante los kernels `comfy-kitchen`, sin requerir nodos adicionales ni CUDA obligatorio salvo la dependencia de `comfy-kitchen`.

El modelo es relevante para desarrolladores que despliegan SD 1.4 en equipos con VRAM limitada o que buscan reducir el peso en disco manteniendo la fidelidad visual. El autor publica métricas objetivas (coseno, SSIM, PSNR, LPIPS) frente a FP16 y BF16, además de comparativas visuales y workflows listos para ComfyUI. La licencia es CreativeML Open RAIL-M, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Latent diffusion (U-Net + codificador de texto CLIP + VAE); cuantizacion ConvRot en el U-Net |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`); Conv2d, CLIP y VAE en FP16 |
| Idiomas soportados | no disponibles (prompts en ingles segun el modelo base) |
| Licencia | creativeml-openrail-m (CreativeML Open RAIL-M) |
| Formato de pesos | safetensors single-file (diffusion-single-file, compatible con ComfyUI) |

Tamaños de los ficheros:

| Tier | Fichero | Tamaño | Formato |
|---|---|---|---|
| INT8 ConvRot | `sd-v1-4-int8-convrot.safetensors` | 1,87 GB | `int8_tensorwise` |
| INT6 ConvRot | `sd-v1-4-int6-convrot.safetensors` | 1,82 GB | `w6a8_int8` |
| INT4 ConvRot | `sd-v1-4-int4-convrot.safetensors` | 1,75 GB | `asym_w4a8_int8` |

## Arquitectura y entrenamiento

El modelo base es Stable Diffusion 1.4, un modelo de difusión latente con U-Net, codificador de texto CLIP y VAE, entrenado por CompVis. Esta publicación no entrena el modelo desde cero: aplica una cuantización post-entrenamiento denominada ConvRot sobre el U-Net, empaquetando los pesos de las capas convolucionales en anchos de bits homogéneos (INT8, INT6 o INT4) y dejando Conv2d, CLIP y VAE en FP16. El autor declara que todos los tiers empaquetados son estrictamente de un único ancho de bits, sin capas de respaldo en INT8 mezcladas.

No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO (no aplica a un modelo de difusión). La innovación técnica destacable es el esquema de cuantización ConvRot (rotaciones de canales orientadas a convoluciones) y la integración con kernels nativos `comfy-kitchen` que permiten ejecutar INT8, INT6 e INT4 sin nodos adicionales en ComfyUI.

## Capacidades

- Generación de imágenes text-to-image (T2I) a partir de prompts en inglés, en resoluciones cuadradas de 512×512, no cuadradas (768×512) y verticales (512×768), segun las comparativas publicadas.
- Image-to-image (I2I) para tareas fotorrealistas, segun los casos de evaluación del autor.
- Inferencia con 30 pasos y sampler `euler` / scheduler `normal` en los ejemplos documentados.
- Carga directa en ComfyUI con el nodo `Load Checkpoint` (ComfyUI >= v0.45.0) sin nodos extra.
- Tres niveles de fidelidad/precisión seleccionables por el usuario: INT8 (máxima fidelidad), INT6 (equilibrio) e INT4 (mínimo peso).
- Compatibilidad con el ecosistema de workflows de ComfyUI (se incluye un workflow JSON de T2I a 512 px).
- No dispone de tool calling, agentes, capacidades multimodales de salida de texto, ni soporte nativo de audio.

## Casos de uso

- Generación de ilustraciones y conceptos en equipos con 8-12 GB de VRAM: al reducir el checkpoint a 1,75-1,87 GB, SD-1.4-ConvRot permite cargar el modelo en GPUs consumer donde la versión FP16 completa deja menos margen para el VAE y buffers de activación.
- Prototipado rápido de pipelines text-to-image en ComfyUI: la carga mediante `Load Checkpoint` nativo y los workflows JSON incluidos permiten validar prompts y configuraciones de sampler sin instalar nodos externos.
- Despliegue en entornos con almacenamiento o ancho de banda limitados: reducir el fichero de 2,13 GB a ~1,75 GB (-18 %) es útil para distribuir checkpoints a nodos de inferencia o incluir el modelo en imágenes de contenedor.
- Evaluación de cuantización en flujos de investigación: las métricas publicadas (coseno, SSIM, PSNR, LPIPS frente a FP16/BF16) sirven como referencia reproducible para comparar técnicas de cuantización ConvRot con INT8/INT6/INT4.
- Aplicaciones creativas con requisitos moderados de calidad: la variante INT8 presenta SSIM medio 0,954 frente a FP16 y es adecuada para moodboards, storyboards y assets de previsualización.
- Escenarios edge o hardware con GPU de gama media: la variante INT4 (1,75 GB) permite ejecutar difusión en equipos con presupuestos de VRAM muy ajustados aceptando una pérdida de calidad (SSIM medio 0,760, LPIPS 0,142).
- Investigación y docencia sobre difusión latente: el modelo base SD 1.4 es bien conocido y las métricas y comparativas visuales publicadas facilitan la reproducción de experimentos.

## Benchmarks y rendimiento

Métricas publicadas por el autor (RTX 5070 12 GB, 10 casos: 6 T2I cuadrados, 2 T2I no cuadrados, 2 I2I fotográficos), medidas frente a `CompVis/stable-diffusion-v1-4` en FP16:

| Tier | Coseno medio / mín. | SSIM medio / mín. | PSNR medio / mín. | LPIPS medio | Tiempo caliente/img |
|---|---|---|---|---|---|
| FP16 baseline | ref | ref | ref | ref | 1,77 s |
| BF16 reference | 0,99465 / 0,98838 | 0,92303 / 0,77204 | 28,23 / 18,30 dB | 0,0415 | 1,75 s |
| INT8 ConvRot | 0,99737 / 0,99061 | 0,95417 / 0,87059 | 31,00 / 22,72 dB | 0,0208 | 1,84 s |
| INT6 ConvRot | 0,99573 / 0,99188 | 0,89864 / 0,76801 | 25,86 / 19,85 dB | 0,0505 | 2,97 s |
| INT4 ConvRot | 0,98462 / 0,96940 | 0,76012 / 0,57324 | 20,49 / 16,70 dB | 0,1424 | 3,13 s |

Observaciones: INT8 obtiene métricas de fidelidad superiores al propio BF16 en coseno, SSIM y PSNR, con un coste de tiempo caliente de +0,07 s (1,84 s frente a 1,77 s). INT6 incrementa el tiempo a 2,97 s y reduce el SSIM a 0,899. INT4 es la variante menos fiel (LPIPS 0,142 frente a 0,021 en INT8) y la más lenta (3,13 s). No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, FID, CLIP-Score) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada; el checkpoint pesa 1,75-1,87 GB, y las pruebas se realizaron en una GPU de 12 GB (RTX 5070), por lo que cabe en GPUs consumer de gama media-alta en cuantización INT4/INT6/INT8.
- GPU utilizadas en las pruebas: RTX 5070 12 GB (referencia del autor).
- Comportamiento en consumer GPU: caben las tres variantes en GPUs con al menos ~6-8 GB de VRAM según la resolución y los buffers activos (no documentado de forma explícita; se infiere del tamaño del fichero y de la resolución 512-768).
- Opciones de despliegue: ComfyUI >= v0.45.0 con kernels `comfy-kitchen` (nativo), en una GPU CUDA. Los ficheros son checkpoints single-file, por lo que no están pensados para vLLM, llama.cpp, Ollama ni TGI (son motores de LLM, no de difusión).
- Latencia y throughput estimados: 1,77 s por imagen en FP16 y 1,75 s en BF16 en la RTX 5070; INT8 1,84 s; INT6 2,97 s; INT4 3,13 s (timepo caliente por imagen, 30 pasos, sampler `euler`, scheduler `normal`).

## Comparativa con modelos similares

| Modelo | Base | Tamaño | Formato | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SD-1.4-ConvRot (INT8/INT6/INT4) | CompVis/stable-diffusion-v1-4 | 1,75-1,87 GB | safetensors single-file (Quant) | 512×512; 768×512 y 512×768 | CreativeML Open RAIL-M | Hugging Face (este repo) |
| CompVis/stable-diffusion-v1-4 (FP16) | — | 2,13 GB | safetensors / ckpt | 512×512 | CreativeML Open RAIL-M | Hugging Face |
| SUSSYEATING/SD-1.5-ConvRot | SD 1.5 | no disponible (repo separado) | safetensors single-file (Quant) | 512×512 (base) | CreativeML Open RAIL-M | Hugging Face |
| SUSSYEATING/SD-1.3-ConvRot | SD 1.3 | no disponible (repo separado) | safetensors single-file (Quant) | 512×512 (base) | CreativeML Open RAIL-M | Hugging Face |

No se dispone de datos de benchmarks de terceros (FID, CLIP-Score) para comparar de forma directa con el modelo base u otros SD 1.x cuantizados; las únicas métricas publicadas son las del propio autor frente a FP16/BF16, presentadas en la sección de benchmarks.

## Limitaciones y advertencias

- La cuantización INT4 degrada significativamente la fidelidad: SSIM medio 0,760 y LPIPS 0,142 frente a 0,021 en INT8, por lo que no es adecuada para aplicaciones con requisitos de calidad altos.
- INT6 reduce el tiempo caliente a 2,97 s frente a 1,84 s en INT8 y empeora el SSIM a 0,899; el autor no documenta el motivo técnico del sobrecoste.
- Requiere ComfyUI >= v0.45.0 y los kernels `comfy-kitchen`; no es directamente portable a otros motores (diffusers, A1111, Automatic1111, etc.) según la model card.
- El modelo base SD 1.4 tiene sesgos conocidos heredados de su entrenamiento (datos web con sesgos demográficos, estereotipos, representación del cuerpo); no se documenta un análisis específico de sesgos en esta publicación.
- Riesgo de alucinación visual: como todo modelo generativo de imágenes, puede producir resultados plausibles pero incorrectos o incoherentes con el prompt, especialmente en anatomía, texto y composición.
- Idiomas: el modelo base está entrenado con prompts en inglés; la fidelidad con otros idiomas no está garantizada. No se listan idiomas oficialmente.
- Licencia CreativeML Open RAIL-M: los derivados están sujetos a las restricciones de uso descritas en el apéndice A (por ejemplo, usos ilegales, perjudiciales o discriminatorios). Cualquier redistribución debe pasar `LICENSE.md` y `NOTICE`.
- Los checkpoints se distribuyen bajo la relación `quantized` respecto al modelo base; no hay nota de versión ni historial de cambios detallado en la model card.
- El nombre técnico del esquema de cuantización (ConvRot) no viene acompañado de documentación adicional en la model card: no se describe el algoritmo ni el método de calibración (dataset, número de muestras).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SUSSYEATING/SD-1.4-ConvRot
- Modelo base: https://huggingface.co/CompVis/stable-diffusion-v1-4
- Repositorios relacionados (SD 1.x ConvRot):
  - https://huggingface.co/SUSSYEATING/SD-1.5-ConvRot
  - https://huggingface.co/SUSSYEATING/SD-1.3-ConvRot
  - https://huggingface.co/SUSSYEATING/SD-1.2-ConvRot
  - https://huggingface.co/SUSSYEATING/SD-1.1-ConvRot
- Licencia (en el repositorio): `LICENSE.md` — https://huggingface.co/SUSSYEATING/SD-1.4-ConvRot/blob/main/LICENSE.md
- Atribuciones: `NOTICE` — https://huggingface.co/SUSSYEATING/SD-1.4-ConvRot/blob/main/NOTICE
- Workflow T2I (512 px): `workflows/sd_1_4_t2i.json` y `workflows/sd_1_4_t2i.png` en el repo
- Métricas: `metrics/sd_v1_4_int8.json`, `metrics/sd_v1_4_int6.json`, `metrics/sd_v1_4_int4.json`
- Comparativas visuales: `comparisons/sd_v1_4_p2_nature_4way.png`, `sd_v1_4_p3_macro_4way.png`, `sd_v1_4_p5_urban_4way.png`, `sd_v1_4_p6_wide_4way.png`, `sd_v1_4_p7_tall_4way.png`
- ComfyUI: https://github.com/comfyanonymous/ComfyUI (referenciado en la model card por la necesidad de v0.45.0 y `comfy-kitchen`)
