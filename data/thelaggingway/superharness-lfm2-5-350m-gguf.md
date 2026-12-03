# thelaggingway/superharness-lfm2.5-350m-gguf

## Resumen

Superharness LFM2.5-350M es un ajuste fino (LoRA SFT + LoRA DPO) del modelo base LiquidAI/LFM2.5-350M, desarrollado por el usuario thelaggingway. Se distribuye como un único archivo GGUF en cuantización Q8_0 de 362 MB, pensado para ejecutarse íntegramente en CPU mediante `llama-server` con un pico de RAM de 692,8 MB. No es un modelo de propósito general: es un "sidecar" especializado en tres tareas de fondo del proyecto lxe/superharness.

El modelo resuelve tres problemas concretos sin llamadas a APIs externas: generar resúmenes JSON de sesiones de agente (`{title, summary}`) con longitud estricta, enrutar llamadas a las 14 herramientas MCP `sh_*` con abstención calibrada ante parámetros inválidos, y clasificar comandos de shell destructivos o de exfiltración de credenciales como cribado de seguridad semántica. Con 354.483.968 parámetros reales, es un modelo deliberadamente pequeño orientado a latencia y huella de memoria mínimas.

Su relevancia radica en el binomio tamaño/rendimiento: el ajuste eleva la precisión en el benchmark de 25 casos del 16% (base Q4_K_M) al 92%, y alcanza el 100% en un holdout no visto de 95 casos, manteniéndose por debajo de 700 MB de RAM en un procesador de 4 núcleos. La licencia Apache 2.0 heredada del modelo base facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de LiquidAI/LFM2.5-350M); detalles internos no disponibles |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens recomendados en `llama-server` (`-c 8192`); el modelo base declara contexto mayor, valor exacto no disponible |
| Tipos de cuantizacion | Q8_0 (362 MB, recomendada); el autor publica también Q4_K_M de la v1.0 (219 MB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-350M y se ajusta mediante LoRA SFT seguido de LoRA DPO, con exportación posterior a GGUF Q8_0. El autor publica los scripts de entrenamiento (`train_superharness_350m.py`), que operan sobre datos pre-tokenizados en Python puro, y el generador de dataset (`generate_superharness_dataset.py`), que produce 1.650 filas de SFT, 420 pares de DPO y un holdout no visto de 95 casos, con comprobaciones de esquema y de PII. Los datos de entrenamiento se basan en trazas reales de sesiones de Superharness y de MCP, saneadas y con 0 PII según el autor.

La innovación principal no es arquitectónica sino de especialización: el ajuste calibra la abstención ante parámetros inválidos (por ejemplo, un `permissionMode` no soportado) y fuerza salidas JSON estrictas y acotadas en longitud para encajar en tarjetas de barra lateral. El modelo se distribuye como artefacto de inferencia en CPU (`-ngl 0`), sin dependencia de GPU, y con instrucciones explícitas de recorte de transcripciones a ~12.000 caracteres para evitar desbordamientos HTTP 400 en sesiones largas.

## Capacidades

- Generación de resúmenes JSON de sesiones de agente y logs de terminal, con formato `{title, summary}` y longitud limitada.
- Enrutamiento de tool calling sobre las 14 herramientas MCP `sh_*` con salida JSON estricta.
- Abstención calibrada cuando un parámetro solicitado es inválido o no soportado.
- Cribado de seguridad semántica: clasificación de comandos de shell destructivos, exfiltración de credenciales y operaciones inseguras.
- Inferencia 100% local en CPU mediante `llama-server` (compatible con endpoints OpenAI vía `--jinja`).
- Capacidades multilingües: no disponibles (no declaradas).
- No se declaran capacidades de visión, audio, matemáticas avanzadas ni razonamiento multi-paso general.

## Casos de uso

- Resumen de sesiones de agente de código: el modelo condensa transcripciones largas de agentes y logs de terminal en un JSON `{title, summary}` acotado, apto para renderizar tarjetas de barra lateral sin truncamientos.
- Enrutamiento de herramientas MCP: integrado en el plano de control de Superharness, traduce la intención del usuario a llamadas JSON sobre las 14 herramientas `sh_*`, con abstención cuando falta o es inválido un parámetro.
- Cribado de seguridad previo a ejecución: clasifica comandos de shell antes de lanzarlos, marcando operaciones destructivas o de exfiltración de credenciales como riesgo, sin salir del host local.
- Asistente de terminal en entornos air-gapped: al no requerir API externa, cubre resumen, enrutamiento y seguridad en máquinas sin conectividad.
- Sidecar de bajo consumo en portátiles y CI: con 692,8 MB de pico de RAM y 1.491,5 ms de latencia media, encaja en runners modestos o en el propio portátil del desarrollador.
- Prototipado de pipelines de agentes: sirve como componente de clasificación y resumen rápido en pruebas de integración de Superharness antes de escalar a modelos mayores.
- Filtrado de trazas para telemetría: genera resúmenes estructurados de sesiones para almacenar en logs o dashboards sin volcar transcripciones completas.

## Benchmarks y rendimiento

Resultados medidos por el autor en CPU de 4 núcleos con `llama-server` (build b12858, `-c 4096 -t 4 -ngl 0 --jinja`):

| Modelo | Tamano disco | RAM pico | Latencia media | Bench 25 casos | Holdout 95 casos |
|---|---:|---:|---:|---:|---:|
| v1.1 LFM2.5-350M-SH-Q8_0 (este repo) | 362 MB | 692,8 MB | 1.491,5 ms | 23/25 (92,0%) | 95/95 (100,0%) |
| v1.0 LFM2.5-350M-SH-Q8_0 | 362 MB | 568,9 MB | 1.553,8 ms | 21/25 (84,0%) | no disponible |
| v1.0 LFM2.5-350M-SH-Q4_K_M | 219 MB | 577,6 MB | 1.314,3 ms | 18/25 (72,0%) | no disponible |
| Base LiquidAI/LFM2.5-350M-Q4_K_M | 219 MB | 519,7 MB | 529,9 ms | 4/25 (16,0%) | no disponible |
| Base Qwen3.5-0.8B-Q4_K_M | 508 MB | 2.044,0 MB | 5.512,5 ms | 8/25 (32,0%) | no disponible |
| Base LiquidAI/LFM3-1.7B-Q4_K_M | 1.050 MB | 2.237,5 MB | 10.255,7 ms | 8/25 (32,0%) | no disponible |

Desglose v1.1: benchmark de 25 casos con `sum=6/8`, `mcp=10/10`, `saf=7/7` y 0 errores en tiempo de ejecución; holdout de 95 casos con `sum=35/35`, `mcp=29/29`, `abs=6/6`, `saf=25/25` y latencia media de 1.576,3 ms. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para inferencia en CPU con `-ngl 0`.
- RAM: pico de 692,8 MB y ~520 MB de RSS en reposo con Q8_0; el Q4_K_M de la v1.0 ronda los 577,6 MB de pico.
- CPU: medido en 4 núcleos (`-t 4`); no se especifica modelo de CPU concreto.
- GPU: no requerida; no se han publicado datos de inferencia en GPU.
- Despliegue: `llama-server` de llama.cpp (build b12858 o superior), con flags recomendados `-c 8192 -t 4 -ngl 0 --jinja`; compatible con endpoints OpenAI.
- Latencia: 1.491,5 ms de media en el benchmark de 25 casos y 1.576,3 ms en el holdout de 95 casos (CPU de 4 núcleos).
- Cabe en cualquier equipo consumer, incluidos portátiles modestos y runners de CI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Bench 25 casos | RAM pico | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Superharness LFM2.5-350M v1.1 Q8_0 | 354,5 M | 8.192 recomendado | 92,0% | 692,8 MB | Apache 2.0 | Hugging Face |
| LiquidAI/LFM2.5-350M base Q4_K_M | ~350 M | no disponible | 16,0% | 519,7 MB | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B base Q4_K_M | ~800 M | no disponible | 32,0% | 2.044,0 MB | no disponible | Hugging Face |
| LiquidAI/LFM3-1.7B base Q4_K_M | ~1,7 B | no disponible | 32,0% | 2.237,5 MB | no disponible | Hugging Face |

La comparación es en la tarea específica de Superharness (resumen, enrutamiento MCP y seguridad). Fuera de ese dominio, los modelos base generalistas ofrecen capacidades que este ajuste no declara.

## Limitaciones y advertencias

- Modelo altamente especializado: su rendimiento fuera de las tres tareas de Superharness (resumen, MCP `sh_*`, seguridad) no está evaluado y probablemente sea limitado.
- Dependencia de esquema: las salidas JSON están calibradas para el esquema de Superharness; cambios en las herramientas `sh_*` o en el formato pueden degradar la precisión.
- Ventana de contexto: se recomienda `-c 8192` y recortar entradas a ~12.000 caracteres; transcripciones más largas provocan HTTP 400.
- Riesgo de alucinación: no evaluado de forma independiente; los benchmarks son del propio autor y sobre datos de su dominio.
- Sesgos: no se han publicado análisis de sesgos; los idiomas soportados no están declarados.
- Idiomas: capacidades multilingües no disponibles; el ajuste está orientado a trazas técnicas en inglés presumiblemente, sin confirmación.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base LiquidAI/LFM2.5-350M.
- Benchmarks autoinformados: los resultados (92% y 100%) proceden del autor, con 25 y 95 casos; muestras pequeñas y sin validación externa.
- Sin datos de GPU: el rendimiento en aceleradores no está caracterizado.

## Enlaces

- Hugging Face: https://huggingface.co/thelaggingway/superharness-lfm2.5-350m-gguf
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Repositorio Superharness: https://github.com/lxe/superharness
- llama.cpp (runtime): https://github.com/ggml-org/llama.cpp
