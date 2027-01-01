# SUSSYEATING/Show-o-512x512-ConvRot

## Resumen

Show-o 512x512 ConvRot es una version cuantizada del modelo multimodal Show-o de 512x512, publicado por el usuario SUSSYEATING. Se distribuye como checkpoints unicos en formato safetensors (~1.08-1.57 GB) disenados para ComfyUI mediante el nodo personalizado ComfyUI-Show-o o para uso directo en Python con kernels CUDA de `comfy-kitchen`. La cuantizacion "ConvRot" aplica pesos INT8, INT6 (W6A8) o INT4 (W4A8) de forma homogenea a las 144 capas lineales lineales del transformer Phi-1.5 (24 capas x 6 matrices), dejando sin cuantizar embeddings, norm layers, lm_head y el tokenizador visual MAGVIT-v2.

El modelo cubre cuatro capacidades en un unico checkpoint: generacion texto-a-imagen 512x512, inpainting, outpainting/extrapolacion y comprension multimodal (VQA). La cuantizacion reduce el tamano del peso entre un 41.6% (INT8) y un 59.9% (INT4) respecto al BF16 (2.70 GB), permitiendo ejecutar todas las tareas en una RTX 5070 de 12 GB con un pico de VRAM de 2.90-3.43 GB y tiempos de generacion de ~6 segundos por imagen a 50 pasos.

Es relevante porque permite desplegar una arquitectura any-to-any completa en GPUs de consumo con perdida minima de calidad medida (SSIM de 0.91-0.93 en inpainting, 96.97% de acuerdo Top-1 en VQA INT6), algo poco habitual en modelos multimodales con generacion visual integrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Phi-1.5 + tokenizador visual MAGVIT-v2 (modelo any-to-any tipo Show-o) |
| Parametros totales | No disponible (peso BF16 de 2.70 GB; ~1.35B parametros en Phi-1.5 + MAGVIT-v2, dato no confirmado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (single-file para `diffusion-single-file`) |

## Arquitectura y entrenamiento

Show-o combina un transformer de lenguaje Phi-1.5 (24 capas) con un tokenizador visual discreto MAGVIT-v2 de 8.192 tokens visuales. El modelo trata texto e imagenes de forma unificada en una secuencia de tokens, y para la generacion visual emplea muestreo MaskGIT multinomial estocastico. Esta version ConvRot cuantiza las 144 capas lineales (`q_proj`, `k_proj`, `v_proj`, `dense`, `mlp.fc1`, `mlp.fc2` en las 24 capas) de forma estrictamente uniforme por tier, sin capas mixtas de respaldo. Las embeddings, normas, QK-LayerNorms, `lm_head` y MAGVIT-v2 permanecen sin cuantizar.

No se ha publicado informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo etapas de RLHF o DPO, en la model card proporcionada. El modelo original es showlab/show-o-512x512; esta publicacion es unicamente una recuantizacion posterior.

## Capacidades

- Generacion de imagen 512x512 a partir de texto (T2I), con 50 pasos y CFG 5.0 recomendados.
- Inpainting sobre imagenes existentes (18 pasos, CFG 3.0).
- Outpainting / extrapolacion de imagen (512x768, 18 pasos, CFG 2.0).
- Comprension multimodal y VQA (pregunta-respuesta sobre imagen).
- Generacion visual con tokens discretos via MaskGIT (8.192 tokens visuales).
- Integracion con ComfyUI mediante cuatro nodos especificos: ShowoT2I, ShowoInpaint, ShowoExtrapolate y ShowoUnderstanding.
- Uso via Python mediante `showo_convrot.py` y kernels CUDA de `comfy-kitchen`.
- Soporte unicamente de ingles.

## Casos de uso

- Generacion de ilustraciones 512x512 en local: con un pico de 2.90-3.43 GB de VRAM y ~6 s/imagen a 50 pasos, es viable generar imagenes en una RTX 5070 o GPU consumer similar sin depender de la nube.
- Edicion de imagenes mediante inpainting: para retocar regiones concretas de una foto o render manteniendo coherencia con el contexto (SSIM 0.91-0.93 respecto al BF16).
- Ampliacion de imagenes (outpainting): para extender una composicion de 512x512 a 512x768 con el nodo ShowoExtrapolate.
- Asistentes visuales en local: el modo Understanding permite hacer VQA sobre imagenes en pipelines privados donde no se quieren enviar imagenes a APIs externas.
- Flujos de trabajo dentro de ComfyUI: al publicarse como single-file safetensors y con nodos registrados en ComfyUI Registry, se integra en pipelines ya existentes de generacion de imagen sin adaptar infraestructura.
- Prototipado de aplicaciones any-to-any: un unico checkpoint cubre generacion, edicion y comprension, simplificando el desarrollo de demos o pruebas de concepto en un solo modelo.
- Investigacion sobre cuantizacion post-entrenamiento: los tiers INT8, INT6 e INT4 con metricas publicadas (SSIM, LPIPS, acuerdo Top-1 en VQA) sirven para comparar tecnicas de cuantizacion en modelos multimodales generativos.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en una NVIDIA RTX 5070 de 12 GB:

| Tier | Pico VRAM | T2I 50 pasos | Inpaint SSIM / LPIPS | Extrap SSIM | MMU KL | MMU Top-1 |
|---|---|---|---|---|---|---|
| BF16 baseline | 4.51 GB | 8.58 s/img | ref | ref | ref | ref |
| INT8 ConvRot | 3.43 GB | 5.95 s/img (1.44x) | 0.9210 / 0.0538 | 0.8411 | 0.0022 | 96.98% |
| INT6 ConvRot | 3.21 GB | 6.13 s/img (1.40x) | 0.9259 / 0.0476 | 0.8157 | 0.0026 | 96.97% |
| INT4 ConvRot | 2.90 GB | 6.09 s/img (1.41x) | 0.9101 / 0.0566 | 0.7959 | 0.0094 | 94.16% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las variaciones en T2I a nivel de composicion completa son esperables por el muestreo MaskGIT estocastico sobre 8.192 tokens visuales.

## Requisitos de hardware

- VRAM estimada: 2.90 GB (INT4), 3.21 GB (INT6), 3.43 GB (INT8) en pico durante inferencia en una RTX 5070 de 12 GB.
- GPUs recomendadas: cualquier GPU CUDA consumer con >=4 GB de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 5070, etc.); en GPUs de datacenter (A100, H100) funcionaria pero no aporta ventajas al ser un modelo pequeno.
- Cabe sin problema en GPUs consumer: los tres tiers caben en GPUs de 4 GB o mas, incluso en tarjetas modestas.
- Opciones de despliegue: ComfyUI via ComfyUI-Show-o (registrado en ComfyUI Registry), o Python directo con `comfy-kitchen`, `transformers`, `safetensors` y `huggingface_hub`. No hay soporte mencionado para vLLM, llama.cpp, Ollama ni TGI dado el formato `diffusion-single-file`.
- Latencia y throughput medidos: ~5.95-6.13 s por imagen 512x512 a 50 pasos; requieren GPU con CUDA y kernels `comfy-kitchen`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Capacidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Show-o 512x512 ConvRot (este) | No disponible (peso INT8 1.57 GB) | No disponible | T2I, inpainting, outpainting, VQA | Apache 2.0 | HF + ComfyUI Registry |
| showlab/show-o-512x512 (base) | No disponible (BF16 2.70 GB) | No disponible | Mismas cuatro capacidades | Apache 2.0 | HF |
| showlab/show-o (varones) | No disponible en la busqueda | No disponible | Any-to-any | Apache 2.0 | HF |

No se dispone de datos de benchmark de modelos terceros en la informacion proporcionada para establecer comparativa cuantitativa con alternativas como Chameleon, Emu o SEED-X.

## Limitaciones y advertencias

- Solo soporta ingles; no se garantiza calidad en otros idiomas.
- Contexto maximo no documentado; conviene no asumir ventanas largas.
- La generacion T2I usa muestreo MaskGIT estocastico, por lo que imagenes completas pueden variar entre ejecuciones aunque los logits sean practicamente identicos (acuerdo Top-1 96.98% en INT8).
- El tier INT4 reduce sensiblemente la calidad en extrapolacion (SSIM 0.7959 frente a 0.8411 de INT8) y en VQA (94.16% frente a 96.98%).
- Los kernels de `comfy-kitchen` requieren CUDA; no se documenta soporte CPU, ROCm ni Metal.
- La model card esta truncada en la informacion disponible; los detalles de uso completo en Python y los enlaces de ejemplos visuales deben consultarse en el repositorio.
- El autor SUSSYEATING es un usuario individual, no el equipo de showlab; la cuantizacion es una contribucion de terceros.
- Como modelo generativo de imagen, puede producir contenido sesgado o inapropiado; no se documenta filtro de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los tokenizadores (MAGVIT-v2, Phi-1.5) tienen sus propias condiciones que conviene revisar.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/SUSSYEATING/Show-o-512x512-ConvRot
- Modelo base: https://huggingface.co/showlab/show-o-512x512
- Nodo ComfyUI: https://github.com/SUSSYEATING/ComfyUI-Show-o
- ComfyUI Registry: https://registry.cozy.org/nodes/comfyui-show-o (segun model card: https://registry.comfy.org/nodes/comfyui-show-o)
- Tokenizador visual: https://huggingface.co/showlab/magvitv2
- Tokenizador de texto: https://huggingface.co/microsoft/phi-1_5
