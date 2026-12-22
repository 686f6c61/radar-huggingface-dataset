# SUSSYEATING/Show-o2-1.5B-ConvRot

## Resumen

Show-o2-1.5B-ConvRot es una versión cuantizada del modelo multimodal any-to-any Show-o2-1.5B, desarrollado originalmente por el laboratorio showlab y redistribuido por el usuario SUSSYEATING en Hugging Face. El modelo base combina un backbone de lenguaje Qwen2.5 de 1.5B parámetros con una cabeza de difusión basada en Wan2.1 para generación de imagen, lo que permite realizar en un único modelo tareas de texto a imagen, comprensión imagen-texto (VQA y captioning) y generación de lenguaje puro.

La contribución de esta ficha es la cuantización mediante la técnica ConvRot en tres niveles (INT8, INT6 e INT4), aplicada de forma estricta a las 276 capas lineales del transformer (196 del backbone Qwen2.5 y 80 de la cabeza de difusión), sin capas mixtas de respaldo. Los checkpoints resultantes reducen el tamaño de 5,66 GB en BF16 a 3,50 GB (INT8), 3,09 GB (INT6) y 2,55 GB (INT4), lo que permite ejecutar el modelo completo en GPUs de consumo con 12 GB de VRAM.

Su relevancia actual radica en que demuestra que un modelo multimodal unificado de 1.5B puede cuantizarse agresivamente manteniendo una fidelidad alta frente al baseline BF16 (SSIM de 0,92 en INT8 y 0,84 en INT4 en generación de imagen), con aceleraciones de hasta 1,42× en inferencia y compatibilidad directa con ComfyUI mediante nodos personalizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal unificada: backbone transformer Qwen2.5 (1.5B) + cabeza de difusión Flow-Matching basada en Wan2.1, con encoder visual SigLIP-so400m-patch14-384 |
| Parametros totales | 1.5B (aproximadamente, segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`), todos con ConvRot; BF16 como baseline |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un unico fichero por tier); requiere `Wan2.1_VAE.pth` sin cuantizar |

## Arquitectura y entrenamiento

El modelo base Show-o2-1.5B es un modelo multimodal any-to-any que unifica generación de texto, comprensión de imagen y síntesis de imagen en una sola arquitectura. El backbone de lenguaje es Qwen2.5-1.5B, sobre el que se añade una cabeza de difusión Flow-Matching derivada de Wan2.1 para la parte de generación de imagen. La entrada visual se procesa con un encoder SigLIP-so400m-patch14-384. La resolución nativa de generación es 432×432 (rejilla latente de 27×27) con `do_shift=False` y `time_shifting_factor=3.0`; las resoluciones 512×512 y 1024×1024 requieren el modelo separado show-o2-1.5B-HQ.

La cuantización ConvRot se aplica de forma homogénea a las 276 capas lineales del transformer: 196 del backbone Qwen2.5 y 80 de la cabeza de difusión. No hay capas de respaldo en precisión mixta. Quedan sin cuantizar los embeddings (con `lm_head` atado), las capas de normalización, los encoders visuales semánticos, las capas de proyección, la cabeza de salida final y el VAE de Wan2.1. La inferencia utiliza kernels CUDA nativos de `comfy-kitchen`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto a imagen a resolución nativa 432×432 con Flow-Matching (50 pasos Euler, CFG 7.5).
- Comprensión multimodal imagen-texto: captioning y respuesta visual a preguntas (VQA) con caché KV.
- Generación de lenguaje puro en inglés y chino.
- Soporte bilingüe inglés/chino en las tres modalidades (T2I, MMU y LM).
- Integración con ComfyUI mediante el paquete de nodos personalizados `ComfyUI-Show-o` (nodos `Showo2T2I` y `Showo2Understanding`).
- Uso directo en Python mediante `showo2_convrot.py` y la función `load_showo2_1_5b_pipeline`.
- Tres niveles de cuantización seleccionables en un único fichero safetensors por tier, sin necesidad de ficheros JSON auxiliares.
- No se menciona soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Generación de imágenes en local con GPU de consumo: con el checkpoint INT8 (3,50 GB) o INT4 (2,55 GB) el modelo cabe en una RTX 5070 de 12 GB con pico de VRAM de 5,58 GB y 4,58 GB respectivamente, permitiendo generar imágenes de 432×432 en 7,5-7,8 segundos por imagen a 50 pasos.
- Flujos de trabajo en ComfyUI: los nodos `Showo2T2I` y `Showo2Understanding` permiten integrar generación de imagen y VQA bilingüe en pipelines visuales existentes sin escribir código Python.
- Descripción automática de imágenes (captioning) en inglés y chino: el modelo responde preguntas sobre el contenido visual con caché KV, adecuado para etiquetado de datasets o accesibilidad.
- Asistentes conversacionales multimodales ligeros: al combinar generación de texto y comprensión de imagen en un único modelo de 1.5B, es viable desplegarlo en entornos con recursos limitados para tareas de pregunta-respuesta sobre imágenes.
- Prototipado de investigación en modelos any-to-any: las tres variantes cuantizadas permiten comparar el impacto de la precisión (INT8/INT6/INT4) frente al baseline BF16 con métricas objetivas (SSIM, PSNR, LPIPS, KL de MMU y LM).
- Evaluación de técnicas de cuantización: el repositorio incluye un informe JSON con métricas comparativas entre tiers, útil como referencia para estudiar el compromiso entre tamaño, velocidad y fidelidad en modelos multimodales.
- Generación de texto en inglés y chino en aplicaciones donde no se necesita la parte visual: el modelo puede usarse como LM puro mediante `generate_text`.

## Benchmarks y rendimiento

Evaluación realizada en NVIDIA RTX 5070 de 12 GB, con T2I a 432×432 (50 pasos Euler, CFG 7.5) y MMU/LM en inglés y chino, comparando cada tier frente al baseline BF16:

| Tier | Peak VRAM | Tiempo T2I 50 pasos | T2I Cos | T2I SSIM | T2I PSNR | T2I LPIPS | MMU (EN+ZH) KL / Top-1 | LM (EN+ZH) KL / Top-1 |
|---|---|---|---|---|---|---|---|---|
| BF16 Baseline | 7,66 GB | 10,73 s/img | ref | ref | ref | ref | ref | ref |
| INT8 ConvRot | 5,58 GB | 7,53 s/img (1,42×) | 0,9921 | 0,9224 | 28,81 dB | 0,0338 | 0,00132 / 97,86% | 0,00148 / 97,83% |
| INT6 ConvRot | 5,13 GB | 7,83 s/img (1,37×) | 0,9919 | 0,9177 | 27,22 dB | 0,0354 | 0,00229 / 97,97% | 0,00331 / 97,29% |
| INT4 ConvRot | 4,58 GB | 7,79 s/img (1,38×) | 0,9795 | 0,8418 | 21,68 dB | 0,0908 | 0,01338 / 94,46% | 0,02493 / 95,62% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pico medido en RTX 5070 de 12 GB): 5,58 GB para INT8, 5,13 GB para INT6, 4,58 GB para INT4 y 7,66 GB para BF16.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y al menos 8 GB de VRAM para INT8/INT6/INT4; el baseline BF16 requiere más de 8 GB.
- Cabe en GPU de consumo: sí, en RTX 5070 de 12 GB (medido) y previsiblemente en GPUs con 8 GB o más para los tiers cuantizados.
- Opciones de despliegue: ComfyUI mediante el paquete `ComfyUI-Show-o`, o Python directo con `showo2_convrot.py` y kernels CUDA de `comfy-kitchen`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 7,53 s/img (INT8), 7,83 s/img (INT6) y 7,79 s/img (INT4) para T2I a 432×432 con 50 pasos, frente a 10,73 s/img del baseline BF16.
- Dependencias: `comfy-kitchen`, `transformers`, `safetensors`, `timm`, `einops`, `huggingface_hub`, `pillow`, `numpy`; el VAE (`Wan2.1_VAE.pth`), el tokenizer/config de Qwen2.5-1.5B-Instruct y el config de SigLIP-so400m-patch14-384 se descargan automáticamente en la primera ejecución.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resolucion T2I nativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Show-o2-1.5B-ConvRot (INT8/INT6/INT4) | 1.5B | no disponible | 432×432 | Apache 2.0 | Hugging Face (SUSSYEATING) |
| showlab/show-o2-1.5B (BF16) | 1.5B | no disponible | 432×432 | Apache 2.0 | Hugging Face (showlab) |
| show-o2-1.5B-HQ | no disponible | no disponible | 512×512 y 1024×1024 | no disponible | Hugging Face (showlab) |

La diferencia principal entre el modelo cuantizado y el baseline BF16 es el tamaño (3,50/3,09/2,55 GB frente a 5,66 GB) y la velocidad de inferencia (hasta 1,42× más rápido en INT8), con una pérdida de fidelidad moderada en INT8/INT6 y más apreciable en INT4 (SSIM de 0,84 frente a 0,92 en INT8). No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La resolución nativa de generación es 432×432; para 512×512 o 1024×1024 hay que usar el modelo separado show-o2-1.5B-HQ.
- La cuantización INT4 introduce una degradación notable en la calidad de imagen (SSIM 0,8418, PSNR 21,68 dB, LPIPS 0,0908) y en la comprensión multimodal (Top-1 de 94,46% frente a 97,86% en INT8); no es recomendable para producción cuando la fidelidad visual sea crítica.
- Solo se soportan inglés y chino; no hay soporte declarado para otros idiomas.
- El modelo requiere una GPU NVIDIA con CUDA y los kernels de `comfy-kitchen`; no se menciona soporte para CPU ni para backends alternativos.
- Riesgo de alucinación no evaluado en la información disponible; al ser un modelo de 1.5B, la capacidad de razonamiento y generación de texto es limitada en comparación con modelos de mayor tamaño.
- Sesgos conocidos: no se documentan en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los componentes auxiliares (Qwen2.5-1.5B-Instruct, Wan2.1, SigLIP) tienen sus propias licencias que deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una redistribución reciente sin validación comunitaria extensa.
- La fecha de creación del repositorio (2026-12-22) es posterior a la fecha actual conocida; conviene verificar la autenticidad y procedencia de los checkpoints antes de usarlos en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SUSSYEATING/Show-o2-1.5B-ConvRot
- Modelo base: https://huggingface.co/showlab/show-o2-1.5B
- VAE de Wan2.1: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
- Tokenizer/config de Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Config de SigLIP-so400m-patch14-384: https://huggingface.co/google/siglip-so400m-patch14-384
- Informe de evaluación (en el repositorio): `metrics/showo2_1_5b_eval_report.json`
- Nodos de ComfyUI (en el repositorio): `ComfyUI-Show-o/`
- Script de inferencia Python (en el repositorio): `showo2_convrot.py`
