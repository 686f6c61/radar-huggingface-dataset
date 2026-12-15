# verdict-models/decider-2b

## Resumen

decider-2b (Verdict-ready) es un paquete de despliegue publicado por verdict-models que empaqueta el modelo de decisión System One `Mapika/decider-2b` para el motor de serving Verdict. No se trata de un modelo nuevo: el repositorio solo anade el manifiesto de serving (`model.json`, tokenizador y sumas de comprobacion) mientras que los pesos (`model.safetensors`, `config.json`, `generation_config.json`) se descargan de `Mapika/decider-2b` en el primer arranque. El modelo subyacente esta construido sobre Qwen3.5-2B-Base, con 1.9B parametros y una ventana de contexto de 32768 tokens (revision v11 del checkpoint, la predeterminada del autor).

Su relevancia radica en la propuesta de "System One decision models": modelos pequenos y rapidos orientados a tareas de clasificacion y decision (etiquetado, eleccion entre opciones, puntuacion) en lugar de generacion abierta de texto. Verdict expone protocolos especificos (`/v1/systemone`, `/v1/decisions`, `/v1/choice`, `/v1/score`, `/v1/noul`) ademas de una capa compatible con OpenAI. El paquete declara fidelidad respecto al estandar dorado del servidor oficial `decider-ai` 1.9.0 (CPU fp32, corpus de 30 casos) con cero cambios de respuesta en CUDA sobre RTX 4090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-2B-Base) |
| Parametros totales | 1.9B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32768 tokens |
| Tipos de cuantizacion | no disponible (el serving se ejecuta en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint remoto en `Mapika/decider-2b`); manifiesto `model.json` y tokenizador en este repo |

## Arquitectura y entrenamiento

El modelo subyacente es `Mapika/decider-2b`, un derivado de Qwen3.5-2B-Base con 1.9B parametros y 32768 tokens de contexto, en su revision de checkpoint v11. La model card no detalla la arquitectura interna mas alla de la base Qwen3.5, ni el numero de tokens de entrenamiento, la composicion del dataset o si hubo etapas de RLHF/DPO. Tampoco se describe ninguna innovacion tecnica especifica del modelo de decision.

El aporte de este repositorio es exclusivamente de serving: un manifiesto `model.json` con presupuestos, temperaturas de calibracion y declaracion de checkpoint; el tokenizador (`tokenizer/tokenizer.json` y `tokenizer_config.json`); y un fichero `SHA256SUMS` con checksums. El motor Verdict ejecuta el checkpoint en bf16 (su precision nativa) y se verifica contra el estandar dorado del servidor oficial `decider-ai` 1.9.0 (CPU fp32, corpus de 30 casos), con cero cambios de respuesta en CUDA sobre RTX 4090.

## Capacidades

- Clasificacion de texto y toma de decisiones: pipeline declarado `text-classification`, con protocolos nativos de eleccion (`/v1/choice`), puntuacion (`/v1/score`) y decision (`/v1/decisions`, `/v1/noul`).
- Protocolo System One (`/v1/systemone`) para decision rapida de un solo paso.
- Capa compatible con OpenAI: `/v1/chat/completions` y `/v1/models`.
- Contexto de 32768 tokens para entradas largas en tareas de decision.
- Ejecucion en GPU mediante contenedor Docker con soporte CUDA.
- No se documentan capacidades de generacion abierta, razonamiento multi-paso, tool calling, agentes, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Clasificacion de tickets de soporte: usar `/v1/score` o `/v1/choice` para asignar categoria y prioridad a cada ticket, aprovechando el contexto de 32768 tokens para incluir historial de conversacion.
- Enrutado de consultas en un asistente: decidir entre varias ramas o herramientas con `/v1/choice` antes de invocar un componente mayor, reduciendo coste y latencia.
- Moderacion de contenido: puntuar texto con `/v1/score` para umbrales configurables en un pipeline de revision.
- Filtrado de candidatos en busqueda o recomendacion: puntuar pares consulta-documento con `/v1/score` y reordenar resultados.
- Decisiones de negocio automatizadas: evaluar solicitudes (credito, devoluciones, excepciones) con `/v1/decisions` y registrar la salida estructurada.
- Serving de alto rendimiento en produccion: desplegar con Verdict en un host con GPU y exponer los endpoints HTTP; en la carga mixta del autor sobre una RTX 4090, Verdict alcanza 33.6 rps a concurrencia 1 frente a 14.0 rps de `decider.serve_vllm`, y 49.2 rps a concurrencia 8 frente a 39.5 rps.
- Integracion con clientes OpenAI: usar `/v1/chat/completions` para conectar herramientas existentes sin cambiar el SDK.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta fidelidad y rendimiento de serving.

Fidelidad frente al estandar dorado (`decider-ai` 1.9.0, CPU fp32, corpus de 30 casos): cero cambios de respuesta en CUDA (RTX 4090). Precisión frente a `decider.serve_vllm` (vLLM 0.29.0), ambos en una RTX 4090:

| Metrica | Verdict | `decider.serve_vllm` | Resultado |
|---|---:|---:|---|
| Peor desviacion | 1.00e-2 | 1.09e-2 | empate |

Rendimiento end-to-end por HTTP en una RTX 4090 (24 GB), carga mixta del autor, ventana estable de 30 s (primeros 10 s descartados), flags por defecto:

| Concurrencia | Verdict rps | `decider.serve_vllm` rps | Ratio rps | Verdict P50 / P99 (ms) | `decider.serve_vllm` P50 / P99 (ms) | Ratio P50 / P99 |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 33.6 | 14.0 | 2.40x | 27.9 / 60.9 | 66.3 / 138.8 | 2.38 / 2.28x |
| 8 | 49.2 | 39.5 | 1.25x | 163.8 / 248.1 | 175.0 / 416.3 | 1.07 / 1.68x |
| 64 | 47.5 | 43.7 | 1.09x | 1262.7 / 1443.9 | 1184.8 / 2394.8 | 0.94 / 1.66x |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 1.9B parametros en bf16 el peso ocupa aproximadamente 3.8 GB, mas overhead de runtime y cache KV para el contexto de 32768 tokens.
- GPU recomendadas: RTX 4090 (24 GB) es la plataforma de referencia en las mediciones del autor. No se documentan otras GPU.
- Cabe en GPU consumer: si, segun las pruebas del autor en RTX 4090; no hay datos para GPU con menos VRAM.
- Despliegue: contenedor Docker `sgyaqing/verdict:latest-cuda` con `serve verdict-models/decider-2b --host 0.0.0.0`; soporte de ModelScope con `VERDICT_USE_MODELSCOPE=1` y el identificador `sgyaqing/decider-2b`.
- Latencia y throughput: 33.6 rps (P50 27.9 ms, P99 60.9 ms) a concurrencia 1; 49.2 rps (P50 163.8 ms, P99 248.1 ms) a concurrencia 8; 47.5 rps (P50 1262.7 ms, P99 1443.9 ms) a concurrencia 64, todo en una RTX 4090.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables de la misma categoria en la informacion proporcionada. La unica comparacion disponible es con el servidor oficial `decider.serve_vllm` (vLLM 0.29.0) ejecutando el mismo checkpoint, recogida en la seccion de benchmarks.

| Modelo / servidor | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| verdict-models/decider-2b (Verdict) | 1.9B | 32768 | 33.6 rps a conc. 1 en RTX 4090 | Apache-2.0 | Hugging Face, Docker |
| Mapika/decider-2b con `decider.serve_vllm` | 1.9B | 32768 | 14.0 rps a conc. 1 en RTX 4090 | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El repositorio no contiene los pesos: el checkpoint se descarga de `Mapika/decider-2b` en el primer arranque, lo que introduce una dependencia externa en el despliegue.
- La model card no documenta sesgos, tasas de alucinacion ni evaluaciones de calidad mas alla de los 30 casos del estandar dorado.
- No se especifican idiomas soportados; no se puede asumir cobertura multilingue.
- La licencia Apache-2.0 se hereda del checkpoint base; el credito del modelo corresponde al autor original y a Qwen3.5-2B-Base.
- No se documentan opciones de cuantizacion ni formatos GGUF; el serving se ejecuta en bf16.
- El modelo esta orientado a decision y clasificacion; no debe asumirse generacion abierta o razonamiento multi-paso.
- Los datos de rendimiento provienen de una unica GPU (RTX 4090) y de la carga mixta del autor; no hay garantia de extrapolacion a otros entornos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/verdict-models/decider-2b
- Modelo base: https://huggingface.co/Mapika/decider-2b
- Motor Verdict: https://github.com/sgyaqing/verdict
