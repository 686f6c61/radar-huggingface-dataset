# Xylolabs/clef-2-MLX-8bit

## Resumen

clef-2-MLX-8bit es una cuantizacion en 8 bits publicada por Xylolabs del modelo multimodal Cloudflare/clef-2, orientada a su ejecucion con la libreria MLX de Apple (entorno `mlx-vlm`). Se trata de una version de pesos reducida que pasa de 113,87 GB en BF16 a 62,123 GB en 8 bits, manteniendo el codificador visual en BF16, con el objetivo de hacer viable la inferencia local en hardware Apple Silicon sin renunciar demasiado a la fidelidad respecto al modelo original.

El modelo base pertenece a la familia qwen4 (etiquetado como `qwen4_moe` en los tags del repositorio) y se describe como un "decision-model" con pipeline `image-text-to-text`, es decir, acepta texto e imagenes como entrada y puede producir tanto texto generativo como decisiones estructuradas mediante una cabeza conjunta (`joint_head.safetensors`). Es relevante ahora porque permite ejecutar un modelo multimodal de gran tamano cuantizado en 8 bits en Mac, con metricas publicadas de fidelidad frente al BF16 y soporte de un drafter MTP (`model-mtp.safetensors`, 913 MB) anadido el 20 de diciembre de 2026.

La ficha se centra en lo que el autor documenta: el proceso de cuantizacion, los requisitos de `mlx-vlm`, las metricas de divergencia KL y acuerdo top-1, y las limitaciones derivadas de la cuantizacion y del uso de codigo remoto (`--trust-remote-code`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4 MoE (tag `qwen4_moe`), multimodal image-text-to-text con codificador visual BF16 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); codificador visual en BF16 |
| Idiomas soportados | no disponible (la model card menciona "multilingual chat" en la evaluacion) |
| Licencia | Apache 2.0 con atribucion (NOTICE) |
| Formato de pesos | safetensors (MLX), incluye `model-mtp.safetensors` de 913 MB y `joint_head.safetensors` en BF16 |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-2 se etiqueta en el repositorio como `qwen4_moe`, lo que indica una arquitectura de mezcla de expertos de la familia qwen4, con pipeline multimodal `image-text-to-text`. Xylolabs publica pesos cuantizados en 8 bits para MLX (`model.safetensors` en formato MLX safetensors) y mantiene el codificador visual en BF16 para preservar la calidad de las representaciones de imagen. Adicionalmente se incluye una cabeza conjunta `joint_head.safetensors` en BF16 destinada a la generacion de decisiones, y un drafter MTP (`model-mtp.safetensors`, 913 MB, 76 tensores `mtp.*`) anadido el 20 de diciembre de 2026, que permite decodificacion especulativa con `mlx-vlm`.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. Tampoco se especifica la dimension de atencion ni la ventana de contexto. Los datos de cuantizacion indican una reduccion de tamano de 113,87 GB (BF16) a 62,123 GB (8 bits), es decir, aproximadamente un 45,5 % menos de almacenamiento. Las metricas de calidad publicadas comparan la version cuantizada frente al BF16 original: divergencia KL media de tokens de 0,0385, acuerdo top-1 de tokens del 93,1 %, KL de decision de 0,0006, brecha media de probabilidad entre opciones de 0,00207, y acuerdo top-1 del 100,0 % tanto en 114 decisiones de texto como en 5 decisiones de imagen. Estas metricas se evaluan sobre WikiText-2, chat multilingue y texto y codigo reservados (held-out).

## Capacidades

- Generacion de texto multimodal: entrada de texto e imagen, salida de texto (pipeline `image-text-to-text`).
- Decisiones estructuradas: mediante `joint_schema_model.py` y la cabeza `joint_head.safetensors` en BF16, el modelo puede emitir decisiones con opciones y probabilidades.
- Decodificacion especulativa con drafter MTP incluido (`model-mtp.safetensors`).
- Evaluado en chat multilingue, aunque la lista de idiomas no esta publicada.
- Inferencia optimizada para Apple Silicon mediante MLX (`mlx-vlm`).
- Integracion con codigo remoto del autor base (`processing_qwen4.py` y `tokenization_qwen4.py`).
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta generacion de codigo, matematicas ni razonamiento extendido de forma explicita, aunque la evaluacion incluye codigo reservado.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: desplegar un modelo multimodal de gran tamano cuantizado a 8 bits (62,123 GB) usando `mlx-vlm==0.8.6`, sin depender de GPUs NVIDIA ni de servicios en la nube.
- Clasificacion y toma de decisiones sobre imagenes: utilizar `joint_schema_model.py` y `joint_head.safetensors` para obtener decisiones con opciones y probabilidades en tareas de texto e imagen, con un acuerdo top-1 documentado del 100 % frente al BF16 en las 114 decisiones de texto y 5 de imagen evaluadas.
- Chat multimodal de proposito general: conversaciones con entrada de imagen y texto usando el pipeline `image-text-to-text` para tareas como descripcion de imagenes o asistencia visual, siempre que el hardware pueda alojar los 62,123 GB de pesos.
- Evaluacion de cuantizaciones: usar el modelo como referencia cuantizada 8-bit para comparar fidelidad (KL de 0,0385 y top-1 de 93,1 %) frente al BF16 original en texto y codigo reservados.
- Prototipado de decodificacion especulativa: emplear el drafter MTP incluido para acelerar la generacion en `mlx-vlm` en entornos de desarrollo locales.
- Investigacion de modelos MoE multimodales: analizar el comportamiento de un MoE qwen4 cuantizado en 8 bits y su degradacion controlada frente al modelo de origen en tareas de decision y generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no aparecen MMLU, HumanEval, GSM8K ni similares). La unica evaluacion publicada son metricas de fidelidad de la cuantizacion frente al BF16 original:

| Metrica (MLX 8-bit) | Valor |
|---|---:|
| Tamano de descarga | 62,123 GB (frente a 113,87 GB en BF16) |
| KL media de tokens | 0,0385 |
| Acuerdo top-1 de tokens | 93,1 % |
| KL de decision | 0,0006 |
| Brecha media de probabilidad entre opciones | 0,00207 |
| Acuerdo top-1 en decisiones de texto (114) | 100,0 % |
| Acuerdo top-1 en decisiones de imagen (5) | 100,0 % |

## Requisitos de hardware

- Almacenamiento: la descarga ocupa 62,123 GB; el repo tiene 62,1 GB, por lo que se necesita espacio en disco para pesos, drafter MTP (913 MB) y cabeza conjunta BF16.
- Memoria unificada: no se publica VRAM/RAM minima; para alojar los pesos en 8 bits seran necesarios al menos ~62 GB de memoria disponible, y mas con cache de contexto y activaciones.
- Hardware objetivo: entorno MLX, es decir, Apple Silicon (Mac con memoria unificada suficiente). No se documentan requisitos para GPU NVIDIA.
- No cabe en GPUs consumer estandar; el autor solo proporciona pesos MLX.
- Despliegue: `mlx-vlm==0.8.6` con `tiktoken`, `xgrammar`, `torch` y `torchvision`; comando de ejemplo `python -m mlx_vlm.generate --trust-remote-code --model Xylolabs/clef-2-MLX-8bit --prompt "..."`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado en la informacion disponible datos de modelos comparables (mismo tamano, arquitectura MoE qwen4 o misma tarea multimodal). El unico punto de comparacion documentado es el BF16 de Cloudflare/clef-2:

| Modelo | Formato | Tamano | Acuerdo top-1 tokens | Licencia |
|---|---|---:|---:|---|
| Xylolabs/clef-2-MLX-8bit | MLX safetensors 8-bit | 62,123 GB | 93,1 % | Apache 2.0 |
| Cloudflare/clef-2 (BF16) | BF16 | 113,87 GB | referencia | Apache 2.0 |

## Limitaciones y advertencias

- La cuantizacion a 8 bits introduce divergencia respecto al BF16: KL media de tokens de 0,0385 y acuerdo top-1 de 93,1 %, lo que implica pequeñas diferencias en la generacion.
- `--trust-remote-code` ejecuta codigo remoto del autor base (`processing_qwen4.py`, `tokenization_qwen4.py`); es un riesgo de seguridad que debe evaluarse en produccion.
- El ejemplo de generacion de texto solo cubre texto; para decisiones hay que usar `joint_schema_model.py` con el `joint_head.safetensors` en BF16, lo que requiere pasos adicionales y espacio extra.
- No se documentan sesgos conocidos ni riesgo de alucinacion; al ser un modelo generativo es probable que persistan alucinaciones, aunque no hay datos al respecto.
- No se publica la lista de idiomas ni la longitud de contexto, lo que dificulta planificar casos de uso multilingues o con documentos largos.
- La ventana de decision evaluada es reducida (114 decisiones de texto y 5 de imagen), por lo que las metricas del 100 % de acuerdo top-1 no garantizan comportamiento general.
- Licencia Apache 2.0 con atribucion: es necesario incluir el fichero NOTICE y la atribucion correspondiente en redistribuciones.
- Solo disponible para MLX; no hay pesos GGUF ni safetensors estandar para vLLM, TGI o llama.cpp en este repositorio.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Xylolabs/clef-2-MLX-8bit
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/clef-2-mlx-8bit/
- Repositorio mlx-vlm (fork): https://github.com/Neywa-Labs/mlx-vlm
- Repositorio Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia local: https://huggingface.co/Xylolabs/clef-2-MLX-8bit/blob/main/LICENSE
- NOTICE local: https://huggingface.co/Xylolabs/clef-2-MLX-8bit/blob/main/NOTICE
- BENCHMARKS.md: https://huggingface.co/Xylolabs/clef-2-MLX-8bit/blob/main/BENCHMARKS.md
