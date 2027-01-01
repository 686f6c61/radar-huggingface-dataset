# SUSSYEATING/SDXL-Refiner-1.0-ConvRot

## Resumen
SDXL-Refiner-1.0-ConvRot es una familia de checkpoints cuantizados en un solo archivo (single-file) del modelo stabilityai/stable-diffusion-xl-refiner-1.0, publicada por el usuario SUSSYEATING. Ofrece tres niveles de cuantización (INT8, INT6 y INT4) mediante el esquema ConvRot, pensados para ejecutarse de forma nativa en ComfyUI (>= v0.45.0) con los kernels de comfy-kitchen y sin nodos adicionales. El objetivo es reducir el peso en disco y la huella de memoria del refiner de SDXL manteniendo la fidelidad visual frente al modelo FP16 original.

El repositorio incluye los pesos listos para cargar en el nodo Load Checkpoint de ComfyUI, comparativas visuales a 1024x1024 con 40 pasos y handoff 0.8, y métricas objetivas (coseno, SSIM y PSNR) frente al baseline FP16 y a una referencia BF16. El refiner se usa en pipelines de dos etapas junto a SDXL Base para refinar el resultado final del muestreo.

Es relevante porque permite ejecutar el refiner de SDXL en entornos con VRAM limitada o en GPU de consumo con una pérdida de calidad medida y documentada (SSIM medio de 0,99280 en INT8 y de 0,97662 en INT4), algo poco frecuente en cuantizaciones de modelos de difusión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net de difusión (SDXL Refiner 1.0) con capas Conv2d y bloques transformer, cuantizada con ConvRot |
| Parametros totales | No disponible (peso FP16 de referencia: 6,08 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusión de imágenes, sin ventana de contexto textual propia) |
| Tipos de cuantizacion | INT8 (int8_tensorwise), INT6 (w6a8_int8), INT4 (asym_w4a8_int8); Conv2d, text encoder y VAE en FP16 |
| Idiomas soportados | Prompts en inglés (idioma del SDXL original); no se declara lista de idiomas en el repositorio |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | safetensors (single-file, cargable con Load Checkpoint de ComfyUI) |

Tamaños de archivo por tier (frente a 6,08 GB FP16):

| Tier | Archivo | Tamaño | Reducción | Formato |
|---|---|---:|---:|---|
| INT8 ConvRot | sdxl-refiner-1.0-int8-convrot.safetensors | 4,64 GB | -23,6 % | int8_tensorwise |
| INT6 ConvRot | sdxl-refiner-1.0-int6-convrot.safetensors | 4,37 GB | -28,0 % | w6a8_int8 |
| INT4 ConvRot | sdxl-refiner-1.0-int4-convrot.safetensors | 4,02 GB | -33,9 % | asym_w4a8_int8 |

## Arquitectura y entrenamiento
El modelo es una derivación cuantizada del SDXL Refiner 1.0 de Stability AI. El refiner original es una U-Net de difusión usada en la segunda etapa de un pipeline de dos pasos: SDXL Base genera el latente inicial y el refiner lo mejora a partir de un punto de handoff (en las comparativas publicadas, 0,8) con 40 pasos y resolución 1024x1024.

La innovación del repositorio es el esquema ConvRot, que cuantiza los pesos de la U-Net a INT8, INT6 o INT4 conservando en FP16 las capas Conv2d, el text encoder y el VAE. El formato INT6 usa activaciones en int8 con pesos de 6 bits (w6a8_int8) y el INT4 usa una cuantización asimétrica w4a8_int8. Los checkpoints se ejecutan con kernels de comfy-kitchen integrados en ComfyUI a partir de la versión v0.45.0.

No se detallan en la información disponible los datos de entrenamiento del SDXL Refiner original (tokens, composición del dataset, uso de RLHF u otras técnicas), ni si hubo fine-tuning adicional en la cuantización más allá del procedimiento de ConvRot.

## Capacidades
- Refinado de imágenes en image-to-image dentro de un pipeline SDXL Base + Refiner.
- Generación y mejora de imágenes a 1024x1024 con prompts de texto en inglés.
- Ejecución nativa en ComfyUI con el nodo Load Checkpoint, sin nodos personalizados.
- Tres compromisos calidad/tamaño seleccionables (INT8, INT6, INT4) según el hardware.
- Compatibilidad con los nodos y workflows estándar de SDXL Refiner (handoff, pasos, scheduler normal en los ejemplos).
- Carga mediante diffusion-single-file, lo que facilita integrarlo en otros runners que admitan safetensors de difusión.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio: es un modelo puramente de imagen.

## Casos de uso
- Flujos de trabajo de ComfyUI para ilustración y arte digital: se descarga el checkpoint cuantizado, se coloca en `ComfyUI/models/checkpoints/` y se monta un pipeline SDXL Base + Refiner como el workflow incluido en el repositorio, con handoff en 0,8 y 40 pasos.
- Despliegue en GPU de consumo: con INT8 (4,64 GB) o INT4 (4,02 GB) el refiner cabe en GPUs de 8-12 GB junto a un base cuantizado, permitiendo pipelines de dos etapas fuera de entornos de servidor.
- Prototipado rápido de producto visual: iterar prompts y seeds con 40 pasos en 1024x1024 usando INT8, que en el hardware de referencia tarda 0,53 s/imagen (frente a 0,56 s en FP16).
- Refinado por lotes en entornos con VRAM ajustada: el tier INT6 reduce el peso un 28 % con SSIM medio de 0,99041 y PSNR medio de 42,08 dB, adecuado para volúmenes altos donde la fidelidad percibida importa más que la exactitud pixel a pixel.
- Generación de assets para videojuegos o escenas con presupuesto de memoria estricto: INT4 reduce el peso un 33,9 % con SSIM medio de 0,97662, útil cuando el refiner convive con otros modelos en la misma GPU.
- Integración en pipelines de image-to-image para retoque y upscaling estilístico: al mantener VAE y text encoder en FP16, el refiner conserva la fidelidad del prompt y del latente de entrada sin recalibrar el pipeline.
- Evaluación comparativa de cuantizaciones: los JSON de métricas incluidos permiten reproducir las medidas de coseno, SSIM y PSNR contra FP16 y BF16 para decidir el tier óptimo en producción.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks clásicos de texto (MMLU, HumanEval, GSM8K) porque no aplica a un modelo de difusión. Se aportan las métricas de reconstrucción y similitud frente al FP16 de referencia, medidas en una RTX PRO 6000 Blackwell de 96 GB con 8 prompts x 1024x1024:

| Tier | Coseno (medio / mínimo) | SSIM (medio / mínimo) | PSNR (medio / mínimo) | Tiempo en caliente |
|---|---|---:|---:|---:|
| FP16 Baseline | referencia | referencia | referencia | 0,56 s/img |
| BF16 Reference | 0,99991 / 0,99987 | 0,99072 / 0,98573 | 42,85 / 39,97 dB | 0,56 s/img |
| INT8 ConvRot | 0,99992 / 0,99985 | 0,99280 / 0,98939 | 43,72 / 41,02 dB | 0,53 s/img |
| INT6 ConvRot | 0,99985 / 0,99973 | 0,99041 / 0,98686 | 42,08 / 40,52 dB | 0,56 s/img |
| INT4 ConvRot | 0,99904 / 0,99849 | 0,97662 / 0,96690 | 37,68 / 35,40 dB | 0,57 s/img |

Destaca que INT8 obtiene valores ligeramente superiores a la referencia BF16 en SSIM y PSNR, y que INT4 mantiene un SSIM medio de 0,97662 con 4,02 GB de peso.

## Requisitos de hardware
- VRAM estimada en inferencia: no se publica un número directo; el repositorio indica peso en disco de 4,02 GB (INT4), 4,37 GB (INT6) y 4,64 GB (INT8), a los que hay que sumar latentes y overhead del pipeline (VAE y text encoder en FP16 en el mismo checkpoint).
- GPU de referencia usada en las pruebas: RTX PRO 6000 Blackwell de 96 GB.
- GPU recomendadas: RTX 4090 o superior para pipelines de dos etapas con base + refiner en INT8; GPUs de 8-12 GB para INT4 o INT6 si el base se cuantiza también.
- Caben en GPU de consumo: sí, con INT4 e INT6 el refiner cabe en GPUs de 8 GB o más dependiendo del tamaño de la imagen y del pipeline.
- Opciones de despliegue: ComfyUI >= v0.45.0 con kernels comfy-kitchen (requiere GPU CUDA); el formato single-file safetensors también permite cargarlo con herramientas que entiendan diffusion-single-file.
- Latencia y throughput medidos: 0,53 s/img (INT8), 0,56 s/img (INT6), 0,57 s/img (INT4), frente a 0,56 s/img en FP16 y BF16 en la RTX PRO 6000 Blackwell con 40 pasos y 1024x1024.

## Comparativa con modelos similares

| Modelo | Peso | Formato | Cuantización | Licencia | Notas |
|---|---:|---|---|---|---|
| SDXL-Refiner-1.0-ConvRot (este) | 4,02-4,64 GB | safetensors single-file | INT8/INT6/INT4 ConvRot | Open RAIL++ | Uso nativo en ComfyUI con comfy-kitchen |
| stabilityai/stable-diffusion-xl-refiner-1.0 | 6,08 GB | safetensors | FP16 | Open RAIL++ | Modelo base oficial, sin cuantizar |
| SUSSYEATING/SDXL-Base-1.0-ConvRot | no disponible | safetensors single-file | ConvRot | Open RAIL++-M | Pareja de base del mismo autor |
| SUSSYEATING/SDXL-Lightning-ConvRot | no disponible | safetensors single-file | ConvRot | Open RAIL++-M | Variante acelerada del mismo autor |

No se dispone de datos comparativos de calidad de otros repositorios de refinadores cuantizados en la información proporcionada.

## Limitaciones y advertencias
- Riesgo de pérdida de fidelidad en INT4: SSIM mínimo de 0,96690 y PSNR mínimo de 35,40 dB, apreciable en escenas con detalle fino.
- Requiere ComfyUI >= v0.45.0 con kernels comfy-kitchen y GPU CUDA; no se garantiza su funcionamiento en otros frameworks de difusión.
- La licencia Open RAIL++-M impone restricciones de uso basadas en el modelo original de Stability AI; es obligatorio redistribuir LICENSE.md y NOTICE con cualquier copia derivada.
- El modelo se limita a la tarea de refiner image-to-image de SDXL; no genera imágenes por sí solo sin un base previo, no admite prompts en castellano de forma explícita y no soporta texto, código ni otras modalidades.
- El repositorio tiene 333 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es limitada.
- No se detallan sesgos del modelo original ni el proceso exacto de cuantización más allá de la descripción de tiers y kernels.
- Uso comercial: permitido bajo Open RAIL++-M con cumplimiento de las restricciones de uso y atribución.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/SUSSYEATING/SDXL-Refiner-1.0-ConvRot
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-xl-refiner-1.0
- Repositorio hermano SDXL Base ConvRot: https://huggingface.co/SUSSYEATING/SDXL-Base-1.0-ConvRot
- Repositorio hermano SDXL Lightning ConvRot: https://huggingface.co/SUSSYEATING/SDXL-Lightning-ConvRot
- Licencia Open RAIL++-M en el repositorio: ./LICENSE.md
- Atribuciones y modificaciones: ./NOTICE
- Workflow SDXL Base + Refiner (JSON): ./workflows/sdxl_refiner_1_0_two_stage.json
- Workflow SDXL Base + Refiner (PNG): ./workflows/sdxl_refiner_1_0_two_stage.png
- Métricas INT8: ./metrics/sdxl_refiner_int8.json
- Métricas INT6: ./metrics/sdxl_refiner_int6.json
- Métricas INT4: ./metrics/sdxl_refiner_int4.json
