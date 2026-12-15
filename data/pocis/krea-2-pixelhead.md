# pocis/Krea-2-PixelHead

## Resumen

Krea-2-PixelHead es una cabeza de lectura directa de píxel (direct pixel readout head) de 27,49 millones de parámetros (52,6 MiB en BF16) desarrollada por el usuario pocis para el modelo de generación de imagen Krea-2. Su función es sustituir al VAE oficial (`qwen_image_vae.safetensors`, 242,0 MiB) en el proceso de decodificación de latentes a imagen RGB, reduciendo la latencia de decodificación de 1468,90 ms a 59,55 ms (una mejora de 24,7×) y el VRAM extra necesario de aproximadamente 1,8–5,5 GB a menos de 0,2 GB.

La pieza se apoya en la formulación de lectura directa de píxel del artículo *FastFrames: Video Generation at Interactive Latency* (arXiv:2611.23226, Apple y Cornell, 2026) y en el trabajo previo de Seunghyun Ji (`sorryhyun`) sobre decodificadores de píxel para modelos Anima. En lugar de pasar por un VAE 3D-causal, la cabeza lee los tokens de imagen objetivo modulados de 6144 dimensiones de `SingleStreamDiT` justo antes de `last.linear` (descartando tokens de texto y de referencia de estilo) y los fusiona con los parches latentes denoizados de 2×2 (`d_lat = 64`) para producir RGB directamente.

Es relevante ahora porque permite flujos de text-to-image en ComfyUI con decodificación casi instantánea y huella de memoria mínima, lo que facilita la generación interactiva y el despliegue en GPUs con poca VRAM, a costa de una fidelidad perceptual inferior al VAE oficial (LPIPS-VGG de 0,2300 frente a la referencia).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de decodificacion directa de pixel (ConvNeXt sin skip + PixelShuffle 1x/2x, fusion de parches latentes 2x2 y lectura RGB puenteada desde SingleStreamDiT) |
| Parametros totales | 27,49 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de imagen) |
| Tipos de cuantizacion | BF16 (tronco) con proyeccion de salida FP32; checkpoint completo en FP32 |
| Idiomas soportados | en, zh (etiquetas de la model card; el modelo no procesa texto directamente) |
| Licencia | MIT |
| Formato de pesos | safetensors (`krea2_pixel_head_bf16.safetensors`, `krea2_pixel_head.safetensors`) |

## Arquitectura y entrenamiento

La cabeza se inserta en el grafo de Krea-2 mediante un nodo de "tap" sobre el cable `MODEL` antes de `KSampler`: captura las características de los tokens de imagen objetivo de 6144 dimensiones justo antes de `last.linear` en el `SingleStreamDiT`, eliminando los tokens de texto y de referencia de estilo, y las combina con los parches latentes denoizados de 2×2 (`d_lat = 64`). La lectura se realiza con un tronco ConvNeXt sin conexiones skip y módulos `PixelShuffle` de factor 1x y 2x, con una proyección de salida en FP32 y lectura RGBA.

El entrenamiento sigue el pipeline de `sorryhyun/anima_lora`: destilación de un solo paso con teacher forcing mediante un `ReplayBuffer` contra `VAE(x̂0)`, refinamiento adversarial con wavelet de Haar 2D y `LL` desacoplado, y fusión de parches latentes con captura de características exacta respecto a CFG antes de la capa lineal. La model card atribuye partes sustanciales de la arquitectura, el flujo de trabajo de tap-and-decode en ComfyUI y el pipeline de entrenamiento al trabajo original de Seunghyun Ji (`sorryhyun`), así como a la formulación de FastFrames (arXiv:2611.23226). No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Decodificacion directa de latentes de Krea-2 a imagen RGB sin VAE, con lectura RGB puenteada de 6144 dimensiones.
- Compatible con Krea-2 en sus variantes `Comfy-Org/Krea-2`, `krea/Krea-2-Turbo` y `krea/Krea-2-Raw`, incluidas cuantizaciones FP8, INT8 y GGUF, y fine-tunes.
- Salida RGBA (canal alfa incluido).
- Integracion nativa en ComfyUI mediante los nodos `Krea-2 Pixel Head Tap` y `Krea-2 Pixel Decode (Zero VAE)`.
- Flujo de trabajo "Zero-VAE" con comparacion opcional contra el VAE oficial, disponible en ingles y chino simplificado.
- No es un modelo generativo autonomo: no genera texto, codigo, matematicas, vision ni tool calling; actua como decodificador acoplado a Krea-2.

## Casos de uso

- Generacion de imagen interactiva en ComfyUI: al sustituir `VAEDecode` por `Krea-2 Pixel Decode (Zero VAE)`, la decodificacion pasa de 1468,90 ms a 59,55 ms, lo que permite iterar prompts y semillas con retroalimentacion casi inmediata en lugar de esperar segundos por cada imagen.
- Despliegue en GPUs con VRAM limitada: el VAE oficial exige entre 1,8 y 5,5 GB adicionales, mientras que esta cabeza usa menos de 0,2 GB, por lo que encaja en tarjetas consumer de gama media donde el VAE completo no cabe junto al modelo base.
- Pipelines de generacion por lotes (batch): el ahorro de 24,7× por imagen se multiplica en lotes grandes, reduciendo el tiempo total de render en entornos de produccion de contenido grafico.
- Prototipado rapido de fine-tunes de Krea-2: al ser compatible con cuantizaciones FP8, INT8 y GGUF y con fine-tunes, permite evaluar variantes del modelo base sin cargar el VAE en cada iteracion.
- Generacion de imagenes con transparencia: la lectura RGBA permite obtener canal alfa directamente, util para assets de interfaz o composicion sobre fondos arbitrarios.
- Investigacion sobre decodificadores sin VAE: el repositorio de entrenamiento `FastFrames-PixelHead-Trainer` y las notas de hooks de DiT sirven como base reproducible para experimentar con lectura directa de pixel en otros modelos de difusion.
- Comparativa de calidad en flujos de trabajo: los workflows incluyen la comparacion opcional contra el VAE oficial, lo que permite decidir caso por caso si se prioriza velocidad (pixel head) o fidelidad (VAE).

## Benchmarks y rendimiento

Evaluacion sobre un split held-out de bellas artes a 768×768 en NVIDIA L4:

| Decodificador | Tamano | Latencia mediana | Aceleracion | PSNR (↑) | LPIPS-VGG (↓) | VRAM extra |
|---|---|---|---|---|---|---|
| `qwen_image_vae` oficial | 242,0 MiB | 1468,90 ms | 1,0× | (referencia) | 0,0000 | ~1,8–5,5 GB |
| `Krea2PixelHead` | 52,6 MiB | 59,55 ms | 24,7× | 33,33 dB | 0,2300 | < 0,2 GB |

PSNR por muestra (recortes 1:1 frente al VAE oficial): retrato con cuello de encaje 37,1 dB; manos de retrato al oleo 39,1 dB; ilustracion en color 32,9 dB; aguafuerte en cobre 30,8 dB.

## Requisitos de hardware

- VRAM extra para inferencia: menos de 0,2 GB, frente a los aproximadamente 1,8–5,5 GB del VAE oficial.
- Peso del checkpoint: 52,6 MiB en BF16 (recomendado) o 104,9 MiB en FP32.
- GPU de referencia en los benchmarks: NVIDIA L4.
- Cabe en cualquier GPU consumer con margen para el modelo base de Krea-2, ya que la cabeza apenas anade memoria.
- Opciones de despliegue: ComfyUI con el nodo `ComfyUI-Krea2-PixelHead` (instalable via ComfyUI Manager como `comfyui-krea2-pixelhead` o `git clone`); los pesos se colocan en `ComfyUI/models/pixel_heads/` o `ComfyUI/models/vae/`.
- Latencia y throughput: 59,55 ms medianos por decodificacion a 768×768 en L4 (24,7× mas rapido que el VAE oficial).

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Latencia | PSNR | LPIPS-VGG | Canales | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| `pocis/Krea-2-PixelHead` | 27,49 M / 52,6 MiB BF16 | 59,55 ms | 33,33 dB | 0,2300 | RGB (lectura RGBA) | MIT | Hugging Face + ComfyUI |
| `pocis/Qwen-Image-2.1-PixelHead` v0.3 | 79,3 MiB | 37,5 ms | 33,81 dB | 0,0736 | RGBA 4 canales | no disponible en la informacion | Hugging Face + ComfyUI |
| `pocis/Qwen-Image-2.1-PixelHead` v0.1 | 48,8 MiB | 7,8 ms | no disponible | no disponible | RGBA 4 canales | no disponible en la informacion | Hugging Face + ComfyUI |
| `pocis/MiniMax-H3-Video-PixelHead` | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion | Preview, no recomendado para produccion |
| `qwen_image_vae` oficial (referencia) | 242,0 MiB | 1468,90 ms | referencia | 0,0000 | RGB | no disponible en la informacion | Incluido con Krea-2 |

## Limitaciones y advertencias

- Fidelidad perceptual inferior al VAE oficial: LPIPS-VGG de 0,2300 frente a 0,0000 de referencia; el PSNR de 33,33 dB implica diferencias visibles en texturas finas.
- La model card no documenta sesgos conocidos ni evaluaciones de sesgo; al heredar el comportamiento de Krea-2, los sesgos del modelo base se trasladan a la salida.
- Riesgo de artefactos en detalles de alta frecuencia, coherente con el LPIPS reportado; en la familia de cabezas de pixel del mismo autor, la variante de video MiniMax-H3 se describe explicitamente con texturas de alta frecuencia suaves.
- Dependencia estricta del modelo base: solo funciona con Krea-2 y sus variantes y fine-tunes; no es un decodificador generico.
- Requiere instalar nodos personalizados de ComfyUI (`ComfyUI-Krea2-PixelHead`) y seguir un flujo de tap-and-decode concreto; no funciona como sustituto directo de `VAEDecode` sin reconfigurar el grafo.
- Licencia MIT: permite uso comercial, pero la atribucion a Seunghyun Ji (`sorryhyun`) y a los autores de FastFrames debe conservarse segun los terminos de la model card.
- El repositorio tiene 0 descargas y 5 likes en el momento de la consulta, por lo que la validacion comunitaria es muy limitada.
- No hay datos publicados sobre rendimiento en otros idiomas, resoluciones distintas de 768×768 ni en GPUs diferentes de la L4.

## Enlaces

- Hugging Face: https://huggingface.co/pocis/Krea-2-PixelHead
- Nodo ComfyUI (GitHub): https://github.com/Wither033/ComfyUI-Krea2-PixelHead
- Comfy Registry: https://registry.comfy.org/publishers/wither033/nodes/comfyui-krea2-pixelhead
- Repositorio de entrenamiento: https://github.com/Wither033/FastFrames-PixelHead-Trainer
- Coleccion de Hugging Face: https://huggingface.co/collections/pocis/fastframes-zero-vae-direct-pixelheads-comfyui-6b031df8e9212f8bae294154
- Paper FastFrames: https://arxiv.org/abs/2611.23226
- Trabajo original de Seunghyun Ji: https://huggingface.co/sorryhyun
- Repositorio `anima_lora`: https://github.com/sorryhyun/anima_lora
- Decodificador `anima_pixel_decoder`: https://huggingface.co/sorryhyun/anima-pixel-decoder
- Nodo `ComfyUI-Anima-PixelDecoder`: https://github.com/sorryhyun/ComfyUI-Anima-PixelDecoder
- Modelo base: https://huggingface.co/Comfy-Org/Krea-2
- Variante Turbo: https://huggingface.co/krea/Krea-2-Turbo
- Variante Raw: https://huggingface.co/krea/Krea-2-Raw
