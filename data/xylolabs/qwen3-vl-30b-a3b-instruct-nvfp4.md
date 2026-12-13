# Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4 es una cuantizacion en formato NVFP4 (W4A16) del modelo multimodal Qwen/Qwen3-VL-30B-A3B-Instruct de Alibaba Qwen. Se trata de un modelo de lenguaje y vision con arquitectura Mixture of Experts (MoE) que conserva los 31.070 millones de parametros totales del original, pero cuyos pesos se han comprimido a 4 bits en los lineales de las capas decodificadoras, reduciendo el repositorio a 19,2 GB. El objetivo es permitir el despliegue de un modelo vision-language de gran tamano en hardware con memoria limitada, manteniendo una fidelidad alta respecto al modelo en BF16.

La cuantizacion ha sido realizada por Xylolabs mediante OBS/GPTQ sobre las 48 capas decodificadoras MoE (192 lineales de atencion y 18.432 lineales de expertos), mientras que los pesos de vision (`model.visual.*`), los 48 routers MoE (`mlp.gate`), los embeddings, las normalizaciones y `lm_head` se mantienen en BF16. El resultado se distribuye en formato `compressed-tensors` con el esquema `nvfp4-pack-quantized`, pensado para su uso con `transformers` en GPUs NVIDIA recientes.

Es relevante ahora porque el modelo base Qwen3-VL-30B-A3B-Instruct es una referencia abierta en tareas image-text-to-text con licencia Apache 2.0, y esta variante cuantizada facilita su evaluacion y despliegue en entornos con VRAM ajustada sin renunciar a la ventana de contexto ni a las capacidades multimodales del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con torre de vision (qwen3_vl_moe) |
| Parametros totales | 31.070.754.032 (31,07 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16, `nvfp4-pack-quantized`, `compressed-tensors`); pesos de vision, routers, embeddings, norms y `lm_head` en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (4 shards, 19,173 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) y una torre de vision, identificado en los tags como `qwen3_vl_moe`. La cuantizacion afecta a las 48 capas decodificadoras MoE: 192 lineales de atencion y 18.432 lineales de expertos se han cuantizado a NVFP4 mediante OBS/GPTQ, mientras que los 48 routers MoE (`mlp.gate`), los pesos visuales (`model.visual.*`), los embeddings, las normalizaciones y `lm_head` permanecen en BF16. El esquema es W4A16: pesos a 4 bits con activaciones en 16 bits.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo original utilizo RLHF o DPO. La model card de esta variante solo documenta el proceso de cuantizacion y sus metricas de fidelidad, no el entrenamiento del modelo base. La innovacion tecnica destacable de esta publicacion es el propio pipeline de cuantizacion NVFP4 con GPTQ, que mantiene una divergencia KL baja respecto a BF16 (media de 0,019257) y un top-1 medio del 94,51% en las pruebas realizadas.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno (pipeline `image-text-to-text`).
- Comprension de imagenes y texto combinados (vision-language), heredada de la torre de vision del modelo base.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible para esta variante.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento extendido (etiquetas think): no confirmado en la informacion disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Analisis de documentos con imagenes: el modelo puede recibir capturas, escaneos o diagramas junto con texto y generar descripciones o extracciones estructuradas, aprovechando la torre de vision conservada en BF16.
- Asistentes conversacionales multimodales: al ser un modelo image-text-to-text, permite conversaciones multi-turno donde el usuario adjunta imagenes y formula preguntas de seguimiento.
- Generacion de descripciones de producto: a partir de fotografias de catalogo, el modelo puede redactar fichas descriptivas y atributos, integrable en pipelines de e-commerce.
- Moderacion de contenido visual con contexto textual: clasificacion y explicacion de imagenes acompanadas de texto de usuario en sistemas de revision.
- Prototipado en GPUs de gama alta para consumo: al ocupar 19,2 GB en NVFP4, puede cargarse en una unica GPU con suficiente VRAM, lo que facilita pruebas de concepto de aplicaciones vision-language sin clústeres multi-GPU.
- Evaluacion comparativa de cuantizaciones: util como referencia para medir la perdida de calidad de NVFP4 frente a BF16 en tareas multimodales, gracias a las metricas KL publicadas.
- Despliegue en entornos con `transformers`: la model card indica que las mediciones se realizaron con PyTorch y `transformers`, por lo que es adecuado para integraciones que ya usan ese stack.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion medidas en NVIDIA H200 con PyTorch y `transformers` (W4A16) frente a BF16:

| Metrica | Valor |
|---|---|
| Tamano | 19,173 GB |
| WikiText-2 KL | 0,022472 |
| Chat KL | 0,017271 |
| Held-out KL | 0,018028 |
| Mean KL | 0,019257 |
| Mean top-1 | 94,51% |
| Answer check | 31/33 |

La model card menciona una comparacion con una linea base `Q4_K_M` (0,80x mean KL) y detalles W4A4 en BENCHMARKS.md, pero no se proporcionan los valores numericos de esa comparacion en la informacion disponible. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 19,2 GB solo para pesos en NVFP4; hay que anadir la memoria de activaciones, cache KV y overhead del runtime, por lo que en la practica se recomienda mas de 24 GB.
- GPU recomendadas: NVIDIA H200 (usada por el autor para las mediciones); por el formato NVFP4, se requiere hardware NVIDIA con soporte para FP4 y `compressed-tensors`.
- GPU de consumo: no se confirma compatibilidad con GPUs consumer; el formato NVFP4 depende de generaciones recientes de NVIDIA y no se garantiza en tarjetas anteriores.
- Opciones de despliegue: `transformers` con PyTorch (stack documentado por el autor). No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4 | 31,07 B (MoE) | no disponible | NVFP4 W4A16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-30B-A3B-Instruct (base) | 31,07 B (MoE) | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Alternativas de otros proveedores | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con modelos de otros proveedores no esta disponible en la informacion proporcionada. La diferencia principal frente al modelo base es el tamano (19,173 GB frente a los pesos BF16) y la fidelidad medida (Mean KL 0,019257, top-1 94,51%).

## Limitaciones y advertencias

- La cuantizacion introduce una divergencia medible respecto a BF16 (Mean KL 0,019257); en tareas sensibles a la precision puede degradarse la calidad.
- El "Answer check" de 31/33 indica que 2 de 33 comprobaciones no coincidieron con el modelo BF16.
- No se dispone de informacion sobre sesgos del modelo base ni de esta variante.
- Riesgo de alucinacion inherente a los modelos generativos; no cuantificado en la informacion disponible.
- Idiomas soportados y limitaciones de contexto no documentados en la informacion proporcionada.
- El formato NVFP4 requiere hardware NVIDIA compatible; el despliegue fuera de ese ecosistema no esta garantizado.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones y avisos del modelo base (ver LICENSE y NOTICE).
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria publica.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-30B-A3B-Instruct
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
- MANIFEST: https://huggingface.co/Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4/blob/main/MANIFEST
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
