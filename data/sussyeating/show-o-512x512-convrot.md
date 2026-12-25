# SUSSYEATING/Show-o-512x512-ConvRot

## Resumen

Show-o 512x512 ConvRot es un paquete de checkpoints cuantizados del modelo multimodal `showlab/show-o-512x512`, publicado por el usuario SUSSYEATING. Show-o combina un transformer de lenguaje tipo Phi-1.5 con un tokenizador visual MAGVIT-v2 para unificar generacion de imagen (512x512), edicion, inpainting, outpainting y comprension imagen-texto en una sola arquitectura any-to-any. La aportacion de este repositorio es la cuantizacion ConvRot en tres niveles (INT8, INT6 e INT4) empaquetados en ficheros `.safetensors` unicos, con todos los lineales del transformer Phi-1.5 (144 capas) en un unico ancho de bits y sin capas mixtas.

El resultado reduce el peso de 2,70 GB en BF16 a 1,57 GB (INT8), 1,36 GB (INT6) o 1,08 GB (INT4), es decir, entre un 41,6 % y un 59,9 % menos, manteniendo una tasa de acuerdo Top-1 en VQA del 96,98 % (INT8) frente al baseline BF16. Los ficheros se cargan en ComfyUI mediante el nodo personalizado incluido (`ComfyUI-Show-o`) o desde Python con `comfy-kitchen`, lo que permite ejecutar las cuatro capacidades del modelo en GPUs de consumo de 12 GB. Es relevante ahora porque demuestra que un modelo any-to-any de 1.300 millones de parametros puede correr en cuantizacion agresiva sin degradar gravemente la comprension ni la edicion de imagen, algo poco habitual en modelos generativos multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any: backbone Phi-1.5 (decoder-only) + tokenizador visual MAGVIT-v2 (8.192 tokens discretos), enmascarado tipo MaskGIT |
| Parametros totales | Base de 1.300 M (Phi-1.5); tamano efectivo del checkpoint cuantizado entre 1,08 y 1,57 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`); todas las 144 capas lineales del transformer Phi-1.5 en el mismo ancho de bits |
| Idiomas soportados | `en` |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors en fichero unico (`diffusion-single-file`) |

## Arquitectura y entrenamiento

Show-o es un modelo any-to-any que usa como backbone Phi-1.5 (transformer decoder-only) y lo acopla a un tokenizador visual MAGVIT-v2. Las imagenes se representan como 8.192 tokens discretos (modelado enmascarado tipo MaskGIT, muestreo multinomial durante la generacion), lo que permite cubrir tareas tanto comprensivas (VQA, image-text-to-text) como generativas (text-to-image, inpainting, extrapolacion, edicion) con un mismo conjunto de pesos. El repositorio base es `showlab/show-o-512x512`, entrenado por Show Lab; la model card de SUSSYEATING no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO (no disponible).

La innovacion principal del repositorio es la cuantizacion ConvRot: se aplica a las 144 capas lineales de Phi-1.5 (24 capas × `q_proj`, `k_proj`, `v_proj`, `dense`, `mlp.fc1`, `mlp.fc2`), mientras que embeddings, LayerNorms, QK-LayerNorms, `lm_head` y el tokenizador MAGVIT-v2 permanecen sin cuantizar. Los checkpoints se cargan con `comfy-kitchen` (kernels CUDA nativos) o mediante el nodo personalizado de ComfyUI; el tokenizer de `microsoft/phi-1_5` y `showlab/magvitv2` se descargan automaticamente la primera vez. La cuantizacion no introduce mecanismos como atencion lineal ni decodificacion especulativa: la mejora es puramente de compresion y velocidad de inferencia sobre el modelo base.

## Capacidades

- Generacion de texto a imagen 512×512 (tarea T2I).
- Inpainting sobre regiones enmascaradas (evaluado con SSIM/LPIPS frente al baseline BF16).
- Outpainting (extrapolacion de imagen, evaluado en formato 512×768).
- Edicion de imagen y conversiones image-to-image.
- Comprension multimodal (VQA / image-text-to-text) con KV cache.
- Muestreo MaskGIT sobre tokens visuales discretos, con control de pasos y CFG.
- Integracion nativa con ComfyUI mediante los nodos `ShowoT2I`, `ShowoInpaint`, `ShowoExtrapolate` y `ShowoUnderstanding`.
- No se documenta soporte de tool calling, agentes, thinking mode ni audio en la informacion disponible.

## Casos de uso

- **Generacion de ilustraciones 512×512 en local**: usar `ShowoT2I` con 50 pasos y CFG 5.0 en una GPU de 12 GB; el tier INT8 tarda 5,95 s/imagen (1,44× respecto a BF16) y ocupa 3,43 GB de VRAM.
- **Relleno y limpieza de fotografias (inpainting)**: enmascarar objetos no deseados con un rectangulo o mascara y ejecutar `ShowoInpaint` a 18 pasos y CFG 3.0; el tier INT6 rinde el mejor SSIM/LPIPS (0,9259 / 0,0476) frente al baseline.
- **Extension de encuadre (outpainting) para composicion editorial**: partir de una imagen 512×512 y extrapolar a 512×768 con `ShowoExtrapolate` (18 pasos, CFG 2.0); el tier INT8 obtiene SSIM 0,8411, la perdida mas baja respecto al baseline.
- **Asistente visual de preguntas y respuestas**: cargar el checkpoint en Python con `load_showo_512_pipeline()` y consultar `pipe.understand_image(img, "...")` con KV cache; el acuerdo Top-1 de INT8 con BF16 es del 96,98 %.
- **Prototipado rapido en ComfyUI**: instalar `ComfyUI-Show-o`, dejar los `.safetensors` en `ComfyUI/models/showo/` y usar los cuatro nodos sin cambiar de modelo en flujos que combinen generacion y edicion.
- **Despliegue en GPUs de consumo de 12 GB (RTX 5070, RTX 3060/4070)**: el tier INT4 reduce el pico de VRAM a 2,90 GB y el peso a 1,08 GB, dejando margen para el tokenizador visual y las activaciones.
- **Investigacion de cuantizacion multimodal**: comparar INT8/INT6/INT4 frente a BF16 con el informe `metrics/showo_512_eval_report.json`, que incluye KL, Top-1 agreement, SSIM, LPIPS y tiempos por imagen.

## Benchmarks y rendimiento

Resultados publicados en la model card (NVIDIA RTX 5070 12 GB, frente a baseline BF16):

| Tier | VRAM pico | T2I 50 pasos | SSIM inpainting | LPIPS inpainting | SSIM extrapolacion | MMU KL | MMU Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 baseline | 4,51 GB | 8,58 s/img | ref | ref | ref | ref | ref |
| INT8 ConvRot | 3,43 GB | 5,95 s/img (1,44×) | 0,9210 | 0,0538 | 0,8411 | 0,0022 | 96,98 % |
| INT6 ConvRot | 3,21 GB | 6,13 s/img (1,40×) | 0,9259 | 0,0476 | 0,8157 | 0,0026 | 96,97 % |
| INT4 ConvRot | 2,90 GB | 6,09 s/img (1,41×) | 0,9101 | 0,0566 | 0,7959 | 0,0094 | 94,16 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM pico segun la model card en RTX 5070 (12 GB): 4,51 GB con BF16, 3,43 GB con INT8, 3,21 GB con INT6 y 2,90 GB con INT4.
- Cabe en GPUs de consumo con 8 GB o mas (RTX 3060, 4060, 4070, 5070) en cualquiera de los tres tiers cuantizados; para BF16 se recomienda 12 GB o mas.
- Tamano en disco de los checkpoints: 1,57 GB (INT8), 1,36 GB (INT6) y 1,08 GB (INT4); el repositorio completo ocupa 4,3 GB.
- Despliegue: ComfyUI mediante el nodo `ComfyUI-Show-o` o Python directo con `showo_convrot.py` y kernels CUDA de `comfy-kitchen`. No se documenta soporte para llama.cpp, Ollama, vLLM ni TGI (modelo multimodal con tokenizador MAGVIT-v2).
- Throughput medido para T2I a 50 pasos: 5,95 s/img (INT8), 6,13 s/img (INT6) y 6,09 s/img (INT4) en RTX 5070 12 GB, frente a 8,58 s/img en BF16 (aceleracion de entre 1,40× y 1,44×).
- Requiere GPU CUDA; no se documenta ejecucion en CPU o Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Capacidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| showlab/show-o-512x512 (BF16) | ~1.300 M | No disponible | T2I, inpainting, outpainting, VQA | Apache-2.0 | HF Hub, base de este repo |
| SUSSYEATING/Show-o-512x512-ConvRot INT8/INT6/INT4 | ~1.300 M | No disponible | Las cuatro capacidades de Show-o | Apache-2.0 | HF Hub (134 descargas, ficha) |
| Difusion pura tipo SDXL/SD 2.1 (no disponible el detalle comparativo) | ~1.000-3.500 M | No disponible | T2I, inpainting | Comunidad / OpenRAIL | HF Hub |

No se han publicado en la informacion proporcionada datos comparativos con modelos any-to-any de la misma categoria (por ejemplo, variantes unificadas de tipo Chameleon o Emu); dicha comparativa esta no disponible.

## Limitaciones y advertencias

- La composicion T2I varia naturalmente entre ejecuciones por el muestreo multinomial MaskGIT sobre 8.192 tokens visuales; las comparaciones visuales no son pixel-exactas.
- El idioma soportado es solo ingles (`en`); el uso en castellano puede degradar la calidad de generacion y de respuestas VQA.
- La cuantizacion INT4 baja el Top-1 agreement a 94,16 % y el SSIM de extrapolacion a 0,7959, con MMU KL de 0,0094; para tareas sensibles se recomienda INT8 o INT6.
- La longitud de contexto, los datos de entrenamiento y los sesgos especificos no estan documentados en la information proporcionada (no disponible).
- La licencia Apache-2.0 permite uso comercial, pero se deben cumplir tambien los bits de dependencia: `microsoft/phi-1_5` y `showlab/magvitv2`, que se descargan automaticamente.
- Requiere GPU CUDA con `comfy-kitchen`; no hay via de inferencia en CPU documentada, lo que limita despliegues fuera de NVIDIA.
- El webhook de evaluacion se realizo en una unica GPU (RTX 5070 12 GB) y con un unico prompt/caso por tarea; los numeros no garantizan consistencia en produccion ni en otros modelos de GPU.
- El repositorio tienen 0 likes y 134 descargas en el momento de la ficha y fue creado el 2026-12-21, por lo que su adopcion es muy reciente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SUSSYEATING/Show-o-512x512-ConvRot
- Modelo base: https://huggingface.co/showlab/show-o-512x512
- Tokenizador visual: https://huggingface.co/showlab/magvitv2
- Tokenizer de texto: https://huggingface.co/microsoft/phi-1_5
- Informe de evaluacion: `./metrics/showo_512_eval_report.json` (dentro del repo)
- Script Python de inferencia: `./showo_convrot.py` (dentro del repo)
- Nodo de ComfyUI: `./ComfyUI-Show-o/` (dentro del repo)
