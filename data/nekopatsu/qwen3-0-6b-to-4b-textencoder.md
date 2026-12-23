# NekoPatsu/Qwen3-0.6B-to-4B-TextEncoder

## Resumen

Qwen3-0.6B-to-4B-TextEncoder es un conjunto de codificadores de texto derivados de Qwen/Qwen3-4B-Instruct-2507, publicados por el usuario NekoPatsu, que sustituyen al codificador Qwen3-0.6B en pipelines de generación de imagen condicionados por ese modelo (Anima 2B y 2.9B, y otros flujos basados en Qwen3-0.6B en Stable Diffusion WebUI Forge - Neo y ComfyUI). La pieza clave es un puente Ridge calibrado que proyecta las representaciones de 2560 dimensiones de Qwen3-4B al espacio de 1024 dimensiones que espera el adaptador de Anima, de modo que no hace falta conservar el fichero Qwen3-0.6B original.

El repositorio ofrece tres variantes cuantizadas de un solo fichero (`int-compact`, `int-fast` e `int-quality`) con recetas de capas distintas (W4A8/W5A8/W6A8, W4A4/W8A8 y BF16/W8A8 respectivamente), más un puente universal en BF16 para usar con ficheros GGUF, FP8 o BF16 de Qwen3-4B sin cuantizar, y extensiones listas para Forge - Neo y ComfyUI. El modelo base declarado es Qwen3-4B-Instruct-2507, con licencia Apache 2.0.

Su relevancia es práctica: permite mejorar la fidelidad del condicionamiento de texto en pipelines de difusión que originalmente usaban un codificador de 0,6B, sin recalibrar manualmente escalas ni mantener dos modelos cargados, y con tamaños que van de 2,27 GiB a 4,53 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B) con puente Ridge embebido de 2560 a 1024 dimensiones; cuantizacion ConvRot-256 con GPTQ por bloques (Block-Hessian) en las variantes cuantizadas |
| Parametros totales | No disponible (heredados de Qwen3-4B; el repo no declara el recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `int-compact`: W4/W5/W6 + A8 (AsymW4A8Int8Layout, ConvRot-256, sin capas W3); `int-fast`: W4A4 + W8A8 ConvRot con 10 capas BF16; `int-quality`: W8A8 ConvRot con 25 capas BF16; puente universal en BF16 |
| Idiomas soportados | No disponibles (el modelo base Qwen3-4B-Instruct-2507 es multilingue, pero el repo no lo declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (ficheros individuales de 2,27 GiB, 3,00 GiB y 4,53 GiB; puente de 5,00 MB; extensiones .zip de 4,00 MB) |

## Arquitectura y entrenamiento

El modelo parte de los pesos FP16 sin perdida de Qwen3-4B-Uncensored, una variante del Qwen3-4B-Instruct-2507, y aplica una cuantizacion post-entrenamiento con ConvRot-256 y GPTQ por bloques basado en Hessian. Cada variante emplea una receta de capas distinta sobre las 252 capas lineales más embedding, normalizacion y puente: `int-compact` combina 1 embedding INT8, 179 capas W4A8 con grupo 32, 35 capas W5A8 con grupo 64 y 38 capas W6A8 con grupo 64, sin ninguna capa de 3 bits; `int-fast` usa embedding BF16, 10 capas BF16 en los indices [0,35], 68 capas W8A8 ConvRot y 174 capas W4A4 ConvRot; `int-quality` usa embedding BF16, 25 capas BF16 en los indices [0,1,6,16,35] y 227 capas W8A8 ConvRot.

El puente de mejora es una regresion Ridge en float64 calibrada por modelo tras la cuantizacion, con 1.000 prompts diversos de anime, Danbooru y lenguaje natural (71.912 tokens). Aprovecha que Qwen3-4B comparte vocabulario de 151.936 tokens y arquitectura con Qwen3-0.6B, de forma que la alineacion token a token es cerrada y no requiere ajustes manuales de escala. El puente universal `anima_qwen3_4b_bridge.safetensors` se calibro sobre el Qwen3-4B oficial sin modificar, para ficheros GGUF, FP8 o BF16 sin cuantizar. No se documenta en la informacion disponible el proceso de entrenamiento del modelo base (datos, RLHF/DPO, etc.).

## Capacidades

- Codificacion de texto para pipelines de difusion condicionados por Qwen3-0.6B, en concreto Anima 2B y 2.9B, y otros flujos que usen ese codificador.
- Doble proposito: activa automaticamente el puente 2560 a 1024 cuando se empareja con Anima o pipelines de Qwen3-0.6B, y emite embeddings nativos de 2560 dimensiones en pipelines estandar de Qwen3-4B (por ejemplo Z-Image o Flux2-Klein).
- Sustitucion directa del codificador Qwen3-0.6B sin necesidad de mantener ese fichero cargado.
- Compatibilidad con Forge - Neo mediante extension y con ComfyUI mediante nodos personalizados (loader y bridge, en beta).
- Uso con ficheros Qwen3-4B GGUF (Q2_K a Q8_0, IQ*, UD-*), FP16, SafeTensors BF16/FP8/BNB mediante el puente universal.
- No se documentan en la informacion disponible capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multimodalidad; el uso previsto es exclusivamente como text encoder.

## Casos de uso

- Generacion de imagen en Forge - Neo con Anima 2B o 2.9B: se coloca la variante `int-compact` en `models/text_encoder/`, se elimina Qwen3-0.6B del desplegable de VAE/Text Encoder y se selecciona el encoder junto con `qwen_image_vae.safetensors`. El puente embebido alinea las representaciones sin ajustes manuales.
- Sustitucion de codificador en ComfyUI: con el nodo `Anima Qwen3-4B Loader (No 0.6B)` se conecta la salida CLIP a los nodos `CLIPTextEncode` habituales, lo que permite retirar el Qwen3-0.6B del grafo.
- Reutilizacion de ficheros GGUF ya existentes: si ya se dispone de un Qwen3-4B en GGUF, FP8 o BF16, el nodo `Anima Qwen3-4B Bridge (GGUF/FP8/BF16)` insertado antes de `CLIPTextEncode` aplica la proyeccion 2560 a 1024 sin duplicar pesos.
- Procesamiento por lotes de prompts en automatizacion: la variante `int-fast` codifica 1.000 prompts en 49,8 s (unos 0,05 s por prompt), adecuada para generacion masiva o scripts de evaluacion.
- Entornos con VRAM limitada: `int-compact` ocupa unos 2,81 GB de VRAM para el text encoder (4,84 bits por peso), menos que un `Q4_K_M.gguf` de 2,33 GiB y aproximadamente la mitad que `int-quality`, lo que permite ejecutar Anima en GPU de gama media.
- Referencia de alta fidelidad para evaluacion o produccion sensible a la calidad: `int-quality` (4,53 GiB, 9,66 bits por peso) ofrece una similitud coseno de validacion de 0,98836 frente a la referencia FP16 sin perdida, con velocidad TensorCore.
- Uso mixto con pipelines de Qwen3-4B: el mismo fichero puede alimentar Z-Image o Flux2-Klein con embeddings nativos de 2560 dimensiones, evitando mantener dos codificadores separados.

## Benchmarks y rendimiento

Los datos disponibles son metricas de fidelidad del puente y de velocidad de codificacion, no benchmarks estandar de LLM (MMLU, HumanEval, GSM8K, etc.). Referencia FP16 sin perdida: `val_cos = 0,98837`, `val_mse = 0,34620`.

| Fichero | Tamano | Bits por peso | VRAM (TE) | Carga | Codificacion 1k prompts | Puente dedicado (val_cos / MSE) |
|---|---|---|---|---|---|---|
| int-compact | 2,27 GiB | 4,84 | ~2,81 GB | 1,49 s | 249,2 s (~0,25 s/prompt) | 0,98815 / 0,35109 |
| int-fast | 3,00 GiB | 6,40 | ~4,13 GB | 1,02 s | 49,8 s (~0,05 s/prompt) | 0,98777 / 0,36241 |
| int-quality | 4,53 GiB | 9,66 | ~5,70 GB | 1,16 s | 58,5 s (~0,06 s/prompt) | 0,98836 / 0,34633 |
| Puente universal (stock Qwen3-4B) | 5,00 MB | no aplica | no aplica | no aplica | no aplica | 0,98640 / 0,38880 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el text encoder en inferencia: ~2,81 GB con `int-compact`, ~4,13 GB con `int-fast` y ~5,70 GB con `int-quality`, segun los datos del autor.
- GPU recomendadas: NVIDIA Turing (SM 7.5) o posterior, requisito explicito por el soporte CUDA de `TensorWiseINT8Layout`, `TensorCoreConvRotW4A4Layout` y `AsymW4A8Int8Layout` en `comfy-kitchen >= 0.2.43`. No se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, cualquier NVIDIA desde Turing (por ejemplo RTX 2060 en adelante) con VRAM suficiente para el encoder mas el modelo de difusion; `int-compact` es la opcion mas ligera.
- Opciones de despliegue: extension de Forge - Neo (`SDUI-Forge-Neo-Anima-Qwen3-4B.zip`) y nodos personalizados de ComfyUI (`ComfyUI-Anima-Qwen3-4B.zip`, en beta). Para ficheros GGUF se usa `CLIPLoaderGGUF` de ComfyUI junto con el nodo bridge. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: carga de 1,02 a 1,49 s; codificacion de 1.000 prompts en 49,8 s (`int-fast`), 58,5 s (`int-quality`) y 249,2 s (`int-compact`), es decir, entre 0,05 y 0,25 s por prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-to-4B-TextEncoder (int-compact) | Base Qwen3-4B, no declarados | No disponible | val_cos 0,98815; 2,27 GiB; ~2,81 GB VRAM | Apache 2.0 | Hugging Face, Forge - Neo, ComfyUI |
| Qwen3-0.6B-to-4B-TextEncoder (int-quality) | Base Qwen3-4B, no declarados | No disponible | val_cos 0,98836; 4,53 GiB; ~5,70 GB VRAM | Apache 2.0 | Hugging Face, Forge - Neo, ComfyUI |
| Qwen3-0.6B original (codificador de Anima) | 0,6B | No disponible | Condicionamiento de referencia del pipeline | Apache 2.0 (Qwen) | Hugging Face, integrado en Forge - Neo y ComfyUI |
| Qwen3-4B-Instruct-2507 sin puente | 4B (recuento no declarado en el repo) | No disponible | Emite 2560 dimensiones; requiere puente externo para Anima | Apache 2.0 | Hugging Face; compatible via puente universal |

No se dispone de datos de benchmarks comparativos frente a otros codificadores de texto para difusion en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta pensado exclusivamente como text encoder para pipelines de difusion; no debe emplearse como LLM conversacional ni para generacion de texto.
- Los pesos derivan de una variante "Uncensored" de Qwen3-4B, lo que implica que el filtrado de contenido del modelo original puede estar ausente o reducido; conviene evaluar los sesgos y contenidos generados antes de usar en produccion.
- La fidelidad del puente se mide con similitud coseno (~0,988) y MSE frente a la referencia FP16, no con evaluaciones humanas de calidad de imagen; puede haber degradacion perceptible en prompts fuera de la distribucion de calibracion (anime, Danbooru y lenguaje natural).
- Los nodos de ComfyUI estan marcados como beta por el autor.
- Requiere `comfy-kitchen >= 0.2.43` con soporte CUDA y GPU NVIDIA Turing o posterior; no se documenta soporte para ROCm, Apple Silicon u otras plataformas.
- No se declaran idiomas soportados ni longitud de contexto en el repositorio.
- El puente universal calibrado sobre Qwen3-4B oficial tiene menor fidelidad (val_cos 0,98640) que los puentes dedicados de cada variante cuantizada.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la procedencia de los pesos base "Uncensored" mas alla de lo indicado en el repo.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validacion por parte de la comunidad es muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/NekoPatsu/Qwen3-0.6B-to-4B-TextEncoder
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Stable Diffusion WebUI Forge - Neo: https://github.com/Haoming02/sd-webui-forge-classic/tree/neo
- Imagen comparativa (Q8_0 GGUF vs int-quality vs w4a8mixed): https://cdn-uploads.huggingface.co/production/uploads/6975b4f66f132f397f55fcd6/5rxR2OWb80mhNbf-yo7JM.png
