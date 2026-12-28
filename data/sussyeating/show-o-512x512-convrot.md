# SUSSYEATING/Show-o-512x512-ConvRot

## Resumen

Show-o 512x512 ConvRot es una familia de checkpoints cuantizados en INT8, INT6 e INT4 del modelo multimodal showlab/show-o-512x512, publicada por el usuario SUSSYEATING el 21 de diciembre de 2026. Show-o es una arquitectura any-to-any que unifica generacion de imagenes (texto a imagen, inpainting, outpainting) y comprension multimodal (VQA, generacion de texto condicionada por imagen) en un unico modelo, combinando un transformer Phi-1.5 con un tokenizador visual MAGVIT-v2.

La relevancia de esta publicacion reside en la cuantizacion ConvRot: reduce el peso de un checkpoint de 2,70 GB en BF16 a entre 1,57 GB (INT8) y 1,08 GB (INT4), con cuantizacion estricta de un solo ancho de bit en las 144 capas lineales del transformer Phi-1.5 (24 capas x 6 proyecciones), sin capas de reserva en precision mixta. Segun la model card, esto permite ejecutar las cuatro capacidades de Show-o en una GPU de consumo de 12 GB (RTX 5070) con picos de VRAM de 2,90-3,43 GB, manteniendo una concordancia del 94-97 % en VQA frente al baseline BF16.

El modelo se distribuye como archivos safetensors de un solo archivo para ComfyUI (mediante el nodo personalizado ComfyUI-Show-o) o para uso directo en Python con los kernels CUDA de comfy-kitchen. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Show-o: transformer Phi-1.5 (parte de lenguaje) + tokenizador visual MAGVIT-v2; enfoque any-to-any con masking generativo y difusion |
| Parametros totales | No disponible de forma explicita en la informacion proporcionada (el backbone Phi-1.5 tiene 144 capas lineales en 24 bloques; el checkpoint BF16 ocupa 2,70 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`); embeddings, normas, QK-LayerNorms, `lm_head` y MAGVIT-v2 sin cuantizar |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors de un solo archivo (`diffusion-single-file`); tamanos: INT8 1,57 GB, INT6 1,36 GB, INT4 1,08 GB |

## Arquitectura y entrenamiento

Show-o es un modelo multimodal any-to-any que combina un transformer autoregresivo de lenguaje (Phi-1.5, con 24 bloques y seis proyecciones lineales por bloque: `q_proj`, `k_proj`, `v_proj`, `dense`, `mlp.fc1`, `mlp.fc2`) con un tokenizador visual discreto MAGVIT-v2 de 8.192 tokens. La generacion de imagenes emplea muestreo multinomial estocastico tipo MaskGIT sobre esos tokens discretos, mientras que la comprension multimodal procesa imagenes tokenizadas junto con texto en la misma secuencia. Esta version concreta es una cuantizacion ConvRot del checkpoint base showlab/show-o-512x512, no un reentrenamiento: las 144 capas lineales del transformer Phi-1.5 se cuantizan de forma homogenea a un unico ancho de bit por tier, sin capas mixtas, y el resto de componentes (embeddings, normas, QK-LayerNorms, `lm_head` y el tokenizador MAGVIT-v2) permanece en precision completa.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base. La model card si documenta la evaluacion de la cuantizacion: sobre una NVIDIA RTX 5070 de 12 GB, el baseline BF16 ocupa 4,51 GB de VRAM pico y tarda 8,58 s por imagen en texto a imagen a 50 pasos; los tiers cuantizados bajan a 2,90-3,43 GB y 5,95-6,13 s por imagen (1,40-1,44x mas rapidos). La cuantizacion se apoya en kernels CUDA nativos de comfy-kitchen y en el script `showo_convrot.py` incluido en el repositorio.

## Capacidades

- Generacion de texto a imagen a 512x512 con muestreo MaskGIT de 8.192 tokens visuales.
- Edicion de imagen: inpainting (relleno de regiones enmascaradas) y outpainting/extrapolacion (por ejemplo, 512x768).
- Comprension multimodal: VQA y respuesta a preguntas sobre imagenes (image-text-to-text).
- Generacion de texto autoregresiva con el backbone Phi-1.5 (capacidad implicita del modelo base; no se detalla en la model card de esta cuantizacion).
- Integracion con ComfyUI mediante nodos dedicados: `ShowoT2I`, `ShowoInpaint`, `ShowoExtrapolate` y `ShowoUnderstanding`.
- Inferencia en Python con `load_showo_512_pipeline` y kernels CUDA de comfy-kitchen.
- No se documentan capacidades de tool calling, agentes, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Generacion de ilustraciones y conceptos a 512x512 en flujos de ComfyUI: el nodo `ShowoT2I` produce imagenes en 5,95-6,13 s con 50 pasos y CFG 5,0 en una RTX 5070 de 12 GB, lo que lo hace viable para iteracion creativa interactiva.
- Inpainting en produccion editorial: el nodo `ShowoInpaint` rellena regiones enmascaradas con SSIM de 0,91-0,93 frente al baseline BF16 en 18 pasos y CFG 3,0, adecuado para retoque de fotografia y eliminacion de objetos.
- Extension de encuadres (outpainting): el nodo `ShowoExtrapolate` amplia imagenes a 512x768 con SSIM de 0,80-0,84 respecto a BF16, util para adaptar material grafico a formatos mas anchos.
- Asistente de descripcion y VQA de imagenes: el nodo `ShowoUnderstanding` responde preguntas sobre imagenes con una concordancia Top-1 del 96,97-96,98 % (INT8/INT6) o 94,16 % (INT4) respecto al baseline BF16, suficiente para tareas de etiquetado y moderacion asistida.
- Prototipado en GPU de consumo: con picos de 2,90-3,43 GB de VRAM, los tres tiers caben en tarjetas de 8-12 GB (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 5070), lo que permite desarrollo local sin GPU de datacenter.
- Pipelines de generacion aumentada en investigacion: al exponer un unico checkpoint para las cuatro capacidades, se pueden encadenar texto a imagen, inpainting y VQA en un mismo grafo de ComfyUI sin cambiar de modelo.
- Evaluacion de cuantizacion: el tier INT6 (`w6a8_int8`) ofrece el mejor compromiso documentado (SSIM 0,9259 en inpainting y 96,97 % de concordancia VQA con solo 1,36 GB), util como referencia en estudios de compresion de modelos multimodales.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre NVIDIA RTX 5070 12 GB, comparados con el baseline BF16 del mismo modelo:

| Tier | VRAM pico | T2I 50 pasos (s/img) | Inpainting SSIM / LPIPS | Extrapolacion SSIM | MMU KL | MMU Top-1 |
|---|---|---|---|---|---|---|
| BF16 baseline | 4,51 GB | 8,58 | referencia | referencia | referencia | referencia |
| INT8 ConvRot | 3,43 GB | 5,95 (1,44x) | 0,9210 / 0,0538 | 0,8411 | 0,0022 | 96,98 % |
| INT6 ConvRot | 3,21 GB | 6,13 (1,40x) | 0,9259 / 0,0476 | 0,8157 | 0,0026 | 96,97 % |
| INT4 ConvRot | 2,90 GB | 6,09 (1,41x) | 0,9101 / 0,0566 | 0,7959 | 0,0094 | 94,16 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, FID, CLIPScore) en la informacion disponible. La model card advierte de que el muestreo MaskGIT estocastico sobre 8.192 tokens visuales provoca variaciones naturales en las composiciones completas de texto a imagen ante pequenos desplazamientos de logits, por lo que las metricas de inpainting, extrapolacion y VQA son las comparaciones mas estables.

## Requisitos de hardware

- VRAM estimada: 2,90 GB pico (INT4), 3,21 GB (INT6) y 3,43 GB (INT8) segun mediciones en RTX 5070 12 GB; el baseline BF16 requiere 4,51 GB.
- GPU recomendadas: cualquier GPU CUDA con al menos 4-6 GB de VRAM libre; los datos publicados corresponden a una RTX 5070 de 12 GB. No hay mediciones publicadas para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en tarjetas de 8-12 GB como RTX 3060 12 GB, RTX 4070 o RTX 5070; para 6 GB el tier INT4 es la opcion mas segura (2,90 GB pico mas margen del sistema).
- Opciones de despliegue: ComfyUI con el nodo personalizado ComfyUI-Show-o (disponible en ComfyUI Registry como `comfyui-show-o`), o Python directo con `comfy-kitchen`, `safetensors`, `transformers`, `huggingface_hub`, `pillow` y `numpy`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 5,95-6,13 s por imagen de 512x512 a 50 pasos y CFG 5,0 en RTX 5070; inpainting y extrapolacion se evaluaron a 18 pasos. No hay datos de throughput en lote ni de latencia de VQA.
- Se requiere descargar `showlab/magvitv2` y el tokenizador de `microsoft/phi-1_5` (se descargan automaticamente en el primer arranque si no estan en `ComfyUI/models/showo/`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Capacidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Show-o 512x512 ConvRot INT8/INT6/INT4 (este) | No disponible (checkpoint 1,08-1,57 GB) | No disponible | T2I 512x512, inpainting, outpainting, VQA | Apache 2.0 | Hugging Face + ComfyUI Registry |
| showlab/show-o-512x512 (base BF16) | No disponible (2,70 GB en BF16) | No disponible | T2I, inpainting, outpainting, VQA | Apache 2.0 (segun modelo base) | Hugging Face |
| Otros modelos any-to-any comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada solo permite comparar esta cuantizacion con su modelo base show-o-512x512; no se incluyen datos de terceros (por ejemplo, modelos de difusion o multimodales de tamano similar) para una comparativa cuantitativa.

## Limitaciones y advertencias

- Solo soporta ingles; no hay soporte multilingue declarado.
- La cuantizacion INT4 reduce la concordancia VQA al 94,16 % (frente al 96,98 % de INT8) y el SSIM de extrapolacion a 0,7959; para tareas de comprension exigentes conviene INT8 o INT6.
- El muestreo estocastico MaskGIT produce variacion en las composiciones de texto a imagen ante cambios minimos de logits; la reproducibilidad exacta entre tiers no esta garantizada aunque se fije la semilla.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los componentes auxiliares (MAGVIT-v2, tokenizador Phi-1.5) deben verificarse por separado en sus repositorios originales.
- Requiere GPU CUDA y los kernels `comfy-kitchen`; no hay soporte documentado para CPU ni para backends alternativos.
- El repositorio tiene 158 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es limitada.
- La model card no especifica la longitud de contexto ni el numero de parametros totales, datos relevantes para planificar despliegues en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SUSSYEATING/Show-o-512x512-ConvRot
- Modelo base: https://huggingface.co/showlab/show-o-512x512
- Nodo ComfyUI: https://github.com/SUSSYEATING/ComfyUI-Show-o
- ComfyUI Registry: https://registry.comfy.org/nodes/comfyui-show-o
- Tokenizador visual: https://huggingface.co/showlab/magvitv2
- Tokenizador de texto: https://huggingface.co/microsoft/phi-1_5
- Informe de evaluacion (en el repo): `metrics/showo_512_eval_report.json`
- Script de inferencia (en el repo): `showo_convrot.py`
