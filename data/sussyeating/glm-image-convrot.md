# SUSSYEATING/GLM-Image-ConvRot

## Resumen

GLM-Image ConvRot es un conjunto de checkpoints cuantizados de un solo archivo (formato `safetensors`) del modelo zai-org/GLM-Image, una arquitectura híbrida compuesta por un VLM autorregresivo de 9B parámetros y un decoder de difusión DiT de 7B parámetros. Lo desarrolla el usuario SUSSYEATING y se distribuye con licencia MIT para su uso en ComfyUI mediante el nodo personalizado ComfyUI-GLM-Image y para `diffusers` con `comfy-kitchen`.

El modelo resuelve el problema de los requisitos de memoria del GLM-Image original en BF16 (34,08 GB combinados): cuantiza las capas lineales del DiT (7B) y del VLM/ViT (9B) con el método ConvRot, manteniendo sin cuantizar los embeddings, las cabezas de salida, el codificador tipográfico ByT5 y el VAE. Se ofrecen tres niveles: INT8 (`int8_tensorwise`, 18,10 GB), INT6 (`w6a8_int8`, 15,10 GB) e INT4 (`asym_w4a8_int8`, 11,10 GB), con reducciones de tamaño del 46,9 %, 55,7 % y 67,4 % respecto a BF16.

Es relevante ahora porque permite ejecutar en GPU de consumo (hasta 18,54 GB de pico de VRAM en INT4 según las métricas del autor) un pipeline de generación y edición de imágenes que, en BF16, requiere 40,56 GB de VRAM en la propia medición del autor, con una pérdida de fidelidad medida y documentada respecto al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: VLM autorregresivo (9B) + decoder de difusión DiT (7B) |
| Parametros totales | 16B combinados (9B VLM + 7B DiT) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`), método ConvRot |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors de un solo archivo (uso con `diffusers` + `comfy-kitchen` o ComfyUI) |
| Tamaño del repositorio | 44,3 GB |
| Uso en producción | Requiere la librería `comfy-kitchen` y GPU CUDA |

## Arquitectura y entrenamiento

La arquitectura subyacente, zai-org/GLM-Image, combina un modelo de lenguaje-visión autorregresivo de 9B parámetros, que actúa como prior autoregresivo y codificador de texto e imagen, con un decoder de difusión DiT de 7B parámetros. Además integra un codificador tipográfico ByT5, un VAE y cabezas de salida.

Esta versión ConvRot no es un modelo entrenado desde cero: cuantiza las capas lineales del DiT y del VLM/ViT mediante el método ConvRot para su ejecución con `comfy-kitchen`, dejando sin cuantizar los módulos sensibles (embeddings, heads, ByT5 y VAE). El autor proporciona comparaciones visuales de cuatro vías (BF16, INT8, INT6, INT4) y métricas de reconstrucción DiT-aislada (PSNR/SSIM) así como de adherencia del VLM (teacher-forced top-1 y KL). No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto a imagen (text-to-image), con énfasis documentado en tipografía e infografías densas (gracias al encoder ByT5).
- Edición de imagen a imagen (image-to-image) y edición de imágenes.
- Transferencia de estilo (documentado con ejemplo de ilustración a tinta y acuarela).
- Preservación de identidad de referencia en nuevas escenas.
- Consistencia multi-imagen y multi-sujeto.
- Generación bilingüe chino/inglés (ejemplo widescreen 1280x768 ZH/EN).
- Resolución habitual de trabajo 1024x1024; el autor muestra también 1280x768.
- Capacidades heredadas del componente VLM como prior autoregresivo (nodo "GLM-Image AR Prior Only").

## Casos de uso

- Generación de carteles y material tipográfico: el encoder ByT5 permite renderizar texto complejo y multilingual; adecuado para pósters e infografías según las comparativas del autor.
- Edición de imágenes por instrucción (I2I): modificación de una imagen de referencia (por ejemplo, cambio de estación o iluminación) manteniendo la composición.
- Transferencia de estilo: aplicar estilos artísticos (acuarela, tinta) a una imagen existente mediante el nodo de estilo.
- Consistencia de personaje o producto: uso del "Reference Stack" y del nodo multi-sujeto para mantener identidad en escenas nuevas.
- Producción de material gráfico bilingüe ZH/EN: útil para campañas dirigidas a mercados asiáticos y anglosajones con texto renderizado en la imagen.
- Despliegue en GPU de consumo: las variantes INT6/INT4 permiten ejecutar el pipeline con pico de VRAM de 18,54 GB (INT4), habilitando estaciones de trabajo con RTX 4090 (24 GB) o RTX PRO 6000 (96 GB) para streaming de pesos vía DynamicVRAM en ComfyUI.
- Prototipado de workflows ComfyUI: nodos dedicados (Text to Image, Image Edit, Multi-Subject, All-in-One, AR Prior Only) facilitan pruebas encadenadas sin código.

## Benchmarks y rendimiento

Mediciones del autor en RTX PRO 6000 Blackwell 96 GB, 1024x1024, 50 pasos DiT, frente a BF16 (zai-org/GLM-Image):

| Tier | Pico VRAM | Tiempo DiT | DiT-Only PSNR (cabin / poster / watch) | DiT-Only SSIM | VLM Top-1 / KL |
| :--- | :---: | :---: | :---: | :---: | :---: |
| BF16 baseline | 40,56 GB | 22,05 s | referencia | 1,0000 | 100,0 % / 0,0000 |
| INT8 ConvRot | 24,60 GB | 17,70 s | 45,92 / 43,44 / 40,26 dB | 0,9981 / 0,9970 / 0,9968 | 92,40 % / 0,0902 |
| INT6 ConvRot | 21,98 GB | 18,41 s | 40,76 / 38,25 / 35,98 dB | 0,9967 / 0,9927 / 0,9934 | 91,55 % / 0,0941 |
| INT4 ConvRot | 18,54 GB | 17,74 s | 32,41 / 28,56 / 29,46 dB | 0,9836 / 0,9607 / 0,9761 | 89,85 % / 0,1017 |

No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, FID, CLIP score) en la información disponible.

## Requisitos de hardware

- Pico de VRAM medido por el autor: 40,56 GB (BF16), 24,60 GB (INT8), 21,98 GB (INT6) y 18,54 GB (INT4) a 1024x1024 y 50 pasos.
- GPU de referencia del autor: RTX PRO 6000 Blackwell 96 GB.
- Cabe en GPU de consumo: la variante INT4 (18,54 GB) entra en una RTX 4090 de 24 GB; INT8/INT6 requieren más de 21 GB, por lo que una RTX 4090 de 24 GB es justa y una RTX 5090 (32 GB) o superior es más cómoda. ComfyUI DynamicVRAM permite streaming de pesos en GPUs de 8–96 GB según el autor.
- Requiere GPU CUDA y `comfy-kitchen` (>=0.2.41 según la sección de quickstart).
- Tiempo del DiT: 17,70 s (INT8), 18,41 s (INT6), 17,74 s (INT4) frente a 22,05 s BF16 en la RTX PRO 6000.
- Opciones de despliegue: ComfyUI con el nodo ComfyUI-GLM-Image (registro oficial `comfyui-glm-image`) o `diffusers` con `glm_image_convrot.py` y `comfy-kitchen`. No se documenta vLLM, llama.cpp, Ollama ni TGI (no aplican al pipeline DiT híbrido).

## Comparativa con modelos similares

| Aspecto | GLM-Image ConvRot (este repo) | zai-org/GLM-Image (BF16) | Otros modelos de difusión cuantizados |
| :--- | :--- | :--- | :--- |
| Parámetros | 16B combinados (9B VLM + 7B DiT) | 16B combinados | No disponible |
| Tamaño en disco | 18,10 / 15,10 / 11,10 GB (INT8/6/4) | 34,08 GB | No disponible |
| Contexto | No disponible | No disponible | No disponible |
| Licencia | MIT | MIT | No disponible |
| Idiomas | zh, en | zh, en | No disponible |
| Formatos | Safetensors single-file, `comfy-kitchen` | Safetensors | No disponible |

No se dispone de comparativas homogéneas con otros modelos cuantizados de imagen híbridos VLM+DiT en la información suministrada.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: en INT4 el PSNR DiT-only baja a 32,41 / 28,56 / 29,46 dB y el top-1 del VLM cae al 89,85 %, lo que puede producir artefactos en tipografía fina y pérdida de adherencia al prompt.
- Solo se documentan dos idiomas (chino e inglés); el comportamiento en castellano no está evaluado.
- Riesgo de alucinación textual e inconsistencia de sujetos propio de pipelines VLM+DiT; las comparativas muestran diferencias visibles entre tiers.
- No es un modelo de lenguaje general: su salida es imagen (o tokens prior), no texto libre.
- La licencia MIT se aplica a este repositorio de cuantización; conviene verificar la licencia del modelo base zai-org/GLM-Image antes de uso comercial.
- Requiere dependencias específicas (`comfy-kitchen`, GPU CUDA y ComfyUI >= v0.45.0 para DynamicVRAM); no es ejecutable en entornos sin CUDA.
- El repositorio pesa 44,3 GB en total: hay que descargar solo el par de archivos del tier elegido.
- Los requisitos exactos de memoria dependen de la resolución y del número de pasos; las mediciones son a 1024x1024 y 50 pasos.

## Enlaces

- Hugging Face: https://huggingface.co/SUSSYEATING/GLM-Image-ConvRot
- Modelo base: https://huggingface.co/zai-org/GLM-Image
- Repositorio ComfyUI-GLM-Image: https://github.com/SUSSYEATING/ComfyUI-GLM-Image
- ComfyUI Registry: https://registry.comfy.org/nodes/comfyui-glm-image
- Quickstart Python (`diffusers` + `comfy-kitchen`) y ficheros de métricas (`metrics/*.json`) y comparativas (`comparisons/*.png`): disponibles en el propio repositorio de Hugging Face.
