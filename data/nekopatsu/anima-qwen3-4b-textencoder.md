# NekoPatsu/Anima-Qwen3-4B-TextEncoder

## Resumen

Anima-Qwen3-4B-TextEncoder es un text encoder cuantizado derivado de Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario NekoPatsu, pensado para sustituir al pequeño Qwen3-0.6B que usan los modelos de generación de imagen Anima (2B y 2.9B) en Stable Diffusion WebUI Forge - Neo y ComfyUI. El objetivo es doble: eliminar la dependencia del encoder de 0.6B y aprovechar la mayor capacidad semántica de un modelo de 4B parámetros para el condicionamiento textual, manteniendo compatibilidad con el espacio de embeddings de 1024 dimensiones que espera Anima mediante un puente Ridge calibrado (`2560 → 1024`).

La cuantización es mixta y orientada a TensorCore: capas Lineales en BF16, W8A8 y W4A4 con ConvRot y GPTQ Block-Hessian, más un puente `anima_bridge` ajustado por modelo tras la cuantización. Se publican dos variantes principales (`w8a8mixed` de 4.53 GiB y `w4a4mixed` de 3.00 GiB) y un puente universal para encoders Qwen3-4B de terceros en GGUF, FP8 o BF16. El modelo base es de tipo transformer denso, con 4B parámetros, ventana de contexto de 32K tokens y licencia Apache 2.0.

La relevancia actual reside en que permite usar un encoder de 4B en pipelines de difusión con VRAM moderada (aproximadamente 4-6 GB para el encoder) y sin necesidad de ajustes manuales de escala, gracias a que Qwen3-4B comparte vocabulario (151,936 tokens) y arquitectura con Qwen3-0.6B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B-Instruct-2507), usado como text encoder |
| Parametros totales | 4B (modelo base); el repo ocupa 27.6 GB en total por incluir varias variantes y extensiones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Qwen3-4B-Instruct-2507 declara 32K tokens, pero la ficha no lo confirma para esta variante) |
| Tipos de cuantizacion | BF16, W8A8 ConvRot (INT8 TensorCore), W4A4 ConvRot (INT4 TensorCore), GPTQ Block-Hessian; puente universal compatible con GGUF (Q2_K–Q8_0, IQ*, UD-*), FP8 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (variantes cuantizadas y puente); el puente universal admite además GGUF, FP8 y BF16 de terceros |

## Arquitectura y entrenamiento

El modelo es un text encoder derivado de Qwen3-4B-Instruct-2507, un transformer denso de 4B parámetros con vocabulario de 151,936 tokens. La variante publicada no se entrena desde cero: se cuantiza desde pesos FP16 sin pérdida (`Qwen3-4B-2507-Instruct-Uncensored-HauhauCS-Aggressive-FP16`) mediante ConvRot y GPTQ Block-Hessian, con una receta de capas por modelo. En `w8a8mixed`, de 252 capas lineales, 25 quedan en BF16 (capas doradas [0, 1, 6, 16, 35]) y 227 en W8A8 ConvRot. En `w4a4mixed`, 10 capas quedan en BF16 (entrada/salida [0, 35]), 68 en W8A8 y 174 en W4A4.

Tras la cuantización, cada archivo se calibra con 1,000 prompts diversos de anime, Danbooru y lenguaje natural (71,912 tokens) para ajustar un puente Ridge `2560 → 1024` específico del modelo, que alinea los embeddings nativos de Qwen3-4B con el espacio `llm_adapter` de Anima. El puente universal se calibra sobre `qwen3_4b_fp8_scaled` oficial para encoders Qwen3-4B de terceros. La innovación destacable es el mecanismo de activación dual: el puente `anima_bridge` se activa automáticamente al emparejarse con Anima y, en pipelines estándar de Qwen3-4B (Z-Image, Flux2-Klein), el modelo emite embeddings nativos de 2560 dimensiones.

## Capacidades

- Codificación de texto para condicionamiento en modelos de difusión Anima 2B y 2.9B, sustituyendo a Qwen3-0.6B sin necesidad de ajustes manuales de escala.
- Emisión de embeddings nativos de 2560 dimensiones en pipelines estándar de Qwen3-4B (Z-Image, Flux2-Klein).
- Compatibilidad con prompts de anime, etiquetas Danbooru y lenguaje natural, según la calibración realizada con 1,000 prompts de esas categorías.
- Integración con Forge - Neo mediante extensión sin edición del núcleo y con ComfyUI mediante nodos personalizados (`Anima Qwen3-4B Loader` y `Anima Qwen3-4B Bridge`).
- Carga de encoders Qwen3-4B de terceros en GGUF, FP8 o BF16 a través del puente universal.
- Ejecución en TensorCore puro (BF16, W8A8, W4A4) sin sobrecarga de desempaquetado agrupado.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento en la información proporcionada.

## Casos de uso

- Generación de imágenes con Anima en Forge - Neo: sustituir el encoder Qwen3-0.6B por esta variante de 4B en el desplegable VAE / Text Encoder, manteniendo el VAE `qwen_image_vae.safetensors`, para obtener condicionamiento con mayor capacidad semántica sin cambiar el checkpoint de Anima.
- Generación de imágenes con Anima en ComfyUI: usar el nodo `Anima Qwen3-4B Loader (No 0.6B)` y conectar su salida CLIP a los nodos `CLIPTextEncode` estándar, eliminando la dependencia del encoder pequeño.
- Reutilización de encoders Qwen3-4B de terceros: cargar cualquier GGUF (Q2_K–Q8_0, IQ*, UD-*), FP8 o BF16 mediante `CLIPLoader` o `CLIPLoaderGGUF` e insertar el nodo `Anima Qwen3-4B Bridge` antes de `CLIPTextEncode` para reutilizar pesos ya descargados.
- Despliegue en GPUs de 12 GB o más con la variante `w8a8mixed`: ofrece fidelidad prácticamente sin pérdida respecto a FP16 (`val_cos = 0.98836`) con ejecución TensorCore BF16 + W8A8 y un coste de VRAM de aproximadamente 5.70 GB para el encoder.
- Despliegue con restricciones de VRAM o de velocidad con `w4a4mixed`: reduce el peso a 3.00 GiB y la VRAM a aproximadamente 4.13 GB, con la codificación más rápida (49.8 s por 1,000 prompts) manteniendo 18.3 dB de PSNR frente a `w8a8mixed`.
- Procesamiento por lotes de prompts de anime y Danbooru: la calibración del puente se realizó con 1,000 prompts (71,912 tokens) de esas categorías, lo que lo hace adecuado para lotes de etiquetas y descripciones en pipelines de generación masiva.
- Integración en pipelines de Qwen3-4B no relacionados con Anima: el modelo emite embeddings de 2560 dimensiones directamente en flujos como Z-Image o Flux2-Klein, sin activar el puente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos cuantitativos son métricas de fidelidad del puente y de rendimiento de codificación:

| Metrica | w8a8mixed | w4a4mixed | Puente universal |
|---|---|---|---|
| Tamano del archivo | 4.53 GiB | 3.00 GiB | 5.00 MB |
| VRAM del encoder | ~5.70 GB | ~4.13 GB | — |
| Tiempo de carga | 1.16 s | 1.02 s | — |
| Codificacion de 1k prompts | 58.5 s | 49.8 s | — |
| `val_cos` del puente dedicado | 0.98836 | 0.98777 | 0.98640 |
| `val_mse` del puente dedicado | 0.3463 | 0.3624 | 0.3888 |
| PSNR frente a w8a8mixed | referencia | 18.3 dB | — |

La referencia sin pérdida FP16 del puente dedicado se reporta con `val_cos = 0.98837` y `val_mse = 0.3462`.

## Requisitos de hardware

- VRAM estimada para inferencia del encoder: aproximadamente 5.70 GB con `w8a8mixed` y 4.13 GB con `w4a4mixed`.
- GPU recomendadas: NVIDIA Turing (SM 7.5) o posterior, requisito explícito para las variantes mixtas en safetensors. No se especifican modelos concretos como A100, H100 o RTX 4090 en la información proporcionada.
- Compatibilidad con GPU de consumo: sí, siempre que sean Turing o más recientes y con VRAM suficiente para el encoder (alrededor de 6 GB para `w8a8mixed` y 4.2 GB para `w4a4mixed`), además de la VRAM que requiera el modelo de difusión Anima.
- Opciones de despliegue: Forge - Neo mediante extensión y ComfyUI mediante nodos personalizados; el puente universal permite cargar encoders GGUF/FP8/BF16 de terceros en ComfyUI con `CLIPLoader` o `CLIPLoaderGGUF`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Dependencia de software: `comfy-kitchen >= 0.2.43` con soporte CUDA INT8 TensorCore para `TensorWiseINT8Layout` y `AsymW4A8Int8Layout`.
- Latencia y throughput: 58.5 s (w8a8mixed) y 49.8 s (w4a4mixed) para codificar 1,000 prompts; tiempos de carga de 1.16 s y 1.02 s respectivamente. No se detalla el hardware usado en esas mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Anima-Qwen3-4B-TextEncoder (w8a8mixed / w4a4mixed) | 4B | no disponible | Text encoder para Anima, Forge - Neo y ComfyUI | Apache 2.0 | Hugging Face (NekoPatsu) |
| Qwen3-0.6B (encoder original de Anima) | 0.6B | no disponible | Text encoder por defecto de Anima | Apache 2.0 (modelo base Qwen3) | Hugging Face (Qwen) |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | 32K (según el modelo base) | LLM instructivo generalista | Apache 2.0 | Hugging Face (Qwen) |

Frente a Qwen3-0.6B, esta variante multiplica por más de seis el número de parámetros y añade un puente calibrado hacia el espacio de Anima, a cambio de un mayor consumo de VRAM (4-6 GB frente a un encoder de 0.6B). Frente al Qwen3-4B-Instruct-2507 original, la diferencia está en la cuantización mixta TensorCore, el puente `anima_bridge` y las extensiones de integración para Forge - Neo y ComfyUI. No se dispone de datos de benchmarks que permitan comparar calidad de condicionamiento entre estas alternativas.

## Limitaciones y advertencias

- El modelo base es una variante "uncensored" (HauhauCS Aggressive), lo que implica que las salvaguardas habituales del Qwen3-4B-Instruct-2507 original pueden estar reducidas o eliminadas; debe revisarse antes de usarlo en producción con contenidos sensibles.
- Los nodos de ComfyUI se publican como beta comunitaria y están escritos contra las API `comfy.text_encoders.anima` y `comfy.sd.load_clip`; pueden romperse con actualizaciones de ComfyUI.
- Requiere `comfy-kitchen >= 0.2.43` y GPU NVIDIA Turing (SM 7.5) o posterior para las variantes mixtas en safetensors; no hay soporte documentado para ROCm, Metal ni CPU.
- La licencia Apache 2.0 cubre el modelo publicado, pero el uso comercial de la variante "uncensored" debe evaluarse también frente a las condiciones del modelo base y de los pesos FP16 de origen.
- No se documentan idiomas soportados ni evaluación multilingüe; la calibración del puente se realizó con prompts de anime, Danbooru y lenguaje natural, sin detallar la composición lingüística.
- El puente universal tiene métricas ligeramente inferiores (`val_cos = 0.98640`) al puente dedicado (`val_cos = 0.98836`), por lo que los encoders de terceros pueden ofrecer menor fidelidad de condicionamiento.
- El repositorio ocupa 27.6 GB en total; conviene descargar solo el archivo de la variante deseada y no el repositorio completo.
- No hay información sobre sesgos, tasas de alucinación ni límites de contexto específicos de esta variante cuantizada.

## Enlaces

- Hugging Face: https://huggingface.co/NekoPatsu/Anima-Qwen3-4B-TextEncoder
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Extensión Forge - Neo: https://github.com/Haoming02/sd-webui-forge-classic/tree/neo
- Fuente de calibración del puente universal: https://huggingface.co/jiangchengchengNLP/qwen3-4b-fp8-scaled
- Imagen comparativa 3-Way (Q8_0 GGUF vs w8a8mixed vs w4a8mixed): https://cdn-uploads.huggingface.co/production/uploads/6975b4f66f132f397f55fcd6/5rxR2OWb80mhNbf-yo7JM.png
