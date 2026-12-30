# NekoPatsu/Qwen3-0.6B-to-4B-TextEncoder

## Resumen

`Qwen3-0.6B-to-4B-TextEncoder` es un conjunto de text encoders cuantizados publicados por el usuario NekoPatsu, derivados de los pesos FP16 de `Qwen3-4B-Uncensored` yCompatibles con el modelo base `Qwen/Qwen3-4B-Instruct-2507`. Está pensado para sustituir al text encoder `Qwen3-0.6B` en pipelines de generación de imágenes condicionados por texto, concretamente en Anima (modelos de 2B y 2,9B) dentro de Stable Diffusion WebUI Forge - Neo y ComfyUI, sin necesidad de conservar el fichero de 0,6B.

La innovación principal es un puente de regresión Ridge por modelo que proyecta de 2560 a 1024 dimensiones, calibrado tras la cuantización, con una fiabilidad reportada de `val_cos ≈ 0,9883` frente a la referencia FP16. El paquete se distribuye en tres variantes cuantizadas (`int-compact`, `int-fast` e `int-quality`) más un puente universal para ficheros Qwen3-4B estándar (GGUF, FP8, BF16) y extensiones de instalación para Forge - Neo y ComfyUI.

Es relevante porque permite usar un text encoder de 4B de una sola pasada, sin el modelo auxiliar de 0,6B, en flujos de trabajo de difusión ya existentes, manteniendo la distribución de condicionamiento de Anima. El repositorio ocupa 32,3 GB en total y la licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Qwen3 (base Qwen3-4B), con puente Ridge 2560 → 1024 embebido |
| Parametros totales | No disponible (derivado de Qwen3-4B; el repo no declara el recuento exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `int-compact`: W4/W5/W6 + A8 mixto (4,84 bpw); `int-fast`: W8A8 + W4A4 (6,40 bpw); `int-quality`: BF16 + W8A8 (9,66 bpw); ConvRot-256 y GPTQ Block-Hessian |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`Qwen3-4B-Uncensored-AnimaTE-int-{compact,fast,quality}.safetensors`), `anima_qwen3_4b_bridge.safetensors`, zips de extensión |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3 y comparte el vocabulario exacto de 151.936 tokens y la estructura general con `Qwen3-0.6B`, lo que permite alinear cada token 1 a 1 mediante regresión Ridge en float64 con espacio de salida `llm_adapter` de Anima. El puente de proyección 2560 → 1024 se calibra por separado para cada variante cuantizada usando 1.000 prompts diversos de anime, Danbooru y lenguaje natural (71.912 tokens) tras la cuantización, y el repositorio incluye también un puente universal BF16 calibrado sobre `Qwen/Qwen3-4B` stock.

La cuantización emplea ConvRot-256 y GPTQ con aproximación Block-Hessian. `int-compact` usa asignación asimétrica sin capas W3: 179 capas W4A8 con grupo 32, 35 capas W5A8 con grupo 64 y 38 capas W6A8 con grupo 64, más un embedding INT8. `int-fast` optimiza el rendimiento en Tensor Cores con BF16 en embedding y en 10 capas seleccionadas, 68 capas W8A8 ConvRot y 174 capas W4A4 ConvRot. `int-quality` conserva BF16 en embedding y en 25 capas y aplica W8A8 ConvRot en las 227 capas restantes. No se menta en la model card ningún proceso de RLHF ni DPO adicional; la información sobre el entrenamiento original de Qwen3-4B-Instruct-2507 no está incluida.

## Capacidades

- Generación de embeddings de texto para condicionamiento de modelos de difusión Anima 2B y 2,9B.
- Salida nativa de 2560 dimensiones en pipelines Qwen3-4B estándar (por ejemplo, Z-Image y Flux2-Klein).
- Activación automática del puente 2560 → 1024 cuando se empareja con Anima o con pipelines que esperan Qwen3-0.6B.
- Sustitución directa del text encoder Qwen3-0.6B sin conservar el fichero de 0,6B.
- Compatibilidad con ficheros Qwen3-4B estándar GGUF (Q2_K a Q8_0, IQ\*, UD-\*, FP16) y safetensors BF16/FP8/BNB mediante el puente universal.
- Integración con Stable Diffusion WebUI Forge - Neo mediante extensión sin edición del núcleo.
- Integración con ComfyUI mediante nodos personalizados `Anima Qwen3-4B Loader` y `Anima Qwen3-4B Bridge` (beta).
- Soporte de cuantización y ejecución con `comfy-kitchen >= 0.2.43` en GPU NVIDIA Turing (SM 7.5) o superior.
- Capacidades de razonamiento, tool calling, agentes o multilingüismo del modelo base: no disponibles en la información proporcionada para esta ficha.

## Casos de uso

- Generación de imágenes con Anima 2B o 2,9B en Forge - Neo: se instala la variante `int-compact` (2,27 GiB) en `models/text_encoder/`, se retira `Qwen3-0.6B` del desplegable VAE/Text Encoder y se selecciona el encoder junto a `qwen_image_vae.safetensors`, con lo que el condicionamiento se resuelve en una sola pasada.
- Sustitución de text encoder en flujos ComfyUI existentes: mediante el nodo `Anima Qwen3-4B Loader (No 0.6B)` se conecta la salida CLIP a los nodos `CLIPTextEncode`, evitando mantener el modelo de 0,6B en memoria.
- Procesos por lotes sobre ficheros Qwen3-4B estándar: con el puente universal y `CLIPLoaderGGUF` o `CLIPLoader` se puede seguir usando cualquier GGUF Q2_K–Q8_0, IQ\*, UD-\* o BF16/FP8 y aplicar el puente en la entrada del condicionamiento.
- Despliegue con restricciones de VRAM: `int-compact` requiere aproximadamente 2,81 GB para el text encoder, frente a 5,70 GB de `int-quality`, lo que permite ejecutar Anima junto a un checkpoint de difusión en GPUs de gama media.
- Generación de imágenes de anime y Danbooru con alto caudal: `int-fast` codifica 1.000 prompts en 49,8 s (unos 0,05 s por prompt), adecuado para automatizaciones y generación masiva.
- Reproducción de calidad casi sin pérdida: `int-quality` logra `val_cos = 0,98836` y `val_mse = 0,34633` frente a la referencia FP16, para evaluaciones donde la fidelidad del condicionamiento es prioritaria.
- Compatibilidad con pipelines de arte digital que esperan embeddings de 2560 dimensiones: el mismo fichero `int-compact` mantiene la salida nativa de 2560 dimensiones para Z-Image y Flux2-Klein sin cambiar de modelo.

## Benchmarks y rendimiento

Los datos publicados se refieren a la fidelidad del puente Ridge y al rendimiento de codificación de 1.000 prompts (71.912 tokens). No se han publicado resultados de benchmarks de conocimiento (MMLU, HumanEval, GSM8K) en la información disponible.

| Variante | Tamaño | bpw totales | VRAM (TE) | Carga | Codificación 1k prompts | `val_cos` del puente | MSE |
|---|---|---|---|---|---|---|---|
| `int-compact` | 2,27 GiB | 4,84 | ~2,81 GB | 1,49 s | 249,2 s (~0,25 s/prompt) | 0,98815 | 0,35109 |
| `int-fast` | 3,00 GiB | 6,40 | ~4,13 GB | 1,02 s | 49,8 s (~0,05 s/prompt) | 0,98777 | 0,36241 |
| `int-quality` | 4,53 GiB | 9,66 | ~5,70 GB | 1,16 s | 58,5 s (~0,06 s/prompt) | 0,98836 | 0,34633 |
| Puente universal (`anima_qwen3_4b_bridge.safetensors`) | 5,00 MB | — | — | — | — | 0,98640 | 0,38880 |

Referencia lossless FP16: `val_cos = 0,98837` y `val_mse = 0,34620`.

## Requisitos de hardware

- VRAM estimada para el text encoder: 2,81 GB con `int-compact`, 4,13 GB con `int-fast` y 5,70 GB con `int-quality`.
- GPU mínima: NVIDIA Turing (SM 7,5) o superior, por los layouts CUDA de `comfy-kitchen >= 0,2,43`.
- GPUs recomendadas: no disponibles en la información proporcionada; no se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabida en GPU de consumo: `int-compact` (2,81 GB) y `int-fast` (4,13 GB) son compatibles con GPUs de consumo de gama media y alta dentro del requisito de arquitectura Turing o posterior; `int-quality` (5,70 GB) exige una GPU con holgura de VRAM para convivir con el checkpoint de difusión.
- Opciones de despliegue: extensión de Forge - Neo (`SDUI-Forge-Neo-Anima-Qwen3-4B.zip`) y nodos de ComfyUI (`ComfyUI-Anima-Qwen3-4B.zip`), cargando ficheros GGUF mediante `CLIPLoaderGGUF` o el puente universal. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1,49 s de carga para `int-compact`, 1,02 s para `int-fast` y 1,16 s para `int-quality`; codificación de 1.000 prompts en 249,2 s, 49,8 s y 58,5 s respectivamente, según los datos del repositorio.

## Comparativa con modelos similares

| Modelo | Parámetros base | Contexto | Salida de embedding | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Qwen3-4B-Uncensored-AnimaTE` (esta ficha) | Qwen3-4B | No disponible | 1024 (puente) o 2560 | ConvRot-256 + GPTQ, W4A8/W4A4/W8A8 | Apache 2.0 | Safetensors y extensiones Forge/ComfyUI |
| `Qwen3-0.6B` (encoder original de Anima) | 0,6B | No disponible | 1024 | FP16 y GGUF estándar | Apache 2.0 | GGUF y safetensors |
| `Qwen/Qwen3-4B-Instruct-2507` (modelo base) | 4B | No disponible | No aplica (LLM) | BF16, FP8, GGUF | Apache 2.0 | Repositorio oficial de Qwen |
| `Qwen3-4B-Uncensored` FP16 (referencia) | 4B | No disponible | 2560 | FP16 | No disponible | Origen no especificado en el repo |

`Qwen3-4B-Uncensored-AnimaTE` se diferencia de `Qwen3-0.6B` en que sustituye el encoder sin mantener el modelo de 0,6B, con un coste de VRAM de 2,81–5,70 GB frente al de un encoder de 0,6B. Frente al modelo base `Qwen3-4B-Instruct-2507`, añade el puente de proyección calibrado y cuantizaciones optimizadas para inferencia de condicionamiento, no para generación de texto.

## Limitaciones y advertencias

- El repositorio no declara idiomas soportados ni longitud de contexto; la información sobre comportamiento multilingüe o de ventana larga no está disponible.
- Los beneficios de fidelidad (`val_cos ≈ 0,988`) se miden sobre 1.000 prompts concretos de anime, Danbooru y lenguaje natural; no se garantiza el mismo comportamiento en dominios fuera de esa distribución.
- La variante `int-compact` usa capas W4/W5/W6 con activaciones INT8; las variantes `int-fast` incorporan W4A4, lo que puede introducir degradación adicional en condicionamientos atípicos.
- Dependencia estricta de `comfy-kitchen >= 0,2,43` y de GPU NVIDIA Turing o superior; no se documenta soporte en AMD, Apple Silicon ni CPU.
- Las extensiones para Forge - Neo y ComfyUI se describen como beta en el caso de los nodos de ComfyUI; la compatibilidad con versiones futuras de ambos entornos no está garantizada.
- El modelo base declarado es `Qwen/Qwen3-4B-Instruct-2507`, pero las variantes se obtienen de pesos `Qwen3-4B-Uncensored`; la relación exacta entre ambos no está documentada en la model card.
- Los nombres de fichero `.safetensors` y de los zips se han conservado para mantener la compatibilidad, por lo que conviene verificar la variante antes de sobrescribir instalaciones en producción.
- La licencia Apache 2.0 cubre los ficheros publicados, pero no se detallan obligaciones adicionales derivadas de los pesos `Qwen3-4B-Uncensored` de origen.

## Enlaces

- Hugging Face: https://huggingface.co/NekoPatsu/Qwen3-0.6B-to-4B-TextEncoder
- README en chino: https://huggingface.co/NekoPatsu/Qwen3-0.6B-to-4B-TextEncoder/blob/main/README_zh.md
- Modelo base declarado: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Forge - Neo: https://github.com/Haoming02/sd-webui-forge-classic/tree/neo
- Comparativa visual de variantes: https://cdn-uploads.huggingface.co/production/uploads/6975b4f66f132f397f55fcd6/5rxR2OWb80mhNbf-yo7JM.png
