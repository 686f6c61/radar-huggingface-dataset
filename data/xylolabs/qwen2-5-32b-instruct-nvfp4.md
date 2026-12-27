# Xylolabs/Qwen2.5-32B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen2.5-32B-Instruct-NVFP4 es una version cuantizada en NVFP4 (W4A16) del modelo Qwen2.5-32B-Instruct de Alibaba, publicada por Xylolabs el 13 de diciembre de 2026. La cuantizacion se ha realizado con ModelOpt de NVIDIA y reduce el peso del modelo a 20,67 GB en cinco shards, manteniendo `embed_tokens`, `lm_head` y las layer norms en BF16. El objetivo es ejecutar un modelo denso de 32B parametros en hardware con memoria limitada, como una NVIDIA DGX Spark, con una degradacion de precision medida y acotada.

La relevancia de esta ficha radica en que demuestra una ruta de despliegue lista para produccion en vLLM con cuantizacion de 4 bits soportada de forma nativa (`--quantization modelopt_fp4`), con datos de fidelidad frente al modelo BF16 original (divergencia KL y acuerdo top-1 sobre ventanas de 512 tokens). Es una cuantizacion de pesos con activaciones en BF16 (W4A16), no una cuantizacion de activaciones.

El modelo base, Qwen2.5-32B-Instruct, es un transformer denso de la familia Qwen2.5 con licencia Apache 2.0, orientado a generacion de texto, razonamiento, codigo y conversacion multi-turno. Esta version hereda sus capacidades y su licencia, y anade la restriccion de ejecutarse sobre kernels NVFP4 en GPUs NVIDIA compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2, Qwen2.5-32B-Instruct) |
| Parametros totales | 32B (modelo base); numero exacto de parametros de esta version no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun el comando de despliegue documentado) |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos en 4 bits, activaciones y capas indicadas en BF16) via ModelOpt |
| Idiomas soportados | no disponibles en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards, 20,67 GB) |

## Arquitectura y entrenamiento

Esta ficha corresponde a un proceso de cuantizacion, no a un entrenamiento desde cero. El modelo es un transformer denso de 32B parametros con atencion completa y la arquitectura Qwen2 (RMSNorm, RoPE, MLP con SwiGLU), tomado del checkpoint `Qwen/Qwen2.5-32B-Instruct` en la revision `5ede1c97bbab6ce5cda5812749b4c0bdf79b18dd`. La cuantizacion se ha hecho con ModelOpt en el esquema `W4A16_NVFP4`: los pesos lineales se almacenan en NVFP4 (4 bits con escalas por bloque), mientras que `embed_tokens`, `lm_head` y las layer norms se conservan en BF16. Las capas que vLLM fusiona comparten una misma escala, segun la nota del changelog del 23 de diciembre de 2026.

No se dispone de datos de entrenamiento del modelo base (numero de tokens, composicion del corpus, uso de RLHF o DPO) en la informacion proporcionada. El autor documenta unicamente el proceso de cuantizacion y la evaluacion de fidelidad frente al BF16, incluida la dependencia de la version de vLLM (0.35.0rc1.dev1031) y de las escalas que aplica en tiempo de inferencia.

## Capacidades

- Generacion de texto conversacional y multi-turno, heredada de Qwen2.5-32B-Instruct.
- Razonamiento y resolucion de problemas de matematicas y logica (capacidades del modelo base, sin verificar en esta ficha).
- Generacion y comprension de codigo (capacidades del modelo base, sin verificar en esta ficha).
- Soporte de contextos largos de hasta 32.768 tokens segun la configuracion documentada de vLLM.
- Compatible con `text-generation-inference` y `endpoints_compatible` segun las etiquetas del repositorio.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para esta version cuantizada; procede verificar la card del modelo base.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Asistente conversacional de 32B self-hosted: desplegado en vLLM con `--quantization modelopt_fp4` y ventana de 32K, permite mantener conversaciones multi-turno con una fidelidad frente al BF16 medible (acuerdo top-1 del 93,34% y KL media de 0,03923), util cuando se requiere un modelo de gama 32B en una GPU con memoria limitada.
- Generacion de codigo y tareas de programacion asistida: el modelo base Qwen2.5-32B-Instruct esta orientado a tareas de codigo y razonamiento; esta version reduce el footprint a 20,67 GB para encajar en nodos donde el BF16 (unos 64 GB en pesos) no cabe.
- Analisis de documentos largos: con 32.768 tokens de contexto configurados en vLLM, sirve para resumen, extraccion y pregunta-respuesta sobre documentos extensos de forma local.
- Despliegue en borde NVIDIA: pensado para una NVIDIA DGX Spark con `--gpu-memory-utilization 0.8`, donde memoria compartida con la CPU permite ejecutar el modelo cuantizado sin GPU dedicada de gama alta.
- Investigacion sobre cuantizacion: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv` con datos de KL, perplexity y acuerdo top-1 sobre WikiText-2 y conjuntos de chat, lo que permite estudiar la calidad frente al tamano de fichero.
- Generacion de texto por lotes en vLLM: la cuantizacion de pesos reduce el ancho de banda de memoria por token generado, aumentando el throughput en escenarios sensibles al coste de memoria.
- Integracion en pipelines con `text-generation-inference`: el repositorio declara compatibilidad con TGI y endpoints compatibles, por lo que puede conectarse a frontales tipo API OpenAI (la compatibilidad concreta con TGI no se detalla en la card).

## Benchmarks y rendimiento

Los datos disponibles son de fidelidad frente al modelo BF16, no de tareas estandar (MMLU, HumanEval, GSM8K).

| Metrica | Xylolabs NVFP4 (W4A16) | BF16 (referencia) |
|---|---:|---:|
| Tamano de pesos | 20,67 GB | no indicado |
| Divergencia KL WikiText-2 (80 ventanas de 512 tokens) | 0,05132 | 0 |
| Divergencia KL chat (39 ventanas de 512 tokens) | 0,05074 | 0 |
| Divergencia KL held-out (40 ventanas de 512 tokens) | 0,01564 | 0 |
| KL media | 0,03923 | 0 |
| Acuerdo top-1 | 93,34% | 100% |
| Respuestas correctas | 7/7 | 7/7 |
| Perplexity WikiText-2 (vLLM, DGX Spark, weights only) | 5,0 | 4,6 |
| Perplexity held-out (vLLM, DGX Spark) | 8,3 | 8,3 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u similares) en la informacion disponible.

## Requisitos de hardware

- Tamano de pesos: 20,67 GB en 5 shards safetensors; el repo ocupa 20,7 GB.
- VRAM estimada para inferencia: aproximadamente 20,7 GB solo para pesos, mas cache KV y overhead de vLLM. Con 32.768 tokens de contexto, la cache KV anade una cantidad significativa de memoria no cuantificada en la card.
- GPU recomendadas: NVIDIA DGX Spark (hardware de referencia en el que el autor ha validado el arranque). Cualquier GPU NVIDIA con soporte de NVFP4 se asume compatible, pero la informacion disponible no lista modelos concretos.
- Cabe en GPU de consumo: no disponible. La cuantizacion NVFP4 requiere kernels especificos y no hay datos de compatibilidad con GPUs de consumo en la information proporcionada.
- Opciones de despliegue: vLLM 0.35.0rc1.dev1031 con `--quantization modelopt_fp4`; la card declara compatibilidad con `text-generation-inference` y `endpoints_compatible`. llama.cpp y Ollama no estan soportados, ya que el formato de cuantizacion es NVFP4 de ModelOpt.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs/Qwen2.5-32B-Instruct-NVFP4 | 32B | 32K | NVFP4 W4A16 (20,67 GB) | Apache 2.0 | Hugging Face, vLLM |
| Qwen/Qwen2.5-32B-Instruct | 32B | 32K | BF16 (no disponible en la informacion) | Apache 2.0 | Hugging Face |
| Qwen2.5-32B-Instruct en AWQ/GPTQ de terceros | 32B | 32K | 4 bits (AWQ/GPTQ) | Apache 2.0 | Hugging Face (no verificado) |
| Otros modelos 30B-35B de la familia Qwen2.5 | no disponible | no disponible | no disponible | Apache 2.0 | no disponible |

No se han encontrado modelos comparables de terceros en la informacion proporcionada; las filas corresponden a variantes del mismo modelo base.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: KL media de 0,03923 y acuerdo top-1 del 93,34% sobre ventanas de 512 tokens, con perplexity WikiText-2 de 5,0 frente a 4,6 en BF16.
- Los benchmarks publicados son de fidelidad frente al BF16, no de tareas estandar; no hay evidencia directa de rendimiento en MMLU, codigo o matematicas para esta version.
- Requiere kernels NVFP4 y una version de vLLM concreta (0.35.0rc1.dev1031) que aplique las escalas esperadas; versiones distintas pueden degradar la precision.
- Los cinco shards se reemplazaron el 23 de diciembre de 2026; descargas anteriores deben repetirse para tener escalas compartidas correctas en capas fusionadas.
- Riesgo de alucinacion y sesgos del modelo base: no se detalla en la informacion disponible.
- Idiomas soportados no documentados en esta ficha.
- Licencia Apache 2.0: uso comercial permitido, sujeto a los avisos NOTICE y LICENSE del repositorio.
- No es compatible con formatos GGUF, Ollama ni llama.cpp, lo que impide su uso en runtimes de CPU o Apple Silicon.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-32B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Guia de ejecucion de Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-32b-instruct-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Benchmarks del autor: https://huggingface.co/Xylolabs/Qwen2.5-32B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- Datos de precision por tamano: https://huggingface.co/Xylolabs/Qwen2.5-32B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Revision del modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct/tree/5ede1c97bbab6ce5cda5812749b4c0bdf79b18dd
