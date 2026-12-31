# NekoPatsu/Qwen3-VL-4B-TextEncoder

## Resumen

Qwen3-VL-4B-TextEncoder es un conjunto de text encoders multimodales cuantizados publicados por el usuario NekoPatsu, derivados del modelo base Qwen3-VL-4B-Instruct (a traves de la variante sin censura DreamFast/Qwen3-VL-4b-Heretic-ComfyUI, de 4.437.815.808 parametros en BF16 y 8,266 GiB). Su proposito es servir como codificador de texto y vision para flujos de Stable Diffusion WebUI Forge - Neo y ComfyUI, en particular para la extraccion de estados ocultos de 12 capas que utilizan los pipelines Krea-2 y Qwen3-VL-4B.

El repositorio ofrece varias recetas de cuantizacion en un unico archivo safetensors que incluye torre de vision, fusionadores DeepStack y LLM: tres niveles GPTQ/ConvRot (`int-compact`, `int-fast` e `int-quality`) y dos ediciones EXL3 Trellis (`EXL-Compact` y `EXL-CompactPlus`) con descarga diferida de la torre de vision a CPU. Todas las capas lineales `model.visual.*` (104 de 104) se cuantizan a W8A8 ConvRot-256, de modo que un mismo archivo sirve tanto para `txt2img` como para `img2img` y edicion con imagen de referencia.

Es relevante ahora porque reduce el peso de un encoder multimodal de 8,27 GiB a entre 1,74 GiB y 4,14 GiB manteniendo cosenos de similitud de capa 12 superiores a 0,99 en las variantes de mayor calidad, lo que permite ejecutar condicionamiento multimodal de Krea-2 en GPUs de consumo con presupuestos de VRAM ajustados, sin plugins adicionales en ComfyUI (requiere `comfy-kitchen >= 0.2.43`) ni en Forge-Neo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3-VL (LLM + torre de vision + fusionadores DeepStack), cuantizado en precision mixta |
| Parametros totales | 4.437.815.808 (modelo BF16 de referencia del repo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ/ConvRot W8A8, W6A8, W5A8, W4A8, W4A4 (grupos 32/64) y EXL3 Trellis (2,97 bpw y superior), mas embeddings INT8 y capas auxiliares BF16 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (unico archivo all-in-one) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Instruct en su variante DreamFast/Qwen3-VL-4b-Heretic-ComfyUI, un checkpoint BF16 de 8,266 GiB con 4.437.815.808 parametros. La cuantizacion se ha calibrado de forma especifica para la extraccion de estados ocultos de 12 capas de Krea-2, tomando las capas `[2, 5, 8, 11, 14, 17, 20, 23, 26, 29, 32, 35]` con `layer_norm_hidden_state=False`, y se ha aplicado GPTQ con Block-Hessian sobre 64 prompts.

Cada variante cuantiza las 252 capas lineales del LLM, 104 capas lineales de la torre de vision (todas a W8A8 ConvRot-256, aproximadamente 0,39 GiB, la mitad del BF16) y las capas de embedding. `int-compact` combina 72 capas W6A8 con grupo 64, 48 W5A8 con grupo 64 y 132 W4A8 con grupo 32, sin capas de 3 bits; `int-fast` usa 142 capas W8A8 ConvRot-256 y 110 capas W4A4 ConvRot-256 con GPTQ para maximizar el rendimiento en Tensor Cores; `int-quality` cuantiza las 252 capas del LLM a W8A8 ConvRot-256. Las ediciones EXL3 emplean cuantizacion Trellis de 2,97 bpw para el LLM, 6 bpw para la torre de vision con descarga diferida a CPU y embeddings en CPU de 4 bits, y requieren el cargador `NekoPatsu/sd-forge-neo-EXL-Loader` en Forge-Neo.

## Capacidades

- Codificacion de prompts de texto para pipelines de difusion Krea-2 y Qwen3-VL-4B (estados ocultos de 12 capas).
- Codificacion multimodal de imagen mas texto, con torre de vision y fusionadores DeepStack incluidos en el mismo archivo.
- Soporte nativo en Stable Diffusion WebUI Forge - Neo mediante `MixedPrecisionOps` y en ComfyUI mediante `comfy-kitchen >= 0.2.43`, sin plugins adicionales.
- Uso indistinto para `txt2img`, `img2img` y edicion con imagen de referencia dentro del mismo fichero.
- Variante base "Heretic" derivada de Qwen3-VL-4B-Instruct, orientada a reducir rechazos en la generacion de prompts.
- En las ediciones EXL3, descarga diferida de la torre de vision a CPU con 0 MB de VRAM en reposo durante `txt2img` y precision Pure A16 en el camino visual.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento con etiquetas think.

## Casos de uso

- Generacion de imagenes con Krea-2 en Forge-Neo: el encoder entrega los estados ocultos de 12 capas que consume el pipeline con `0.99987` de coseno en la variante `int-quality`, frente a 8,27 GiB del BF16 original.
- Flujos `img2img` y edicion con imagen de referencia: al incluir la torre de vision W8A8 ConvRot-256 en el mismo safetensors, no hay que cargar un segundo archivo y se obtiene coseno multimodal de hasta `0.98912`.
- Despliegue en GPUs de consumo con poca VRAM: `EXL-Compact` ocupa 1,74 GiB en disco y 1,30 GiB de VRAM residente en `txt2img`, lo que permite encajar el encoder junto a un modelo de difusion en tarjetas de 8-12 GB.
- Automatizacion de tuberias de generacion masiva de prompts en ComfyUI: `int-fast` procesa 16 prompts de texto en 2,11 s y 4 prompts multimodales en 1,49 s usando solo W8A8 y W4A4 sobre Tensor Cores.
- Reduccion del pico de memoria en produccion: `EXL-CompactPlus` declara una reduccion de 1,55 GiB respecto a `int-quality` con paridad casi sin perdida (`0.99902-0.99905` de coseno en capa 12 y `0.98802` en MM-4).
- Validacion de calidad de condicionamiento antes de desplegar: las metricas publicadas sobre 16 prompts no vistos (`Unseen-16`) y 4 prompts multimodales (`MM-4`) permiten elegir el nivel de cuantizacion segun el presupuesto de VRAM y la fidelidad exigida.

## Benchmarks y rendimiento

Los datos publicados miden fidelidad de representacion (coseno de estados ocultos de capa 12 y L35, error L2 relativo) y tiempos de codificacion, no benchmarks academicos:

| Variante | Tamano | bpw | Unseen-16 12L cos (min) | L35 cos | rel_L2 | MM-4 12L cos (min) | 16 prompts texto / 4 mm | NaN |
|---|---|---|---|---|---|---|---|---|
| BF16 de referencia | 8,27 GiB | 16,00 | 1,00000 | 1,00000 | 0,0000 | 1,00000 | 2,21 s / 1,53 s | 0 |
| int-compact | 2,74 GiB | 5,31 | 0,99598 (0,99517) | 0,99056 | 0,1181 | 0,98158 (0,97568) | 4,84 s / 2,07 s | 0 |
| int-fast | 3,18 GiB | 6,16 | 0,99187 (0,99001) | 0,98054 | 0,1671 | 0,97337 (0,96744) | 2,11 s / 1,49 s | 0 |
| int-quality | 4,14 GiB | 8,02 | 0,99987 (0,99983) | 0,99972 | 0,0202 | 0,98912 (0,98240) | 2,15 s / 1,51 s | 0 |
| EXL-Compact | 1,74 GiB | 2,97 (LLM) | 0,99228 / 0,99243 | 0,99080 (min_cos) | no disponible | 0,96591 | 1,70 s / 1,35 s | no disponible |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 1,30 GiB en `txt2img` y 1,66 GiB en multimodal para `EXL-Compact`; 1,98 GiB en `txt2img` para `EXL-CompactPlus`; el resto de variantes GPTQ no publica cifra de VRAM, aunque el peso en disco va de 2,74 a 4,14 GiB y la torre de vision residente suma unos 0,39 GiB en Forge-Neo.
- Cabe en GPUs de consumo: si, con las ediciones EXL3 en tarjetas de 8 GB o superiores; `int-compact` (2,74 GiB) es la opcion GPTQ mas ligera para presupuestos ajustados.
- GPUs recomendadas: no disponible en la informacion proporcionada; las variantes `int-fast` y `int-quality` estan disenadas para ejecutarse sobre Tensor Cores (W8A8 y W4A4).
- Opciones de despliegue: Stable Diffusion WebUI Forge - Neo (con `MixedPrecisionOps`), ComfyUI con `comfy-kitchen >= 0.2.43`, y las ediciones EXL3 con `NekoPatsu/sd-forge-neo-EXL-Loader`.
- Latencia y throughput: 16 prompts de texto en 1,70-4,84 s y 4 prompts multimodales en 1,35-2,07 s segun variante; carga en frio de 0,21 s declarada para las ediciones EXL3.
- Nota de VRAM de Forge-Neo: un archivo solo de texto cargado en Forge-Neo upstream reserva igualmente unos 0,78 GiB de una carcasa BF16 de `self.visual` sin inicializar, por lo que estos archivos all-in-one usan unos 0,39 GiB menos de VRAM que un fichero solo de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-4B-TextEncoder (este) | 4.437.815.808 (base) | no disponible | 0,99187-0,99987 de coseno en 12 capas; 1,30-4,14 GiB | Apache 2.0 | Hugging Face, 0 descargas y 1 like |
| Qwen/Qwen3-VL-4B-Instruct | 4B (clase) | no disponible | referencia instruct sin cuantizar | Apache 2.0 | Hugging Face |
| DreamFast/Qwen3-VL-4b-Heretic-ComfyUI | 4.437.815.808 | no disponible | BF16 de referencia: 1,00000 de coseno, 8,27 GiB | Apache 2.0 | Hugging Face |
| Qwen3-VL-4B solo texto (ficheros sin `visual.*`) | 4B (clase) | no disponible | no disponible | Apache 2.0 | ecosistema ComfyUI |

## Limitaciones y advertencias

- La informacion disponible no documenta sesgos conocidos ni evaluaciones de alucinacion del modelo.
- El modelo esta disenado como text encoder para difusion; no se garantiza su comportamiento como modelo generativo de texto de proposito general.
- La fidelidad se mide frente al BF16 del repo base "Heretic", no frente a Qwen3-VL-4B-Instruct original, por lo que cualquier divergencia introducida por esa variante se hereda.
- `int-compact` presenta el mayor error relativo L2 (0,1181) y el peor tiempo de codificacion texto (4,84 s para 16 prompts), a cambio del menor tamano entre las variantes GPTQ.
- Las ediciones EXL3 requieren un cargador externo (`NekoPatsu/sd-forge-neo-EXL-Loader`) y degradan mas el coseno multimodal (`0,96591` en EXL-Compact frente a `0,98912` en `int-quality`).
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y el campo de pipeline no esta disponible; el soporte y mantenimiento son limitados.
- Idiomas soportados y longitud de contexto no estan especificados; no se debe asumir un maximo de tokens sin verificar la configuracion del modelo base.
- Licencia Apache 2.0: permite uso comercial con atribucion y conservacion del aviso de licencia, pero el modelo base de Qwen y el checkpoint "Heretic" mantienen sus propios terminos, que deben revisarse.

## Enlaces

- Hugging Face: https://huggingface.co/NekoPatsu/Qwen3-VL-4B-TextEncoder
- Cargador EXL3 para Forge-Neo: https://huggingface.co/NekoPatsu/sd-forge-neo-EXL-Loader
- Modelo base cuantizado: https://huggingface.co/DreamFast/Qwen3-VL-4b-Heretic-ComfyUI
- Modelo base original: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Stable Diffusion WebUI Forge - Neo: https://github.com/Haoming02/sd-webui-forge-classic/tree/neo
