# Xylolabs/clef-2-MLX-4bit

## Resumen

clef-2-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo Cloudflare/clef-2, publicada por Xylolabs. Se trata de una variante multimodal de tipo image-text-to-text construida sobre una arquitectura MoE (tags `qwen4_moe`) con un cabezal de decisión específico (`joint_head`), pensada para ejecutar el modelo base en hardware con mucha menos memoria que los 113,87 GB en BF16 del original, que quedan reducidos a 35,82 GB.

La cuantización es mixta: los expertos enrutados del MoE usan 4 bits con `group_size=64` (y 5 bits en `down_proj` en 33 de las 40 capas), los shards PLE de n-gramas usan 4 bits, y `lm_head`, embeddings, atención y expertos compartidos usan 8 bits. El cabezal de decisión (`joint_head.safetensors`), el vision tower, los routers y las normas se mantienen en BF16 exacto del modelo original.

Es relevante ahora porque permite ejecutar un modelo MoE multimodal grande en Apple Silicon (vía MLX) y también en CUDA con la build de MLX, manteniendo una fidelidad alta respecto al BF16 original: 90,18 % de Top-1 en el backbone y 114/114 en el cabezal de decisión según la evaluación publicada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `qwen4_moe`), multimodal image-text-to-text con vision tower y cabezal de decisión |
| Parametros totales | no disponible (el autor advierte que el recuento de parámetros está sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (expertos enrutados, `group_size=64`), 5 bits (`down_proj` en 33 de 40 capas), 8 bits (`lm_head`, embeddings, atención, expertos compartidos), BF16 exacto (cabezal de decisión, vision tower, routers, normas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con atribución en NOTICE) |
| Formato de pesos | safetensors (formato affine de MLX; `joint_head.safetensors`, `model-mtp.safetensors`) |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-2 es un MoE multimodal orientado a toma de decisiones, con un vision tower y un cabezal conjunto (`joint_head`) que produce decisiones estructuradas, además de un cabezal de lenguaje estándar. La cuantización de Xylolabs aplica un esquema mixto por tipo de tensor: los expertos enrutados se cuantizan a 4 bits affine con `group_size=64`, con `down_proj` a 5 bits en 33 de las 40 capas; los shards PLE de n-gramas a 4 bits; y las partes sensibles (embeddings, `lm_head`, atención, expertos compartidos) a 8 bits. El cabezal de decisión, el vision tower, los routers y las normas se conservan en BF16 exacto para no degradar la salida estructurada.

No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el modelo base. La model card menciona además un drafter MTP en 8 bits (`model-mtp.safetensors`, 913 MB, 76 tensores `mtp.*`) añadido el 2026-12-20, que habilita decodificación especulativa. Requiere `--trust-remote-code` para cargar `processing_qwen4.py` y `tokenization_qwen4.py` de Cloudflare.

## Capacidades

- Generación de texto y razonamiento en un modelo MoE de gran tamaño.
- Procesamiento multimodal image-text-to-text: entrada de imágenes junto con texto.
- Cabezal de decisión estructurado (`joint_head`) para tareas de clasificación/selección con salida tipada.
- Decodificación especulativa mediante el drafter MTP en 8 bits incluido en el repositorio.
- Ejecución en Apple Silicon vía MLX (`mlx-vlm`) y en CUDA mediante la build de MLX (verificado en una NVIDIA H200 con el archivo de 3 bits).
- Soporte de `--trust-remote-code` para los procesadores y tokenizadores propios de Qwen4.
- Capacidades multilingües: no disponible (los idiomas no están declarados).

## Casos de uso

- Inferencia local en Apple Silicon: ejecutar un MoE multimodal de gran tamaño en un Mac con memoria unificada, usando MLX y `mlx-vlm`, gracias a la reducción de 113,87 GB a 35,82 GB.
- Toma de decisiones estructurada: usar el cabezal `joint_head` para clasificar o seleccionar opciones con salida tipada, aprovechando que se mantiene en BF16 exacto y logra 114/114 en la evaluación del autor.
- Asistentes multimodales: procesar imágenes junto con texto (image-text-to-text) para responder preguntas sobre contenido visual.
- Investigación sobre cuantización: comparar fidelidad (Mean KL, Top-1) frente al BF16 original usando `BENCHMARKS.md` y `accuracy-by-size.csv`.
- Despliegue en GPU de gama alta: servir el modelo en una H200 o similar con la build CUDA de MLX, con menor huella de memoria que el BF16.
- Evaluación de decodificación especulativa: integrar el drafter MTP en 8 bits para reducir latencia en generación autoregresiva.
- Prototipado de agentes con razonamiento multi-paso: el modelo base está orientado a decisiones y puede encadenarse en pipelines de agentes, aunque no se declara soporte explícito de tool calling.

## Benchmarks y rendimiento

Evaluación publicada por el autor, medida en una NVIDIA H200 SXM frente al modelo BF16 original (`Cloudflare/clef-2` @ `0fe0dd34811c`):

| Metrica | MLX 4-bit (mixto 4/5/8 bits) |
|---|---:|
| Tamano | 35,82 GB |
| Backbone Mean KL | 0,0837 |
| Backbone Top-1 | 90,18 % |
| Joint-Head Top-1 (114 preguntas) | 114/114 (100,00 %) |
| Decision Mean KL | 0,000486 |
| Mean Prob Gap | 0,00222 |
| Multimodal Top-1 (5 preguntas) | 5/5 (100,00 %) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 35,8 GB en disco; la inferencia requiere al menos ese orden de magnitud de memoria (memoria unificada en Apple Silicon o VRAM en GPU).
- GPU recomendadas: NVIDIA H200 (verificado con el archivo de 3 bits en la build CUDA de MLX 0.33.0); GPUs con 40-80 GB de VRAM son el objetivo natural.
- ¿Cabe en consumer GPU? No en GPUs de 24 GB en esta cuantización; con el archivo de 3 bits podría acercarse, pero no hay datos de tamaño exacto disponibles.
- Opciones de despliegue: `mlx-vlm` (recomendado por el autor), MLX con build CUDA; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Dependencias: `mlx-vlm==0.8.6`, `tiktoken`, `xgrammar`, `torch`, `torchvision`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clef-2-MLX-4bit | no disponible (MoE) | no disponible | Backbone Top-1 90,18 %, Joint-Head 100 % | Apache 2.0 | Hugging Face (MLX, 4 bits) |
| Cloudflare/clef-2 (BF16) | no disponible (MoE) | no disponible | Referencia BF16 | Apache 2.0 | Hugging Face |
| Otros MoE multimodales comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros no está verificado por el autor; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- La cuantización introduce una divergencia medible frente al BF16 (Backbone Mean KL 0,0837, Top-1 90,18 %); no es idéntica al original.
- Requiere `--trust-remote-code`, lo que ejecuta código Python del repositorio (`processing_qwen4.py`, `tokenization_qwen4.py`): riesgo de seguridad en entornos no confiables.
- No se declaran idiomas soportados ni longitud de contexto; no se puede garantizar cobertura multilingüe.
- El comando de quickstart usa solo el modelo de lenguaje y no el cabezal de decisión; para tareas de decisión hay que cargar `joint_head.safetensors` y `joint_schema_model.py` explícitamente.
- Licencia Apache 2.0 con obligación de atribución en NOTICE; el uso comercial está permitido pero debe respetarse la atribución.
- No hay datos publicados de latencia, throughput ni benchmarks estándar (MMLU, HumanEval, GSM8K).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-2-MLX-4bit
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Guía Model Zoo: https://modelzoo.xylolabs.com/m/clef-2-mlx-4bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: BENCHMARKS.md y accuracy-by-size.csv en el repositorio de Hugging Face
- Licencia: LICENSE y NOTICE en el repositorio de Hugging Face
