# Xylolabs/Qwen3-VL-32B-Instruct-NVFP4

## Resumen

Qwen3-VL-32B-Instruct-NVFP4 es una cuantizacion en formato NVFP4 (W4A16) del modelo multimodal Qwen3-VL-32B-Instruct de Alibaba Qwen, publicada por Xylolabs. El checkpoint emplea el formato `nvfp4-pack-quantized` de la libreria `compressed-tensors` y esta pensado para su despliegue en vLLM sobre GPU con soporte de FP4 en CUDA. El modelo base es un vision-language de 32.000 millones de parametros con arquitectura Qwen3-VL, orientado a tareas de image-text-to-text y conversacion multimodal.

La cuantizacion afecta exclusivamente a las 448 proyecciones del decodificador de lenguaje, cuantizadas en NVFP4 con group size 16, mientras que los 351 tensores del codificador de vision y del proyector, los embeddings de tokens, las capas de normalizacion y `lm_head` se mantienen en BF16. El resultado es un repositorio de 21,86 GB de pesos (frente a los aproximadamente 64 GB del modelo en BF16), con una divergencia media de KL de 0,01753 y un 95,05 % de agreement top-1 respecto al modelo original.

Es relevante ahora porque permite servir un VLM de 32B con contexto de 32.768 tokens en una unica GPU de 48 GB (o incluso en un NVIDIA DGX Spark con memoria compartida), algo inviable con el modelo en BF16, manteniendo una perdida de calidad muy contenida segun las metricas publicadas por el autor. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language Qwen3-VL (decodificador de lenguaje + codificador de vision + proyector multimodal) |
| Parametros totales | 32B (modelo base); recuento de parametros del checkpoint cuantizado sin verificar |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (configuracion recomendada `--max-model-len 32768`; la longitud nativa del modelo base no esta detallada en la informacion disponible) |
| Tipos de cuantizacion | NVFP4 W4A16 params (group size 16) en las 448 proyecciones del decodificador; BF16 en vision encoder, proyector, embeddings, norms y `lm_head` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`compressed-tensors`, esquema `nvfp4-pack-quantized`) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento (PTQ) del modelo Qwen/Qwen3-VL-32B-Instruct (revision `0cfaf48183f5`). La arquitectura subyacente combina un codificador de vision con un decodificador de lenguaje tipo transformer y un proyector multimodal que conecta ambos espacios. El proceso de cuantizacion aplica NVFP4 con group size 16 a las proyecciones lineales del decodificador de lenguaje, manteniendo intactas en BF16 todas las capas sensibles: encoder de vision (351 tensores incluyendo proyector), token embeddings, normalizaciones y `lm_head`. Las capas que vLLM fusiona comparten escala de cuantizacion, lo que garantiza consistencia entre el checkpoint y el kernel de inferencia.

Las metricas de fidelidad publicadas por el autor comparan la salida del modelo NVFP4 frente a la del modelo en BF16 sobre 512 tokens, con 80 ventanas de WikiText-2, 39 de chat y 40 de held-out: KL media de 0,01753, agreement top-1 del 95,05 % y perplexity de 9,9 (WikiText-2) y 8,8 (held-out) frente a 9,6 y 8,7 del BF16. El proceso de entrenamiento original del modelo base (datos, RLHF, DPO u otras etapas) no esta descrito en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multimodal (entrada de imagen y texto combinados, pipeline `image-text-to-text`).
- Comprension de imagenes integrada en el decodificador de lenguaje: descripcion, extraccion de informacion visual y razonamiento sobre contenido grafico.
- Instrucciones y formato conversacional (variante Instruct del modelo base).
- Mantiene intactos en BF16 los modulos de vision, por lo que no se degrada la parte visual por la cuantizacion.
- Contexto de hasta 32.768 tokens en la configuracion servida con vLLM.
- Despliegue compatible con vLLM y kernels CUDA FP4; no se documenta compatibilidad con llama.cpp, Ollama u otras herramientas en la informacion disponible.
- Tool calling y function calling: no documentado en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo procesa imagenes adjuntas por el usuario (capturas de error, productos, documentos) junto con el historial de conversacion, con ventana de 32K tokens para mantener contexto de sesiones largas.
- Analisis de documentos escaneados en pipelines internos: extraccion de texto e interpretacion de graficos y tablas en imagenes, servido en una GPU de 48 GB para uso concurrente.
- Automatizacion de QA visual sobre aplicaciones: ingesta de capturas de pantalla en CI para detectar regresiones visuales y describir diferencias en lenguaje natural.
- Generacion de descripciones y metadatos para catalogos de imagen: procesamiento por lotes en vLLM con throughput alto gracias a la reduccion de pesos a 21,86 GB.
- Asistente de accesibilidad: sintesis de descripciones detalladas de contenido visual para entornos con poca memoria, usando el kernel FP4 en GPU Blackwell o DGX Spark.
- Prototipado de agentes multimodales en el puesto de trabajo: un solo DGX Spark puede servir el modelo para experimentacion con entrada de imagen y texto, dejando memoria al sistema via `--gpu-memory-utilization 0.8`.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion respecto al modelo base en BF16 (512 tokens, escalas aplicadas por vLLM):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 21,86 GB | 0,01936 | 0,01789 | 0,01536 | 0,01753 | 95,05 % |

Perplexity servida en vLLM sobre NVIDIA DGX Spark:

| Servido en vLLM | Redondeo | Perplexity WikiText-2 | Perplexity held-out |
|---|---|---:|---:|
| Xylolabs NVFP4 | solo pesos | 9,9 | 8,8 |
| BF16 | - | 9,6 | 8,7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, MMMU, etc.) en la informacion disponible. Las cifras anteriores miden unicamente la fidelidad de la cuantizacion frente al modelo original.

## Requisitos de hardware

- VRAM estimada: 21,9 GB de pesos mas 8,6 GB de cache KV para un contexto de 32K, mas los buffers de vLLM; el autor recomienda planificar una GPU de 48 GB.
- GPU recomendadas: NVIDIA DGX Spark (entorno de referencia de las pruebas), GPUs con soporte nativo FP4 (serie Blackwell, p. ej. B200/B100) y, para ejercitar el kernel NVFP4, CUDA con accesibilidad a ese formato.
- Compatibilidad con consumer GPU: no documentada en la informacion disponible; el tamano de 48 GB proyectado excluye las RTX de 24 GB de gama consumidor.
- Despliegue: vLLM 0.35.0rc1.dev1031 (comando de referencia: `vllm serve Xylolabs/Qwen3-VL-32B-Instruct-NVFP4 --dtype bfloat16 --max-model-len 32768 --gpu-memory-utilization 0.8`), con `compressed-tensors` como libreria de carga. No se documenta compatibilidad con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de revision: el 2026-12-23 se reemplazaron los cinco shards de pesos; si la descarga es anterior, hay que volver a descargar el checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Calidad vs BF16 | Licencia |
|---|---|---:|---|---|---|
| Xylolabs/Qwen3-VL-32B-Instruct-NVFP4 | 32B | 32K (configurado) | NVFP4 W4A16, 21,86 GB | KL 0,01753, top-1 95,05 % | Apache 2.0 |
| Qwen/Qwen3-VL-32B-Instruct (BF16) | 32B | Hasta 32K recomendado | Sin cuantizar (~64 GB) | Referencia | Apache 2.0 |
| Xylolabs/Qwen3-VL-8B-Instruct-NVFP4 | 8B | No disponible en la ficha | NVFP4 | No disponible en la ficha | Apache 2.0 |
| Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4 | 30B MoE (A3B activos) | No disponible en la ficha | NVFP4 | No disponible en la ficha | Apache 2.0 |

Los dos ultimos pertenecen a la misma familia NVFP4 publicada por Xylolabs; sus metricas de fidelidad y requisitos de contexto no se detallan en la informacion disponible para esta ficha.

## Limitaciones y advertencias

- La cuantizacion introduce una perdida medible de calidad: perplexity de 9,9 frente a 9,6 en WikiText-2 y top-1 agreement del 95,05 % frente al BF16; aplicar tests propios por dominio antes de produccion.
- La calidad se evalua solo frente al modelo base; no hay benchmarks de tareas publicados que permitan comparar contra otros VLM.
- El soporte NP4 depende de vLLM y de kernels CUDA con FP4; en hardware sin soporte NVFP4 el despliegue puede no ser funcional o requerir rutas alternativas no documentadas.
- Los pesos se actualizaron el 2026-12-23; descargas anteriores no son compatibles con la version actual (escalas compartidas en capas fusionadas por vLLM).
- La longitud de contexto nativa del modelo base mas alla de los 32K configurados no se detalla en la informacion disponible.
- Sesgos conocidos: heredados del modelo Qwen3-VL-32B-Instruct; no se documentan en la ficha revisada.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; el modelo base mantiene el riesgo tipico de los VLM en preguntas abiertas sobre contenido visual.
- Idiomas soportados no listados en la ficha; hereda los del modelo base, que no se especifican aqui.
- Licencia Apache 2.0: permite uso comercial, redistribucion y modificacion, con obligacion de conservar avisos de licencia y NOTICE; no hay restricciones comerciales adicionales documentadas.
- Advertencias de produccion: el checkpoint se publica con 370 descargas y 0 likes, con mantenimiento reciente; validar estabilidad de las revisiones y fijar el hash del commit en los despliegues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-32B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-32b-instruct-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-VL-32B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3-VL-32B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
- Checkpoints relacionados:
  - https://huggingface.co/Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4
  - https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-NVFP4
  - https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-NVFP4
  - https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-NVFP4
