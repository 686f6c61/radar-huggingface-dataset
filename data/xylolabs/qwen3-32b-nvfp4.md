# Xylolabs/Qwen3-32B-NVFP4

## Resumen

Xylolabs/Qwen3-32B-NVFP4 es una version cuantizada en formato NVFP4 del modelo Qwen/Qwen3-32B, publicada por Xylolabs. Se trata de un checkpoint de generacion de texto de 32B parametros (arquitectura Qwen3, tipo transformer denso) cuyos pesos han sido convertidos a 4 bits en punto flotante NVFP4 mediante ModelOpt con el esquema W4A16, manteniendo en BF16 las capas `embed_tokens`, `lm_head` y las layer norms. El repositorio ocupa 20,666 GB repartidos en 5 shards en formato safetensors.

El modelo resuelve el problema de desplegar un LLM de 32B en GPUs con VRAM limitada: frente a los aproximadamente 64 GB que exigiria el checkpoint BF16 original, esta version reduce el peso a ~20,7 GB con una perdida de fidelidad medida muy baja (KL de 0,048747 en WikiText-2 y 90,72 % de acuerdo top-1 respecto a BF16). Es relevante ahora porque NVFP4 es el formato nativo de las GPUs Blackwell de NVIDIA (H200/B200), donde permite acelerar la inferencia manteniendo la precision cercana al modelo original.

La ficha se basa en la informacion publicada en la model card y en los metadatos de Hugging Face. No se dispone de datos de entrenamiento propios del modelo base ni de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantizado en NVFP4 con ModelOpt (W4A16) |
| Parametros totales | 32B (modelo base Qwen/Qwen3-32B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 (W4A16, pesos 4 bits, activaciones 16 bits); `embed_tokens`, `lm_head` y layer norms en BF16 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards, 20,666 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint Qwen/Qwen3-32B (revision `9216db5781bf21249d130ec9da846c4624c16137`), un transformer denso de 32B parametros. La cuantizacion se ha realizado con ModelOpt en el esquema W4A16_NVFP4: los pesos lineales se almacenan en 4 bits con formato NVFP4 (punto flotante de 4 bits con escalado por bloque, disenado para las unidades tensor de las GPUs Blackwell de NVIDIA), mientras que las activaciones se mantienen en 16 bits. Las capas `embed_tokens`, `lm_head` y las layer norms se conservan en BF16 para no degradar la entrada/salida del modelo.

No se dispone de informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF/DPO o tecnicas de razonamiento) mas alla de la referencia a la model card original de Qwen/Qwen3-32B. La cuantizacion no implica reentrenamiento: es una conversion post-entrenamiento cuyos efectos se miden mediante divergencia KL y acuerdo top-1 frente al modelo BF16.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo y matematicas: capacidades heredadas del modelo base Qwen3-32B; no se detallan en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento (thinking): no disponible en la informacion proporcionada.
- Compatible con `text-generation-inference` y `endpoints_compatible` segun los tags del repositorio.

## Casos de uso

- Despliegue de un LLM de 32B en una unica GPU con 24-32 GB de VRAM: al ocupar 20,666 GB en pesos, el checkpoint cabe en GPUs como RTX 4090 (24 GB) o L4 (24 GB) con cuantizacion NVFP4, algo inviable con el BF16 original (~64 GB). Adecuado para entornos con presupuesto de memoria ajustado.
- Inferencia acelerada en GPUs Blackwell (B200/GB200) o Hopper con soporte NVFP4: el formato NVFP4 aprovecha las unidades tensor de 4 bits, reduciendo el ancho de banda de memoria y aumentando el throughput frente a BF16.
- Servicio de generacion de texto conversacional en produccion: el modelo se integra en TGI (`text-generation-inference`) y en endpoints compatibles, permitiendo servir un asistente de chat con la calidad de Qwen3-32B a menor coste de VRAM.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv` con metricas KL y top-1, utiles para investigadores que comparan esquemas de cuantizacion (NVFP4, GPTQ, AWQ) sobre el mismo modelo base.
- Fine-tuning ligero o LoRA sobre el modelo cuantizado: al reducir el peso a ~20,7 GB, es posible cargar el modelo y adaptadores en GPUs de 24-48 GB, aunque la cuantizacion W4A16 limita el entrenamiento completo.
- Prototipado de pipelines de razonamiento y generacion de codigo: el modelo hereda las capacidades de Qwen3-32B; se usaria como backend de un asistente de programacion o de un pipeline de analisis de texto, siempre que el hardware soporte NVFP4.
- Benchmarking de hardware: util para medir el rendimiento real de kernels NVFP4 en distintas GPUs (H200, B200) frente a BF16, dado que el autor publica comparativas de precision por tamano de checkpoint.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion medidas en NVIDIA H200 (PyTorch, `transformers 5.27.0`, W4A16) frente a BF16:

| Metrica | Xylolabs NVFP4 | BF16 (referencia) |
|---|---|---|
| Tamano | 20,666 GB | ~64 GB (no indicado) |
| WikiText-2 KL | 0,048747 | 0 (referencia) |
| WikiText-2 top-1 | 90,72 % | 100 % (referencia) |
| Chat KL | 0,036234 | 0 (referencia) |
| Chat top-1 | 94,07 % | 100 % (referencia) |
| Held-out KL | 0,030479 | 0 (referencia) |
| Held-out top-1 | 92,92 % | 100 % (referencia) |
| Answer check | 38/40 | 39/40 (0 regresiones, 1 casi empate) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las metricas anteriores miden la divergencia respecto al modelo BF16, no la calidad absoluta del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: ~20,7 GB solo en pesos; con overhead de activaciones y KV cache, se recomienda al menos 24 GB para contextos cortos y 32-48 GB para contextos largos.
- GPU recomendadas: NVIDIA H200 y B200/GB200 (soporte nativo NVFP4); en Hopper (H100) el formato puede requerir emulacion o no estar soportado de forma nativa segun la version de las librerias.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) para contextos moderados, siempre que el runtime soporte NVFP4; en GPUs sin soporte NVFP4 nativo la inferencia puede degradarse o no funcionar.
- Opciones de despliegue: `transformers` (libreria declarada), `text-generation-inference` (tag del repo), endpoints compatibles; no se mencionan llama.cpp, Ollama ni vLLM en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-32B-NVFP4 | 32B | No disponible | NVFP4 (W4A16), 20,666 GB | Apache 2.0 | Hugging Face (94 descargas, 0 likes) |
| Qwen/Qwen3-32B (BF16) | 32B | No disponible | BF16, ~64 GB | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3-32B (GPTQ/AWQ) | 32B | No disponible | 4 bits (GPTQ/AWQ) | Apache 2.0 | No verificadas en la informacion proporcionada |

La comparativa se limita al modelo base y a cuantizaciones alternativas no verificadas en esta ficha. No se dispone de datos de rendimiento de terceros para comparar con rigor.

## Limitaciones y advertencias

- La cuantizacion introduce una perdida de fidelidad medible: KL de 0,048747 en WikiText-2 y 90,72 % de acuerdo top-1 frente a BF16; en tareas sensibles a precision puede haber degradacion adicional no capturada por estas metricas.
- El formato NVFP4 requiere hardware y librerias compatibles (GPUs Blackwell, versiones recientes de ModelOpt/TensorRT-LLM o transformers con soporte NVFP4); en GPUs sin soporte nativo puede no ejecutarse o hacerlo con bajo rendimiento.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion para esta cuantizacion; el modelo hereda las limitaciones del base Qwen3-32B.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no se detallan en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse los avisos de `LICENSE` y `NOTICE` del repositorio y la licencia del modelo base.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el; el tamano real del repo es 20,7 GB.
- El repositorio tiene muy poca traccion (94 descargas, 0 likes) y fue creado en diciembre de 2026; no hay evidencia de validacion independiente en produccion.
- La model card no documenta el proceso de cuantizacion paso a paso ni las versiones exactas de ModelOpt utilizadas, lo que dificulta la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-32B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-32B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3-32B-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Grafica de KL medio: https://huggingface.co/Xylolabs/Qwen3-32B-NVFP4/resolve/main/accuracy-mean-kl-dark.png
- Grafica de top-1: https://huggingface.co/Xylolabs/Qwen3-32B-NVFP4/resolve/main/accuracy-top1-dark.png
