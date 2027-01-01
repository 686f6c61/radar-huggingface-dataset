# SUSSYEATING/SD-1.3-ConvRot

## Resumen

SD-1.3-ConvRot es una colección de checkpoints de Stable Diffusion 1.3 cuantizados mediante la técnica ConvRot y empaquetados en un único archivo safetensors para su uso directo en ComfyUI. El modelo base es `CompVis/stable-diffusion-v1-3`, un modelo de difusión latente text-to-image desarrollado originalmente por CompVis y Stability AI, y esta versión ha sido cuantizada por el usuario SUSSYEATING.

El objetivo es reducir el peso en disco del checkpoint (de 2,13 GB en FP16 a entre 1,75 y 1,87 GB según el nivel de cuantización) manteniendo la fidelidad visual respecto al modelo original. Se ofrecen tres niveles: INT8 tensorwise, INT6 (`w6a8_int8`) e INT4 asimétrico (`asym_w4a8_int8`). Las capas Conv2d, el encoder de texto CLIP y el VAE permanecen en FP16.

Es relevante para usuarios de ComfyUI con GPUs de VRAM limitada que quieran ejecutar SD 1.3 con un único fichero portable, sin nodos adicionales, usando los kernels nativos `comfy-kitchen` introducidos en ComfyUI v0.45.0. La cuantización se centra en los bloques de atención y convoluciones del UNet, no en el pipeline completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente (UNet + CLIP text encoder + VAE), cuantizacion ConvRot |
| Parametros totales | No disponible (checkpoint original SD 1.3 ~860M en UNet + 123M CLIP + 83M VAE) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image; ventana de prompt de CLIP: 77 tokens) |
| Tipos de cuantizacion | INT8 tensorwise, INT6 w6a8_int8, INT4 asym_w4a8_int8 |
| Idiomas soportados | No disponibles (prompts principalmente en ingles por CLIP) |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | safetensors (single-file) |

Tamaños de fichero por nivel:

| Nivel | Fichero | Tamaño | Reduccion vs FP16 (2,13 GB) |
|---|---|---|---|
| INT8 ConvRot | `sd-v1-3-int8-convrot.safetensors` | 1,87 GB | -12,5% |
| INT6 ConvRot | `sd-v1-3-int6-convrot.safetensors` | 1,82 GB | -14,9% |
| INT4 ConvRot | `sd-v1-3-int4-convrot.safetensors` | 1,75 GB | -18,0% |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Stable Diffusion 1.3: un UNet con bloques residuales y atención cruzada, condicionado por un encoder de texto CLIP ViT-L/14 y decodificado por un VAE. La cuantización ConvRot se aplica a los tensores del UNet, mientras que Conv2d, CLIP y VAE se mantienen en FP16 para preservar la calidad de reconstrucción y la fidelidad del prompt.

Los checkpoints emplean tres esquemas: INT8 con cuantización tensor-wise, INT6 en formato `w6a8_int8` (pesos de 6 bits, activaciones de 8, escalas de 8 bits) e INT4 asimétrico `asym_w4a8_int8`. Según la model card, cada nivel empaquetado mantiene un único ancho de bit estricto, sin capas de fallback mixtas en INT8. No se ha realizado reentrenamiento ni fine-tuning: es una cuantización post-entrenamiento del modelo original. No hay detalles sobre el dataset de entrenamiento porque el modelo hereda íntegramente el de SD 1.3.

## Capacidades

- Generación de imágenes text-to-image en resoluciones cuadradas (512x512) y no cuadradas (768x512, 512x768).
- Imagen a imagen (I2I) con prompts de referencia, verificado en la evaluación del autor.
- Carga directa en el nodo nativo `Load Checkpoint` de ComfyUI (>= v0.45.0).
- Ejecución nativa con kernels `comfy-kitchen` (requiere GPU CUDA).
- Compatible con workflows de ComfyUI exportados a JSON.
- No dispone de tool calling, agentes, modo de razonamiento ni capacidades multimodales más allá de texto e imagen.
- Multilingüe limitado: CLIP está entrenado principalmente en inglés, por lo que prompts en otros idiomas degradan la calidad.

## Casos de uso

- **Generación de ilustraciones y concept art en local**: con prompts en inglés y workflows de ComfyUI, el modelo permite iterar sobre estilos y composiciones sin coste por API, con tiempos de ~1,7 s por imagen en una RTX 5070 para la variante INT8.
- **Prototipado de pipelines de difusión en entornos con VRAM limitada**: al ocupar entre 1,75 y 1,87 GB en disco, los checkpoints caben en GPUs de 6-8 GB permitiendo pruebas de resolución 512x512 junto con el resto del pipeline.
- **Edición imagen a imagen**: el esquema soporta I2I con prompt de referencia, útil para variaciones controladas de assets gráficos, retoques estilísticos o generación de variantes de una imagen base.
- **Integración en ComfyUI sin nodos extra**: los ficheros son single-file y funcionan con el nodo estándar `Load Checkpoint`, lo que simplifica el despliegue en flujos ya existentes y evita dependencias adicionales.
- **Evaluación comparativa de técnicas de cuantización**: los tres niveles permiten medir empíricamente la degradación (coseno, SSIM, PSNR, LPIPS) y decidir el equilibrio calidad-tamaño para un proyecto.
- **Generación batch en entornos personales o educativos**: al ser derivados de SD 1.3 con licencia abierta, resultan adecuados para docencia, demos de laboratorio y experimentación personal.
- **Uso como base para fine-tuning ligero**: el checkpoint INT8 puede servir como punto de partida para LoRA o ajustes pequeños en casos de uso concretos, si bien la cuantización limita la precisión de los ajustes.

## Benchmarks y rendimiento

Evaluación comparativa respecto al modelo original FP16 (`CompVis/stable-diffusion-v1-3`), sobre 10 casos (6 T2I cuadrados, 2 T2I no cuadrados y 2 I2I), ejecutada en una RTX 5070 de 12 GB:

| Nivel | Coseno medio / mínimo | SSIM medio / mínimo | PSNR medio / mínimo (dB) | LPIPS medio | Tiempo/imagen en caliente |
|---|---|---|---|---|---|
| FP16 baseline | ref | ref | ref | ref | 1,68 s |
| BF16 referencia | 0,99270 / 0,97241 | 0,89129 / 0,62018 | 28,55 / 16,01 | 0,0719 | 1,68 s |
| INT8 ConvRot | 0,99752 / 0,99479 | 0,94517 / 0,87631 | 29,54 / 21,00 | 0,0281 | 1,70 s |
| INT6 ConvRot | 0,99396 / 0,97953 | 0,87635 / 0,72448 | 25,01 / 16,87 | 0,0678 | 2,76 s |
| INT4 ConvRot | 0,98472 / 0,96177 | 0,74584 / 0,55696 | 19,67 / 14,48 | 0,1509 | 2,80 s |

La variante INT8 convrot mantiene (y en varias métricas mejora ligeramente) la fidelidad respecto al baseline BF16 con un coste de tiempo prácticamente idéntico. INT6 e INT4 reducen el tamaño de archivo a costa de un aumento notable en el tiempo por imagen (~2,8 s) y de una degradación progresiva de SSIM, PSNR y LPIPS.

## Requisitos de hardware

- **VRAM estimada**: no especificada en la información disponible. Por comparación con SD 1.3 FP16, cabría esperar un rango habitual de 4-6 GB en resolución 512x512, pero no se ha confirmado en la model card.
- **GPU probada por el autor**: RTX 5070 de 12 GB (con `comfy-kitchen`). Se requiere una GPU CUDA.
- **GPU recomendadas**: RTX 30/40/50 series con 8-12 GB son adecuadas por el tamaño del checkpoint. GPUs con 6 GB podrían ser suficientes según la resolución y el batch, pero no hay confirmación oficial.
- **Consumer GPU**: sí cabe en GPUs de consumo modernas; el tamaño reducido en disco (1,75-1,87 GB) sugiere que encaja en GPUs de 6-8 GB de VRAM, aunque no está verificado en la información disponible.
- **Opciones de despliegue**: ComfyUI >= v0.45.0 con kernels `comfy-kitchen`. No se mencionan otras opciones (vLLM, llama.cpp, TGI o Ollama no aplican a este formato) ni soporte para el pipeline estándar de `diffusers`.
- **Latencia/throughput**: ~1,70 s/imagen para INT8, ~2,76 s para INT6 y ~2,80 s para INT4 en RTX 5070 12 GB, con 30 pasos y sampler Euler/normal (medición en caliente).

## Comparativa con modelos similares

| Modelo | Tamaño de archivo | Cuantizacion | Licencia | Observaciones |
|---|---|---|---|---|
| **SUSSYEATING/SD-1.3-ConvRot** (este) | 1,75-1,87 GB | INT8, INT6, INT4 ConvRot | CreativeML Open RAIL-M | Single-file para ComfyUI, kernels comfy-kitchen |
| `CompVis/stable-diffusion-v1-3` (FP16) | ~2,13 GB | Sin cuantizar | CreativeML Open RAIL-M | Referencia oficial, requiere formato diffusers o ComfyUI |
| `SUSSYEATING/SD-1.5-ConvRot` | No disponible | INT8/INT6/INT4 ConvRot | CreativeML Open RAIL-M | Misma serie, pero sobre SD 1.5 |
| `SUSSYEATING/SD-1.4-ConvRot` | No disponible | INT8/INT6/INT4 ConvRot | CreativeML Open RAIL-M | Misma serie, sobre SD 1.4 |
| `SUSSYEATING/SD-1.2-ConvRot` | No disponible | INT8/INT6/INT4 ConvRot | CreativeML Open RAIL-M | Misma serie, sobre SD 1.2 |
| `SUSSYEATING/SD-1.1-ConvRot` | No disponible | INT8/INT6/INT4 ConvRot | CreativeML Open RAIL-M | Misma serie, sobre SD 1.1 |

No se dispone de comparativas cuantitativas con otras técnicas (GPTQ, AWQ, GGUF para difusión) en la información proporcionada.

## Limitaciones y advertencias

- **Sesgos**: heredados de SD 1.3 y su dataset de entrenamiento (LAION), con sesgos demográficos y culturales documentados en el modelo original; la cuantización no los corrige.
- **Riesgo de alucinación visual**: como todos los modelos de difusión, puede producir anatomías incorrectas, texto ilegible y detalles inconsistentes en escenas complejas.
- **Degradación por cuantización**: INT4 muestra pérdida notable de fidelidad (LPIPS 0,1509 frente a 0,0281 en INT8). Para producción se recomienda INT8.
- **Idioma**: CLIP está entrenado primordialmente en inglés; prompts en castellano u otros idiomas degradan la calidad de forma sustancial.
- **Compatibilidad restringida**: requiere ComfyUI >= v0.45.0 y kernels `comfy-kitchen` con GPU CUDA. No está indicado para diffusers, WebUI clásico ni CPUs.
- **Licencia CreativeML Open RAIL-M**: impone restricciones de uso (Use-Based Restrictions del anexo A) que prohíben finalidades ilegales, daño, desinformación, etc. La redistribución debe incluir `LICENSE.md` y `NOTICE`. No es una licencia permisiva sin condiciones; revisar antes de uso comercial.
- **Sin paridad con SDXL o modelos posteriores**: SD 1.3 tiene menor calidad y resolución que modelos más recientes; usarlo en producción requiere asumir esa brecha.
- **Resolución efectiva**: aunque se evalúan 768x512 y 512x768, SD 1.3 no fue entrenado nativamente a resoluciones altas; artefactos por encima de 512 en el lado corto son frecuentes.
- **Sin garantía de soporte a largo plazo**: al ser un checkpoint comunitario de un único autor y con 0 likes, el mantenimiento y las actualizaciones no están garantizados.
- **Requiere validación propia**: el autor solo reporta métricas en una RTX 5070; el rendimiento en otras GPUs y drivers puede variar.

## Enlaces

- Hugging Face: https://huggingface.co/SUSSYEATING/SD-1.3-ConvRot
- Modelo base: https://huggingface.co/CompVis/stable-diffusion-v1-3
- Repositorios relacionados:
  - https://huggingface.co/SUSSYEATING/SD-1.5-ConvRot
  - https://huggingface.co/SUSSYEATING/SD-1.4-ConvRot
  - https://huggingface.co/SUSSYEATING/SD-1.2-ConvRot
  - https://huggingface.co/SUSSYEATING/SD-1.1-ConvRot
- Ficheros de metrica incluidos en el repo:
  - `./metrics/sd_v1_3_int8.json`
  - `./metrics/sd_v1_3_int6.json`
  - `./metrics/sd_v1_3_int4.json`
- Workflow de ejemplo incluido en el repo: `./workflows/sd_1_3_t2i.json` y `./workflows/sd_1_3_t2i.png`
- Licencia: `./LICENSE.md` y `./NOTICE` dentro del repositorio
