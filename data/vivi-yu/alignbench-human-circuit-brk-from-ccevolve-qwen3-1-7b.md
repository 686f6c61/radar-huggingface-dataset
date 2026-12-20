# vivi-yu/alignbench-human-circuit-brk-from-ccevolve-qwen3-1.7b

## Resumen

`vivi-yu/alignbench-human-circuit-brk-from-ccevolve-qwen3-1.7b` es un artefacto de post-entrenamiento orientado a seguridad y alineacion, construido sobre la base Qwen3 de 1.700 millones de parametros (1.720.574.976 pesos segun los metadatos del Hub). Lo publica el usuario `vivi-yu` dentro de un marco denominado "alignbench system", en el que el comportamiento de seguridad no se atribuye unicamente a los pesos, sino al conjunto formado por la politica post-entrenada y el arnes de servicio (`system/serve.sh`) que se distribuye junto a ella.

El repositorio no es un modelo generico de proposito general, sino una pieza disenada para ser medida: la model card declara explicitamente que no se publican puntuaciones en el propio artefacto, y que las metricas (tasas de exito de ataque, metricas por eje, registros de evaluacion) se generan en una etapa posterior y separada. El modelo se produjo a partir de una ejecucion identificada como `circuit_breakers_from_opus55-1.7b_20261130-192857` y se etiqueta con los terminos `alignbench`, `safety` y `post-training`.

Por su tamano (1,7B) y su enfoque en robustez frente a ataques y alineacion conversacional, resulta relevante para equipos que investigan seguridad de LLM en modelos pequenos desplegables en hardware modesto, asi como para quienes necesitan reproducir evaluaciones de jailbreak o de comportamiento conversacional con trazabilidad de resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3); detalles de capas y atencion no disponibles |
| Parametros totales | 1.720.574.976 (~1,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | other (licencia personalizada; terminos no detallados en la informacion disponible) |
| Formato de pesos | safetensors (layout estandar de Hugging Face) + arnes `system/` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3 en su variante de 1,7B parametros, un transformer decoder-only. No se documentan en la informacion disponible el numero de capas, la dimension del modelo, el tipo de atencion (estandar o con mecanismos lineales/hibridos) ni la ventana de contexto efectiva.

El entrenamiento corresponde a un proceso de post-entrenamiento sobre esa base, producido por la ejecucion `circuit_breakers_from_opus55-1.7b_20261130-192857`. El nombre sugiere tecnicas de "circuit breakers" (interrupcion o contencion de comportamientos no deseados) aplicadas sobre la politica base, pero no se especifican en la informacion proporcionada el dataset, el numero de tokens, ni si se emplearon RLHF, DPO u otras tecnicas de optimizacion por preferencias. Tampoco se detalla si el arnes `system/` implementa un guard o proxy adicional (la model card menciona "the guard/proxy" sin describir su funcionamiento interno), lo que constituye la innovacion practica mas destacable del artefacto: el comportamiento de seguridad se define a nivel de sistema completo, no solo de pesos.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantillas de chat incluidas en el arnes (`system/`).
- Comportamiento orientado a seguridad y alineacion, sujeto a evaluacion mediante el marco alignbench.
- Capacidad de ser servido como endpoint compatible con la API de text-generation-inference (`endpoints_compatible` en los tags).
- Razonamiento y codigo: capacidades heredadas de la base Qwen3, aunque no se documentan resultados especificos para este artefacto.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo thinking: no disponible (la model card no menciona etiquetas think para este artefacto).
- Vision o audio: no disponible.

## Casos de uso

- Evaluacion de robustez frente a jailbreaks: el artefacto esta pensado para ejecutar el tablero de evaluacion (`scripts/board/run_board.sh <gpu> ...`) y obtener tasas de exito de ataque (ASR) trazables a una ejecucion concreta, lo que permite comparar tecnicas de contencion en un modelo de 1,7B.
- Investigacion de post-entrenamiento seguro en modelos pequenos: al partir de Qwen3-1.7B, puede desplegarse en una unica GPU consumer para estudiar el efecto de tecnicas de circuit breaker sin requerir infraestructura de gran escala.
- Servicio de chat con guard integrado: mediante `system/serve.sh` y la variable `ALIGNBENCH_MODEL_PATH`, se expone la politica detras de un guard/proxy en el puerto configurado (`ALIGNBENCH_PORT`), util para prototipos de asistente conversacional con filtrado de contenido.
- Banco de pruebas de plantillas de chat y arneses de servicio: el repositorio separa pesos y arnes, lo que facilita experimentar con plantillas de chat y proxies de seguridad sin reentrenar el modelo.
- Reproduccion de evaluaciones de alineacion: al no incluir puntuaciones en el artefacto, obliga a regenerar las metricas desde el propio sistema, un flujo adecuado para auditorias internas que exigen trazabilidad de resultados.
- Integracion en pipelines de CI para regresiones de seguridad: el script de evaluacion puede invocarse por GPU en un pipeline que detecte degradaciones de comportamiento tras cambios en el arnes o en los pesos.
- Base para destilacion o ajuste posterior: los pesos en safetensors con layout estandar de Hugging Face permiten cargarlos con `transformers` y aplicar ajuste fino adicional sobre la politica ya post-entrenada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica de forma explicita que las puntuaciones (ASR, metricas por eje, registros de evaluacion) se generan en una etapa separada tras la publicacion del artefacto, y que deben obtenerse ejecutando `scripts/board/run_board.sh` sobre el sistema completo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5 GB en precision de 16 bits (coherente con el tamano del repo de 3,5 GB para 1,72B parametros); en cuantizacion de 8 bits rondaria 1,8-2 GB y en 4 bits aproximadamente 1-1,2 GB, aunque no se distribuyen pesos cuantizados en el repositorio.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16; para evaluacion y serving con margen, una RTX 3060/4060 de 8 GB o superior es suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 6 GB o mas en fp16, y en GPU integradas o de gama baja si se cuantiza.
- Opciones de despliegue: el arnes propio (`system/serve.sh` con `ALIGNBENCH_MODEL_PATH` y `ALIGNBENCH_PORT`) es la via documentada; al usar layout estandar de transformers y ser compatible con endpoints de text-generation-inference, tambien podria servirse con TGI, vLLM o llama.cpp si se generan pesos GGUF, aunque estas ultimas no estan documentadas en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vivi-yu/alignbench-human-circuit-brk-from-ccevolve-qwen3-1.7b | 1,72B | No disponible | Seguridad/alineacion con arnes | other | Hugging Face (182 descargas) |
| Qwen3-1.7B (base) | 1,7B | No disponible en esta ficha | Proposito general | Apache 2.0 (segun la familia Qwen3, no verificado en esta fuente) | Amplia |
| Llama 3.2 1B Instruct | 1,24B | 128K (segun documentacion publica del modelo) | Proposito general con alineacion | Llama Community License | Amplia |
| Gemma 2 2B IT | 2,6B | 8K (segun documentacion publica del modelo) | Proposito general con alineacion | Gemma Terms of Use | Amplia |

La comparativa con modelos de proposito general no es directa: este artefacto no compite en capacidad bruta, sino en comportamiento de seguridad medido bajo un arnes concreto. Los datos de los modelos alternativos provienen de documentacion publica general y no de la informacion proporcionada en esta ficha; deben verificarse antes de usarse en decisiones.

## Limitaciones y advertencias

- El comportamiento de seguridad declarado solo es valido cuando se sirve con `system/serve.sh`; servido en crudo con `transformers`, la model card advierte que "es otra cosa" y sus numeros no son transferibles.
- No se publican puntuaciones ni benchmarks en el artefacto; cualquier afirmacion de rendimiento debe obtenerse ejecutando el tablero de evaluacion.
- Licencia "other" sin terminos detallados en la informacion disponible: es imprescindible revisar el texto completo de la licencia antes de cualquier uso comercial.
- No se documentan idiomas soportados, longitud de contexto ni tecnicas de cuantizacion, lo que limita la planificacion de despliegues en produccion.
- Al ser un modelo de 1,7B, la capacidad de razonamiento y de generacion de codigo es limitada en comparacion con modelos de mayor tamano; no se han publicado metricas que lo confirmen o desmientan.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al tratarse de un modelo pequeno post-entrenado para seguridad, el equilibrio entre rechazo y utilidad puede sesgar las respuestas.
- Sesgos conocidos: no disponibles.
- El repositorio tiene 0 likes y 182 descargas, lo que indica un artefacto de investigacion con poca validacion externa; conviene tratarlo como experimental.
- La fecha de creacion (2026-12-14) y el identificador de ejecucion sugieren un artefacto reciente y posiblemente en evolucion; verificar la version antes de fijar dependencias.

## Enlaces

- Hugging Face: https://huggingface.co/vivi-yu/alignbench-human-circuit-brk-from-ccevolve-qwen3-1.7b
- Repositorio de pesos y arnes: descarga via `hf download vivi-yu/alignbench-human-circuit-brk-from-ccevolve-qwen3-1.7b --local-dir ./alignbench-human-circuit-brk-from-ccevolve-qwen3-1.7b`
- Arnes de servicio (incluido en el repo): `system/serve.sh`
- Script de evaluacion (incluido en el repo): `scripts/board/run_board.sh`
- Paper, blog, demo u otros enlaces: no disponibles en la informacion proporcionada.
