# SUSSYEATING/Pony-Soup-V2-ConvRot

## Resumen

Pony Soup V2 ConvRot es un conjunto de checkpoints cuantizados en un solo archivo de tipo diffusion-single-file para ComfyUI, derivados del modelo de difusion AstraliteHeart/pony-soup-v2 (a su vez construido sobre Stable Diffusion v1.5). Lo publica el usuario SUSSYEATING y ofrece tres niveles de cuantizacion ConvRot: INT8 (int8_tensorwise), INT6 (w6a8_int8) e INT4 (asym_w4a8_int8), todos en formato safetensors y cargables directamente con el nodo Load Checkpoint de ComfyUI 0.45.0 o superior mediante los kernels nativos de comfy-kitchen.

El modelo resuelve el problema de ejecutar un checkpoint de SD 1.5 afinado para la estetica Pony Diffusion en GPUs con poca VRAM: reduce el peso de los pesos de 2,13 GB en FP16 a entre 1,87 GB (INT8) y 1,75 GB (INT4), preservando en FP16 las capas Conv2d, el codificador de texto CLIP ViT-L/14 y el VAE personalizado del modelo base. Es relevante porque permite inferencia text-to-image en resoluciones de 512x512, 768x768, 512x768 y 768x512 con CLIP skip 1 y 2 en GPUs de consumo como la RTX 5070 de 12 GB, donde la version FP16 de referencia tarda 1,83 s por imagen.

La cuantizacion es estricta por nivel (sin capas de respaldo INT8 mezcladas en los niveles INT6 e INT4) y el autor publica metricas de fidelidad frente a FP16 (coseno, SSIM, PSNR, LPIPS) y comparativas visuales para 10 casos de prueba. La licencia es CreativeML Open RAIL-M, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente (UNet + CLIP ViT-L/14 + VAE), derivada de Stable Diffusion v1.5 / Pony Diffusion |
| Parametros totales | no disponible (pesos en FP16: 2,13 GB; FP32: 4,27 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image sin ventana de contexto textual) |
| Tipos de cuantizacion | INT8 (int8_tensorwise), INT6 (w6a8_int8), INT4 (asym_w4a8_int8); Conv2d, CLIP y VAE en FP16 |
| Idiomas soportados | no disponible (prompts en texto; el modelo base usa CLIP ViT-L/14) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (diffusion-single-file) |
| Tamano del repo | 5,4 GB |
| Resoluciones soportadas | 512x512, 768x768, 512x768, 768x512 |
| CLIP skip | 1 y 2 |
| Modelo base | AstraliteHeart/pony-soup-v2 |

## Arquitectura y entrenamiento

La arquitectura es la de Stable Diffusion v1.5: un UNet de difusion latente que opera sobre representaciones comprimidas por un VAE, condicionado por un codificador de texto CLIP ViT-L/14. El modelo base, pony-soup-v2, es un fine-tuning orientado a la estetica Pony Diffusion. Este repositorio no entrena un modelo nuevo: aplica cuantizacion ConvRot a los pesos FP32 del modelo base y los empaqueta en checkpoints de archivo unico para ComfyUI.

La cuantizacion ConvRot reduce los pesos del UNet a INT8, INT6 o INT4 segun la variante, manteniendo en FP16 las capas Conv2d, el text encoder CLIP ViT-L/14 y el VAE personalizado de Pony Soup V2. Cada nivel es estrictamente de un solo ancho de bit, sin capas de respaldo INT8 mezcladas. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si se emplearon tecnicas de RLHF o DPO; tampoco se documenta ningun mecanismo de decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de imagenes text-to-image en resoluciones 512x512, 768x768, 512x768 y 768x512.
- Ejecucion nativa en ComfyUI mediante el nodo Load Checkpoint (ComfyUI >= 0.45.0) con kernels comfy-kitchen, sin nodos adicionales.
- Compatibilidad con CLIP skip 1 y CLIP skip 2.
- Soporte de image-to-image (I2I), incluido en el conjunto de evaluacion del autor.
- Cuantizacion en tres niveles (INT8, INT6, INT4) para ajustar el uso de VRAM.
- Inferencia en GPU CUDA; no se documenta soporte de CPU ni de otros backends.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades de audio o vision mas alla del pipeline text-to-image.

## Casos de uso

- Generacion de ilustraciones en estilo Pony Diffusion en equipos con GPU de 12 GB: el checkpoint INT8 ocupa 1,87 GB y tarda 1,77 s por imagen en una RTX 5070, por lo que permite iterar rapidamente sobre prompts en 512x512 y 768x768.
- Despliegue en ComfyUI sin nodos personalizados: al cargarse con el nodo Load Checkpoint estandar (ComfyUI >= 0.45.0), se integra en flujos existentes de generacion de imagenes sin instalar extensiones.
- Prototipado en GPUs de consumo con VRAM limitada: la variante INT4 (1,75 GB) reduce el peso un 59,0 % frente a FP32 y un 18,0 % frente a FP16, lo que facilita ejecutar el modelo junto a otros componentes del pipeline.
- Generacion de imagenes verticales y horizontales: el soporte de 512x768 y 768x512 cubre formatos de retrato y paisaje sin recortes, con CLIP skip 1 y 2 segun el estilo deseado.
- Image-to-image para variaciones de una imagen de referencia: el modelo admite I2I y el autor lo incluye en su bateria de evaluacion de 10 casos, util para refinar composiciones existentes.
- Evaluacion comparativa de cuantizaciones: las metricas publicadas (coseno, SSIM, PSNR, LPIPS) permiten elegir el nivel de cuantizacion segun la tolerancia a perdida de fidelidad, por ejemplo INT8 para maxima calidad o INT4 para minimo consumo de VRAM.
- Integracion en pipelines de generacion por lotes en CUDA: el tiempo de calentamiento de 1,77 s por imagen en INT8 y 2,66-2,78 s en INT4/INT6 permite estimar el throughput de lotes pequenos en una sola GPU.

## Benchmarks y rendimiento

Metricas de fidelidad frente a FP16 (AstraliteHeart/pony-soup-v2) en 10 casos (512x512, 768x768, 512x768, 768x512, CLIP skip 1 y 2, I2I), medidas en una RTX 5070 de 12 GB:

| Nivel | Coseno medio / minimo | SSIM medio / minimo | PSNR medio / minimo | LPIPS medio / maximo | Tiempo caliente por imagen |
|---|---|---|---|---|---|
| FP16 (referencia) | ref | ref | ref | ref | 1,83 s |
| BF16 (referencia) | 0,99539 / 0,98557 | 0,96522 / 0,90825 | 34,00 / 24,99 dB | 0,0247 / 0,0809 | 1,85 s |
| INT8 ConvRot | 0,99147 / 0,94233 | 0,96054 / 0,85699 | 33,20 / 19,16 dB | 0,0307 / 0,1460 | 1,77 s |
| INT6 ConvRot | 0,98286 / 0,92494 | 0,92348 / 0,82772 | 29,26 / 18,46 dB | 0,0626 / 0,1667 | 2,78 s |
| INT4 ConvRot | 0,96062 / 0,85212 | 0,80271 / 0,54056 | 22,78 / 13,37 dB | 0,1643 / 0,3877 | 2,66 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, FID, CLIP score) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los pesos ocupan 1,87 GB (INT8), 1,82 GB (INT6) y 1,75 GB (INT4), a lo que hay que sumar activaciones, CLIP y VAE en FP16.
- GPU recomendada por el autor para las mediciones: RTX 5070 de 12 GB.
- Requiere GPU CUDA con kernels comfy-kitchen; no se documenta ejecucion en CPU.
- Cabe en GPU de consumo: si, segun las mediciones del autor en una RTX 5070 de 12 GB; no se especifican otros modelos de GPU.
- Opciones de despliegue: ComfyUI >= 0.45.0 con el nodo Load Checkpoint y kernels comfy-kitchen. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- Latencia: 1,77 s por imagen en INT8, 2,78 s en INT6 y 2,66 s en INT4 (tiempo caliente, 10 casos, RTX 5070 12 GB); la referencia FP16 tarda 1,83 s.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros / peso | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pony Soup V2 ConvRot INT8 | 1,87 GB (pesos) | 512x512 a 768x512 | Coseno 0,99147; SSIM 0,96054; 1,77 s/img | creativeml-openrail-m | Hugging Face, ComfyUI |
| Pony Soup V2 ConvRot INT6 | 1,82 GB (pesos) | 512x512 a 768x512 | Coseno 0,98286; SSIM 0,92348; 2,78 s/img | creativeml-openrail-m | Hugging Face, ComfyUI |
| Pony Soup V2 ConvRot INT4 | 1,75 GB (pesos) | 512x512 a 768x512 | Coseno 0,96062; SSIM 0,80271; 2,66 s/img | creativeml-openrail-m | Hugging Face, ComfyUI |
| AstraliteHeart/pony-soup-v2 (FP16) | 2,13 GB (pesos) | 512x512 a 768x512 | Referencia; 1,83 s/img | creativeml-openrail-m | Hugging Face |
| AstraliteHeart/pony-soup-v2 (FP32) | 4,27 GB (pesos) | 512x512 a 768x512 | no disponible | creativeml-openrail-m | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion INT4 degrada notablemente la fidelidad: SSIM minimo de 0,54056, PSNR minimo de 13,37 dB y LPIPS maximo de 0,3877 frente a la referencia FP16; no es adecuada si se exige maxima calidad visual.
- INT6 presenta un tiempo por imagen (2,78 s) superior al de INT8 (1,77 s) y a la referencia FP16 (1,83 s) en las mediciones del autor, por lo que no ofrece ventaja de velocidad frente a INT8.
- El modelo hereda los sesgos y riesgos del modelo base Pony Soup V2 y de Stable Diffusion v1.5; no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion visual y artefactos propios de modelos de difusion; no se documenta una evaluacion de seguridad de contenido.
- La licencia CreativeML Open RAIL-M impone restricciones de uso basadas en el uso (Use-Based Restrictions, seccion III parrafo 5 y anexo A) y obliga a propagar LICENSE.md y NOTICE en cualquier redistribucion.
- Requiere ComfyUI >= 0.45.0 y GPU CUDA con kernels comfy-kitchen; no funciona en versiones anteriores ni en entornos sin CUDA.
- No se documentan idiomas soportados ni calidad multilingue de los prompts; el codificador de texto es CLIP ViT-L/14.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SUSSYEATING/Pony-Soup-V2-ConvRot
- Modelo base: https://huggingface.co/AstraliteHeart/pony-soup-v2
- Licencia (LICENSE.md): https://huggingface.co/SUSSYEATING/Pony-Soup-V2-ConvRot/blob/main/LICENSE.md
- Atribuciones (NOTICE): https://huggingface.co/SUSSYEATING/Pony-Soup-V2-ConvRot/blob/main/NOTICE
- Metricas INT8: https://huggingface.co/SUSSYEATING/Pony-Soup-V2-ConvRot/blob/main/metrics/pony_soup_v2_int8.json
- Metricas INT6: https://huggingface.co/SUSSYEATING/Pony-Soup-V2-ConvRot/blob/main/metrics/pony_soup_v2_int6.json
- Metricas INT4: https://huggingface.co/SUSSYEATING/Pony-Soup-V2-ConvRot/blob/main/metrics/pony_soup_v2_int4.json
