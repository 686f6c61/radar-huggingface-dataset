# NekoPatsu/Qwen3-VL-4B-TextEncoder

## Resumen

Qwen3-VL-4B-TextEncoder es un text encoder multimodal cuantizado, publicado por NekoPatsu, derivado de Qwen/Qwen3-VL-4B-Instruct a traves del checkpoint intermedio DreamFast/Qwen3-VL-4b-Heretic-ComfyUI. Se distribuye en tres variantes de cuantizacion (`int-compact`, `int-fast` e `int-quality`) empaquetadas en un unico fichero safetensors que incluye el LLM, la torre de vision y los mergers DeepStack, con calibracion especifica para la extraccion de 12 capas ocultas que usa Krea-2.

El objetivo no es el chat generalista, sino servir como codificador de texto y de referencia multimodal en pipelines de generacion de imagen (txt2img e img2img) dentro de Stable Diffusion WebUI Forge - Neo y ComfyUI, sin necesidad de plugins adicionales ni ficheros mmproj separados. El modelo base cuenta con 4.437.815.808 parametros en BF16 (8,27 GiB) y aqui se reduce hasta 2,74 GiB en la variante mas ligera, manteniendo una fidelidad de coseno de 0,99598 sobre 12 capas en la variante compact.

Es relevante porque demuestra una cuantizacion consciente de la arquitectura (receta por capas basada en sensibilidad medida) que reduce el peso a un tercio del original manteniendo las capacidades multimodales completas. La licencia es Apache 2.0, lo que facilita su redistribucion e integracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3-VL (LLM + torre de vision ViT + mergers DeepStack) |
| Parametros totales | 4.437.815.808 (checkpoint BF16 de referencia) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 per-channel en embeddings; W8A8 ConvRot-256; W4A4 ConvRot-256 GPTQ; W6A8 g=64, W5A8 g=64 y W4A8 g=32 (solo en int-compact) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un unico fichero all-in-one: LLM + vision tower + DeepStack mergers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-VL-4B: un LLM de 4B parametros con proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, acompanado de una torre de vision con 104 capas lineales en `model.visual.*`, empaquetada con el checkpoint BF16 `qwen3-vl-4b-heretic.safetensors` de DreamFast (variante "Heretic" destinada a ComfyUI).

La cuantizacion se calibro con un procedimiento Block-Hessian GPTQ de 64 prompts y una funcion objetivo especifica: las 12 capas ocultas que Krea-2 extrae en las posiciones `[2, 5, 8, 11, 14, 17, 20, 23, 26, 29, 32, 35]`, con `layer_norm_hidden_state=False`. La jerarquia de sensibilidad medida (en `Δcos / GiB` para W4A4) indica que las proyecciones `v_proj` dominan (`mid_6_29.v_proj` 0,1492; `early_0_5.v_proj` 0,1024; `tail_30_35.v_proj` 0,0901), seguidas de `down_proj`, `k_proj`, `up_proj`, `gate_proj` y `o_proj` en rangos intermedios y bajos. Sobre esa base, la variante `int-compact` evita capas de 3 bits y reparte 72 capas en W6A8, 48 en W5A8 y 132 en W4A8; `int-fast` usa 142 capas W8A8 y 110 W4A4; `int-quality` lleva las 252 capas del LLM a W8A8.

Las 104 capas lineales de `model.visual.*` se cuantizan de forma uniforme a W8A8 ConvRot-256 (aproximadamente 0,39 GiB, el 50 % del BF16), con igualacion a potencia de 4 (todas divisibles por 256). El embedding (`151936 x 2560`) se guarda en INT8 per-channel sin convrot. No se informa de detalles sobre el dataset de entrenamiento original ni de fases de RLHF/DPO del modelo base.

## Capacidades

- Codificacion de texto y extraccion de estados ocultos en 12 capas intermedias, calibrada para pipelines Krea-2.
- Codificacion multimodal de prompts con imagen de referencia (image + text) gracias a la torre de vision incluida en el mismo fichero.
- Soporte de txt2img e img2img / edicion con imagen de referencia dentro de Forge - Neo y ComfyUI.
- Compatibilidad nativa con `comfy-kitchen >= 0.2.43`, sin plugins adicionales ni mmproj separado.
- Capacidades generativas heredadas del modelo base Qwen3-VL-4B-Instruct (conversacion, razonamiento, codigo), aunque la calibracion esta optimizada para extraccion de representaciones, no para decodificacion de texto.
- No se dispone de datos sobre tool calling, modo thinking, audio u otras capacidades del modelo base en la informacion disponible.

## Casos de uso

- Generacion de imagen en ComfyUI: colocar el fichero en `models/text_encoders/` y usarlo como codificador del prompt junto a un checkpoint Krea-2 y un VAE, sin cargar mmproj aparte.
- Edicion con imagen de referencia (img2img): la torre de vision cuantizada permite codificar prompts que combinan imagen y texto en el mismo fichero, con `int-compact` para GPUs con poca VRAM.
- Despliegue con presupuesto de VRAM ajustado: `int-compact` (2,74 GiB, sin capas de 3 bits) mantiene una fidelidad de 0,99598 en las 12 capas y resulta mas fiel que `int-fast` con 0,44 GiB menos.
- Maximizar fidelidad de reconstruccion: `int-quality` (4,14 GiB) alcanza 0,99987 de coseno en 12 capas y 0,98912 en multimodal, siendo la opcion recomendada cuando el objetivo es calidad casi sin perdida.
- Maximizar throughput de extraccion: `int-fast` (3,18 GiB) con W4A4 + W8A8 en TensorCore procesa 16 prompts en 2,11 s y 4 prompts multimodales en 1,49 s, lo que resulta adecuado para colas de generacion de alta concurrencia.
- Reducir el consumo de VRAM en Forge-Neo respecto a ficheros solo-texto: al incluir la torre visual cuantizada (~0,39 GiB) en lugar de la carcasa BF16 vacia que Forge-Neo asigna (~0,78 GiB), los ficheros all-in-one consumen aproximadamente 0,39 GiB menos durante txt2img.
- Experimentacion con cuantizacion por capas: las recetas por bloques publicadas (W6A8/W5A8/W4A8) sirven como referencia reproducible para investigar cuantizacion dirigida a extraccion de estados ocultos intermedios en lugar de a la ultima capa.

## Benchmarks y rendimiento

| Fichero | Tamano | bpw | `Unseen-16` 12L cos (min) | `L35` cos | `rel_L2` | `MM-4` 12L cos (min) | 16p txt / 4p mm | NaN |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 de referencia | 8,27 GiB | 16,00 | 1,00000 | 1,00000 | 0,0000 | 1,00000 | 2,21 s / 1,53 s | 0 |
| `int-compact` | 2,74 GiB | 5,31 | 0,99598 (0,99517) | 0,99056 | 0,1181 | 0,98158 (0,97568) | 4,84 s / 2,07 s | 0 |
| `int-fast` | 3,18 GiB | 6,16 | 0,99187 (0,99001) | 0,98054 | 0,1671 | 0,97337 (0,96744) | 2,11 s / 1,49 s | 0 |
| `int-quality` | 4,14 GiB | 8,02 | 0,99987 (0,99983) | 0,99972 | 0,0202 | 0,98912 (0,98240) | 2,15 s / 1,51 s | 0 |

Las metricas se obtuvieron recargando los pesos desde disco con `MixedPrecisionOps` de Forge-Neo sobre 16 prompts de texto estrictamente no vistos (`Unseen-16`) y 4 prompts multimodal imagen + texto (`MM-4`). No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks academicos.

## Requisitos de hardware

- GPU NVIDIA Turing (SM 7.5) o posterior; `comfy-kitchen >= 0.2.43` con soporte CUDA para `TensorWiseINT8Layout`, `TensorCoreConvRotW4A4Layout` y `AsymW4A8Int8Layout`.
- Tamanos de peso: `int-compact` 2,74 GiB, `int-fast` 3,18 GiB, `int-quality` 4,14 GiB; anadir margen para activaciones, KV cache y el contexto de tiles de la torre de vision.
- Cabe en GPUs de consumo: las tres variantes son compatibles con tarjetas de 8 GB o mas de VRAM, siempre que el runtime soporte los layouts citados.
- Despliegue: Stable Diffusion WebUI Forge - Neo (`models/text_encoder/`) y ComfyUI (`models/text_encoders/`) con `comfy-kitchen >= 0.2.43`. No se informa de soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida en el entorno de pruebas del autor: 16 prompts de texto en 2,11 s (int-fast), 2,15 s (int-quality) y 4,84 s (int-compact); 4 prompts multimodales en 1,49-2,07 s. El BF16 de referencia tarda 2,21 s / 1,53 s.
- Consideracion de VRAM en Forge-Neo: el loader `Qwen3VL` mantiene `self.visual` residente; los ficheros all-in-one ocupan ~0,39 GiB frente a los ~0,78 GiB de la carcasa BF16 vacia que asigna el loader a ficheros solo-texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Qwen3-VL-4B-Heretic-TextEncoder (`int-quality`) | 4B (8,02 bpw, 4,14 GiB) | No disponible | 0,99987 cos 12L / 0,98912 MM-4 / 2,15 s | Apache 2.0 | Hugging Face (NekoPatsu) |
| DreamFast/Qwen3-VL-4b-Heretic-ComfyUI (BF16) | 4.437.815.808 | No disponible | 1,00000 cos 12L / 8,27 GiB / 2,21 s | Apache 2.0 (segun base) | Hugging Face (DreamFast) |
| Qwen/Qwen3-VL-4B-Instruct | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face (Qwen) |
| Fichero solo-texto Qwen3-VL-4B en Forge-Neo | 4B | No disponible | Requiere ~0,78 GiB de carcasa visual vacia; sin multimodal | Apache 2.0 | Derivados comunitarios |

Los tres modelos comparables comparten base Qwen3-VL-4B; las diferencias relevantes son el tamano en disco, la inclusion de la torre de vision y la fidelidad de las 12 capas extraidas. No hay alternativas de otra familia comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La calibracion esta optimizada para Krea-2 (12 capas `[2, 5, ..., 35]`, `layer_norm_hidden_state=False`) y para extraccion de representaciones; el rendimiento en decodificacion generativa de texto tras la cuantizacion no se documenta.
- `int-compact` es la variante mas lenta en el benchmark del autor (4,84 s para 16 prompts, mas del doble que `int-fast`), a pesar de ser la mas pequena.
- `int-fast` con W4A4 tiene el peor error relativo L2 (0,1671) y la menor fidelidad multimodal (0,97337), por lo que puede degradar prompts con imagen de referencia.
- Dependencia estricta de `comfy-kitchen >= 0.2.43` y de GPU NVIDIA SM 7.5 o superior; no hay soporte documentado para CPU, AMD/ROCm ni Apple Silicon.
- El modelo se distribuye con pesos cuantizados para inferencia; no se garantiza la reproducibilidad exacta de las metricas de coseno fuera del entorno de pruebas descrito (Forge-Neo + `MixedPrecisionOps`).
- Riesgo de alucinacion y sesgos del LLM subyacente: no se informa de evaluaciones al respecto; la cuantizacion agresiva de capas sensibles (`v_proj`) puede amplificar errores en prompts largos o poco frecuentes.
- No hay informacion sobre idiomas soportados ni sobre el tratamiento de contextos prolongados tras la cuantizacion; el repositorio declara "idiomas no disponibles".
- Licencia Apache 2.0 permisiva para uso comercial, pero conviene verificar las obligaciones de atribucion del modelo base y del checkpoint intermedio.
- Repositorio con 1 like y 0 descargas en el momento de la consulta, sin validacion externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NekoPatsu/Qwen3-VL-4B-TextEncoder
- Modelo base intermedio: https://huggingface.co/DreamFast/Qwen3-VL-4b-Heretic-ComfyUI
- Modelo base original: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Stable Diffusion WebUI Forge - Neo: https://github.com/Haoming02/sd-webui-forge-classic/tree/neo
- Lectora en chino del repositorio: ./README_zh.md (referenciada en la model card)
