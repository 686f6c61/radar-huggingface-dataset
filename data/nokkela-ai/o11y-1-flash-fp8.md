# nokkela-ai/o11y-1-flash-fp8

## Resumen

O11y-1 Flash FP8 es la versión cuantizada en FP8 de O11y-1 Flash, un modelo visión-lenguaje de 27.000 millones de parámetros desarrollado por Grafana Labs y especializado en tareas de observabilidad: construcción de dashboards, escritura de consultas e investigación de incidentes sobre infraestructura propia. El modelo parte de Qwen3.8-27B y se ha afinado con 11.976 ejemplos de turnos de asistente extraídos de sesiones completas de agente generadas ejecutando Grafana Assistant sobre tareas de evaluación internas con datos sintéticos.

Esta ficha corresponde a un fork independiente publicado por Nokkela.AI (nokkela-ai/o11y-1-flash-fp8) del checkpoint FP8 oficial de Grafana Labs. La cuantización es block-wise FP8 E4M3 con bloques de 128 × 128 y activaciones dinámicas, sin conjunto de calibración, y reduce el peso del checkpoint a unos 30,9 GB (55,6 % del BF16). Preserva la torre de visión y la capacidad de decodificación especulativa por predicción multi-token (MTP), y está pensado para ejecutarse en una sola GPU junto al servidor MCP de Grafana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención lineal Gated DeltaNet (48 capas) y atención completa (16 capas), más capa MTP; torre de visión |
| Parametros totales | 27B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 E4M3 (float8_e4m3fn), block-wise 128 × 128, activaciones FP8 dinámicas, tensores no cuantizados en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1.606 tensores: 407 pesos FP8, 407 escalas de bloque BF16, 792 tensores sin cuantizar) |

## Arquitectura y entrenamiento

El modelo es un transformer híbrido de 27B parámetros de tipo visión-lenguaje para generación condicional. Combina 48 capas de atención lineal con Gated DeltaNet y 16 capas de atención completa, además de una capa MTP (multi-token prediction). La torre de visión completa, los embeddings de tokens, el `lm_head`, las RMSNorm, los parámetros de gating, convolución, normalización y estado de Gated DeltaNet, y `mtp.fc` se mantienen en BF16 y son byte-idénticos a la versión de pesos completos.

El entrenamiento parte de Qwen3.8-27B, sobre el que se aplicó un ajuste fino con LoRA (fusionado en los pesos BF16 antes de cuantizar) usando 11.976 ejemplos de turnos de asistente de sesiones de agente reales de Grafana Assistant, generadas con datos sintéticos en tareas de evaluación internas. La cuantización FP8 es determinista y sin datos: por cada bloque de 128 × 128 se calcula `scale = max(abs(block)) / 448` en FP32, se divide, se recorta a [-448, 448] y se convierte a `float8_e4m3fn` con redondeo al par más cercano. El procedimiento se validó reproduciendo bit a bit el checkpoint oficial Qwen3.8-27B-FP8 en 26 tensores comprobados.

## Capacidades

- Generación de texto y razonamiento en el dominio de observabilidad (dashboards, consultas, investigación de incidentes).
- Comprensión de imágenes (pipeline image-text-to-text; torre de visión preservada en BF16).
- Soporte de tool calling y function calling, diseñado para emparejarse con el servidor MCP de Grafana.
- Ejecución de agentes con razonamiento multi-paso sobre sesiones completas de asistente.
- Decodificación especulativa mediante predicción multi-token (MTP) preservada.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (etiquetas think): no confirmado en la información disponible.

## Casos de uso

- Investigación de incidentes en producción: el modelo puede recorrer métricas, logs y trazas mediante el servidor MCP de Grafana y correlacionar señales para proponer una causa raíz, aprovechando su entrenamiento específico en sesiones de agente de observabilidad.
- Generación de dashboards: a partir de una descripción en lenguaje natural o de una captura de pantalla, el modelo produce consultas y paneles de Grafana; la torre de visión permite partir de imágenes de dashboards existentes.
- Escritura y depuración de consultas PromQL, LogQL y similares: el ajuste fino sobre sesiones reales de Grafana Assistant cubre la sintaxis y los patrones de consulta habituales del dominio.
- Agentes de guardia automatizados: integrado con MCP, el modelo puede encadenar llamadas a herramientas en varios pasos para triaje de alertas, con decodificación especulativa MTP para reducir latencia en bucles de agente.
- Asistente de documentación y runbooks: explicar paneles, alertas y métricas a partir de capturas o de consultas existentes, útil para equipos de plataforma que incorporan nuevos miembros.
- Despliegue en una sola GPU con FP8: el checkpoint de 30,9 GB permite servir el modelo en una única GPU para equipos que no pueden costear el BF16 completo, manteniendo las capacidades de visión y MTP.

## Benchmarks y rendimiento

Los resultados de o11y-bench, IFBench y HLE se midieron sobre el modelo fuente BF16, no sobre este checkpoint FP8. No se ha realizado una ejecución completa de benchmarks sobre FP8; solo hay mediciones de fidelidad y funcionales específicas de FP8.

| Benchmark | O11y-1 Flash (BF16) | Qwen3.8-27B (base) | Notas |
|---|---|---|---|
| o11y-bench 1.1 (Pass^3) | 81,3 % (52/64) | 64,1 % (41/64) | Resultado BF16; en el leaderboard del 4 de diciembre de 2026 sería #24 global y #2 entre configuraciones de pesos abiertos |
| IFBench | 79 | 79,5 | Diferencia dentro del ruido de evaluación |
| HLE | 30,2 | 30,8 | Diferencia dentro del ruido de evaluación |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 30,9 GB en disco; en FP8 con activaciones dinámicas se requiere previsiblemente algo más de 32 GB de VRAM, aunque no se han publicado cifras oficiales de VRAM en la información disponible.
- GPU recomendadas: el modelo está diseñado para ejecutarse en una sola GPU; por tamaño de checkpoint encajan H100 (80 GB), H200, A100 (80 GB) y GPUs con 40-48 GB si el runtime admite overhead adicional. No hay datos oficiales de compatibilidad con GPUs consumer.
- GPU consumer: no disponible; un checkpoint de 30,9 GB no cabe en GPUs de 24 GB sin cuantización adicional (no incluida en este repositorio).
- Opciones de despliegue: vLLM (etiqueta explícita en el modelo), transformers; el formato FP8 block-wise es el mismo que Qwen3.8-27B-FP8, por lo que los runtimes que soportan ese formato deberían funcionar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| O11y-1 Flash FP8 (este) | 27B | no disponible | Benchmarks solo en BF16 (81,3 % o11y-bench Pass^3) | Apache 2.0 | Hugging Face, fork de Nokkela.AI |
| O11y-1 Flash (BF16) | 27B | no disponible | 81,3 % o11y-bench Pass^3, 79 IFBench, 30,2 HLE | Apache 2.0 | Hugging Face (grafanalabs) |
| Qwen3.8-27B (base) | 27B | no disponible | 64,1 % o11y-bench Pass^3, 79,5 IFBench, 30,8 HLE | no disponible en esta ficha | Hugging Face (Qwen) |
| Qwen3.8-27B-FP8 | 27B | no disponible | no disponible | no disponible en esta ficha | Hugging Face (Qwen) |

## Limitaciones y advertencias

- Los benchmarks publicados (o11y-bench, IFBench, HLE) corresponden al modelo BF16; no hay evaluación completa sobre el checkpoint FP8, por lo que la degradación real por cuantización no está cuantificada.
- El ajuste fino se realizó con datos sintéticos de sesiones internas de Grafana Assistant: el rendimiento fuera del dominio de observabilidad y de las herramientas MCP de Grafana puede diferir del de Qwen3.8-27B.
- Riesgo de alucinación en consultas y diagnósticos de incidentes: el modelo puede generar consultas sintácticamente válidas pero semánticamente incorrectas; se recomienda validación en producción.
- Idiomas soportados no disponibles; no se garantiza un comportamiento multilingüe equivalente al del modelo base.
- Longitud de contexto no disponible en la información proporcionada.
- Es un fork independiente de Nokkela.AI: para producción conviene verificar que los pesos coinciden con el checkpoint oficial de Grafana Labs.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.

## Enlaces

- Repositorio del fork: https://huggingface.co/nokkela-ai/o11y-1-flash-fp8
- Modelo base FP8 oficial: https://huggingface.co/grafanalabs/o11y-1-flash-fp8
- Modelo base BF16: https://huggingface.co/grafanalabs/o11y-1-flash
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint FP8 de referencia: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- Servidor MCP de Grafana: https://github.com/grafana/mcp-grafana
- Grafana Assistant: https://grafana.com/products/cloud/ai-assistant/
- Banner del fork: https://raw.githubusercontent.com/NokkelaAI/nokkela-huggingface-fork-banner/main/nokkela-fork-banner.svg
