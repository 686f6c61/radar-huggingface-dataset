# superbolt-labs/Qwen3.8-27B-EXL3

## Resumen

`superbolt-labs/Qwen3.8-27B-EXL3` es una coleccion de cuantizaciones de 4 bits en formato EXL3 (ExLlamaV3) del modelo denso Qwen3.8-27B de Qwen, publicada por SuperBolt Labs. El repositorio ofrece cuatro ramas (`--revision`) con precisiones efectivas de 2,50 a 4,00 bits por peso (bpw), que reducen el requisito de VRAM en inferencia desde los 47,72 GiB del modelo BF16 de referencia hasta un rango de 8,02 a 12,27 GiB.

La propuesta tecnica se apoya en la cuantizacion QTIP con calibracion automatica ("self-calibrated") y verificacion de divergencia KL frente a la referencia BF16, con un KLD medio de 0,00596 en la rama de 4,00 bpw. Esto permite ejecutar un modelo de 27B en GPUs de consumo con perdida de calidad medible y acotada, lo que resulta relevante para despliegues locales y para entornos con VRAM limitada.

El modelo base es denso, de 64 capas y aproximadamente 7.463.956.864 parametros segun los metadatos del Hub, con licencia Apache 2.0. El repositorio esta orientado a ExLlamaV3/TabbyAPI de forma nativa, con soporte comunitario para vLLM y SGLang mediante plugins.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.8-27B), 64 capas |
| Parametros totales | 7.463.956.864 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card (el ejemplo de uso emplea `-cs 65536`) |
| Tipos de cuantizacion | EXL3 (QTIP lattice), ramas de 2,50, 3,00, 3,50 y 4,00 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, libreria `exllamav3`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de 64 capas con unos 7,46 mil millones de parametros. El repositorio no documenta detalles del entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esos datos no estan disponibles en la informacion proporcionada.

La innovacion del repositorio reside en la cuantizacion: EXL3-SC emplea reticulas QTIP con calibracion automatica, generando ramas con precisiones efectivas de 2,50 a 4,00 bpw. La calidad se verifica mediante KLD frente a la referencia BF16 (47,72 GiB de VRAM, PPL de referencia 1,6867, suelo de ruido BF16 de 0,00009 KLD), medida con `exllamav3/eval/qbench.py`. Las ramas de 4,00, 3,50 y 3,00 bpw se clasifican como "PLATINUM" y la de 2,50 bpw como "GOLD".

## Capacidades

- Generacion de texto en modo conversacional (`pipeline_tag: text-generation`).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.8-27B, aunque la model card del repositorio no detalla capacidades especificas.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas del Hub figura como no disponible).
- Capacidades especiales (modo thinking, vision, audio): no documentadas. Existe un repositorio GGUF hermano con `mmproj`, lo que sugiere soporte multimodal en la familia, pero no se confirma para esta variante EXL3.
- Inferencia con cache KV cuantizada en fp8 o fp8_e4m3 segun el motor de despliegue.

## Casos de uso

- Despliegue local en GPU de consumo: la rama de 3,00 bpw ocupa 9,44 GiB de VRAM, lo que permite ejecutar un modelo de 27B en tarjetas de 12 o 16 GB con cache KV en fp8, manteniendo un KLD medio de 0,02118 frente a BF16.
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con ventanas largas (el ejemplo de la model card usa 65.536 tokens de contexto) en infraestructura propia sin depender de APIs externas.
- Servidor de inferencia con TabbyAPI o ExLlamaV3: la integracion nativa con `exllamav3` permite servir el modelo con cuantizacion EXL3 y cache KV de 4 bits, reduciendo el coste por token frente a BF16.
- Pipelines de generacion de codigo en produccion: al ser una cuantizacion verificada por KLD, es adecuada para tareas de autocompletado y generacion de codigo donde se requiere un equilibrio entre calidad y huella de memoria.
- Evaluacion comparativa de tecnicas de cuantizacion: las cuatro ramas con KLD medido permiten estudiar la relacion entre bpw y degradacion de calidad en un modelo denso de 27B.
- Prototipado de agentes y asistentes en entornos con VRAM limitada: la rama de 2,50 bpw (8,02 GiB) permite experimentar con un modelo de 27B en GPUs de 8 a 10 GB, aceptando un KLD medio de 0,04561.
- Despliegue en vLLM o SGLang mediante plugins comunitarios: util para integrar el modelo en infraestructura ya basada en estos servidores, con cache KV en fp8.

## Benchmarks y rendimiento

Los unicos datos publicados son las metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Rama (`--revision`) | BPW | VRAM GPU | KLD medio | KLD mediano | PPL in-domain | Tier |
|---|---:|---:|---:|---:|---:|---|
| main (`4.00bpw_sc`) | 4,00 | 12,27 GiB | 0,00596 | 0,00167 | 1,6978 | PLATINUM |
| `3.50bpw` | 3,50 | 10,86 GiB | 0,01079 | 0,00306 | 1,7046 | PLATINUM |
| `3.00bpw` | 3,00 | 9,44 GiB | 0,02118 | 0,00608 | 1,7259 | PLATINUM |
| `2.50bpw` | 2,50 | 8,02 GiB | 0,04561 | 0,01326 | 1,7729 | GOLD |

Referencia BF16: 47,72 GiB de VRAM, PPL de referencia 1,6867, suelo de ruido BF16 de 0,00009 KLD. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): 8,02 GiB (2,50 bpw), 9,44 GiB (3,00 bpw), 10,86 GiB (3,50 bpw) y 12,27 GiB (4,00 bpw). Hay que sumar la cache KV, que depende de la longitud de contexto y de su cuantizacion (fp8 o 4 bits).
- Referencia BF16 del modelo base: 47,72 GiB de VRAM.
- GPU recomendadas: NVIDIA con sm_80 o superior para el plugin de vLLM; el despliegue nativo con ExLlamaV3 requiere GPUs NVIDIA compatibles con CUDA.
- Cabe en GPU de consumo: si, en tarjetas de 12 a 16 GB para las ramas de 2,50 a 3,50 bpw con contexto moderado; la rama de 4,00 bpw requiere al menos 16 GB para dejar margen a la cache KV.
- Opciones de despliegue: ExLlamaV3 y TabbyAPI (nativo, recomendado), vLLM mediante `yeasah/vllm-exl3-plugin`, SGLang mediante `sybil-solutions/trellis-serve`. Existe tambien un repositorio GGUF hermano para llama.cpp, Ollama y LM Studio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `superbolt-labs/Qwen3.8-27B-EXL3` | 7,46 B (27B nominal) | no disponible (ejemplo con 65.536) | EXL3, 2,50-4,00 bpw | Apache 2.0 | Cuantizacion verificada por KLD, 8,02-12,27 GiB de VRAM |
| `superbolt-labs/Qwen3.8-27B-GGUF` | 7,46 B (27B nominal) | no disponible | GGUF, 10 niveles `SB-IQ1_M` a `SB-Q8_0` | Apache 2.0 | Mismo modelo base, orientado a llama.cpp, Ollama y LM Studio; incluye `mmproj` BF16 |
| `Qwen/Qwen3.8-27B` (BF16) | 7,46 B (27B nominal) | no disponible | safetensors BF16 | Apache 2.0 | Referencia de calidad, 47,72 GiB de VRAM |

No se dispone de datos de benchmarks ni de contexto para comparar con otros modelos de la misma categoria fuera de la familia Qwen3.8-27B.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser una cuantizacion, hereda los sesgos del modelo base Qwen3.8-27B.
- Riesgo de alucinacion: no cuantificado en la model card; la degradacion por cuantizacion se mide solo como KLD y PPL, no como tasa de alucinacion.
- La rama de 2,50 bpw presenta un KLD medio de 0,04561, unas 7,6 veces superior al de la rama de 4,00 bpw, por lo que no es recomendable para tareas sensibles a la precision.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados en el repositorio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B puede tener terminos adicionales que conviene revisar.
- El soporte en vLLM y SGLang depende de plugins comunitarios (`yeasah/vllm-exl3-plugin`, `sybil-solutions/trellis-serve`), no de soporte oficial, lo que implica riesgo de mantenimiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del despliegue.
- El tamano del repo es de 50,6 GB porque incluye las cuatro ramas; la descarga completa no es necesaria si se selecciona una revision concreta.

## Enlaces

- Hugging Face: https://huggingface.co/superbolt-labs/Qwen3.8-27B-EXL3
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Coleccion de la familia: https://huggingface.co/collections/superbolt-labs/qwen38-27b-6b23acbd00fbf0c875b62ad4
- Repositorio GGUF hermano: https://huggingface.co/superbolt-labs/Qwen3.8-27B-GGUF
- Plugin de vLLM: https://github.com/yeasah/vllm-exl3-plugin
- Servidor SGLang con EXL3: https://github.com/sybil-solutions/trellis-serve
