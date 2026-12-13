# Xylolabs/Qwen3.6-35B-A3B-NVFP4

## Resumen

Xylolabs/Qwen3.6-35B-A3B-NVFP4 es una cuantizacion de precision mixta del modelo multimodal Qwen/Qwen3.6-35B-A3B, publicada por Xylolabs. No se trata de un modelo nuevo entrenado desde cero, sino de un checkpoint cuantizado con la herramienta ModelOpt en formato `MIXED_PRECISION` que combina pesos NVFP4 (W4) y FP8 sobre las proyecciones lineales del transformer, manteniendo en BF16 exacto el codificador visual y los modulos de prediccion multi-token (MTP) nativos.

El objetivo es reducir el peso del modelo de los aproximadamente 72 GB en BF16 a 23,4 GB, permitiendo su despliegue en GPUs con menos memoria sin degradar de forma significativa la calidad. Segun la model card, la cuantizacion aplica Full-Hessian Block-OBS combinado con GPTQ intra-bloque, reajuste de escalas E4M3 y descenso por coordenadas, logrando una reduccion del 72,00 % en el error cuadratico medio (MSE) frente a una cuantizacion RTN del mismo tamano.

El modelo base es un transformer MoE (mezcla de expertos) de 35.951.822.704 parametros totales con arquitectura `qwen3_5_moe` y pipeline `image-text-to-text`, es decir, acepta imagenes y texto como entrada y genera texto. La licencia es Apache-2.0, lo que permite uso comercial. Es relevante para quienes necesitan desplegar un modelo multimodal de ~36B en hardware limitado manteniendo buena fidelidad respecto al BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (`qwen3_5_moe`), con codificador visual y modulos MTP |
| Parametros totales | 35.951.822.704 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4) en 30.841 proyecciones lineales de expertos enrutados, expertos compartidos y `lm_head`; FP8 E4M3 en 130 proyecciones de atencion; BF16 exacto en vision (333/333), MTP (19/19), embeddings, routers y norms. Solo W4A16 (activaciones BF16) |
| Idiomas soportados | no disponible (la model card menciona evaluacion multilingue pero no lista idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (5 shards, 124.468 tensores, 23,424 GB), layout ModelOpt `MIXED_PRECISION` con `quantization_config` y `hf_quant_config.json` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos (MoE) con 40 capas, segun se deduce de la descripcion de las proyecciones cuantizadas ("40-layer routed MoE experts"). Incorpora expertos enrutados y expertos compartidos, ademas de un codificador visual para entrada de imagenes y modulos nativos de prediccion multi-token (MTP). La cuantizacion se aplico sobre el checkpoint upstream en la revision `345d467b117d1fd5eda9b879a5988de9ae5f47a7`.

La innovacion tecnica de esta release es el metodo de cuantizacion: Full-Hessian Block-OBS con GPTQ intra-bloque, reajuste de escalas E4M3 y descenso por coordenadas. Se preservan en BF16 exacto el codificador visual (333 de 333 tensores `model.visual.*`) y los modulos MTP (19 de 19 tensores `mtp.*`), asi como embeddings, routers y normas. Las proyecciones de expertos y `lm_head` usan NVFP4 con escalas FP8 E4M3 y `weight_scale_2` FP32; las 130 proyecciones de atencion usan FP8. No se ofrecen datos sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Procesamiento de imagen y texto como entrada (`image-text-to-text`), con codificador visual en BF16 exacto.
- Razonamiento multi-paso y prediccion multi-token nativa (modulos MTP preservados).
- Capacidades multilingues: la model card menciona evaluacion sobre un conjunto "multilingual/code/prose", lo que sugiere soporte de varios idiomas, aunque no se detallan cuales.
- Generacion de codigo: el conjunto de evaluacion held-out incluye codigo.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Modo thinking: la model card no menciona etiquetas think para esta release.
- Ejecucion W4A16 unicamente (pesos NVFP4/FP8 dequantizados, activaciones BF16); no se ofrece ejecucion con activaciones FP4 (W4A4).

## Casos de uso

- Despliegue multimodal en GPUs de 24-48 GB: con 23,4 GB de pesos, el checkpoint cabe en una RTX 4090 (24 GB) o A6000 (48 GB) para inferencia W4A16, permitiendo procesar imagenes y texto sin recurrir a un A100/H100 de 80 GB que requeriria la version BF16.
- Asistentes conversacionales con entrada visual: el codificador visual en BF16 exacto permite tareas de descripcion de imagenes, respuesta a preguntas sobre documentos escaneados o analisis de capturas, manteniendo la fidelidad del modelo original en la rama visual.
- Generacion de codigo en pipelines: al conservar calidad en el conjunto held-out de codigo (KL 0,043316, top-1 92,65 %), es adecuado para autocompletado y generacion en entornos con memoria limitada.
- Investigacion sobre cuantizacion: util como referencia reproducible para comparar metodos de cuantizacion NVFP4 frente a RTN o `llama.cpp` Q4_K_M (la model card reporta 0,83x el KL de este ultimo).
- Procesamiento de documentos multilingues: la evaluacion sobre prosa y codigo multilingue sugiere uso en extraccion y resumen de documentos en varios idiomas, aunque no se listan idiomas concretos.
- Prototipado rapido en una sola GPU: el formato de 5 shards y 23,4 GB facilita cargar el modelo en notebooks o estaciones de trabajo con una unica GPU para experimentacion con razonamiento multi-paso.

## Benchmarks y rendimiento

Resultados medidos en una NVIDIA H200 (SM90) con PyTorch y `transformers 5.27.0`, con pesos NVFP4/FP8 dequantizados y activaciones BF16 (W4A16), frente a la referencia BF16 completa en PyTorch:

| Conjunto | KL | top-1 |
|---|---:|---:|
| WikiText-2 (80x512) | 0,026132 | 92,57 % |
| Chat (40x512) | 0,040305 | 93,74 % |
| Held-out multilingue/codigo/prosa (40x512) | 0,043316 | 92,65 % |

- KL medio en 3 conjuntos de texto (W4A16): 0,036585, equivalente a 0,83x el de `llama.cpp` Q4_K_M de serie.
- Verificacion de respuestas `33 + 7`: 40/40 frente a 39/40 del BF16, con 0 regresiones.
- Reduccion del 72,00 % en MSE (Full-H) frente a RTN del mismo tamano.
- Control de auto-KL del BF16: 0,000000 con 100,00 % top-1.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 23,4 GB solo para pesos; con cache KV y overhead de activaciones BF16 se recomienda al menos 28-32 GB para contextos moderados.
- GPU recomendadas: NVIDIA H200 (usada para las mediciones), H100, A100 80 GB para margen amplio; A6000/L40S (48 GB) para produccion comoda.
- GPU de consumo: cabe en RTX 4090 (24 GB) solo para pesos, con contexto corto; en RTX 3090 (24 GB) igualmente ajustado. No cabe en GPUs de 16 GB o menos.
- Opciones de despliegue: `transformers` con ModelOpt (formato nativo de esta release); no se reclama ejecucion en motores de servicio externos (vLLM, TGI, llama.cpp) en la model card. El formato NVFP4 requiere soporte de ModelOpt y kernels compatibles; no es un GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: esta release es solo W4A16; no se ofrece ejecucion W4A4 (activaciones FP4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-35B-A3B-NVFP4 | 35,95B | no disponible | safetensors NVFP4+FP8 (W4A16), 23,4 GB | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.6-35B-A3B (base) | 35,95B | no disponible | safetensors BF16 (~72 GB) | Apache-2.0 | Hugging Face |
| `llama.cpp` Q4_K_M del mismo base | 35,95B | no disponible | GGUF Q4_K_M | Apache-2.0 | via llama.cpp |

Frente al base BF16, esta release reduce el peso a un tercio con KL de 0,026-0,043 y top-1 del 92-94 %. Frente a `llama.cpp` Q4_K_M, la model card reporta 0,83x el KL medio, es decir, menor divergencia. No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo W4A16: no se ofrece ejecucion con activaciones FP4 (W4A4); el rendimiento en motores de servicio externos no esta verificado por el autor.
- Requiere soporte de ModelOpt y `transformers` reciente; no es compatible con llama.cpp ni con formatos GGUF directamente.
- Degradacion medible aunque pequena: top-1 del 92,57-93,74 % frente a BF16, con KL no nulo en todos los conjuntos.
- Riesgo de alucinacion: no evaluado en la model card; aplican los riesgos del modelo base.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no listados explicitamente; la evaluacion multilingue no especifica que lenguas cubre.
- Longitud de contexto: no disponible; el rendimiento con contextos largos no esta medido.
- Uso comercial: permitido por Apache-2.0, pero conviene revisar LICENSE y NOTICE del repositorio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
