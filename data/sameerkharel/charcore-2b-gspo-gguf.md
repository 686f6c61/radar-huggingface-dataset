# sameerkharel/CharCore-2B-GSPO-GGUF

## Resumen

CharCore-2B-GSPO-GGUF es la version cuantizada en formato GGUF de CharCore-2B-GSPO, un modelo de 1.942.653.248 parametros (aproximadamente 2B) desarrollado por el usuario sameerkharel y orientado a la generacion de especificaciones estructuradas para animacion de personajes y fisica en Blender. El modelo deriva de la familia Qwen3.5 y se distribuye bajo licencia Apache 2.0, con dos variantes de cuantizacion (Q4_K_M y Q8_0) pensadas para ejecucion en CPU.

Su relevancia practica radica en el ajuste especifico mediante GSPO (Group Sequence Policy Optimization) sobre tareas de creacion y modificacion de rigs de personajes: el autor reporta mejoras sustanciales en seguridad biomecanica, coincidencia de fisica de tela y reescritura no destructiva de especificaciones. El modelo se publica como companion local de Blender, con integracion prevista via llama-server y Ollama, y no como un modelo generalista de proposito multiple.

El repositorio ocupa 4.1 GB y contiene unicamente artefactos de inferencia (no pesos completos en safetensors), por lo que su uso esta pensado para despliegue local en estaciones de trabajo con CPU, sin necesidad de GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (detalles de capas y atencion no disponibles) |
| Parametros totales | 1.942.653.248 (aproximadamente 2B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (4 bits, recomendada) y Q8_0 (8 bits) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo base es sameerkharel/CharCore-2B-GSPO, del que este repositorio solo publica las conversiones cuantizadas a GGUF. Los tags del Hub indican que pertenece a la familia qwen3_5, con un total de 1.942.653.248 parametros, lo que situa el backbone en la clase de 2B. No se dispone de informacion sobre el numero de capas, dimensiones de atencion, ventana de contexto nativa ni regimen de entrenamiento multiplicativo.

El ajuste se realizo con GSPO (Group Sequence Policy Optimization), segun se deduce del nombre del modelo base y de la comparativa de la model card. El autor publica una tabla comparativa entre el modelo base sin ajustar y el ajustado sobre 240 prompts bloqueados no vistos, lo que sugiere una evaluacion especifica de dominio en lugar de benchmarks generalistas. No se documentan datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset, ni si hubo pasos adicionales de RLHF o DPO.

## Capacidades

- Generacion de texto estructurado en JSON estricto para especificaciones de animacion de personajes.
- Generacion de poses y secuencias de joints orientadas a rigs de personajes con restricciones biomecanicas (evitar torsiones de torso de 360 grados y rodillas invertidas).
- Creacion de configuraciones de fisica de tela y de otras propiedades fisicas en el contexto de Blender.
- Reescritura no destructiva de especificaciones existentes (operacion "delta rework" o reescritura diferencial).
- Modo conversacional, segun el tag conversational del Hub.
- Compatibilidad con endpoints HTTP mediante llama.cpp (llama-server) y Ollama.
- No se documentan capacidades de vision, audio, tool calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Generacion asistida de rigs de personaje en Blender: el modelo produce JSON con la estructura de huesos, jerarquia y restricciones, que un script integrado en Blender consume para construir el rig automaticamente.
- Validacion biomecanica en pipelines de animacion: el modelo evita explicitamente articulaciones fuera de rango (torso con giros de 360 grados, rodillas invertidas), reduciendo la necesidad de correccion manual posterior.
- Configuracion de simulacion de tela: genera especificaciones de cloth physics que coinciden con las esperadas (el autor reporta 34.2% de equivalencia exacta frente a 0.0% del modelo base).
- Reescritura incremental de especificaciones existentes: dado un JSON de rig o fisica ya valido, el modelo produce un parche minimo que conserva el resto de campos, con una media de 52.3 tokens por reescritura (frente a 143.5 en el modelo base).
- Integracion en herramientas de automatizacion local: al ejecutarse en CPU con llama-server en el puerto 8081, puede consumirse desde un addon de Blender o un script externo sin depender de GPU ni de APIs en la nube.
- Prototipado rapido de personajes en entornos sin GPU: la cuantizacion Q4_K_M permite iterar sobre prompts de rig y fisica en portatiles, con un throughput que el autor situa en mas de 100 tokens por segundo en CPU.

## Benchmarks y rendimiento

La model card publica una comparativa del modelo base frente al ajustado con GSPO sobre 240 prompts no vistos:

| Metrica (n = 240) | Base sin ajustar | CharCore-2B-GSPO |
|---|---|---|
| JSON estricto valido | 61.2% | 54.6% |
| 100% biomecanicamente seguro | 28.8% | 53.3% |
| CREATE: coincidencia exacta de cloth physics | 0.0% | 34.2% |
| CREATE: MAE de pose de joints (menor es mejor) | 36.44 grados | 22.35 grados |
| CREATE: tokens de salida medios | 139.3 | 309.1 |
| DELTA REWORK: parche no destructivo exacto | 0.0% | 93.3% |
| DELTA REWORK: tokens medios por reescritura | 143.5 | 52.3 |
| HEAL: auto-reparacion de especificacion corrupta | 0.0% | 0.0% |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB en GPU si se ejecuta en CPU; en GPU, aproximadamente 1.5-2.0 GB para Q4_K_M y 2.5-3.0 GB para Q8_0 (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: no se especifican; el modelo esta disenado explicitamente para ejecucion en CPU de portatiles.
- Compatibilidad con GPU de consumo: si, cabe en cualquier GPU consumer con mas de 3 GB de VRAM, aunque no es el caso de uso principal.
- Opciones de despliegue: llama.cpp (llama-server), Ollama y cualquier runtime compatible con GGUF que acepte arquitectura qwen3_5.
- Latencia y throughput: el autor afirma mas de 100 tokens por segundo en CPU de portatil, aunque no se detallan ni la CPU de referencia ni el tamano de prompt empleado.
- Compatibilidad con endpoints: el tag endpoints_compatible del Hub indica que puede servirse a traves de la infraestructura estandar de llama.cpp.

## Comparativa con modelos similares

No se dispone de datos publicados para construir una comparativa fiable con otros modelos de la misma categoria. El modelo pertenece a una clase de 2B de la familia Qwen3.5, pero no se ha documentado la comparativa con otras variantes Qwen3.5, y no existen alternativas publicas conocidas especializadas en generacion de especificaciones de rig y fisica para Blender. Se indica como no disponible.

## Limitaciones y advertencias

- La tasa de JSON estricto valido empeora tras el ajuste (54.6% frente a 61.2% del base), por lo que el modelo no garantiza salida parseable en todos los casos y el consumidor debe validar y reintentar.
- La tarea de auto-reparacion de especificaciones corruptas (HEAL) no muestra mejora alguna: 0.0% tanto en base como en ajustado.
- El modelo depende de un dominio muy restringido (Blender, rigs, fisica de personajes) y no se ha evaluado su comportamiento fuera de ese dominio.
- No se informa de idiomas soportados; se desconoce si el ajuste GSPO pueda degradar el multilingueismo nativo de Qwen3.5.
- La longitud de contexto no se documenta, lo cual impide garantizar el manejo de especificaciones largas.
- Riesgo de alucinacion en campos de rig no presentes en el prompt; el autor no aporta metricas de fidelidad semantica mas alla del MAE de pose.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, siempre que se conserve el aviso de licencia.
- La fecha de creacion (27 de diciembre de 2026) y el numero de descargas (0) indican un modelo muy reciente y sin validacion externa de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sameerkharel/CharCore-2B-GSPO-GGUF
- Modelo base: https://huggingface.co/sameerkharel/CharCore-2B-GSPO
