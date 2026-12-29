# Xylolabs/Llama-3.3-70B-Instruct-NVFP4

## Resumen

Llama-3.3-70B-Instruct-NVFP4 es una cuantizacion en formato NVFP4 (4 bits en pesos, 16 bits en activaciones, W4A16) del modelo meta-llama/Llama-3.3-70B-Instruct, publicada por Xylolabs. El objetivo es reducir el peso en disco hasta 42,71 GB para poder servir el modelo de 70.000 millones de parametros en una unica GPU H100 de 80 GB con vLLM, manteniendo una fidelidad alta frente a la version en BF16.

La cuantizacion cubre las 560 capas de atencion y MLP con pesos de 4 bits, mientras que los embeddings, la capa de salida y las normalizaciones permanecen en BF16. El artefacto declara compatibilidad con `compressed-tensors` y con vLLM (versiones 0.34.0 y 0.36.0), e incluye metricas de divergencia KL y acuerdo top-1 frente al modelo original.

Es relevante ahora porque el despliegue de modelos de 70B en produccion sigue limitado por memoria: NVFP4 permite un ahorro sustancial de huella de memoria con una perdida pequena de calidad medible, lo que facilita servir el modelo en una sola H100/H200 sin tensor parallelism.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.3), cuantizado a NVFP4 en capas de atencion y MLP |
| Parametros totales | 70B (modelo base Llama-3.3-70B-Instruct; parametros exactos de la version cuantizada no disponibles) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de despliegue usa `--max-model-len 8192` |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos 4 bits, activaciones 16 bits); embeddings, capa de salida y normas en BF16 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Llama 3.3 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors (9 shards, 42,71 GB), compatible con `compressed-tensors` y vLLM |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.3-70B-Instruct, un transformer decoder-only de 70.000 millones de parametros propiedad de Meta. Xylolabs no reentrena weights: aplica cuantizacion post-entrenamiento en formato NVFP4 (tamano de bloque 4 bits, con activaciones en 16 bits) a las 560 capas de atencion y MLP. Las capas mas sensibles (embeddings, lm_head y normas) se mantienen en BF16 para preservar la calidad.

La cuantizacion se valida frente al original en BF16 usando 80 ventanas de WikiText-2, 41 de chat y 46 held-out de 512 tokens, en PyTorch con las escalas que aplica vLLM. No se dispone de informacion sobre datos de entrenamiento adicionales, RLHF, DPO ni innovaciones de entrenamiento en la informacion proporcionada; el modelo hereda las del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles (heredada del modelo base Instruct).
- Razonamiento, matemeticas y generacion de codigo segun las capacidades del modelo base.
- Soporte de tool calling / function calling y de agentes multi-paso, segun el modelo base.
- Modo "thinking" o vision: no aplicable; el modelo base Llama 3.3 70B es solo texto.
- Capacidades multilingues: no disponibles en la model card.
- Ejecucion en vLLM con el pipeline `text-generation` y `text-generation-inference`/`endpoints_compatible`.

## Casos de uso

- Servicio de chat en produccion en una sola GPU H100/H200: el modelo ocupa 42,7 GB en disco y 2,7 GB de KV cache para 8K tokens, con lo que cabe en 80 GB junto con el overhead de vLLM (~1,8 GB).
- Inferencia a escala con vLLM y tensor parallelism opcional: reduce la huella por GPU permitiendo mayor batch y throughput.
- Agentes y automatizacion de tareas: el modelo base soporta function calling y razonamiento multi-paso; este cuantizado mantiene fidelidad top-1 del 87,8 % respecto a BF16.
- Retrieval-Augmented Generation con contexto de hasta 8K tokens: los KV cache estimados permiten interacciones multi-turno con contexto razonable.
- Evaluacion comparativa de cuantizaciones: la model card incluye metricas KL/perplexity que facilitan comparar NVFP4 con otras cuantizaciones (GGUF, AWQ, GPTQ, etc.).
- Prototipado de aplicaciones LLM en entornos con presupuesto de una GPU: permite correr un 70B Instruct en un unico acelerador profesional.
- Generacion de documentacion tecnica y resumenes: capacidades de texto generales heredadas del modelo base Instruct.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad frente al modelo original en BF16 (divergencia KL y acuerdo top-1), no benchmarks de tarea (MMLU, HumanEval, GSM8K).

| Metrica | Valor |
|---|---|
| Tamano de pesos | 42,71 GB |
| WikiText-2 KL | 0,16359 |
| Chat KL | 0,07016 |
| Held-out KL | 0,14660 |
| Mean KL | 0,12678 |
| Top-1 agreement | 87,80 % |
| Perplexity WikiText-2 (NVFP4, vLLM 0.36.0) | 6,18 (vs 5,50 en BF16) |
| Perplexity Chat | 6,79 (vs 6,95 en BF16) |
| Perplexity Held-out | 7,05 (vs 6,52 en BF16) |

## Requisitos de hardware

- Pesos en disco/VRAM: 42,71 GB (safetensors, 9 shards).
- KV cache para 8192 tokens: ~2,7 GB; overhead de vLLM ~1,8 GB.
- GPU recomendada: NVIDIA H100 (80 GB) o H200 (80 GB); la model card indica explicitamente que el formato arranca en vLLM 0.34.0 y 0.36.0 sobre una H200.
- No cabe en GPUs consumer (RTX 4090 24 GB) sin offload o tensor parallelism adicional.
- Despliegue: vLLM (`vllm serve Xylolabs/Llama-3.3-70B-Instruct-NVFP4 --max-model-len 8192`); soporte de `text-generation-inference` y endpoints compatibles declarados en tags.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: el 2026-12-28 se reemplazaron los 9 shards; los antiguos producian texto no utilizable en vLLM. Descargar la version actual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.3-70B-Instruct-NVFP4 | 70B | no disponible (ejemplo a 8K) | NVFP4 W4A16 | Llama 3.3 Community License | Hugging Face |
| meta-llama/Llama-3.3-70B-Instruct (BF16) | 70B | 128K (segun modelo base) | BF16 | Llama 3.3 Community License | Hugging Face |
| Otras cuantizaciones del mismo base (AWQ/GPTQ/GGUF) | 70B | heredado | 4-bit / 8-bit | Llama 3.3 Community License | Hugging Face |

No se dispone de datos de comparativa directa frente a otras cuantizaciones en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: top-1 agreement del 87,80 % frente a BF16 y perplexities ligeramente superiores en WikiText-2 y held-out.
- Requiere vLLM (probado en 0.34.0 y 0.36.0) y no es compatible con llama.cpp/Ollama en su forma NVFP4; para formatos GGUF habria que recurrir a otras cuantizaciones.
- El 2026-12-28 se reemplazaron todos los shards; versiones anteriores son inutilizables en vLLM.
- Licencia Llama 3.3 Community con Acceptable Use Policy adicional: revisar condiciones para uso comercial.
- Sesgos, alucinaciones y limitaciones linguisticas heredados del modelo base; no hay evaluaciones especificas de esta cuantizacion mas alla de las metricas KL/perplexity.
- Idiomas soportados y contexto maximo exacto no figuran en la model card; el contexto de la cuantizacion puede estar limitado por las restricciones de memoria de la configuracion de servicio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.3-70B-Instruct-NVFP4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/llama-3.3-70b-instruct-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
