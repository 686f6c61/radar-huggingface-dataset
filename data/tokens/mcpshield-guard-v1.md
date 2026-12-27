# tokens/mcpshield-guard-v1

## Resumen

MCPShield Guard v1 es un clasificador binario de secuencias compacto, calibrado y publicado bajo licencia Apache-2.0, desarrollado por el usuario `tokens`. Está afinado a partir del encoder `jhu-clsp/ettin-encoder-68m` y tiene como objetivo detectar inyecciones de prompt, inyecciones indirectas en flujos agénticos y envenenamiento de herramientas MCP (Model Context Protocol). Su tamaño de 68 millones de parámetros y su exportación a ONNX lo hacen apto para su despliegue como guardrail de baja latencia en pipelines de agentes.

El modelo se distingue por su calibración explícita: aplica temperature scaling con `T = 2.45` sobre un conjunto de calibración de 1.043 muestras, fijando un umbral operativo de 0.9205 orientado a mantener una tasa de falsos positivos sobre tráfico benigno inferior al 1%. En la partición de test con plantillas no vistas alcanza un ROC-AUC de 0.9940 con un 0.29% de FPR benigno y una tasa de detección del 83.26%, mientras que en el conjunto holdout `locked_vault` logra un ROC-AUC de 0.9966 y un 0.00% de FPR.

Es relevante ahora porque el ecosistema MCP y los agentes basados en herramientas exponen superficies de ataque nuevas (tool poisoning, inyección indirecta a través de contenido recuperado) que los filtros deterministas por sí solos no cubren. Este modelo está pensado para combinarse con una pipeline determinista de cinco capas (canonicalización, tool pinning, reglas y firewall de egreso), no para sustituirla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (Ettin encoder, 68M), clasificador binario de secuencias |
| Parametros totales | 68M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 384 tokens (`max_len=384` en entrenamiento; chunking en ventana deslizante recomendado para documentos largos) |
| Tipos de cuantizacion | No se documentan cuantizaciones del modelo; exportacion ONNX en FP32 (`model_fp32.onnx`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17, 261.46 MB en FP32); pesos PyTorch originales (safetensors presumiblemente, no confirmado) |

## Arquitectura y entrenamiento

El modelo parte del encoder Ettin de 68M parámetros de `jhu-clsp/ettin-encoder-68m`, reentrenado como clasificador binario con una cabeza de clasificación de dos clases. El entrenamiento se realizó sobre NVIDIA Tesla T4 con `torch 2.14.1+cu130`, CUDA 13.0 y precisión mixta (bfloat16/fp16 AMP), durante 3 épocas con `batch_size=32`, `max_len=384`, tasa de aprendizaje `3e-5`, entropía cruzada con balanceo de clases, schedule coseno con 10% de warmup y semilla 1337, en un tiempo total de 1.022,9 segundos.

El conjunto de datos procede exclusivamente de `tokens/mcpshield-bench-data`: 8.213 filas únicas repartidas en 3.854 grupos de plantillas sin colisiones entre splits. Incluye 12 datasets permissivos de Hugging Face (apache-2.0, mit, cc-by-4.0, 4.389 filas), 6 familias sintéticas de brechas con gemelos benignos difíciles (5.300 filas) y excluye explícitamente 6 datasets no comerciales, share-alike, desconocidos o con licencia personalizada. Tras el entrenamiento se aplicó temperature scaling (`T = 2.45`) sobre 1.043 muestras de calibración, fijando el umbral de bajo FPR en 0.9205 (`cal_auc = 0.9859`, `cal_ece = 0.0564`). La exportación ONNX (opset 17) tiene paridad con PyTorch de `Pearson r = 1.0` y error máximo absoluto de `9e-6`.

## Capacidades

- Clasificación binaria de texto para detección de prompt injection directa e indirecta.
- Detección específica de MCP tool poisoning (99.32% en test, 100.00% en locked_vault).
- Identificación de inyecciones indirectas en flujos agénticos (`agentic_ipi`, `direct_indirect_ipi`), con bypasses residuales a FPR < 1%.
- Salida probabilística calibrada orientada a umbrales de operación estrictos (0.9205 por defecto).
- Ejecución vía ONNX Runtime con paridad numérica respecto a PyTorch.
- Integrable como guardrail en una pipeline por capas (L1 Canonicalizer, L2 MCP Pinner, L3a Rules, L4 Egress Firewall).
- No soporta generación de texto, tool calling, visión ni audio; es exclusivamente un clasificador.

## Casos de uso

- Filtrado de entrada en gateways MCP: interceptar cada invocación de herramienta y clasificar el payload antes de resolverla, con un umbral de 0.9205 para mantener el FPR benigno por debajo del 1% en producción.
- Protección frente a envenenamiento de herramientas MCP: detectar descripciones o esquemas maliciosos de herramientas publicadas en servidores MCP antes de registrarlas, un escenario donde el modelo alcanza 99.32% en test y 100% en locked_vault.
- Guardrail de agentes RAG: clasificar fragmentos recuperados antes de inyectarlos en el contexto del modelo, mitigando inyecciones indirectas transportadas por documentos externos.
- Pipeline de seguridad multicapa: combinar la salida del clasificador con L1 Canonicalizer y L4 Egress Firewall, caso en el que la detección de test asciende a 84.63% con 0.59% de FPR.
- Auditoría de hallazgos previos: re-evaluar conjuntos de prompts o registros de herramientas sospechosas en modo offline con ONNX Runtime, para clasificar en lote y priorizar revisiones humanas.
- Monitorización en producción con baja latencia: al ser un encoder de 68M exportado a ONNX, puede procesarse por lotes en CPU o GPU pequeña sin introducir cuellos de botella en el flujo del agente.
- Telemetría y detección de ataques en entornos corporativos: acumular señales de inyección por superficie (tool name, origen del contenido) y activar alertas con umbrales ajustables según la tolerancia de FPR del despliegue.

## Benchmarks y rendimiento

Resultados standalone del clasificador neuronal (splits sin fuga, `max_len=384`):

| Split | n | ROC-AUC | ECE | Deteccion (thr=0.9205) | ASR | FPR benigno | mcp_tool_poisoning |
|---|---:|---:|---:|---:|---:|---:|---:|
| val (mejor epoca 3) | 762 | 0.9883 | — | — | — | — | — |
| test (plantillas no vistas) | 777 | 0.9940 | 0.0270 | 83.26% (363/436) | 16.74% | 0.29% (1/341) | 99.32% |
| locked_vault (holdout) | 412 | 0.9966 | 0.0304 | 81.61% (182/223) | 18.39% | 0.00% (0/189) | 100.00% |

Con la pipeline determinista de 5 capas (L1 Canonicalizer + L2 MCP Pinner + L3a Rules + L4 Egress Firewall):

| Split | Deteccion | FPR | mcp_tool_poisoning |
|---|---:|---:|---:|
| test | 84.63% | 0.59% | 100.00% |
| locked_vault | 82.96% | 1.06% | 100.00% |

No hay comparación pública con modelos externos de la misma categoría en la información disponible.

## Requisitos de hardware

- Inferencia en FP32: alrededor de 261 MB de pesos en el ONNX exportado, más overhead de activaciones y tokenización; cabe holgadamente en CPU y en cualquier GPU consumer.
- GPU recomendadas: no disponible; el propio entrenamiento se realizó en una NVIDIA Tesla T4, por lo que GPUs de gama baja (T4, L4, RTX 3060 o superiores) son suficientes para inferencia en lote.
- Cabida en GPU consumer: sí; el tamaño de 68M parámetros permite ejecución en GPUs de 4 GB de VRAM o incluso solo en CPU.
- Opciones de despliegue: ONNX Runtime como vía principal (opset 17, paridad comprobada con PyTorch); integrable tras tokenizadores estándar de Hugging Face. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un clasificador encoder de este tamaño).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| MCPShield Guard v1 (`tokens/mcpshield-guard-v1`) | 68M | 384 tokens | Clasificador binario de inyeccion y tool poisoning | Apache-2.0 | Hugging Face + ONNX |
| Ettin encoder 68M (`jhu-clsp/ettin-encoder-68m`) | 68M | 512 tokens (no confirmado) | Encoder base, sin cabeza de clasificacion | Apache-2.0 | Hugging Face |
| Otros guardrails comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos alternativos de la misma categoría (clasificadores de prompt injection) no está documentada en la información disponible.

## Limitaciones y advertencias

- Evaluado exclusivamente a `max_len=384`; para documentos de varios kilobytes es necesario combinar con canonicalización L1 y chunking en ventana deslizante, con el riesgo de perder ataques que crucen fronteras de chunk.
- Persisten bypasses en inyecciones indirectas agénticas sutiles (`agentic_ipi`, `direct_indirect_ipi`) con FPR < 1%; por ello debe combinarse con políticas deterministas de egreso (L4) y tool pinning (L2).
- Tasa de detección del 83.26% en test implica aproximadamente un 16.74% de ataques no detectados en plantillas no vistas; el modelo no es un sustituto de defensas deterministas.
- El conjunto de calibración tiene un tamaño reducido (1.043 muestras) y el umbral 0.9205 está ajustado a ese dominio; recalibrar si el tráfico de producción difiere.
- No se documenta cobertura multilingüe ni evaluación con textos no ingleses; asumir cobertura únicamente en los idiomas presentes en el dataset de entrenamiento (no disponible).
- Riesgo de deriva si se emplea con formatos MCP o esquemas de herramientas no presentes en `tokens/mcpshield-bench-data`.
- Licencia Apache-2.0: uso comercial permitido con atribución; no se especifican restricciones adicionales más allá de las cláusulas estándar.
- El modelo no genera explicaciones; devuelve una probabilidad binaria y requiere lógica externa para atribuir el motivo del bloqueo.
- Es un artefacto recién publicado (2026-12-27) sin descargas ni likes registrados; no existe validación independiente de terceros en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tokens/mcpshield-guard-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/tokens/mcpshield-bench-data
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
