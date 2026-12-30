# SC117/Qwen-AgentWorld-35B-A3B-MTP-APEX-GGUF

## Resumen

Qwen-AgentWorld-35B-A3B-MTP-APEX-GGUF es una distribucion cuantizada en GGUF del modelo Qwen-AgentWorld-35B-A3B, publicado por el usuario SC117 y basado en el checkpoint original de Qwen. Se trata de un modelo de lenguaje tipo world model especializado en simulacion de entornos para agentes: recibe acciones e historial y predice el estado siguiente del entorno, en lugar de operar como un asistente conversacional generico.

El modelo subyacente es un Qwen3.5 MoE con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional de inferencia respecto a un denso del mismo tamano. Esta release anade una capa MTP (multi-token prediction) nativa extraida de los tensores publicos de Qwen3.5-35B-A3B y convierte el resultado a BF16 GGUF antes de cuantizarlo en tiers APEX-I con una imatrix especifica.

Es relevante porque permite ejecutar el world model fuera de GPUs de datacenter mediante formato GGUF, algo poco comun en modelos MoE de 35B orientados a simulacion agentica. La relevancia practica esta limitada por el propio diseno del modelo: su proposito es simular entornos, no actuar como asistente general ni como modelo de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 MoE con capa MTP nativa inyectada |
| Parametros totales | 35B (aproximado, segun model card de la release) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Tiers APEX-I en GGUF; BF16 GGUF previo a la cuantizacion |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Ruta de mezclador MoE | 256 expertos enrutados, 8 activos por token |
| Modelo base | Qwen/Qwen-AgentWorld-35B-A3B |
| Tamano del repo | 82,1 GB |
| Descargas | 3.425 |
| Likes | 7 |
| Fecha de creacion | 2026-07-08 |
| Ultima actualizacion | 2026-12-30 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3.5 MoE: una mezcla de expertos con 256 expertos enrutados y 8 activos por token, con 35B parametros totales y unos 3B activos. Esta release no ha recibido LoRA ni abliteration; el autor indica que el checkpoint conserva los pesos originales de Qwen. Sobre ese checkpoint se anadio una unica capa MTP (multi-token prediction) extraida de los tensores `mtp.*` del modelo publico Qwen3.5-35B-A3B tras una verificacion por probe; la receta y las fuentes figuren en `recipe/source-recipe.json` del repositorio.

El flujo de produccion fue: inyeccion de la capa MTP en el safetensors, conversion a GGUF en BF16 y cuantizacion a los distintos tiers APEX-I empleando una imatrix especifica del modelo. El autor advierte explicitamente en el README que la imatrix usada no esta archivada, por lo que la reproduccion es aproximada. No se detallan en la informacion disponible el corpus de entrenamiento original, el numero de tokens consumidos, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se especifica la longitud de contexto nativa ni el esquema exacto de atencion.

## Capacidades

- Simulacion de entornos agenticos: predice estados de entorno a partir de acciones e historial, segun la definicion del modelo de world model.
- Generacion de texto condicionada a contexto de agente (observaciones, acciones, transiciones).
- Soporte declarado de multimodalidad por los tags del repositorio (tag `multimodal`), aunque la informacion disponible no detalla modalidades soportadas.
- Capacidad multilingue limitada a ingles y chino.
- Decodificacion acelerada mediante la capa MTP inyectada (prediccion multi-token), compatible con motores que la habiliten.
- **No** recomendado por el autor como asistente diario, modelo de codigo ni backbone de agente autonomo general, salvo que se necesite el comportamiento de world model.

## Casos de uso

- Simulacion de entornos para entrenamiento por RL de agentes: el modelo actua como sustituto de un entorno real (por ejemplo, entornos de navegacion o interaccion con herramientas) generando transiciones estado-accion a bajo coste, evitando latencias del entorno real durante rollouts.
- Evaluacion offline de politicas agenticas: dados un estado inicial y una secuencia de acciones, el modelo devuelve estados siguientes, permitiendo comparar politicas sin necesidad de ejecutar el entorno real.
- Generacion sintetica de trayectorias para datasets de agentes: se pueden producir trazas estado-accion-estado para entrenar modelos de politica o para aumentar datasets de tool use.
- Planificacion con contrafactuales: el modelo permite predecir el resultado de acciones alternativas en el mismo estado, util para elegir acciones en agentes basados en busqueda o evaluacion por simulacion.
- Entornos de prueba para sistemas de agentes: usar el world model como sandbox para validar pipelines de agentes antes de conectarlos a herramientas reales con efectos laterales.
- Investigacion sobre world models en lenguaje: experimentar con predicciones de estado en entornos textuales y medir la fidelidad de las simulaciones frente a entornos reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en detalle. El tamano del repositorio (82,1 GB) cubre todos los tiers APEX-I; la VRAM concreta depende del tier descargado y de la longitud de contexto.
- GPU recomendadas: no disponibles en la informacion proporcionada. Perfil razonable para un MoE de ~35B totales cuantizado: GPU con 24-48 GB para cargar el modelo completo o descarga a CPU segun motor.
- GPU de consumo: no disponible de forma explicita; los tiers cuantizados APEX-I estan pensados para despliegue en hardware con capacidad reducida, pero no se confirman modelos concretos (RTX 3060, 4090, etc.) en la informacion.
- Despliegue: al ser GGUF, es compatible con motores tipo llama.cpp y derivados (Ollama, LM Studio, KoboldCpp) segun permitan el esquema MoE de Qwen3.5. No se indica compatibilidad con vLLM, TGI u otros.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen-AgentWorld-35B-A3B-MTP-APEX-GGUF | 35B totales / ~3B activos | No disponible | Apache-2.0 | Hugging Face (GGUF) | World model para agentes, con MTP | 
| Qwen/Qwen-AgentWorld-35B-A3B | 35B totales / ~3B activos | No disponible | Apache-2.0 (segun base) | Hugging Face | Checkpoint original en safetensors |
| Qwen3.5-35B-A3B | 35B totales / ~3B activos | No disponible | Apache-2.0 | Hugging Face | Modelo general Qwen3.5 MoE; fuente de los tensores MTP |

Los modelos comparables en la misma categoria (world models de agentes publicados en abierto con arquitectura MoE comparable) no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que el modelo esta disenado para simulacion de entornos y no se recomienda como asistente general, modelo de codigo o backbone de agente autonomo.
- La imatrix usada en la cuantizacion no esta archivada; la reproduccion de los tiers APEX-I es aproximada y puede variar respecto al pipeline original.
- La capa MTP procede de otro modelo (Qwen3.5-35B-A3B), no del checkpoint original; el autor indica que se verifico por probe, pero es una modificacion respecto al publicado por Qwen.
- Idiomas soportados limitados a ingles y chino; no se reporta soporte de castellano.
- No hay datos publicados de benchmarks, por lo que la calidad de la simulacion no esta cuantificada.
- Licencia Apache-2.0 con base Qwen; revisar terminos del modelo base (`Qwen/Qwen-AgentWorld-35B-A3B`) por si anaden condiciones adicionales.
- No se especifica longitud de contexto, lo que dificulta dimensionar el presupuesto de memoria en simulaciones largas.
- Los tags incluyen `multimodal`, pero no hay documentacion sobre el modo multimodal en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/SC117/Qwen-AgentWorld-35B-A3B-MTP-APEX-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen-AgentWorld-35B-A3B
- QA en chino (README_zh): https://huggingface.co/SC117/Qwen-AgentWorld-35B-A3B-MTP-APEX-GGUF/blob/main/README_zh.md
- Receta de cuantizacion: `recipe/source-recipe.json` dentro del repositorio del autor.
