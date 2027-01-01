# SUSSYEATING/Pony-Diffusion-V1-ConvRot

## Resumen

Pony-Diffusion-V1-ConvRot es una familia de checkpoints de un solo archivo del modelo de difusion text-to-image Pony Diffusion V1, cuantizados mediante la tecnica ConvRot en tres niveles de precision: INT8, INT6 (w6a8_int8) e INT4 (asym_w4a8_int8). Lo publica el usuario SUSSYEATING en Hugging Face como derivado cuantizado de AstraliteHeart/pony-diffusion, un modelo basado en Stable Diffusion v1.4 y Waifu-Diffusion, orientado a la generacion de imagenes de estilo ilustracion y personajes.

El objetivo de la publicacion es reducir el peso de los checkpoints manteniendo la calidad visual: los archivos ocupan entre 1,75 GB (INT4) y 1,87 GB (INT8), frente a los 2,13 GB del FP16 original. La cuantizacion aplica ConvRot a las capas de la UNet, mientras que las capas Conv2d, el text encoder CLIP ViT-L/14 y el VAE se mantienen en FP16.

Su relevancia actual reside en que se integra directamente en ComfyUI (version 0.45.0 o superior) mediante el nodo Load Checkpoint y los kernels nativos de comfy-kitchen, sin necesidad de nodos adicionales. Esto permite ejecutar el modelo en GPU de consumo con menos memoria, algo util para usuarios de ComfyUI que quieren acelerar la inferencia o liberar VRAM en tarjetas de 12 GB o menos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusion de Stable Diffusion v1.4 (fine-tune de Waifu-Diffusion), con text encoder CLIP ViT-L/14 y VAE |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo text-to-image; entrada mediante prompt de texto) |
| Tipos de cuantizacion | INT8 (int8_tensorwise), INT6 (w6a8_int8) e INT4 (asym_w4a8_int8), todos con ConvRot |
| Idiomas soportados | no disponible (prompts en texto; no se especifican idiomas) |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | safetensors de un solo archivo para ComfyUI (diffusion-single-file) |

## Arquitectura y entrenamiento

El modelo base, AstraliteHeart/pony-diffusion, es un fine-tune de Stable Diffusion v1.4 entrenado a partir de Waifu-Diffusion y orientado a la generacion de imagenes de personajes e ilustracion. Esta publicacion no reentrena el modelo: aplica cuantizacion posteriores al entrenamiento (PTQ) con la tecnica ConvRot sobre los pesos upstream en FP32, convirtiendo la UNet en pesos de 8, 6 y 4 bits. Se conservan en FP16 las capas Conv2d, el text encoder CLIP ViT-L/14 y el VAE.

Segun la model card, todos los tiers estan empaquetados a un unico ancho de bits, sin capas de fallback INT8 mezcladas, y cargan directamente con los kernels de comfy-kitchen en ComfyUI. La evaluacion del autor, realizada en una RTX 5070 de 12 GB con 10 casos (6 T2I cuadrados, 2 T2I no cuadrados y 2 I2I sobre renders reales), compara los cuantizados frente al FP16 y BF16 de referencia mediante similitud coseno, SSIM, PSNR y LPIPS. No se detallan la composicion del dataset ni el proceso de entrenamiento del modelo upstream.

## Capacidades

- Generacion de imagenes text-to-image (T2I) mediante prompts de texto.
- Generacion de imagenes con dimensiones no cuadradas (se evaluo con 768x512 y 512x768).
- Image-to-image (I2I) sobre renders reales, segun los casos de evaluacion del autor.
- Estilos de ilustracion y personajes, heredados del fine-tune Pony Diffusion V1 sobre Stable Diffusion v1.4.
- Ejecucion nativa en ComfyUI con el nodo Load Checkpoint (ComfyUI >= v0.45.0) y los kernels de comfy-kitchen.
- Compatibilidad con workflows de ComfyUI proporcionados en el repositorio (text-to-image en JSON y PNG).
- Soporte de tres tamanos de checkpoint intercambiables (INT8, INT6, INT4) segun el equilibrio entre memoria y fidelidad.
- Tool calling o agentes: no disponible (no es un modelo de lenguaje).

## Casos de uso

- Generacion rapida de ilustraciones en ComfyUI: cargar el checkpoint INT8 a traves del nodo Load Checkpoint y generar imagenes cuadradas o no cuadradas con 30 pasos y sampler euler/normal, obteniendo tiempos de 1,62 s por imagen en una RTX 5070 de 12 GB.
- Despliegue en GPU de consumo con VRAM limitada: usar el tier INT4 (1,75 GB) en tarjetas de 8-12 GB cuando el FP16 no cabe junto con otros modelos en memoria, renunciando a algo de fidelidad (SSIM media 0,83018, LPIPS 0,1108).
- Iteracion de prompts con calidad cercana al original: el tier INT8 obtiene similitud coseno media 0,99659 y SSIM 0,95947 frente al FP16, lo que lo hace adecuado para prototipado de prompts sin la sobrecarga del modelo sin cuantizar.
- Pipeline de I2I para retoques sobre renders reales: segun la evaluacion del autor, los checkpoints soportan casos de I2I con imagenes de render real, utiles en flujos de trabajo con ControlNet o referencias visuales.
- Uso en ComfyUI sin nodos personalizados: al integrarse de forma nativa con los kernels comfy-kitchen, evita instalar extensiones adicionales y simplifica el mantenimiento de instalaciones ya existentes.
- Distribucion y puesta en produccion con requisitos de almacenamiento: los archivos de 1,75-1,87 GB reducen el tamano del repositorio (5,4 GB en total) frente a los pesos FP32 de 4,27 GB, facilitando la descarga y el intercambio de checkpoints entre equipos.

## Benchmarks y rendimiento

Resultados publicados por el autor en RTX 5070 de 12 GB, 10 casos (6 T2I cuadrados, 2 T2I no cuadrados, 2 I2I sobre renders reales), 30 pasos, euler/normal:

| Tier | Coseno medio / minimo | SSIM medio / minimo | PSNR medio / minimo | LPIPS medio | Tiempo caliente por imagen |
|---|---|---|---|---|---|
| FP16 Baseline | referencia | referencia | referencia | referencia | 1,68 s |
| BF16 Reference | 0,99262 / 0,97104 | 0,94451 / 0,79428 | 33,99 / 21,23 dB | 0,0317 | 1,67 s |
| INT8 ConvRot | 0,99659 / 0,98711 | 0,95947 / 0,82780 | 35,78 / 22,69 dB | 0,0227 | 1,62 s |
| INT6 ConvRot | 0,99351 / 0,97468 | 0,92867 / 0,75269 | 31,34 / 20,54 dB | 0,0410 | 2,66 s |
| INT4 ConvRot | 0,98208 / 0,95378 | 0,83018 / 0,53914 | 24,94 / 15,60 dB | 0,1108 | 2,58 s |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el autor evalua en una GPU de 12 GB (RTX 5070) y los checkpoints ocupan entre 1,75 GB y 1,87 GB en disco, por lo que el uso de VRAM sera de varios GB adicionales por activaciones y latentes.
- GPU recomendadas: el autor cita una RTX 5070 de 12 GB; requiere GPU CUDA con kernels comfy-kitchen. No se especifican otras GPU.
- GPU de consumo: cabe en tarjetas de 12 GB (RTX 5070 segun la evaluacion); no se confirma compatibilidad con tarjetas menores a 8 GB.
- Despliegue: ComfyUI >= v0.45.0 con el nodo Load Checkpoint y los kernels nativos comfy-kitchen; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput: en RTX 5070 de 12 GB, entre 1,62 s y 2,66 s por imagen (segun tier) con 30 pasos, sampler euler y scheduler normal.

## Comparativa con modelos similares

| Modelo | Formato | Tamano aprox. | Precision | Licencia | Integracion ComfyUI |
|---|---|---|---|---|---|
| AstraliteHeart/pony-diffusion (FP16) | safetensors | 2,13 GB | FP16 | CreativeML Open RAIL-M | Estandar |
| AstraliteHeart/pony-diffusion (FP32) | safetensors | 4,27 GB | FP32 | CreativeML Open RAIL-M | Estandar |
| SUSSYEATING/Pony-Diffusion-V1-ConvRot INT8 | safetensors | 1,87 GB | int8_tensorwise | CreativeML Open RAIL-M | Nativa (comfy-kitchen) |
| SUSSYEATING/Pony-Diffusion-V1-ConvRot INT6 | safetensors | 1,82 GB | w6a8_int8 | CreativeML Open RAIL-M | Nativa (comfy-kitchen) |
| SUSSYEATING/Pony-Diffusion-V1-ConvRot INT4 | safetensors | 1,75 GB | asym_w4a8_int8 | CreativeML Open RAIL-M | Nativa (comfy-kitchen) |

No se dispone de datos de otros modelos cuantizados comparables ni de metricas de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Los sesgos del modelo upstream (Pony Diffusion V1 sobre Waifu-Diffusion) no estan documentados en la informacion disponible; el fine-tune esta orientado a personajes e ilustracion, lo que limita su uso en fotografia realista.
- Riesgo de alucinacion visual: como modelo de difusion, no garantiza fidelidad a prompts complejos ni a detalles especificos; no se detallan metricas de adherencia al texto.
- El tier INT4 muestra una caida notoria en fidelidad frente a FP16 (SSIM medio 0,83018, minimo 0,53914, LPIPS 0,1108), por lo que no es recomendable cuando se busca maxima calidad.
- INT6 e INT4 presentan tiempos por imagen superiores al INT8 (2,66 s y 2,58 s frente a 1,62 s) en la evaluacion del autor, probablemente por el costo de kernels de menor ancho de bits.
- Requiere ComfyUI en version 0.45.0 o superior y GPU CUDA con kernels comfy-kitchen; no funciona con versiones anteriores sin adaptacion.
- Restricciones de licencia: los checkpoints son derivados bajo CreativeML Open RAIL-M, con prohibiciones de uso para finalidades recogidas en el Attachment A; la redistribucion obliga a acompanar LICENSE.md y NOTICE.
- El modelo base es una licencia con restricciones de uso y no es una licencia permisiva tipo Apache o MIT; revisar las restricciones antes de un uso comercial.
- No se especifican idiomas soportados ni tamano de contexto; las entradas son prompts de texto sin informacion de ventana.
- No se dispone de informacion sobre parametros totales del modelo, dataset de entrenamiento ni resultados de adherencia semantica.

## Enlaces

- Hugging Face: https://huggingface.co/SUSSYEATING/Pony-Diffusion-V1-ConvRot
- Modelo base: https://huggingface.co/AstraliteHeart/pony-diffusion
- Metricas INT8: https://huggingface.co/SUSSYEATING/Pony-Diffusion-V1-ConvRot/blob/main/metrics/pony_v1_int8.json
- Metricas INT6: https://huggingface.co/SUSSYEATING/Pony-Diffusion-V1-ConvRot/blob/main/metrics/pony_v1_int6.json
- Metricas INT4: https://huggingface.co/SUSSYEATING/Pony-Diffusion-V1-ConvRot/blob/main/metrics/pony_v1_int4.json
- Workflow T2I (JSON): https://huggingface.co/SUSSYEATING/Pony-Diffusion-V1-ConvRot/blob/main/workflows/pony_diffusion_v1_t2i.json
- Licencia: https://huggingface.co/SUSSYEATING/Pony-Diffusion-V1-ConvRot/blob/main/LICENSE.md
- NOTICE: https://huggingface.co/SUSSYEATING/Pony-Diffusion-V1-ConvRot/blob/main/NOTICE
