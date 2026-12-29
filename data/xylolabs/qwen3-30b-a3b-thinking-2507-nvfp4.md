# Xylolabs/Qwen3-30B-A3B-Thinking-2507-NVFP4

## Resumen

Xylolabs/Qwen3-30B-A3B-Thinking-2507-NVFP4 es una cuantizacion NVFP4 (formato W4A16 de NVIDIA ModelOpt) del modelo Qwen/Qwen3-30B-A3B-Thinking-2507, un transformer MoE de Qwen con 30.000 millones de parametros totales y unos 3.000 millones activos por token. El trabajo lo publica la cuenta Xylolabs, que reduce el modelo original de 61,07 GB en BF16 a 18,09 GB repartidos en cuatro shards de safetensors, manteniendo en BF16 exacto las embeddings, la `lm_head`, las capas RMSNorm y las 48 puertas de router de los expertos MoE.

La relevancia practica es directa: el modelo cuantizado cabe en una GPU de 32 GB (los pesos ocupan 18,1 GB y la cache para 32K de contexto unos 3,2 GB), lo que permite servir un modelo de razonamiento de 30B en hardware de gama prosumer como una NVIDIA DGX Spark o una RTX 5090. La cuantizacion afecta a los 18.624 pesos lineales de atencion y de expertos MoE, que pasan a 4 bits E2M1 con micro-escalas E4M3 de grupo 16, con una perdida de fidelidad frente a BF16 de KL media 0,02391 y una concordancia top-1 del 94,15% sobre ventanas de 512 tokens.

Se distribuye bajo licencia Apache 2.0, igual que el modelo base, y se carga en vLLM con el backend `modelopt_fp4`. La copia ha sido actualizada el 28 de diciembre de 2026, tras reemplazar los cuatro shards el 23 de diciembre para unificar las escalas de las capas que vLLM fusiona.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe) |
| Parametros totales | 30B (modelo base); el recuento de parametros del repo no esta verificado |
| Parametros activos | Aproximadamente 3B (segun la nomenclatura A3B del modelo base) |
| Longitud de contexto | 32.768 tokens (valor recomendado en el quickstart de vLLM); la longitud nativa del modelo base no se detalla en la informacion disponible |
| Tipos de cuantizacion | NVFP4 W4A16 (ModelOpt): pesos lineales de atencion y expertos MoE en 4 bits E2M1 con micro-escalas E4M3 y `group_size=16`; embeddings, `lm_head`, RMSNorm y puertas de router MoE en BF16 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, 18,09 GB totales) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de Qwen/Qwen3-30B-A3B-Thinking-2507, un transformer con mezcla de expertos (MoE) de la familia Qwen3 en su variante "Thinking" con fecha 2507. La arquitectura `qwen3_moe` combina bloques de atencion con capas de expertos dispersos y 48 puertas de router, que en esta version se conservan en BF16 para no degradar el enrutamiento. La cuantizacion se aplica a los 18.624 pesos lineales de atencion y de expertos: todos pasan a 4 bits E2M1 con micro-escalas E4M3 por grupo de 16 elementos, un formato que NVIDIA define para acelerar la inferencia en GPUs Blackwell mediante tensor cores FP4.

No se detalla en la informacion disponible el dataset de entrenamiento del modelo base (numero de tokens, composicion, fases de RLHF o DPO). Si se documenta el proceso de cuantizacion: realizada con NVIDIA ModelOpt, con medicion de deriva frente a BF16 sobre 80 ventanas de WikiText-2, 39 ventanas de chat y 40 ventanas held-out de 512 tokens, usando las escalas que aplica vLLM en inferencia. El 23 de diciembre de 2026 se reemplazaron los cuatro shards para que las capas que vLLM fusiona compartan una unica escala. La model card tambien apunta que el archivo FP4 de otra cuenta almacena escalas separadas en 5.711 grupos de capa que vLLM fusiona, por lo que sus metricas reflejan el comportamiento de vLLM sobre ese archivo y no la calidad de su redondeo.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (el modelo base es la variante Thinking con etiquetas think en la salida).
- Resolucion de problemas complejos con cadenas de razonamiento largas, apropiadas para matematicas, logica y tareas analiticas.
- Generacion de codigo y soporte de instrucciones tecnicas, heredado del modelo base Qwen3.
- Compatibilidad con el parser de razonamiento `qwen3` en vLLM (`--reasoning-parser qwen3`), que separa el bloque de pensamiento de la respuesta final.
- Conversacion multi-turno (pipeline `text-generation` etiquetado como `conversational`).
- Soporte multilingue: heredado del modelo base, aunque los idiomas concretos no estan listados en la informacion proporcionada.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y carga estandar en transformers/vLLM.

## Casos de uso

- Razonamiento matemático y analitico en produccion: el modo thinking permite descomponer problemas de varios pasos; el modelo cuantizado ocupa 18,1 GB, de modo que se puede servir en una unica GPU de 32 GB con contexto de 32K.
- Asistente de programacion con contexto largo: con 32.768 tokens de ventana se pueden cargar varios ficheros junto con el historial de conversacion para tareas de refactorizacion o revision de codigo.
- Atencion al cliente compleja: conversaciones multi-turno con parser de razonamiento `qwen3` para separar el razonamiento interno de la respuesta visible al usuario final.
- Agentes y flujos multi-paso: el modelo base Qwen3 es compatible con tool calling y agentes; en esta version el backend de vLLM expone el modelo como endpoint `chat/completions` integrable en orquestadores.
- Inferencia local en estaciones de trabajo: el quickstart documentado funciona en una NVIDIA DGX Spark con `--gpu-memory-utilization 0.8`, lo que permite razonamiento de 30B en hardware de escritorio.
- Evaluacion de cuantizacion y despliegue: sirve como referencia reproducible para comparar deriva frente a BF16 (KL media 0,02391, top-1 94,15%) antes de adoptar NVFP4 en produccion.
- Procesamiento por lotes de documentos tecnicos: 32K de contexto y modo thinking para clasificacion, extraccion y sintesis de informes largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se documentan metricas de fidelidad de la cuantizacion frente al modelo base en BF16:

| Quant | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 18,09 GB | 0,02191 | 0,02526 | 0,02456 | 0,02391 | 94,15% |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 10,1 | 9,3 |
| BF16, NVIDIA DGX Spark | - | 9,8 | 9,2 |

Las metricas KL se calculan sobre 80 ventanas de WikiText-2, 39 de chat y 40 held-out de 512 tokens, usando las escalas que aplica vLLM. No se comparan en la model card con otros modelos de la misma categoria (solo con el BF16 de referencia).

## Requisitos de hardware

- VRAM estimada: 18,1 GB de pesos mas 3,2 GB de cache para 32K de contexto, mas los buffers de vLLM; la model card recomienda planificar una GPU de 32 GB.
- GPU documentada: NVIDIA DGX Spark (memoria compartida CPU-GPU; el quickstart usa `--gpu-memory-utilization 0.8` para reservar memoria a la CPU).
- Aceleracion NVFP4: requiere soporte de FP4 en el backend de vLLM (`modelopt_fp4`); vLLM 0.35.0rc1.dev1031 es la version donde se documento el arranque.
- Cabe en GPU de consumo de gama alta con 32 GB o mas (por ejemplo, RTX 5090); no cabe en GPUs de 24 GB sin reducir contexto o fuera de este formato.
- Opciones de despliegue: vLLM (verificado), compatible con transformers segun la libreria declarada; llama.cpp, Ollama y TGI no estan confirmados para NVFP4 en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Tamano en disco |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-30B-A3B-Thinking-2507-NVFP4 | 30B totales / ~3B activos | 32K documentado | NVFP4 W4A16 | Apache 2.0 | 18,09 GB |
| Qwen/Qwen3-30B-A3B-Thinking-2507 (BF16) | 30B totales / ~3B activos | no detallado en la info disponible | BF16 | Apache 2.0 | 61,07 GB |
| NVFP4/Qwen3-30B-A3B-Thinking-2507-FP4 | 30B totales / ~3B activos | no detallado | FP4 (escalas separadas en 5.711 grupos) | no disponible | no disponible |

La diferencia con el BF16 original es la reduccion de 61,07 GB a 18,09 GB con una KL media de 0,02391 y top-1 del 94,15%. Frente al archivo FP4 de la cuenta NVFP4, la model card indica solo que aquel almacena escalas separadas en 5.711 grupos que vLLM fusiona; no se ofrece comparativa de calidad entre ambos. No hay mas modelos comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: inherente al modelo base y acentuado por el modo thinking; conviene validar salidas en tareas factuales.
- Deriva de cuantizacion: la perplejidad en WikiText-2 sube de 9,8 (BF16) a 10,1 con NVFP4; usar la version cuantizada cuando la precision no sea critica.
- El modelo es la variante Thinking con etiquetas think; en produccion hay que usar el parser `qwen3` de vLLM para separar razonamiento y respuesta, y evitar que el bloque de pensamiento se filtre al usuario.
- La cuantizacion NVFP4 depende de hardware con soporte de FP4 y de un backend de vLLM especifico (`modelopt_fp4`); no se garantiza funcionamiento en otros runtimes.
- Licencia Apache 2.0: uso comercial permitido con atribucion y sin restricciones adicionales de la familia Qwen; verificar el aviso de derechos de Qwen.
- Los shards fueron reemplazados el 23 de diciembre de 2026; descargar de nuevo si la copia es anterior, porque las escalas de las capas fusionadas por vLLM han cambiado.
- Idiomas concretos y contexto nativo del modelo base no estan documentados en la informacion disponible; asumir cobertura multilingue de Qwen3 requiere verificacion propia.
- Sin datos de latencia, throughput ni benchmarks de calidad de tarea (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-Thinking-2507-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
- Guia del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3-30b-a3b-thinking-2507-nvfp4/
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Repositorio de Xylolabs con assets: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-Thinking-2507-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-Thinking-2507-NVFP4/blob/main/accuracy-by-size.csv
- Archivo FP4 alternativo comparado: https://huggingface.co/NVFP4/Qwen3-30B-A3B-Thinking-2507-FP4
