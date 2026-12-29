# Xylolabs/Qwen3-30B-A3B-Instruct-2507-NVFP4

## Resumen

Xylolabs/Qwen3-30B-A3B-Instruct-2507-NVFP4 es una cuantización weight-only NVFP4 (W4A16_NVFP4) del modelo Qwen/Qwen3-30B-A3B-Instruct-2507, publicada por Xylolabs en formato safetensors de NVIDIA ModelOpt. Reduce el peso de los shards de 61,067 GB en BF16 a 18,094 GB repartidos en 4 shards, con pesos lineales de atención y de expertos MoE enrutados en FP4 con grupos de 16, mientras que routers, embeddings, normas y lm_head permanecen en BF16/FP32.

El modelo mantiene la arquitectura qwen3_moe (MoE, 30B totales y 3B activos por token) y la licencia Apache 2.0 del modelo base. Su relevancia actual es que permite servir el modelo con una ventana de 32K y ~18,1 GB de pesos en una única GPU de 32 GB (el autor lo valida en una NVIDIA DGX Spark con vLLM), algo inviable con los pesos BF16, manteniendo una fidelidad alta: 93,87% de acuerdo top-1 con BF16 y KL media de 0,02747 sobre 80 ventanas de WikiText-2, 39 de chat y 40 held-out de 512 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_moe (transformer con mezcla de expertos, MoE) |
| Parametros totales | 30B (segun el nombre del modelo base; el recuento de parametros del repo no esta verificado) |
| Parametros activos | 3B (según "A3B" en el nombre del modelo base) |
| Longitud de contexto | 32K en la carga de referencia (`--max-model-len 32768`) |
| Tipos de cuantizacion | Weight-only NVFP4 (W4A16): FP4 con grupos de 16 en atención y expertos MoE enrutados; routers, embeddings, normas y lm_head en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (NVIDIA ModelOpt), 4 shards, 18,094 GB |

## Arquitectura y entrenamiento

El modelo es una cuantización, no un entrenamiento nuevo. La arquitectura del base es qwen3_moe, un transformer con capas de mezcla de expertos (MoE) de 30B parámetros totales y ~3B activos por token. Xylolabs aplica cuantización NVFP4 weight-only con NVIDIA ModelOpt: las matrices lineales de atención y de los expertos MoE enrutados se guardan en FP4 con escala por grupo de 16; los routers, embeddings, normas y lm_head se mantienen en BF16/FP32. En los shards, las capas que vLLM fusiona comparten una única escala (el changelog del 2026-12-22 reemplazó los cuatro shards con esta corrección).

La evaluación de fidelidad del autor usa divergencia KL y acuerdo top-1 frente a BF16 sobre 80 ventanas de WikiText-2, 39 de chat y 40 held-out de 512 tokens, aplicando las escalas que vLLM fusiona. El proceso de cuantización no expone datos de entrenamiento (token, dataset, RLHF/DPO), que hereda del modelo base Qwen3-30B-A3B-Instruct-2507 y no se detallan en la información disponible.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag "conversational").
- Razonamiento y matemáticas: capacidades generales del base Qwen3-30B-A3B-Instruct-2507 (no aparecen mediciones específicas en la información disponible).
- Generación de código: hereda del base; no se detallan benchmarks.
- Tool calling / function calling: soportado por el base de la familia Qwen3 Instruct (no aparece detallado en la model card disponible).
- Agentes y razonamiento multi-paso: la model card propone usarlo con agentes de codificación; también está marcado como endpoints_compatible.
- Multilingüismo: no se detallan idiomas soportados en la información disponible (el base Qwen3 es multilingüe, pero no hay lista concreta).
- Longitud de contexto: ventana de carga de 32K según el quickstart de vLLM.
- Etiquetas think: no se menciona su uso en la model card disponible.

## Casos de uso

- Servicio conversacional en una sola GPU de 32 GB: el modelo cabe con 32K de contexto (18,1 GB de pesos + 3,2 GB de KV cache) en una DGX Spark o GPU equivalente, lo que permite productivizar el 30B-A3B sin clúster.
- Despliegue en vLLM con el backend modelopt: sirve como reemplazo fiel de BF16 (93,87% top-1, KL media 0,02747) en endpoints OpenAI-compatibles del proyecto vllm, útil cuando se requiere la calidad del base y la memoria cuantizada.
- Agente de codificación: la model card incluye un prompt listo para que un agente lance el modelo en vLLM; encaja en workflows tipo asistente de código por su tamaño activo de 3B, que reduce el coste de decodificación por token.
- Chat de contexto largo: con 32K tokens de ventana, es adecuado para análisis de documentos técnicos, resúmenes de repositorios o sesiones multi-turno extensas.
- Evaluación técnica rápida en GPU consumer de gama alta o workstation (24-32 GB): sirve para investigadores que quieren probar el Qwen3-30B-A3B sin recursos de datacenter, aceptando el requisito de memoria en la línea de 32 GB.
- Inferencia en clústeres con memoria compartida CPU/GPU: el quickstart usa `--gpu-memory-utilization 0.8` para dejar memoria al CPU; este patrón es aplicable a nodos tipo DGX Spark donde GPU y CPU comparten memoria.
- Estudios de compresión: el repositorio acompaña benchmarks de fidelidad por tamaño (`BENCHMARKS.md`, `accuracy-by-size.csv`), útil para comparar el impacto de otras cuantizaciones sobre el mismo base.

## Benchmarks y rendimiento

Datos de fidelidad frente a BF16 publicados por el autor (80 ventanas WikiText-2, 39 de chat, 40 held-out de 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 18,09 GB | 0,02448 | 0,03352 | 0,02440 | 0,02747 | 93,87% |

Perplejidad servida en vLLM en NVIDIA DGX Spark:

| Modelo servido | Escalas | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4 | solo pesos | 10,0 | 9,4 |
| BF16 (base) | - | 9,8 | 9,2 |

No se han publicado en la información disponible resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.). Los datos anteriores miden fidelidad de la cuantización contra el BF16 del base, no calidad absoluta.

## Requisitos de hardware

- VRAM estimada: 18,1 GB de pesos; 3,2 GB de caché KV para 32K de contexto; los búferes de vLLM se suman, por lo que el autor recomienda planificar una GPU de 32 GB.
- GPU recomendadas: NVIDIA DGX Spark (validada, vLLM 0.35.0rc1.dev1031). El formato NVFP4 apunta a GPUs NVIDIA compatibles con FP4 (familia Blackwell y equivalentes); no se detallan otras GPUs en la información disponible.
- Consumer GPU: el requisito de ~16-32 GB excluye GPUs de menos VRAM; no hay confirmación de prueba en GPU consumer en la información disponible.
- Despliegue: vLLM con `--quantization modelopt` (comando de referencia: `vllm serve Xylolabs/Qwen3-30B-A3B-Instruct-2507-NVFP4 --quantization modelopt --max-model-len 32768 --gpu-memory-utilization 0.8`). Otras opciones (llama.cpp, Ollama, TGI) no están cubiertas por la información disponible.
- Latencia y throughput: no se detallan en la información disponible; solo se confirma el arranque y la evaluación en DGX Spark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-30B-A3B-Instruct-2507-NVFP4 | 30B totales / 3B activos (base) | 32K en carga de referencia | 93,87% top-1 vs BF16; KL media 0,02747 | apache-2.0 | Hugging Face, 18,09 GB |
| Qwen/Qwen3-30B-A3B-Instruct-2507 (BF16) | 30B totales / 3B activos | no detallado | Referencia (perplejidad 9,8 / 9,2 en DGX Spark) | apache-2.0 | Hugging Face, 61,067 GB |
| NVFP4/Qwen3-30B-A3B-Instruct-2507-FP4 | 30B totales (base) | no detallado | El autor señala que ese archivo guarda escalas separadas en 5.720 grupos que vLLM fusiona y que las métricas reflejan la fusión, no su redondeo | no disponible en la información | Hugging Face |

## Limitaciones y advertencias

- Es una cuantización: el rendimiento de tarea depende del base Qwen3-30B-A3B-Instruct-2507 y no se han publicado benchmarks de tarea para esta versión.
- Pérdida de fidelidad medible: perplejidad de 10,0/9,4 frente a 9,8/9,2 en BF16 y 93,87% de acuerdo top-1 con el original; pequeña degradación en KL y top-1 aceptable para la mayoría de usos, pero verificable en dominios sensibles.
- Requisito de software: usa escalas modelopt; solo se documenta el backend `modelopt` de vLLM (0.35.0rc1.dev1031 o superior usable). Otros motores no están probados según la información disponible.
- Requisito de hardware: FP4 en la práctica exige GPUs NVIDIA con soporte NVFP4; en GPUs sin esa capacidad la conversión o el fallback no están documentados.
- Arquivos reemplazados: el 2026-12-22 se sustituyeron los cuatro shards para compartir escala en capas fusionadas por vLLM; descargas anteriores a esa fecha son incorrectas.
- Idiomas: no se publica lista de idiomas; la cobertura real multilingüe es la del base.
- Licencia: Apache 2.0 (incluye LICENSE, NOTICE y MANIFEST), por lo que el uso comercial está permitido con atribución y avisos; verificar la versión exacta del base referenciada (commit `0d7cf23991f4`).
- Sesgos y alucinaciones: no se documentan análisis específicos; se heredan del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-Instruct-2507-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Guía de la model card: https://modelzoo.xylolabs.com/m/qwen3-30b-a3b-instruct-2507-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio de Xylolabs (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-Instruct-2507-NVFP4/blob/main/BENCHMARKS.md
- CSV de precisión por tamaño: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-Instruct-2507-NVFP4/blob/main/accuracy-by-size.csv
- Otro archivo NVFP4 citado en la card: https://huggingface.co/NVFP4/Qwen3-30B-A3B-Instruct-2507-FP4
