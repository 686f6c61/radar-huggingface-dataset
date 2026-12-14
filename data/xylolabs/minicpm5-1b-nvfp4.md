# Xylolabs/MiniCPM5-1B-NVFP4

## Resumen

MiniCPM5-1B-NVFP4 es una cuantizacion en formato NVFP4 del modelo openbmb/MiniCPM5-1B, publicada por Xylolabs. No se trata de un modelo entrenado desde cero, sino de una conversion de los pesos originales a precision FP4 de 4 bits mediante la herramienta ModelOpt de NVIDIA, usando cuantizacion OBS/GPTQ en grupos de 16 pesos. El objetivo es reducir el espacio en disco y habilitar aceleracion en hardware Blackwell con kernels nativos W4A4.

El modelo base MiniCPM5-1B pertenece a la familia MiniCPM de OpenBMB, orientada a modelos compactos de un solo billon de parametros para generacion de texto conversacional. Esta version cuantizada mantiene la licencia Apache 2.0 del upstream y esta pensada para despliegues con vLLM sobre GPUs NVIDIA Hopper y Blackwell.

La relevancia de esta ficha radica en que es una publicacion de cuantizacion, no un modelo nuevo: los datos de rendimiento disponibles son metricas de fidelidad respecto al modelo BF16 original (KL divergence y top-1 agreement), no benchmarks de capacidades como MMLU o HumanEval. La informacion sobre arquitectura, entrenamiento e idiomas del modelo base no se detalla en la model card proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de openbmb/MiniCPM5-1B; detalles no disponibles) |
| Parametros totales | 1B (segun nombre del modelo base; no verificado en la model card) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible en esta ficha; el ejemplo de despliegue usa max-model-len 1024 |
| Tipos de cuantizacion | NVFP4 (FP4 de 4 bits), variantes W4A16 y W4A4; grupos de 16 pesos; escalas globales compartidas en proyecciones fusionadas por vLLM |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del upstream) |
| Formato de pesos | safetensors (ModelOpt NVFP4), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. Esta publicacion es una cuantizacion: los pesos de openbmb/MiniCPM5-1B (revision ac83f813ba7d) se convierten a FP4 con ModelOpt, usando OBS/GPTQ en grupos de 16 pesos. Las proyecciones que vLLM fusiona comparten sus escalas FP4 globales. No hay informacion sobre el dataset de calibracion, el numero de tokens de entrenamiento del modelo base ni si este uso RLHF o DPO.

El checkpoint esta pensado para ejecutarse en vLLM 0.34.0 sobre NVIDIA Hopper mediante el kernel `HummingNvFp4LinearKernel`, que realiza GEMM FP4 weight-only con activaciones en BF16 (W4A16). La aceleracion nativa W4A4 requiere hardware NVIDIA Blackwell. En las pruebas del autor, el modelo genero texto coherente en dos prompts greedy, con 8 y 9 tokens coincidentes respectivamente antes de divergir del modelo BF16.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Compatible con transformers y text-generation-inference.
- Compatible con endpoints (tag endpoints_compatible).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Despliegue de bajo coste en GPUs Blackwell: el modelo permite aprovechar kernels W4A4 nativos para servir un modelo de 1B con menor huella de memoria que la version BF16, adecuado para entornos con VRAM limitada.
- Inferencia en produccion con vLLM: se puede lanzar con `vllm serve Xylolabs/MiniCPM5-1B-NVFP4 --quantization modelopt_fp4`, integrandose en pipelines existentes de vLLM sin cambios de codigo.
- Prototipado rapido de asistentes conversacionales: al ser un modelo de 1B y ~1,2 GB en disco, es viable para demos y entornos de desarrollo con recursos modestos.
- Evaluacion de cuantizacion: util para investigadores que comparan la fidelidad de NVFP4 frente a GGUF Q4_K_M u otros formatos en tareas de generacion corta.
- Servicio de texto en edge o nodos con GPU Hopper: el kernel HummingNvFp4LinearKernel permite ejecutar el modelo en A100/H100 con activaciones BF16.
- Base para fine-tuning o destilacion sobre pesos cuantizados: sirve como punto de partida para experimentos que requieran un checkpoint compacto de 1B con licencia Apache 2.0.

## Benchmarks y rendimiento

Los datos publicados son metricas de fidelidad respecto al modelo BF16, no benchmarks de capacidades. La media pondera por igual WikiText-2, chat y texto retenido.

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Media KL | Respuestas greedy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4-W4A16 | 1,185 GB | 0,049090 | 87,37% | 0,056729 | 88,88% | 0,049635 | 87,65% | 0,051818 | 20/33 + 4/7 |
| Xylolabs NVFP4-W4A4 | 1,185 GB | 0,178348 | 76,44% | 0,187053 | 79,51% | 0,172801 | 77,13% | 0,179400 | 19/33 + 4/7 |

Comparativa adicional del autor: W4A16 obtuvo 24/40 con KL media de 0,051818, frente a llama.cpp Q4_K_M con 22/40 y KL media de 0,099265. Los resultados W4A4 usan activaciones FP4 simuladas con las escalas de entrada calibradas. No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB solo para pesos en FP4; el total depende de la longitud de contexto y del overhead de vLLM (KV cache, activaciones).
- GPU recomendadas: NVIDIA Hopper (H100, H200) para W4A16 con `HummingNvFp4LinearKernel`; NVIDIA Blackwell para aceleracion nativa W4A4.
- GPU de consumo: no se confirma compatibilidad con GPUs consumer (RTX 4090, etc.) en la informacion disponible; el autor solo reporta ejecucion en Hopper.
- Opciones de despliegue: vLLM 0.34.0 con `--quantization modelopt_fp4`; transformers. No se menciona soporte de llama.cpp, Ollama o TGI para este formato NVFP4.
- Latencia y throughput: no disponibles. El ejemplo de despliegue usa `--max-model-len 1024`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/MiniCPM5-1B-NVFP4 | 1B | no disponible | NVFP4 (safetensors) | Apache 2.0 | Cuantizacion FP4 para Hopper/Blackwell |
| openbmb/MiniCPM5-1B (base) | 1B | no disponible | BF16 (safetensors) | Apache 2.0 | Modelo original sin cuantizar |
| llama.cpp Q4_K_M (referencia del autor) | 1B | no disponible | GGUF | Apache 2.0 | 22/40 respuestas greedy, KL media 0,099265 |

La comparativa se limita a lo reportado en la model card; no se dispone de datos de otros modelos de 1B (Qwen, Llama, Gemma) en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion, no un modelo nuevo: hereda las limitaciones y sesgos del modelo base MiniCPM5-1B, que no se detallan en la informacion disponible.
- Riesgo de alucinacion: inherente a modelos de lenguaje de 1B; no se han publicado evaluaciones especificas.
- Perdida de fidelidad: W4A16 mantiene un top-1 medio del 87-88% respecto a BF16; W4A4 baja al 76-79%, con divergencia temprana en generacion greedy (8-9 tokens en las pruebas del autor).
- Aceleracion W4A4 solo en Blackwell; en Hopper se ejecuta como weight-only W4A16.
- Compatibilidad limitada: el autor solo verifica vLLM 0.34.0 y transformers; no hay confirmacion de soporte en llama.cpp, Ollama u otros motores para este formato.
- Idiomas soportados no documentados en esta ficha; conviene consultar la model card del upstream.
- Licencia Apache 2.0 permite uso comercial, pero deben conservarse los avisos de atribucion al upstream y a Xylolabs.
- El recuento de parametros no esta verificado en la model card; el tamano de 1B proviene del nombre del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-1B-NVFP4
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Revision upstream fijada: https://huggingface.co/openbmb/MiniCPM5-1B/tree/ac83f813ba7da263c51a9f3ec37c2072597e54af
- Model card upstream: https://huggingface.co/openbmb/MiniCPM5-1B/blob/ac83f813ba7da263c51a9f3ec37c2072597e54af/README.md
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/MiniCPM5-1B-NVFP4/blob/main/BENCHMARKS.md
