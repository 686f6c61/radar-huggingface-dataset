# StudioYebisu-ship-it/Ming-Image-0.2-Design-Layer-FineQuant-ComfyUI

## Resumen

Ming-Image-0.2-Design-Layer-FineQuant-ComfyUI es un paquete de pesos cuantizados y empaquetados para ComfyUI del modelo `inclusionAI/Ming-Image-0.2-Design-Layer`, un modelo de difusion de tipo Next-DiT especializado en la descomposicion de ilustraciones en capas RGBA independientes. Lo publica el usuario StudioYebisu-ship-it y su proposito es ofrecer paquetes de un solo archivo `.safetensors` que funcionan en una instalacion estandar de ComfyUI sin nodos personalizados.

El repositorio cubre los pesos BF16 originales, cuatro variantes cuantizadas con FineQuant (`int8_bf16mix`, `w4a8_mix`, `fp8_e4m3fn`, `nvfp4_fp8mix`), el VAE RGBA compartido de 4 canales y cuatro flujos de trabajo listos para importar: diseno general, rigging de personajes 2D, rigging Live2D de 11 partes para VTuber y descomposicion por bounding box. Ademas incluye un PSD de 11 capas compatible con Live2D, Photoshop y CLIP STUDIO PAINT, y un script de conversion de PNG a PSD.

El modelo es relevante para el flujo de produccion de arte 2D y VTubing, ya que automatiza una tarea que normalmente requiere trabajo manual de recorte y separacion de partes (pelo delantero, ojos, cejas, boca, cabeza, ropa, extremidades, fondo). El modelo base es un DiT de aproximadamente 6 mil millones de parametros segun la model card, con un text encoder MLLM especifico para esta variante de capas. El tamano del repositorio es de 127,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Next-DiT (modelo de difusion transformer) con VAE RGBA de 4 canales |
| Parametros totales | aproximadamente 6B (segun la model card del autor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | BF16 original, `int8_bf16mix`, `w4a8_mix`, `fp8_e4m3fn`, `nvfp4_fp8mix` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.safetensors` de un solo archivo para ComfyUI; PSD y PNG en el showcase |

## Arquitectura y entrenamiento

El modelo base es un Next-DiT (Diffusion Transformer) especializado en descomposicion de capas, con un text encoder formado por un MLLM, un connector, un MLP y un tokenizer. La variante `0.2-Design-Layer` incorpora los tokens `cap_pad_token` y `x_pad_token` en el DiT, lo que obliga a embeber el metadato `metadata["config"] = '{"transformer": {"image_model": "ming_image"}}'` en cada `.safetensors` para que ComfyUI detecte `MingImage` en lugar de `ZImage`. El text encoder de esta variante tiene pesos de `connector`, `mlp` y `tokenizer.json` entrenados especificamente y no es intercambiable con el de `0.2-Design`.

El paquete FineQuant aplica una cuantizacion guiada por sensibilidad sobre los pesos BF16 originales, generando cuatro variantes con distintos compromisos de precision y memoria. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO, ya que se trata de un modelo de imagen y no de lenguaje.

## Capacidades

- Descomposicion de ilustraciones en capas RGBA independientes con canal alfa real.
- Generacion de un PSD de 11 capas orientado a rigging Live2D (pelo delantero, ojos, cejas, boca, cabeza y cuello, ropa superior, brazos y manos, ropa inferior, piernas y calzado, pelo trasero, fondo).
- Rigging de personajes 2D y VTuber con partes separadas listas para animacion.
- Descomposicion por bounding box para recortes ajustados por parte.
- Salida compatible con Photoshop, CLIP STUDIO PAINT y Live2D Cubism.
- Ejecucion en ComfyUI estandar sin nodos personalizados.
- Conversion de salidas PNG a PSD por capas mediante script incluido (`layers_to_psd.py`, basado en Pillow y NumPy).
- No se documentan capacidades de texto, codigo, matematicas, tool calling, agentes ni audio.

## Casos de uso

- Produccion de VTubers: el modelo separa una ilustracion en 11 partes RGBA con bounding boxes ajustados, que se importan directamente en Live2D Cubism para crear el rigging de un avatar. El showcase reporta 11/11 capas separadas correctamente a 672x896.
- Pipeline de arte para videojuegos 2D: descomposicion automatica de personajes en capas para animacion por huesos o por sprites, reduciendo el trabajo manual de recorte en Photoshop.
- Edicion no destructiva de ilustraciones: generar un PSD por capas permite retocar pelo, ropa o fondo de forma independiente sin volver a dibujar la pieza completa.
- Integracion en ComfyUI existente: los flujos de trabajo incluidos (diseno general, rigging 2D, rigging VTuber de 11 partes y descomposicion por bounding box) se importan en una instalacion estandar sin instalar nodos adicionales.
- Prototipado rapido de assets para CLIP STUDIO PAINT: el PSD de showcase se abre directamente en la herramienta y sirve como plantilla de capas para nuevos personajes.
- Despliegue en GPU de consumo o en la nube: la variante `int8_bf16mix` alcanza un pico de VRAM del DiT de 9,97 GiB en una NVIDIA L4, lo que permite ejecutarla en GPUs de gama media y en instancias cloud economicas.
- Automatizacion de conversion de formatos: el script `layers_to_psd.py` convierte las salidas PNG RGBA de ComfyUI en PSD por capas dentro de un pipeline por lotes.

## Benchmarks y rendimiento

Los datos disponibles corresponden al showcase del propio autor con la variante `int8_bf16mix`, a 672x896, 12 pasos, CFG 2.0, sampler euler/simple y seed 42:

| Metrica | Resultado |
|---|---|
| PSNR composite vs entrada | 36,37 dB |
| SSIM composite vs entrada | 0,9877 |
| PSNR re-stacked (L11 a L1) vs entrada | 29,82 dB |
| SSIM re-stacked (L11 a L1) vs entrada | 0,9532 |
| Capas separadas correctamente | 11/11 |
| Pico de VRAM del DiT (NVIDIA L4) | 9,97 GiB |

No se han publicado resultados de benchmarks comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un modelo de generacion y descomposicion de imagen.

## Requisitos de hardware

- VRAM estimada: el pico del DiT con `int8_bf16mix` es de 9,97 GiB en una NVIDIA L4; las variantes BF16 y de mayor precision requieren mas memoria, aunque no se detalla la cifra exacta.
- GPU recomendadas: NVIDIA L4 validada en el showcase; por rango de memoria, se espera compatibilidad con A100, H100 y RTX 4090 para las variantes de mayor precision, aunque no se confirma en la informacion disponible.
- GPU de consumo: la variante `int8_bf16mix` cabe en GPUs consumer con al menos 12 GB de VRAM; las variantes `fp8_e4m3fn` y `nvfp4_fp8mix` reducen aun mas el requisito, aunque no se aportan cifras concretas.
- Despliegue: ComfyUI estandar (sin nodos personalizados), con paquetes de un solo archivo `.safetensors`.
- Latencia y throughput: no disponibles; el showcase usa 12 pasos con CFG 2.0 y sampler euler/simple, pero no se publican tiempos por imagen.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. La comparativa se limita a las variantes del propio paquete:

| Variante | Precision | VRAM del DiT | Uso recomendado |
|---|---|---|---|
| BF16 original | maxima | no disponible | referencia de calidad |
| `int8_bf16mix` | mixta int8/BF16 | 9,97 GiB (L4) | produccion en GPU media |
| `w4a8_mix` | pesos 4 bits, activaciones 8 bits | no disponible | maxima reduccion de memoria |
| `fp8_e4m3fn` | FP8 E4M3 | no disponible | GPUs con soporte FP8 |
| `nvfp4_fp8mix` | NVFP4 mixto con FP8 | no disponible | GPUs Blackwell con NVFP4 |

## Limitaciones y advertencias

- El modelo esta especializado en descomposicion de capas de ilustraciones; no es un modelo de lenguaje ni sirve para generacion de texto, codigo o razonamiento.
- La variante `0.2-Design-Layer` requiere su propio text encoder; reutilizar el de `0.2-Design` produce resultados incorrectos.
- Es obligatorio que cada `.safetensors` del DiT incluya el metadato `image_model: ming_image`; sin el, ComfyUI detecta `ZImage` y el modelo no funciona como se espera.
- El repositorio ocupa 127,8 GB, lo que exige espacio de almacenamiento considerable y una descarga selectiva de variantes.
- El numero de descargas es 0 y el modelo se publico en diciembre de 2026, por lo que la validacion comunitaria es practicamente inexistente.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de idioma, al no ser un modelo de lenguaje.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre la calidad en dominios distintos al showcase publicado.
- El showcase se limita a una unica ilustracion de VTuber a 672x896; no hay evidencia de generalizacion a otros estilos, resoluciones o tipos de personaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/StudioYebisu-ship-it/Ming-Image-0.2-Design-Layer-FineQuant-ComfyUI
- Modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design-Layer
- PSD de showcase (11 capas): https://huggingface.co/StudioYebisu-ship-it/Ming-Image-0.2-Design-Layer-FineQuant-ComfyUI/blob/main/showcase/vtuber_11layers_live2d.psd
- Flujo de trabajo de rigging VTuber: https://huggingface.co/StudioYebisu-ship-it/Ming-Image-0.2-Design-Layer-FineQuant-ComfyUI/blob/main/workflows/ming_image_0.2_design_layer_vtuber_rigging.json
- Script PNG a PSD: https://huggingface.co/StudioYebisu-ship-it/Ming-Image-0.2-Design-Layer-FineQuant-ComfyUI/blob/main/scripts/layers_to_psd.py
- Video de showcase: https://huggingface.co/StudioYebisu-ship-it/Ming-Image-0.2-Design-Layer-FineQuant-ComfyUI/blob/main/showcase/vtuber_layer_showcase.mp4
- Ilustracion de entrada: https://huggingface.co/StudioYebisu-ship-it/Ming-Image-0.2-Design-Layer-FineQuant-ComfyUI/blob/main/showcase/input_vtuber.png
- Capas PNG individuales: https://huggingface.co/StudioYebisu-ship-it/Ming-Image-0.2-Design-Layer-FineQuant-ComfyUI/tree/main/showcase/layers
