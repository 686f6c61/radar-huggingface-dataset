# Xylolabs/clef-2-MLX-3bit

## Resumen

`Xylolabs/clef-2-MLX-3bit` es una cuantizacion de 3 bits en formato MLX (`mlx-vlm`, esquema affine) del modelo `Cloudflare/clef-2`, un modelo de decision multimodal de tipo MoE con enrutado, etiquetado en el repositorio como `qwen4_moe` y `image-text-to-text`. El trabajo lo publica Xylolabs y reduce los 113,87 GB en BF16 del modelo original a 31,49 GB, manteniendo en BF16 exacto el cabezal de decision (`joint_head.safetensors`), el codificador de vision, los routers y las capas de normalizacion.

Su relevancia practica es que permite ejecutar en una sola GPU un modelo originalmente pensado para infraestructura de gran escala: la cuantizacion mixta usa 3 bits para los expertos MoE enrutados, 4 bits en el `down_proj` de 24 de las 40 capas externas y en los fragmentos de n-gramas PLE, y 8 bits en `lm_head`, embeddings, atencion y expertos compartidos. El autor reporta que la fidelidad frente al modelo BF16 original es alta en el cabezal de decision (KL media de 0,000708 y 114/114 aciertos Top-1) y moderada en el backbone (KL media de 0,1724).

El modelo se distribuye bajo licencia Apache 2.0, con instrucciones de arranque mediante `mlx-vlm`, y el autor indica que la ejecucion se ha probado sobre una NVIDIA H200 con el build CUDA de MLX 0.33.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con enrutado de expertos (etiqueta `qwen4_moe`) y codificador de vision; cabezal de decision conjunto (`joint_head`) |
| Parametros totales | No disponible (el autor advierte de que el recuento de parametros no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta: 3 bits affine (`group_size=64`) en expertos MoE enrutados; 4 bits en `down_proj` de 24 de 40 capas externas y en fragmentos PLE n-gramas; 8 bits en `lm_head`, embeddings, atencion y expertos compartidos; BF16 exacto en cabezal de decision, `vision_tower`, routers y normas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con atribucion en `NOTICE`) |
| Formato de pesos | MLX safetensors (`model-mtp.safetensors`, `joint_head.safetensors`), libreria `mlx`, requiere `--trust-remote-code` |

## Arquitectura y entrenamiento

El modelo base es `Cloudflare/clef-2`, etiquetado en el repositorio como `decision-model` y `qwen4_moe`. La arquitectura combina un backbone de mezcla de expertos con enrutado (con capas externas e internas, expertos compartidos y routers) y un codificador de vision, mas un cabezal de decision conjunto (`joint_head.safetensors` acompanado de `joint_schema_model.py`) que puntua decisiones. Se anaden fragmentos PLE de n-gramas y un cabezal de lenguaje (`lm_head`).

Esta publicacion es exclusivamente una cuantizacion: no se ha reentrenado el modelo. La receta de Xylolabs aplica 3 bits affine con `group_size=64` a los expertos MoE enrutados, sube a 4 bits el `down_proj` de 24 de las 40 capas externas y los fragmentos PLE n-gramas, y mantiene en 8 bits `lm_head`, embeddings, atencion y expertos compartidos. El cabezal de decision, el `vision_tower`, los routers y las normas permanecen en el BF16 exacto del modelo upstream (`0fe0dd34811c`). Ademas, el 2026-12-20 se incorporo un drafter MTP (`model-mtp.safetensors`, 913 MB, 76 tensores `mtp.*`) en 8 bits como opcion de decodificacion especulativa.

No se dispone de informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento sobre entradas de texto e imagen (`pipeline_tag: image-text-to-text`).
- Procesamiento de imagenes mediante el codificador de vision mantenido en BF16 exacto.
- Tarea especifica de decision: cabezal conjunto (`joint_head`) con esquema declarado en `joint_schema_model.py`, evaluado con 114 preguntas de decision.
- Capacidad de decodificacion especulativa mediante el drafter MTP en 8 bits (913 MB, 76 tensores `mtp.*`).
- Ejecucion en `mlx-vlm` con tokenizador y procesador propios de Qwen4 (`processing_qwen4.py`, `tokenization_qwen4.py`).
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Enrutado y clasificacion de decisiones con el cabezal conjunto: el modelo puede usarse para puntuar decisiones estructuradas con el esquema de `joint_schema_model.py`, aprovechando que el cabezal se conserva en BF16 exacto y que la cuantizacion mantiene un KL media de 0,000708 frente al original.
- Clasificacion de imagenes con justificacion textual: el `vision_tower` en BF16 permite tareas de image-text-to-text, con 5/5 de acierto Top-1 reportados en el conjunto multimodal de 5 preguntas de la evaluacion del autor.
- Inferencia local en una unica GPU de datacenter: con 31,49 GB de pesos, el modelo cabe en una H200 (la ejecucion de referencia se hizo en una H200 SXM) y evita depender del modelo BF16 de 113,87 GB.
- Prototipado rapido de aplicaciones multimodales en macOS y Apple Silicon mediante MLX, instalando `mlx-vlm==0.8.6`, `tiktoken`, `xgrammar`, `torch` y `torchvision`.
- Aplicaciones sensibles a la latencia de generacion: el drafter MTP en 8 bits incorporado el 2026-12-20 permite decodificacion especulativa para reducir el coste por token.
- Validacion de fidelidad de cuantizacion en pipelines propios: el repositorio publica `BENCHMARKS.md` y `accuracy-by-size.csv`, utiles como referencia para decidir si 3 bits es aceptable frente a las variantes de mayor precision.
- Despliegue de un modelo de decision como componente de un sistema mayor, expuesto a traves de la API de `mlx-vlm` con expectativas de resolucion de restricciones gramaticales mediante `xgrammar`.

## Benchmarks y rendimiento

Evaluacion medida en una NVIDIA H200 SXM frente al modelo BF16 original `Cloudflare/clef-2` en el commit `0fe0dd34811c`:

| Metrica | Valor |
|---|---|
| Precision | MLX 3 bits (mixta 3/4/8 bits) |
| Tamano | 31,49 GB |
| Backbone Mean KL | 0,1724 |
| Backbone Top-1 | 86,06 % |
| Joint-Head Top-1 (114 preguntas) | 114/114 (100,00 %) |
| Decision Mean KL | 0,000708 |
| Mean Prob Gap | 0,00244 |
| Multimodal Top-1 (5 preguntas) | 5/5 (100,00 %) |

No se han publicado en la informacion disponible resultados de benchmarks tipo MMLU, HumanEval o GSM8K, ni comparaciones con otros modelos distintos del BF16 original.

## Requisitos de hardware

- Tamano del repositorio: 31,5 GB; pesos almacenados de 31,49 GB mas un drafter MTP de 913 MB.
- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 31,5 GB y requiere memoria adicional para las activaciones del codificador de vision y del contexto.
- La ejecucion de referencia documentada se realizo en una NVIDIA H200 SXM con el build CUDA de MLX 0.33.0.
- Encaje en GPU de consumo: no disponible; los 31,49 GB de pesos exceden la VRAM de las GPU de consumo habituales, por lo que en ese caso haria falta descarga a memoria del sistema o no es viable.
- Opciones de despliegue: `mlx-vlm` (comando `python -m mlx_vlm.generate --trust-remote-code`), con `mlx-vlm==0.8.6` y dependencias `tiktoken`, `xgrammar`, `torch` y `torchvision`. No se mencionan vLLM, llama.cpp ni TGI.
- Latencia y throughput: no disponibles; el autor solo menciona la disponibilidad del drafter MTP para decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/clef-2-MLX-3bit` | 31,49 GB (repo 31,5 GB) | No disponible | Backbone Top-1 86,06 %; Joint-Head Top-1 100 % | Apache 2.0 | Hugging Face, libreria `mlx` |
| `Cloudflare/clef-2` (BF16) | 113,87 GB | No disponible | Referencia BF16 original; el cuantizado se compara contra el | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion degrada el backbone: el KL medio de 0,1724 y el 86,06 % de Top-1 indican que no es equivalente al BF16 original en tareas generales, aunque el cabezal de decision sobrevive practicamente intacto.
- Requiere `--trust-remote-code`: el comando de arranque ejecuta `processing_qwen4.py` y `tokenization_qwen4.py` de Cloudflare, lo que implica ejecutar codigo remoto no auditado.
- El comando rapida descrito usa solo el modelo de lenguaje, no el cabezal de decision; quien necesite la tarea de decision debe integrar `joint_head.safetensors` y `joint_schema_model.py` por separado.
- Los idiomas soportados no estan declarados en el repositorio.
- La longitud de contexto y el numero de parametros no estan disponibles, y el autor advierte de que el recuento de parametros no esta verificado, por lo que no deben inferirse tamano ni VRAM de el.
- Sesgos conocidos y riesgo de alucinacion: no disponible en la informacion proporcionada, si bien cualquier cuantizacion a 3 bits incrementa el riesgo de errores en generacion abierta.
- La licencia Apache 2.0 permite uso comercial, pero mantiene obligaciones de atribucion reflejadas en `NOTICE`.
- La evaluacion del autor se limita a un H200 SXM con MLX CUDA 0.33.0; no hay datos de rendimiento en otras plataformas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/clef-2-MLX-3bit
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/clef-2-mlx-3bit/
- Implementacion `mlx-vlm` usada: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Grafico de divergencia KL: https://huggingface.co/Xylolabs/clef-2-MLX-3bit/resolve/main/accuracy-mean-kl-dark.png
- Grafico de acuerdo Top-1: https://huggingface.co/Xylolabs/clef-2-MLX-3bit/resolve/main/accuracy-top1-dark.png
