# superbolt-labs/Qwen4-35B-A3B-EXL3

## Resumen

Qwen4-35B-A3B-EXL3 es una cuantizacion en formato EXL3 (ExLlamaV3) del modelo Qwen4-35B-A3B, un transformer MoE hibrido con vision desarrollado por Qwen (Alibaba) y cuantizado por superbolt-labs. El modelo base combina 35.000 millones de parametros totales con solo 3.000 millones activos por token, mediante una arquitectura MoE de 256 expertos por capa y 40 capas que alterna atencion lineal GDN (Gated DeltaNet) con atencion dispersa en una proporcion 3:1, e incluye una tabla de n-gramas PLE de 20.000 millones de parametros y contexto nativo de 1 millon de tokens.

La ficha cubre la coleccion de 9 ramas cuantizadas EXL3/EXL3-SC con precisiones entre 2,00 y 6,00 bits por peso (bpw), disenadas para ejecutarse en ExLlamaV3 y TabbyAPI. La rama principal (`main`, 4,17 bpw) ocupa 16,86 GiB de VRAM activa en GPU, lo que permite servir un modelo de 35.000 millones de parametros con capacidades multimodales en una unica GPU de consumo de 24 GB. La tabla de n-gramas PLE se mantiene en 8 bits en RAM del host o SSD, sin coste de VRAM.

Es relevante ahora porque demuestra que las tecnicas de cuantizacion auto-calibrada con verificacion KLD permiten comprimir un MoE multimodal de 35B a un rango de 8,6-24,4 GiB de VRAM con perdida de calidad medible y acotada frente a la referencia BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (GDN linear attention + sparse attention, ratio 3:1), 40 capas, 256 expertos por capa, con tabla PLE de n-gramas y vision |
| Parametros totales | 35B (modelo base); 10.097.079.936 parametros en los pesos del repo cuantizado |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 1M tokens nativos |
| Tipos de cuantizacion | EXL3 / EXL3-SC (QTIP lattice, self-calibrated), 9 ramas de 2,00 a 6,00 bpw; tabla PLE en 8 bits (ng8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ExLlamaV3 / EXL3) |

## Arquitectura y entrenamiento

El modelo base es `Qwen4MoeForConditionalGeneration`, un MoE hibrido de 35B totales y 3B activos con 256 expertos por capa en 40 capas. La topologia alterna atencion lineal GDN con atencion dispersa en proporcion 3:1, lo que reduce el coste de atencion en contextos largos y permite el contexto nativo de 1M tokens. Incluye una tabla PLE (n-gram embedding) de 20B parametros y soporte de vision (pipeline `image-text-to-text`). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

La cuantizacion EXL3 usa reticulas QTIP con calibracion automatica (self-calibrated) y verificacion dual KLD frente a la referencia BF16 (63,67 GiB de VRAM activa, suelo de ruido in-domain de 0,0132 KLD y WikiText-2 de 0,0315 KLD). Cada rama se evalua con `exllamav3/eval/qbench.py` y se clasifica en tiers PLATINUM, GOLD, SILVER o EXTREME. La tabla PLE se mantiene en 8 bits y ExLlamaV3 la transmite desde RAM del host o NVMe, con 0,0 GiB de VRAM adicional.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Comprension de imagen y texto (image-text-to-text), con pipeline multimodal.
- Contexto de hasta 1M tokens nativos, adecuado para documentos largos y conversaciones extensas.
- Arquitectura MoE con 3B parametros activos: inferencia mas rapida que un denso de 35B.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener historiales largos y documentos de producto sin truncar. La rama de 4,17 bpw (16,86 GiB) cabe en una RTX 4090.
- Analisis de documentos largos con imagenes: al ser multimodal, puede procesar informes con tablas y figuras junto a texto extenso, usando el contexto de 1M tokens para contratos, expedientes o manuales tecnicos.
- Asistente de codigo en local: con 3B parametros activos y cuantizacion de 4 bpw, la latencia es baja en GPU de consumo, adecuado para autocompletado y revision en entornos sin conexion.
- Procesamiento de imagenes medicas o tecnicas con descripcion textual: el pipeline image-text-to-text permite generar informes descriptivos a partir de imagenes, con despliegue en servidor propio por la licencia Apache 2.0.
- Despliegue en estaciones de trabajo con una sola GPU: la rama de 2,00 bpw (8,63 GiB) permite ejecutar el modelo en GPUs de 12 GB, util para prototipado y entornos con VRAM limitada.
- Servicio de inferencia con TabbyAPI: las recetas de lanzamiento (`exllamav3-tabbyapi.sh`) permiten exponer el modelo como API compatible con OpenAI para integrarlo en pipelines internos.
- Evaluacion de calidad de cuantizacion: las 9 ramas con KLD verificado permiten a investigadores medir el compromiso calidad/VRAM en un MoE multimodal de 35B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican metricas de calidad de cuantizacion (KLD y perplejidad frente a la referencia BF16):

| Rama | BPW | VRAM GPU activa | KLD in-domain | Top-1% match | PPL in-domain (ref 1,493) | KLD WikiText-2 | PPL WikiText-2 (ref 7,009) | Tier |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `6.00bpw` | 6,00 | 24,41 GiB | 0,0185 | 95,96% | 1,481 | 0,0375 | 7,027 | PLATINUM |
| `5.00bpw` | 5,00 | 20,50 GiB | 0,0261 | 95,00% | 1,507 | 0,0478 | 7,005 | PLATINUM |
| `main` (4.17bpw_sc_opt_mae) | 4,17 | 16,86 GiB | 0,0500 | 93,36% | 1,547 | no disponible | no disponible | PLATINUM |
| `4.00bpw` | 4,00 | 16,58 GiB | 0,0436 | 93,52% | 1,533 | 0,0692 | 7,046 | PLATINUM |
| `3.50bpw` | 3,50 | 14,48 GiB | 0,0685 | 92,05% | 1,572 | 0,0976 | 7,033 | GOLD |
| `3.00bpw` | 3,00 | 12,61 GiB | 0,1025 | 89,84% | 1,631 | 0,1361 | 7,080 | GOLD |
| `2.50bpw` | 2,50 | 10,51 GiB | 0,1694 | 86,72% | 1,748 | 0,2127 | 7,275 | SILVER |
| `2.00bpw` | 2,00 | 8,63 GiB | 0,2781 | 82,54% | 1,959 | 0,2895 | 7,292 | EXTREME |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 8,63 GiB (2,00 bpw) y 24,41 GiB (6,00 bpw) de VRAM activa en GPU, segun la rama. La tabla PLE ng8 (~21 GiB) reside en RAM del host o NVMe con 0,0 GiB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB) para las ramas de 4,00-6,00 bpw; RTX 3090/4080 (16-24 GB) para 3,50-4,17 bpw; GPUs de 12 GB para 2,00-2,50 bpw. A100/H100 no son necesarias para el rango de VRAM activa.
- Cabe en GPU de consumo: si, desde 8,63 GiB hasta 24,41 GiB segun rama.
- Opciones de despliegue: ExLlamaV3 y TabbyAPI (libreria nativa `exllamav3`). Existen formatos alternativos del mismo autor para llama.cpp/Ollama/LM Studio (GGUF), vLLM/SGLang (MXFP8) y TensorRT-LLM/vLLM Blackwell (NVFP4).
- Latencia y throughput estimados: no disponible. El modelo activa 3B parametros por token, lo que reduce el coste de computo respecto a un denso de 35B.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | VRAM minima |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3 (esta ficha) | 35B | 3B | 1M | EXL3 | Apache 2.0 | 8,63 GiB (2,00 bpw) |
| Qwen4-35B-A3B (BF16) | 35B | 3B | 1M | safetensors | Apache 2.0 | 63,67 GiB activa |
| Qwen4-35B-A3B-GGUF (superbolt-labs) | 35B | 3B | 1M | GGUF | Apache 2.0 | 24,0-55,9 GiB |
| Qwen4-35B-A3B-NVFP4 (superbolt-labs) | 35B | 3B | 1M | NVFP4 | Apache 2.0 | 25-28 GiB |
| Qwen4-35B-A3B-MXFP8 (superbolt-labs) | 35B | 3B | 1M | MXFP8 | Apache 2.0 | 76 GiB |

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad medible: en la rama de 2,00 bpw el KLD in-domain sube a 0,2781 y el Top-1% match baja al 82,54%, frente a 0,0185 y 95,96% en 6,00 bpw. Para produccion se recomienda 4,00 bpw o superior.
- La rama `main` (4,17 bpw) no tiene datos de KLD en WikiText-2 publicados, solo in-domain.
- El repo ocupa 194,3 GB en total por incluir las 9 ramas; el disco por rama es de ~31-47 GiB incluyendo la tabla PLE ng8.
- La tabla PLE ng8 (~21 GiB) requiere RAM del host o almacenamiento NVMe rapido; no cabe en VRAM.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; la model card no detalla cobertura linguistica.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar los terminos del modelo base Qwen/Qwen4-35B-A3B.
- La libreria exllamav3 limita el despliegue a ese ecosistema; para otros motores hay que usar las variantes GGUF, NVFP4 o MXFP8 del mismo autor.
- Solo 57 descargas y 0 likes en el momento de la consulta: ecosistema de validacion limitado.

## Enlaces

- Hugging Face: https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-EXL3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Coleccion de formatos SuperBolt Labs: https://huggingface.co/collections/superbolt-labs/qwen4-35b-a3b-6b227bb4564af6bdbb6ea5bd
- Variante GGUF: https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-GGUF
- Variante NVFP4: https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-NVFP4
- Variante MXFP8: https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-MXFP8
- Recetas de despliegue: https://github.com/superbolt-labs/recipes/tree/main/models/qwen/qwen4-35b-a3b
- Script TabbyAPI: https://github.com/superbolt-labs/recipes/blob/main/models/qwen/qwen4-35b-a3b/exllamav3-tabbyapi.sh
