# scronkfinkle/Qwen4-35B-A3B-sparrow-NVFP4

## Resumen

Qwen4-35B-A3B-sparrow-NVFP4 es un checkpoint cuantizado en NVFP4 del modelo sparrow, una edicion abliterada (sin rechazos) de Qwen/Qwen4-35B-A3B realizada por el usuario scronkfinkle mediante la herramienta Heretic. El modelo base es un transformer MoE multimodal de Qwen, con 39.858.509.680 parametros totales y aproximadamente 3B activos por token (segun la nomenclatura A3B), orientado a tareas image-text-to-text. La cuantizacion se ha realizado con NVIDIA Model Optimizer 0.49.0 especificamente para GPUs Blackwell, siguiendo el layout publicado por RadixArk al no existir receta oficial de NVIDIA para Qwen4.

El interes de esta ficha radica en que documenta un caso practico de cuantizacion NVFP4 W4A4 sobre un MoE de gran tamano con expertos enrutados, manteniendo el resto de componentes en BF16. El autor reporta una calidad (KLD contra el modelo BF16) practicamente identica a la del checkpoint NVFP4 de RadixArk, lo que lo convierte en una alternativa viable para despliegue en hardware Blackwell con requisitos de VRAM reducidos respecto al BF16.

Se distribuye bajo licencia Apache 2.0, igual que el modelo base, aunque al tratarse de un derivado abliterado el autor advierte explicitamente de que respondera a peticiones que el original rechaza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con capas MTP y torre de vision |
| Parametros totales | 39.858.509.680 |
| Parametros activos | aproximadamente 3B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A4 en expertos enrutados; BF16 en atencion, indexer QSA, GDN, expertos compartidos, hyper-connections, routers, embeddings y cabeza de salida; BF16 en tabla n-gram PLE y capa MTP; BF16 en torre de vision |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), con export ModelOpt (`quant_method: modelopt`, `quant_algo: NVFP4`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidad multimodal image-text-to-text, que incluye una torre de vision, una capa de prediccion multi-token (MTP) y un indexer QSA, ademas de mecanismos GDN y hyper-connections. La variante sparrow aplica abliteration con Heretic sobre los pesos del modelo base para eliminar los rechazos, y posteriormente se cuantiza a NVFP4.

La receta de cuantizacion usa NVIDIA Model Optimizer 0.49.0 (`hf_ptq.py`) con transformers 5.27.0. Al no existir receta oficial para Qwen4, se adopta la de los MoE Qwen3.x: NVFP4 en pesos (escalas estaticas) y en entradas, aplicado exclusivamente a los expertos enrutados (gate, up, down) de las 40 capas, dejando fuera la capa MTP. La calibracion emplea busqueda de escalas por Hessiano local con barrido de escalas FP8, capa por capa (cada capa calibrada sobre las salidas cuantizadas de la anterior), con 512 muestras de 2.048 tokens del mix Nemotron post-training v3 de NVIDIA, batch size 1. El proceso completo tardo 1 h 17 min en dos RTX PRO 6000 Blackwell. La tabla n-gram PLE (capa 1, 128 shards) se mantiene en BF16, a diferencia de RadixArk que la usa en FP8, lo que anade unos 20 GB al checkpoint (62,7 GiB en total).

## Capacidades

- Generacion de texto y razonamiento multimodal image-text-to-text, al conservar la torre de vision en BF16.
- Modo thinking con parametros de muestreo recomendados por Qwen: temperature=1.0, top_p=0.95, top_k=20.
- Razonamiento multi-step y soporte de agentes heredado del modelo base (no verificado en esta cuantizacion).
- Tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Ausencia de rechazos por abliteration: el modelo respondera a peticiones que el original declina.

## Casos de uso

- Despliegue en GPUs Blackwell con VRAM limitada: el formato NVFP4 reduce el peso de los expertos enrutados a 4 bits, permitiendo servir un MoE de casi 40B parametros en hardware que no admitiria el BF16 completo.
- Investigacion sobre cuantizacion de MoE: sirve como referencia reproducible de una receta ModelOpt aplicada a expertos enrutados con calibracion por Hessiano local, util para comparar tecnicas de PTQ.
- Evaluacion de abliteration: permite estudiar el impacto de eliminar rechazos sobre la calidad y el comportamiento del modelo en tareas de generacion libre.
- Prototipado multimodal: al mantener la torre de vision en BF16, puede usarse para experimentos de image-text-to-text en entornos con presupuesto de VRAM ajustado.
- Generacion de texto a gran escala con thinking mode: los parametros de muestreo recomendados permiten reproducir el comportamiento del modelo base en tareas de razonamiento.
- Comparacion de layouts de cuantizacion: util para contrastar el layout ModelOpt de este checkpoint con el `MIXED_PRECISION` de RadixArk y medir diferencias de calidad y rendimiento.

## Benchmarks y rendimiento

El autor reporta unicamente metricas de fidelidad de cuantizacion (KLD sobre Wikitext-2, 100 chunks de 512 tokens) medidas a traves de Basalt 0.7.2, comparando el pack Basalt construido desde este checkpoint contra el modelo sparrow BF16:

| Build | Evaluado contra | KLD media | KLD mediana | KLD p99 | Top-1 |
|---|---|---:|---:|---:|---:|
| Este checkpoint, como pack Basalt | sparrow BF16 | 0,0719 | 0,0274 | 0,772 | 88,83% |
| Checkpoint NVFP4 de RadixArk, mismos pasos Basalt | Qwen4-35B-A3B BF16 | 0,0754 | 0,0285 | 0,838 | 88,62% |

Como referencia de escala, el autor indica que los pesos BF16 de este modelo evaluados contra si mismos con distinto batch size dan KLD 0,015 y top-1 95,2%, y que el GGUF Q8_0 obtiene KLD 0,027. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 62,7 GiB en disco; en memoria requiere al menos esa cantidad mas overhead de activaciones y cache KV, por lo que se recomienda un minimo de 80 GB de VRAM.
- GPUs recomendadas: NVIDIA Blackwell, en particular RTX PRO 6000 Blackwell (usadas para la calibracion) y B200; el formato NVFP4 esta disenado para esta generacion.
- Cabe en consumer GPU: no de forma holgada; una RTX 5090 (32 GB) no es suficiente para el modelo completo, y las GPUs consumer no Blackwell no aprovecharian el formato NVFP4.
- Opciones de despliegue: el autor no ha probado SGLang, vLLM ni Transformers con este checkpoint. RadixArk ejecuta su NVFP4 equivalente en SGLang, por lo que es la via mas plausible. Existen formatos alternativos del mismo modelo: GGUF para llama.cpp y packs Basalt.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-sparrow-NVFP4 (este) | 39,86B totales, ~3B activos | no disponible | NVFP4 + BF16 | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | mismo modelo base | no disponible | NVFP4 + FP8 en tabla n-gram | Apache 2.0 (heredada) | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 39,86B totales, ~3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face |

La diferencia principal entre este checkpoint y el de RadixArk es el layout: este usa export estandar ModelOpt con `exclude_modules` y tabla n-gram en BF16, mientras que RadixArk usa lista `MIXED_PRECISION` y tabla n-gram en FP8. En calidad de cuantizacion, ambos se consideran equivalentes segun las metricas KLD del autor.

## Limitaciones y advertencias

- Modelo abliterado: los rechazos han sido eliminados, por lo que respondera a peticiones que el original declina; el autor traslada toda la responsabilidad de uso al usuario.
- No probado por el autor en SGLang, vLLM ni Transformers; el soporte en estos frameworks no esta verificado.
- Las diferencias de layout frente a RadixArk (tabla n-gram en BF16 en lugar de FP8, configuracion como `exclude_modules` en lugar de `MIXED_PRECISION`) no han sido probadas en inferencia.
- Riesgo de alucinacion inherente al modelo base y potencialmente alterado por la abliteration; no se han publicado evaluaciones al respecto.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero al ser un derivado modificado conviene revisar las implicaciones legales y eticas de distribuir un modelo sin rechazos.
- El checkpoint anade unos 20 GB respecto al de RadixArk por mantener la tabla n-gram en BF16, lo que incrementa los requisitos de almacenamiento y VRAM.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/scronkfinkle/Qwen4-35B-A3B-sparrow-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint NVFP4 de referencia (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Version GGUF: https://huggingface.co/scronkfinkle/Qwen4-35B-A3B-sparrow-GGUF
- Packs Basalt: https://huggingface.co/scronkfinkle/Qwen4-35B-A3B-sparrow-Basalt
- Receta SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
