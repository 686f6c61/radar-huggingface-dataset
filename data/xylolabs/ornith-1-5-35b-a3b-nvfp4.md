# Xylolabs/Ornith-1.5-35B-A3B-NVFP4

## Resumen

Ornith-1.5-35B-A3B-NVFP4 es una cuantizacion en NVFP4 (formato de 4 bits nativo de las GPU NVIDIA Blackwell) del modelo multimodal ornith-ai/Ornith-1.5-35B-A3B, un modelo de arquitectura MoE (Mixture of Experts) de la familia Qwen3.5 con capacidad de entrada imagen-texto. Lo publica Xylolabs, que aplica una receta de cuantizacion mixta con ModelOpt: pesos NVFP4 (W4A16) en expertos MoE enrutados y compartidos y en `lm_head`, proyecciones de atencion en FP8, y vision, cabezas MTP, embeddings, routers y normalizaciones en BF16.

El resultado ocupa 23,420 GB en 5 shards y mantiene una divergencia KL frente al modelo BF16 de 0,057 en WikiText-2, con un 89,70% de acuerdo top-1 y una tasa de acierto de 39/40 en comprobacion de respuestas. Es relevante para quien necesite desplegar un MoE multimodal de ~35B parametros totales con licencia MIT en hardware NVIDIA moderno, reduciendo el peso de los pesos respecto al checkpoint BF16 sin degradar de forma apreciable la calidad.

La ficha se centra en la variante cuantizada; los datos de arquitectura, entrenamiento e idiomas del modelo base no se detallan en la informacion disponible y se marcan como no disponibles cuando procede.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (tipo `qwen3_5_moe`), con vision encoder y cabezas MTP nativas |
| Parametros totales | ~35B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | ~3B (segun el sufijo A3B del nombre; no disponible de forma explicita) |
| Longitud de contexto | 32768 tokens en el ejemplo de despliegue de vLLM |
| Tipos de cuantizacion | NVFP4 (W4A16) en expertos MoE y `lm_head`; FP8 en proyecciones de atencion; BF16 en vision, MTP, embeddings, routers y norms |
| Idiomas soportados | no disponible |
| Licencia | MIT (con UPSTREAM_QWEN_LICENSE y NOTICE) |
| Formato de pesos | safetensors (5 shards, 23,420 GB), libreria transformers |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de la familia Qwen3.5, identificado en los tags como `qwen3_5_moe`, con pipeline `image-text-to-text`. Incorpora un encoder de vision (`model.visual.*`) y cabezas MTP (Multi-Token Prediction) nativas (`mtp.*`), lo que sugiere capacidad de decodificacion especulativa o prediccion multi-token. El checkpoint cuantizado conserva estas partes en BF16 y cuantiza a NVFP4 los expertos MoE enrutados y compartidos y el `lm_head` (W4A16, activaciones en 16 bits), mientras que las proyecciones de atencion pasan a FP8.

La cuantizacion se ha realizado con ModelOpt en modo `MIXED_PRECISION` y una receta OBS/GPTQ (cuantizacion basada en observacion y GPTQ) a partir del checkpoint upstream en la revision `10fbf86fed7ecee4a061f8b499a618f46001cac1`. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO en el modelo base; esa informacion no esta disponible en la ficha.

## Capacidades

- Generacion de texto conversacional en modo chat (tag `conversational`).
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`): el encoder de vision se mantiene en BF16 para preservar la calidad multimodal.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen3.5 MoE (no detalladas en la informacion disponible).
- Soporte de decodificacion multi-token mediante cabezas MTP nativas (`mtp.*`), orientado a acelerar la inferencia.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y despliegue en vLLM 0.35.0.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y uso en agentes: no disponibles de forma explicita en la informacion proporcionada.

## Casos de uso

- Despliegue de chat multimodal en produccion: con 32768 tokens de contexto y soporte en vLLM, el modelo puede atender conversaciones multi-turno con imagenes adjuntas en un unico H200, manteniendo calidad cercana al BF16 (KL de 0,080 en chat).
- Asistente de analisis de imagenes y documentos: al conservar el encoder de vision en BF16, es adecuado para tareas de descripcion, extraccion de informacion y preguntas sobre imagenes sin perdida apreciable de precision visual.
- Inferencia de bajo coste en hardware Blackwell: la cuantizacion NVFP4 reduce el peso de los pesos a 23,4 GB, permitiendo servir un MoE de ~35B en una sola GPU H200 con `--max-num-seqs 64`.
- Generacion de codigo asistida: el modelo base Qwen3.5 MoE es competente en codigo; esta variante permite integrarlo en pipelines de CI/CD o IDEs con menor huella de memoria (no se dispone de benchmarks especificos de codigo para confirmar el nivel).
- Evaluacion de modelos y experimentacion: util para investigadores que quieran comparar el impacto de la cuantizacion NVFP4 frente a BF16 en tareas de chat, vision y texto general, con metricas de KL y top-1 publicadas.
- Servicio de API compatible con OpenAI: el tag `endpoints_compatible` y el despliegue en vLLM permiten exponerlo como endpoint estandar para aplicaciones cliente.
- Razonamiento multi-paso con prediccion multi-token: las cabezas MTP nativas pueden aprovecharse para decodificacion especulativa y reducir latencia en tareas generativas largas.

## Benchmarks y rendimiento

Resultados de la cuantizacion NVFP4 frente al modelo BF16, medidos en NVIDIA H200 con PyTorch y transformers 5.27.0 (W4A16):

| Metrica | Valor NVFP4 | Referencia BF16 |
|---|---:|---:|
| Tamano del checkpoint | 23,420 GB | no disponible |
| Perplejidad WikiText-2 | 11,5 | 11,4 |
| Perplejidad texto reservado | 14,7 | 14,5 |
| WikiText-2 KL | 0,057174 | 0 (referencia) |
| WikiText-2 top-1 | 89,70% | 100% (referencia) |
| Chat KL | 0,080168 | 0 (referencia) |
| Chat top-1 | 91,13% | 100% (referencia) |
| Texto reservado KL | 0,055544 | 0 (referencia) |
| Texto reservado top-1 | 91,17% | 100% (referencia) |
| Answer check | 39/40 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 23,420 GB en NVFP4; con cache KV y overhead de vLLM se recomienda al menos 32-48 GB de VRAM para contexto de 32768 tokens y `--max-num-seqs 64`.
- GPU recomendadas: NVIDIA H200 (configuracion validada por el autor con vLLM 0.35.0); al ser NVFP4, requiere GPU con soporte Blackwell (B200/GB200) o, segun la implementacion de vLLM, H200 con kernels compatibles.
- Cabe en consumer GPU: no disponible de forma confirmada; el tamano de 23,4 GB descarta GPUs de 16-24 GB en la configuracion completa con contexto largo.
- Opciones de despliegue: vLLM 0.35.0 (comando oficial `vllm serve Xylolabs/Ornith-1.5-35B-A3B-NVFP4 --max-model-len 32768 --max-num-seqs 64`), transformers 5.27.0. No se indica soporte de llama.cpp, Ollama o TGI para NVFP4.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-NVFP4 (este) | ~35B totales / ~3B activos | 32768 | NVFP4 (W4A16) + FP8 atencion | MIT | Hugging Face, vLLM |
| ornith-ai/Ornith-1.5-35B-A3B (base BF16) | ~35B totales / ~3B activos | no disponible | BF16 | MIT | Hugging Face |
| Modelos Qwen3.5 MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de terceros no esta disponible en la informacion proporcionada; el autor publica una comparacion completa con rivales en `BENCHMARKS.md` y `accuracy-by-size.csv` del repositorio.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una divergencia medible frente a BF16: KL de 0,057-0,080 y acuerdo top-1 del 89,7-91,2%, lo que puede afectar a tareas sensibles a la precision.
- Requiere hardware con soporte NVFP4 (NVIDIA Blackwell o configuraciones validadas en H200); no es portable a GPUs sin esos kernels.
- Los idiomas soportados no estan documentados en la informacion disponible; no se puede asumir cobertura multilingue amplia.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de sesgo ni de robustez.
- La licencia MIT permite uso comercial, pero el repositorio incluye UPSTREAM_QWEN_LICENSE y NOTICE que deben revisarse y respetarse.
- El recuento de parametros (~35B totales, ~3B activos) proviene del nombre del modelo y no esta verificado; no debe usarse para estimar VRAM sin medir.
- No se dispone de benchmarks estandar de razonamiento, codigo o matematicas para esta variante cuantizada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/ornith-1.5-35b-a3b-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-NVFP4/blob/main/accuracy-by-size.csv
