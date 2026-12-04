# zxzinn/strands-decider-E4B-int8-fp8

## Resumen

strands-decider-E4B-int8-fp8 es una version pre-cuantizada del modelo StrandsAgents/strands-decider-E4B-gemma4-v2-2611, un modelo de decision derivado de la familia Gemma 4 con aproximadamente 7.630 millones de parametros totales y 42 capas. Lo publica el usuario zxzinn y su proposito no es la generacion de texto abierta, sino la clasificacion y la toma de decisiones estructuradas (routing, hooks de agente, limites text-to-SQL y deteccion de fuga de datos) dentro de pipelines de agentes. El pipeline declarado en Hugging Face es text-classification.

La relevancia de esta ficha esta en el empaquetado: el autor redistribuye el modelo base en un formato propio denominado northbrio_int8_embed_fp8_dyn_v1, con embeddings en INT8 simetrico por fila y lineales del decodificador en FP8 dinamico mediante torchao, manteniendo la torre de vision en bfloat16. El objetivo declarado es una carga de bajo consumo de VRAM sin picos de memoria, con una reduccion de peso aproximadamente a la mitad respecto al checkpoint en bfloat16.

El modelo solo declara soporte para ingles y chino, tiene licencia Apache-2.0 y se distribuye como safetensors con un manifiesto de cuantizacion, sin pickle. No es un modelo conversacional generalista: es un componente de decision que devuelve etiquetas y probabilidades calibradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (familia Gemma 4), 42 capas, con torre de vision y proyecciones multimodales |
| Parametros totales | 7.632.868.736 (7,63 mil millones) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Embeddings INT8 simetrico por fila (qweight + row_scale/embed_scale en BF16); lineales del decodificador en FP8 dinamico (float8_e4m3fn, escalas float32); torre de vision y proyecciones en BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors + quantization_manifest.json (formato northbrio_int8_embed_fp8_dyn_v1), sin pickle |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder de 42 capas de la familia Gemma 4, con un total de 7.632.868.736 parametros. La model card describe una torre de vision y proyecciones multimodales, ademas de un audio_tower que en esta version se omite por no ser necesario para la tarea de decision. El checkpoint tambien elimina el lm_head, lo que confirma que la salida no es generativa de vocabulario completo sino orientada a clasificacion y decision. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base.

La innovacion tecnica de esta version es el esquema de cuantizacion. Los embeddings embed_tokens y embed_tokens_per_layer se almacenan en INT8 simetrico por fila con escalas en BF16, mientras que las 342 capas lineales del decodificador (repartidas en 42 capas) se cuantizan con Float8DynamicActivationFloat8WeightConfig de torchao en float8_e4m3fn con escalas float32. La model card menciona ademas el uso de torch.compile en modo default con dynamic=True, atencion SDPA bidireccional de prefijo empaquetada y poda de tokens con KV compartida en la capa 24 durante la evaluacion. No se detalla el proceso de entrenamiento del modelo base ni el dataset de calibracion de la cuantizacion.

## Capacidades

- Clasificacion y decision estructurada: el modelo devuelve etiquetas de decision con probabilidades calibradas, no texto libre.
- Routing de peticiones: evaluado en un suite de enrutamiento con resultados 12/12 en smoke, 27/26 en boundary R-M y 4/4 en imagenes.
- Hooks de agente: deteccion de eventos y disparadores en pipelines de agentes, con 49/50 en el suite correspondiente (un falso positivo, cero falsos negativos).
- Limites text-to-SQL: clasificacion de peticiones en el limite de consultas SQL, con 31/32 (16 en ingles, 15 en chino).
- Deteccion de fuga de datos (DLP) en chino tradicional: 24/24 en modo simple y multi, incluida la variante de cuatro cabeceras.
- Capacidad multimodal parcial: conserva la torre de vision y las proyecciones en BF16, por lo que puede procesar entradas de imagen en las tareas evaluadas.
- Multilingue limitado: ingles y chino (incluido chino tradicional) segun la model card.
- Calibracion de confianza: ECE de 0,0463 y cero errores de alta confianza (>=0,90) sobre 168 casos.
- No soporta generacion de texto abierta ni tool calling generativo: el lm_head se ha eliminado del checkpoint.

## Casos de uso

- Enrutamiento de peticiones en un agente multi-herramienta: el modelo clasifica cada entrada y decide que herramienta o flujo activar, con latencias p50 de 38 ms que permiten integrarlo en el camino critico de un agente sin penalizacion perceptible.
- Deteccion de limites en text-to-SQL: se usa como guardarrail que decide si una consulta cae dentro del dominio permitido antes de ejecutar SQL, con soporte bilingue ingles/chino y 31/32 de acierto en el suite de evaluacion.
- Prevencion de fuga de datos (DLP) en entornos de chino tradicional: clasifica contenido sensible en modo simple y multi-cabecera, con 24/24 en el suite y latencia p50 de 57,77 ms en la variante de cuatro cabeceras.
- Hooks y disparadores de agentes: se integra como clasificador de eventos que activa acciones (notificaciones, bloqueos, escalados) con 49/50 de acierto y cero falsos negativos, lo que reduce el riesgo de omitir eventos criticos.
- Despliegue en hardware de baja VRAM: con 7,429 GiB de VRAM activa y 8,0 GiB de pico en inferencia, cabe en GPUs de consumo con 12 GB o mas y permite ejecutar el clasificador junto a otros componentes en la misma maquina.
- Clasificacion de imagenes en pipelines de decision: al conservar la torre de vision en BF16, puede evaluar entradas visuales en tareas de routing (4/4 en el suite de imagenes) sin un modelo de vision separado.
- Servicio de alta concurrencia: con throughput de 20,02 QPS a batch 1 y 31,47 QPS a batch 8, es adecuado para clasificacion en linea con varios workers sobre una sola GPU.

## Benchmarks y rendimiento

Resultados verificados por el autor sobre NVIDIA GB10 (sm_121), comparando el checkpoint cuantizado con la referencia bf16_eager sobre un suite retenido de 202 decisiones:

| Metrica | Cuantizado | Baseline bf16_eager |
|---|---:|---:|
| VRAM activa / pico de carga / pico de inferencia (GiB) | 7,429 / 7,429 / 8,0 | 14,230 / 14,230 / 14,346 |
| Latencia global p50 / p95 (ms) | 38,07 / 62,27 | 121,19 / 153,98 |
| DLP zh-TW de cuatro cabeceras, p50 (ms) | 57,77 | 177,79 |
| Throughput B1 / B4 / B8 (QPS) | 20,02 / 30,07 / 31,47 | 8,09 / 8,07 / 8,06 |
| Suite 1 routing (smoke / boundary R-M / inv / img) | 12-12 / 27-26 / True / 4/4 | 12-12 / 27-26 / True / 4/4 |
| Suite 2 hooks de agente | 49/50 (FP=1, FN=0) | 49/50 |
| Suite 3 limite text-to-SQL | 31/32 (EN=16, ZH=15) | 31/32 |
| Suite 4 DLP zh-TW (simple+multi / sub 4 cabeceras) | 24/24 (16/16) | 24/24 (16/16) |
| ECE de calibracion / errores de alta confianza (>=0,90) | 0,0463 / 0/168 | 0,0477 / 0/169 |
| Cambios de decision frente a bf16_eager (max abs dp) | 0/202 (0,0566) | referencia |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 7,429 GiB en carga y ejecucion, 8,0 GiB de pico en inferencia segun medicion del autor en GB10.
- GPU recomendadas: NVIDIA GB10 (plataforma medida, sm_121). Para otras arquitecturas no hay medicion publicada; el soporte de FP8 depende de la generacion de GPU (Ada Lovelace o posterior para FP8 nativo).
- GPU de consumo: cabe en tarjetas con 12 GB o mas de VRAM; con 8 GB el margen es muy ajustado y depende del runtime.
- Opciones de despliegue: el formato northbrio_int8_embed_fp8_dyn_v1 requiere el manifiesto de cuantizacion y torchao; la model card cita torch.compile con dynamic=True. No se declara soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput medidos: p50 de 38,07 ms y p95 de 62,27 ms en el suite global; 20,02 QPS a batch 1, 30,07 QPS a batch 4 y 31,47 QPS a batch 8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| strands-decider-E4B-int8-fp8 | 7,63 mil millones | no disponible | Clasificacion/decision, FP8+INT8 | Apache-2.0 | Hugging Face (repo de 7,9 GB) |
| StrandsAgents/strands-decider-E4B-gemma4-v2-2611 | no disponible en la informacion | no disponible | Modelo base de decision, BF16 | Apache-2.0 | Hugging Face |
| Gemma 4 (familia base) | no disponible en la informacion | no disponible | Generacion de texto multimodal | Terminos de Gemma | Hugging Face |

No se dispone de datos de benchmarks comparativos con otras alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de decision, no generativo: el lm_head y el audio_tower se han eliminado, por lo que no puede usarse para generacion de texto ni para tareas de audio.
- Idiomas limitados a ingles y chino; no hay soporte declarado de castellano ni de otras lenguas.
- La cuantizacion FP8 depende de soporte hardware; en GPUs sin FP8 nativo el rendimiento puede degradarse o requerir emulacion.
- El formato propietario northbrio_int8_embed_fp8_dyn_v1 exige el manifiesto de cuantizacion y torchao; no es directamente compatible con runtimes estandar como llama.cpp u Ollama.
- Riesgo de alucinacion y de clasificacion erronea en dominios no cubiertos por el suite de evaluacion; los resultados (202 decisiones) son un conjunto limitado y no garantizan generalizacion.
- Sesgos desconocidos: no se documenta la composicion del dataset de entrenamiento ni del de calibracion.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y sus derivados pueden estar sujetos adicionalmente a los terminos de la familia Gemma; conviene verificar la compatibilidad antes de produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de los resultados reportados por el autor.
- La calibracion reportada (ECE 0,0463) es especifica del suite evaluado; en produccion con distribuciones distintas puede degradarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zxzinn/strands-decider-E4B-int8-fp8
- Modelo base: https://huggingface.co/StrandsAgents/strands-decider-E4B-gemma4-v2-2611
- Commit del modelo base: 1717bca732ba4ef8c8c531fbc9875fafaf858811
- torchao (libreria de cuantizacion citada): no disponible en la informacion proporcionada
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada
