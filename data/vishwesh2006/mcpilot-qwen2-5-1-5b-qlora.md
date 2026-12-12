# VIshwesh2006/mcpilot-qwen2.5-1.5b-qlora

## Resumen

MCPilot es un ajuste fino (fine-tune) del modelo Qwen2.5-1.5B-Instruct, desarrollado por el usuario VIshwesh2006, orientado especificamente al enrutamiento de herramientas MCP (Model Context Protocol) en un unico turno sobre un conjunto de 12 herramientas candidatas. El modelo no busca conversacion general, sino resolver una tarea acotada: dado un contexto y una lista de herramientas, elegir exactamente una o abstenerse, emitiendo un objeto JSON estricto con los campos `tool`, `arguments` y `reason`. Se entrena mediante QLoRA local sobre datos sinteticos deterministas generados por scripts propios.

El modelo resulta relevante como ejemplo de especializacion extrema de un LLM pequeno (1.540 millones de parametros) para una tarea de contrato estructurado, con resultados casi perfectos sobre su distribucion sintetica de test (exactitud de herramienta 1.000 en el adaptador QLoRA). Su interes practico radica en que demuestra que un modelo de 1.5B cuantizado en GGUF puede servir de enrutador local de herramientas en una GPU de 4 GB (RTX 3050), con latencias p95 en torno a 0,63 s para Q5_K_M. No obstante, sus propios autores advierten que las metricas reflejan el ajuste a una distribucion sintetica, no trafico MCP real.

La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct (transformer denso), y el artefacto publicado incluye pesos en safetensors y variantes GGUF (Q4_K_M y Q5_K_M). La licencia declarada es Apache-2.0 para el modelo base, aunque la model card senala que las licencias del dataset y de los artefactos deben finalizarse antes de la publicacion publica en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base: Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 (segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M y Q5_K_M publicados; adaptador QLoRA (4-bit) y modelo fusionado en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (modelo base); codigo del repositorio MIT; licencias de dataset y artefactos pendientes de finalizar |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer denso de 1.540 millones de parametros. Sobre esa base se aplica un ajuste QLoRA local (cuantizacion de 4 bits durante el entrenamiento) para especializarlo en una unica tarea: seleccionar una herramienta entre 12 candidatas o abstenerse, y devolver un JSON estricto con `tool`, `arguments` y `reason`. Existe un modelo de respaldo (Qwen2.5-0.5B-Instruct) previsto por si el de 1.5B no completaba la ejecucion local de prueba, aunque los resultados publicados corresponden al de 1.5B.

Los datos de entrenamiento son sinteticos y deterministas, generados por `scripts/generate_data.py` y validados por `scripts/validate_data.py`; la model card remite a `data/processed/data_card.md` para el detalle de composicion. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacable no esta en la arquitectura, sino en el pipeline de exportacion: adaptador LoRA, fusion a 16 bits, conversion a GGUF Q4_K_M/Q5_K_M, comparacion en validacion y congelacion de la variante de demo antes de puntuar una unica vez el test bloqueado.

## Capacidades

- Enrutamiento de herramientas MCP en un unico turno sobre 12 herramientas candidatas.
- Seleccion de exactamente una herramienta o abtencion explicita (casos "no-tool").
- Emision de un objeto JSON estricto con `tool`, `arguments` y `reason`.
- Cumplimiento de contrato de salida (contract valid) medido en el conjunto de test.
- Razonamiento acotado para justificar la eleccion de herramienta (campo `reason`).
- Ejecucion local en llama.cpp sobre GPU de 4 GB.
- No soporta conversacion multi-turno, chat general, ejecucion real de herramientas ni comandos de shell (fuera de alcance declarado).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Enrutador local de herramientas en agentes MCP: dado un contexto y un catalogo de 12 herramientas, el modelo elige la herramienta y los argumentos en un unico paso, lo que encaja en pipelines de agentes que delegan la seleccion en un modelo pequeno y barato.
- Despliegue en hardware de gama baja: al caber en GGUF Q5_K_M en una RTX 3050 de 4 GB con p95 de 0,631 s, permite montar un enrutador de herramientas en equipos de escritorio o estaciones sin GPU de datacenter.
- Filtrado y abtencion en produccion: el modelo aprende a abstenerse cuando ninguna herramienta es adecuada, util para evitar llamadas erroneas en sistemas con catalogo fijo de acciones.
- Prototipado de asistentes con contrato JSON: sirve como base para validar un esquema de salida estricto (`tool`, `arguments`, `reason`) antes de escalar a modelos mayores.
- Demostraciones y docencia sobre QLoRA y exportacion GGUF: el repositorio documenta el camino adaptador, fusion, cuantizacion y evaluacion, util como referencia de pipeline completo.
- Evaluacion comparativa de enrutadores: sus metricas sobre test bloqueado (exactitud, exact call, contract valid, argument F1) permiten contrastar enrutadores pequenos frente a modelos frontier via API en la misma tarea.
- Enrutamiento en entornos con restricciones de coste: al no tener coste por llamada de API en servicio local, es adecuado para volumen alto de selecciones de herramienta donde la latencia y el coste de API serian limitantes.

## Benchmarks y rendimiento

Test bloqueado (n=500; 350 vistos, 75 no-tool, 75 no vistos):

| Modelo | Tool accuracy | Exact call | Contract valid | Argument F1 |
|---|---:|---:|---:|---:|
| Base Qwen2.5-1.5B (4-bit) | 0.046 | 0.044 | 0.046 | 0.113 |
| Base + Outlines | 0.236 | 0.200 | 0.274 | 0.313 |
| Frontier gratuito via OpenRouter | 0.758 | 0.734 | 0.758 | 0.810 |
| Adaptador QLoRA | 1.000 | 0.970 | 1.000 | 0.951 |
| Fusionado FP16 | 1.000 | 0.964 | 1.000 | 0.946 |
| GGUF Q5_K_M | 1.000 | 0.964 | 1.000 | 0.941 |
| GGUF Q4_K_M | 0.998 | 0.950 | 0.998 | 0.933 |

Validacion (n=500): Q5_K_M seleccionado como variante de demo con tool accuracy 0.998 y exact 0.988, frente a Q4 con 0.992 y 0.978. En test, Q5 no altera tool accuracy ni exact call respecto al FP16 fusionado; Q4 pierde 0,2 y 1,4 puntos respectivamente.

Latencia (prediccion por fichero, concurrencia 1, RTX 3050): Q5 test p95 0,631 s; Q4 test p95 0,711 s; FP16 fusionado test p95 1,188 s.

## Requisitos de hardware

- VRAM estimada: Q4_K_M y Q5_K_M caben en 4 GB (probado en RTX 3050); el modelo fusionado en FP16 requiere mas memoria que las variantes cuantizadas (no se especifica cifra exacta).
- GPU recomendadas: RTX 3050 (4 GB) validada para la demo; cualquier GPU consumer con 4 GB o mas deberia poder ejecutar las variantes GGUF.
- Cabe en GPU consumer: si, en RTX 3050 y superiores con al menos 4 GB.
- Opciones de despliegue: llama.cpp para las variantes GGUF; el adaptador QLoRA y el modelo fusionado FP16 requieren un stack de inferencia estandar (no detallado en la informacion disponible).
- Latencia: p95 de 0,631 s (Q5) y 0,711 s (Q4) en RTX 3050 con concurrencia 1; sin coste por llamada de API en servicio local.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool accuracy (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MCPilot Qwen2.5-1.5B QLoRA | 1.540 M | no disponible | 1.000 | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen2.5-1.5B-Instruct base (4-bit) | 1.540 M | no disponible | 0.046 | Apache-2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct + Outlines | 1.540 M | no disponible | 0.236 | Apache-2.0 | Hugging Face |
| Frontier gratuito via OpenRouter | no disponible | no disponible | 0.758 | no disponible | API |

La comparativa se limita a los modelos evaluados en la model card; no se dispone de datos de otros enrutadores especializados comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Las metricas casi perfectas miden el ajuste a una distribucion sintetica generada por plantillas, no el rendimiento sobre trafico MCP real.
- La revision humana de los 500 ejemplos de test sigue pendiente.
- El modelo esta fuera de alcance para conversacion multi-turno, chat general, ejecucion real de herramientas o comandos de shell y decisiones de alto riesgo.
- No se deben usar descripciones de herramientas no confiables en produccion sin sandboxing adicional.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el contrato JSON estricto mitiga parcialmente la salida invalida, pero no garantiza argumentos correctos fuera de la distribucion de entrenamiento.
- Limitaciones de contexto e idioma: no disponibles.
- Licencias: el modelo base es Apache-2.0 y el codigo MIT, pero las licencias del dataset y de los artefactos deben finalizarse antes de la publicacion publica; conviene verificar antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/VIshwesh2006/mcpilot-qwen2.5-1.5b-qlora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo de respaldo: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
