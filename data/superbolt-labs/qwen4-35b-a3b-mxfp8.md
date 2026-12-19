# superbolt-labs/Qwen4-35B-A3B-MXFP8

## Resumen

Qwen4-35B-A3B-MXFP8 es una cuantizacion en MXFP8 (formato de 8 bits con escala microscópica, W8A16) del modelo multimodal Qwen4-35B-A3B, publicada por superbolt-labs. El modelo base, desarrollado por Qwen (Alibaba), es un transformer MoE de tipo `Qwen4MoeForConditionalGeneration` con 35.000 millones de parametros totales y 3.000 millones activos por token, disenado para tareas de imagen-texto a texto (pipeline `image-text-to-text`).

La relevancia de esta variante radica en su enfoque de cuantizacion selectiva: en lugar de cuantizar todos los tensores por igual, superbolt-labs aplica un perfilado "Model X-Ray" sobre 890 tensores 2D para identificar 64 tensores con valores atipicos (outliers) de alta curtosis y los mantiene en BF16 nativo junto con `lm_head`, proyecciones GDN, el indexador de atencion dispersa, las capas de borde, el encoder de vision y las tablas PLE de n-gramas. El resultado ocupa 76 GiB en 18 shards de safetensors, con una ventana de contexto nativa de 1.000.000 de tokens.

El modelo esta pensado para despliegue en GPUs Blackwell de gran capacidad (96-128 GB unificados o multi-GPU con TP=2/TP=4), y la model card reporta pruebas de no inferioridad estadistica frente a BF16 en benchmarks de contexto ultralargo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: Gated DeltaNet lineal + atencion dispersa completa en proporcion 3:1, 40 capas, `hidden_size = 2048`, `head_dim = 256`; incluye encoder de vision y cabezas MTP especulativas de 2B |
| Parametros totales | 35B (metadatos del Hub: 56.823.261.843 incluyendo tablas PLE y cabezas) |
| Parametros activos | 3B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP8-W8A16 (pesos FP8, activaciones BF16); 64 tensores outlier + `lm_head` + GDN + indexador + vision + PLE en BF16 nativo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (18 shards, 81,2 GB de repo, 76 GiB de pesos) |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina capas de atencion lineal Gated DeltaNet con capas de atencion dispersa completa en una proporcion 3:1 a lo largo de 40 capas. El componente MoE emplea 256 expertos por capa con 3B de parametros activos sobre 35B totales, lo que reduce el coste computacional por token. Adicionalmente incorpora una tabla de embeddings PLE de n-gramas de 20B parametros (10M entradas en la capa 2), que puede descargarse a RAM del host o SSD sin consumir VRAM, un encoder de vision y cabezas MTP de 2B para decodificacion especulativa.

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni si se aplico RLHF o DPO en la informacion proporcionada. La innovacion destacable de esta variante es el proceso de cuantizacion: el manifiesto `superbolt_xray_manifest.json` documenta el escaneo de 890 tensores 2D, identificando 64 tensores de alta curtosis (el maximo en `layers.36.mlp.gate.weight`, con crest 146,7 y curtosis 2.130,9) que se preservan en precision nativa para evitar degradacion. La model card reporta tambien pruebas de no inferioridad con McNemar emparejado (alpha = 0,05) comparando KV cache FP8 frente a BF16 de referencia.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto, salida de texto).
- Procesamiento de contexto ultralargo: ventana nativa de 1.000.000 de tokens, verificada en AA-LCR, LongBench-v2 y MRCR.
- Razonamiento multi-paso y soporte de agentes, segun el pipeline `image-text-to-text` y la arquitectura MoE con cabezas MTP especulativas.
- Decodificacion especulativa mediante cabezas MTP de 2B parametros.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo puede procesar contratos, informes o expedientes de hasta 1M de tokens combinando texto y capturas, gracias a su ventana nativa y a la atencion dispersa que reduce el coste del KV cache.
- Asistentes de investigacion multimodal: integracion en pipelines que reciben figuras de papers, tablas escaneadas y texto largo, aprovechando el encoder de vision y el contexto de 1M tokens para responder preguntas que cruzan multiples secciones.
- Despliegue en estaciones de trabajo Blackwell: con 76 GiB de pesos cabe en una GPU unificada de 128 GB (GB10/DGX Spark) o en RTX PRO 6000 Blackwell de 96 GB, permitiendo inferencia local de un modelo de 35B con contexto largo sin depender de la nube.
- Servicio de inferencia con vLLM o SGLang: la variante MXFP8-W8A16 esta orientada a estos motores, lo que facilita servir el modelo con batching continuo y KV cache FP8 validado como no inferior frente a BF16.
- Razonamiento agentico con decodificacion especulativa: las cabezas MTP de 2B permiten acelerar la generacion en tareas de varios pasos donde la latencia por token es critica.
- Evaluacion comparativa de cuantizaciones: el repositorio forma parte de una familia (GGUF, NVFP4, EXL3) con recetas de despliegue publicadas, util para equipos que necesitan medir el impacto de distintas precisiones sobre el mismo modelo base.

## Benchmarks y rendimiento

La model card reporta resultados de pruebas de no inferioridad con McNemar emparejado (alpha = 0,05) comparando KV cache FP8 frente a BF16 de referencia:

| Benchmark | N emparejado | BF16 baseline | Candidato FP8 | Delta | McNemar p | Veredicto |
|---|---:|---:|---:|---:|---:|---|
| AA-LCR | 100 | 79,0% | 83,0% | +4,0 pp | 0,344 | No inferior |
| LongBench-v2 | 108 | 64,8% | 60,2% | -4,6 pp | 0,302 | No inferior |
| MRCR (ratio medio) | 100 | 0,6756 | 0,6919 | +0,0163 | no disponible | No inferior |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 76 GiB de pesos en MXFP8-W8A16, mas KV cache; las tablas PLE de n-gramas pueden descargarse a RAM del host o SSD con 0,0 GiB de VRAM adicional.
- GPU recomendadas: NVIDIA GB10 / DGX Spark 128 GB, RTX PRO 6000 Blackwell 96 GB, H200 141 GB para ejecucion en una sola GPU.
- Multi-GPU: 2x 48 GB o 4x 24-32 GB con TP=2 o TP=4, segun la model card, con precision equivalente a BF16 casi sin perdida.
- Cabe en GPU consumer: no en GPUs consumer de 24 GB; requiere al menos 96 GB en una sola tarjeta o configuracion multi-GPU.
- Opciones de despliegue: Hyperflare, vLLM, SGLang (segun la model card); recetas de lanzamiento en el repositorio `superbolt-labs/recipes` (script `flare-mxfp8-gb10.sh`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MXFP8 (este) | 35B totales / 3B activos | 1.000.000 | MXFP8-W8A16, 76 GiB | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1.000.000 | BF16 nativo | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | 1.000.000 | NVFP4, 25-28 GiB | Apache 2.0 | Hugging Face (superbolt-labs) |
| Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | 1.000.000 | GGUF Q2_K_XL a Q8_0, 24,0-55,9 GiB | Apache 2.0 | Hugging Face (superbolt-labs) |
| Qwen4-35B-A3B-EXL3 | 35B totales / 3B activos | 1.000.000 | EXL3, 2,00-6,00 bpw, 8,6-24,4 GiB VRAM activa | Apache 2.0 | Hugging Face (superbolt-labs) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas para esta variante; el modelo base es un LLM multimodal y presenta el riesgo habitual de generacion no fiel.
- Limitaciones de contexto o idioma: los idiomas soportados no estan documentados; la ventana de 1M tokens es nativa pero el coste de atencion crece con la longitud.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B y de los componentes derivados.
- Caveat de produccion: la cuantizacion MXFP8-W8A16 esta orientada a GPUs Blackwell; en hardware sin soporte FP8 el rendimiento puede degradarse o requerir fallback. Las pruebas de no inferioridad reportadas son con N=100-108 por benchmark, por lo que la evidencia estadistica es limitada.
- El repositorio tiene 45 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-MXFP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Coleccion de la familia: https://huggingface.co/collections/superbolt-labs/qwen4-35b-a3b-6b227bb4564af6bdbb6ea5bd
- Recetas de despliegue: https://github.com/superbolt-labs/recipes/tree/main/models/qwen/qwen4-35b-a3b
- Script de lanzamiento: https://github.com/superbolt-labs/recipes/blob/main/models/qwen/qwen4-35b-a3b/flare-mxfp8-gb10.sh
- Variante GGUF: https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-GGUF
- Variante NVFP4: https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-NVFP4
- Variante EXL3: https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-EXL3
