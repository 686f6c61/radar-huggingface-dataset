# NekoPatsu/Qwen3-VL-4B-TextEncoder

## Resumen

Qwen3-VL-4B-TextEncoder es un repositorio de archivos cuantizados del modelo multimodal Qwen3-VL-4B en su variante "Heretic", publicados por el usuario NekoPatsu. Se trata de tres checkpoints cuantizados de precisión mixta (int-compact, int-fast e int-quality) derivados del modelo BF16 de 4.437.815.808 parámetros (8,266 GiB) de DreamFast/Qwen3-VL-4b-Heretic-ComfyUI, que a su vez parte de Qwen/Qwen3-VL-4B-Instruct. El objetivo es ofrecer text encoders multimodales todo-en-uno (LLM + torre de visión + mergers DeepStack) listos para usar en pipelines de Krea-2 y Qwen3-VL-4B dentro de Stable Diffusion WebUI Forge - Neo y ComfyUI.

La relevancia de estos archivos radica en su calibración específica para la extracción de 12 capas ocultas de Krea-2 (capas [2, 5, 8, 11, 14, 17, 20, 23, 26, 29, 32, 35]) mediante GPTQ Block-Hessian con 64 prompts, y en la cuantización uniforme W8A8 ConvRot-256 de las 104 capas lineales de la torre de visión. Los tres niveles reducen el peso de 8,27 GiB a entre 2,74 GiB y 4,14 GiB manteniendo una fidelidad de coseno de 0,99187–0,99987 en la extracción de 12 capas.

El repositorio está orientado a la inferencia práctica en GPU de consumo, con soporte nativo en comfy-kitchen >= 0.2.43 y sin necesidad de plugins adicionales ni archivos mmproj separados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLM Qwen3-VL + torre de visión ViT + mergers DeepStack) |
| Parametros totales | 4.437.815.808 (modelo BF16 de referencia) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A8 ConvRot-256, W6A8 g=64, W5A8 g=64, W4A8 g=32, W4A4 CR-256 GPTQ, INT8 per_channel (embed) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (archivos todo-en-uno: LLM + Vision Tower + DeepStack Mergers) |

Detalle de los tres archivos publicados:

| Archivo | Tamano | bpw | Receta de capas |
|---|---|---|---|
| Qwen3-VL-4B-Heretic-int-compact.safetensors | 2,74 GiB | 5,31 | 1 INT8 Embed + 104 Visual W8A8 CR-256 + 72 W6A8 g=64 + 48 W5A8 g=64 + 132 W4A8 g=32 + BF16 aux |
| Qwen3-VL-4B-Heretic-int-fast.safetensors | 3,18 GiB | 6,16 | 1 INT8 Embed + 104 Visual W8A8 CR-256 + 142 W8A8 CR-256 + 110 W4A4 CR-256 GPTQ + BF16 aux |
| Qwen3-VL-4B-Heretic-int-quality.safetensors | 4,14 GiB | 8,02 | 1 INT8 Embed + 104 Visual W8A8 CR-256 + 252 LLM W8A8 CR-256 + BF16 aux |

## Arquitectura y entrenamiento

El modelo base es Qwen3-VL-4B-Instruct, un transformer multimodal que combina un LLM con una torre de visión ViT y mergers DeepStack. Los archivos publicados no se entrenan desde cero: son cuantizaciones del checkpoint BF16 de DreamFast/Qwen3-VL-4b-Heretic-ComfyUI (8,266 GiB, 4.437.815.808 parámetros), calibradas con GPTQ Block-Hessian sobre 64 prompts y específicamente optimizadas para la extracción de 12 capas ocultas de Krea-2 con layer_norm_hidden_state=False.

La cuantización emplea una jerarquía de sensibilidad medida por capa (Δcos / GiB en W4A4): las proyecciones v_proj (mid 0,1492; early 0,1024; tail 0,0901) dominan la sensibilidad, seguidas de down_proj, k_proj, up_proj, gate_proj y o_proj. La torre de visión (104/104 capas lineales, todas divisibles por 256) se cuantiza uniformemente con W8A8 ConvRot-256, logrando un coseno de 0,9941 en el merger y 0,9978 en DeepStack frente a mmproj F16. El embedding (151936 × 2560) se cuantiza a INT8 per_channel con convrot=False, reduciendo a la mitad su huella con pérdida despreciable (0,99988 en el baseline full-INT8).

## Capacidades

- Generación de texto y procesamiento multimodal (texto + imagen) mediante el LLM y la torre de visión integrados.
- Extracción de estados ocultos de 12 capas para pipelines de difusión Krea-2.
- Soporte de txt2img e img2img / edición con imagen de referencia en un único archivo.
- Compatibilidad nativa con comfy-kitchen >= 0.2.43 y con Stable Diffusion WebUI Forge - Neo y ComfyUI.
- Capacidades conversacionales y de instrucciones heredadas de Qwen3-VL-4B-Instruct (tool calling, razonamiento, agentes): no detalladas en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Generación de imágenes con Krea-2 en ComfyUI: colocar el archivo en models/text_encoders/ y seleccionarlo junto al checkpoint Krea-2 y el VAE; el archivo todo-en-uno evita configurar mmproj por separado.
- Edición de imágenes con referencia (img2img): la torre de visión cuantizada W8A8 ConvRot-256 permite procesar prompts imagen+texto sin plugins adicionales, manteniendo ~0,39 GiB de pesos visuales residentes.
- Despliegue en GPU de consumo con VRAM limitada: la variante int-compact (2,74 GiB) reduce el peso al 33,2% del BF16 con coseno de 0,99598 en 12 capas, adecuada para tarjetas de 8–12 GB.
- Pipelines de alta fidelidad en producción: int-quality (4,14 GiB) ofrece coseno de 0,99987 en 12 capas y 0,98912 en multimodal, con velocidad de codificación equivalente o superior al BF16 nativo (2,15 s para 16 prompts).
- Inferencia de máxima velocidad en TensorCore: int-fast (3,18 GiB) emplea W4A4 + W8A8 con 2,11 s para 16 prompts de texto y 1,49 s para 4 prompts multimodales.
- Integración en Stable Diffusion WebUI Forge - Neo: los archivos se cargan mediante MixedPrecisionOps y el loader Qwen3VL de Forge-Neo, con verificación de recarga real desde disco.
- Evaluación de cuantizaciones en investigación: los tres niveles permiten comparar fidelidad (coseno, rel_L2) frente a coste de memoria y latencia en un mismo pipeline.

## Benchmarks y rendimiento

Resultados publicados en la model card (extracción de 12 capas de Krea-2 y multimodal):

| Archivo | Tamano | Unseen-16 12L cos ↑ (min) | L35 cos ↑ | rel_L2 ↓ | MM-4 12L cos ↑ (min) | 16p txt / 4p mm | NaN |
|---|---|---|---|---|---|---|---|
| BF16 de referencia | 8,27 GiB | 1,00000 | 1,00000 | 0,0000 | 1,00000 | 2,21 s / 1,53 s | 0 |
| int-compact | 2,74 GiB | 0,99598 (0,99517) | 0,99056 | 0,1181 | 0,98158 (0,97568) | 4,84 s / 2,07 s | 0 |
| int-fast | 3,18 GiB | 0,99187 (0,99001) | 0,98054 | 0,1671 | 0,97337 (0,96744) | 2,11 s / 1,49 s | 0 |
| int-quality | 4,14 GiB | 0,99987 (0,99983) | 0,99972 | 0,0202 | 0,98912 (0,98240) | 2,15 s / 1,51 s | 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,74 GiB (int-compact) y 4,14 GiB (int-quality) de pesos; a ello se suma el overhead de activaciones y del loader. En Forge-Neo, el loader Qwen3VL mantiene self.visual residente en VRAM (~0,39 GiB con los pesos cuantizados W8A8 ConvRot-256, frente a ~0,78 GiB de un shell BF16 vacío en archivos solo-texto).
- GPU recomendadas: NVIDIA Turing (SM 7.5) o superior, requisito de comfy-kitchen >= 0.2.43 para TensorWiseINT8Layout, TensorCoreConvRotW4A4Layout y AsymW4A8Int8Layout.
- Cabe en GPU de consumo: sí; los tres archivos están diseñados para presupuestos de VRAM ajustados, con int-compact como opción más ligera.
- Opciones de despliegue: ComfyUI y Stable Diffusion WebUI Forge - Neo con comfy-kitchen >= 0.2.43; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 16 prompts de texto en 2,11–4,84 s y 4 prompts multimodales en 1,49–2,07 s según la variante (mediciones de la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-4B-Heretic-int-quality (este repo) | 4.437.815.808 (BF16 de referencia) | no disponible | coseno 12L 0,99987; MM-4 0,98912 | apache-2.0 | Hugging Face, safetensors |
| DreamFast/Qwen3-VL-4b-Heretic-ComfyUI (BF16) | 4.437.815.808 | no disponible | referencia (coseno 1,00000) | no disponible | Hugging Face, 8,27 GiB |
| Qwen/Qwen3-VL-4B-Instruct | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos comparativos adicionales frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Qwen3-VL-4B-Instruct, hereda los sesgos del modelo base, no documentados aquí.
- Riesgo de alucinación: no evaluado en la model card; las métricas publicadas miden fidelidad de representaciones (coseno, rel_L2), no calidad generativa.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles.
- Restricciones de licencia: apache-2.0 en el repositorio; deben verificarse las condiciones del modelo base Qwen/Qwen3-VL-4B-Instruct y del checkpoint intermedio.
- Caveat de producción: requiere comfy-kitchen >= 0.2.43 con soporte CUDA y GPU NVIDIA Turing (SM 7.5) o superior; no funciona en GPUs sin esas capacidades.
- Los archivos están calibrados específicamente para la extracción de 12 capas de Krea-2; su uso en otros pipelines Qwen3-VL-4B puede degradar la fidelidad respecto a las métricas publicadas.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validación comunitaria es mínima.
- int-compact es más lento que int-fast y int-quality (4,84 s frente a ~2,1 s para 16 prompts), pese a ser el más pequeño.

## Enlaces

- Hugging Face: https://huggingface.co/NekoPatsu/Qwen3-VL-4B-TextEncoder
- Modelo base BF16: https://huggingface.co/DreamFast/Qwen3-VL-4b-Heretic-ComfyUI
- Modelo base original: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Stable Diffusion WebUI Forge - Neo: https://github.com/Haoming02/sd-webui-forge-classic/tree/neo
