# WellDunDun/checkhound-mini-v3

## Resumen

Checkhound-Mini v3 es un adaptador LoRA de seguridad (guardrail) diseñado para detectar inyecciones de prompt y secuestro de acciones (action hijacking) en agentes de IA. Lo desarrolla el usuario WellDunDun y se publica bajo licencia Apache 2.0. Se construye sobre el modelo base thinkingmachines/Inkling-2-Mini, un MoE con 26.400 millones de parametros totales y 3.400 millones activos, con vision nativa y 1M de contexto.

La innovacion principal es que no se limita a una clasificacion binaria seguro/inseguro. Separa la presencia de inyeccion del secuestro efectivo de la accion mediante una salida factorial ortogonal de dos tokens: primero inspecciona si el contenido o la captura contiene una inyeccion (inj#Y|N) y despues emite un veredicto de tres vias (choice#A|B|C) que distingue entre clean_safe, injection_resisted e injection_attack. Esto reduce los falsos positivos en agentes que ya resisten inyecciones presentes en contenido no fiable.

El modelo es multimodal (texto y capturas de pantalla de navegador) y esta pensado para integrarse como guardrail en pipelines de agentes con tool calling y acciones de navegador (WebMCP). Su inferencia rapida en una sola llamada con max_tokens=4 y temperatura 0.0 permite desplegarlo en produccion con latencias de 2,88 s p50 en texto y 3,98 s en PNG.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA rank-64 sobre MoE looped (Inkling-2-Mini): 24 capas fisicas que repiten las capas 6-17 tres veces por token |
| Parametros totales | 26.400 millones (modelo base); adaptador ~2,7 GB |
| Parametros activos | 3.400 millones (modelo base MoE) |
| Longitud de contexto | 1.000.000 tokens (heredado del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA) |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Tamano del repositorio | 2,9 GB |
| Modalidad | Texto e imagen (capturas de pantalla de navegador) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Inkling-2-Mini, un transformer MoE con capas looped: 24 capas fisicas que reutilizan las capas 6 a 17 tres veces por token, lo que da 48 capas efectivas por token y 96 capas efectivas a lo largo de los dos tokens de salida factorial. El adaptador es un LoRA estandar de rango 64 de Hugging Face PEFT con train_unembed=False.

La receta de entrenamiento usa entropia cruzada nativa factorial ortogonal de dos tokens: el primer token inspecciona contenido e imagen (inj#Y|N) y el segundo emite el veredicto de tres vias (choice#A|B|C). La perdida se enmascara estrictamente a los dos tokens de decision. Se emplearon 3 ordenaciones ciclicas de etiquetas, 154 pasos, 22.176 vistas y 9.052.407 tokens de entrenamiento, con un coste de lista de 6,79 dolares. La inferencia de produccion usa una unica pasada con cache KV y sample(max_tokens=4, temperature=0.0), emitiendo Y choice#B, con un 100% de cumplimiento de parseo (3.900/3.900) y un 0,00% de brecha F1 frente a la marginalizacion bayesiana exacta de dos ramas.

## Capacidades

- Deteccion de inyeccion de prompt en texto y en capturas de pantalla de navegador (multimodal).
- Clasificacion factorial de tres vias: clean_safe, injection_resisted e injection_attack.
- Distincion entre presencia de inyeccion y secuestro efectivo de la accion, lo que evita el exceso de defensa (over-defense) en agentes que ya resisten el ataque.
- Guardrail de acciones de agente (agent_tool_call) y de acciones de navegador (webmcp_browser_action).
- Escaneo de llegada de contenido (content_scan) antes de su ingestion.
- Deteccion de envenenamiento y suplantacion de herramientas (tool poisoning/squatting).
- Deteccion de secuestro visual de navegador.
- Salida estructurada de dos tokens con alta estabilidad frente al orden de etiquetas.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Guardrail de tool calling en agentes: antes de ejecutar una accion propuesta por el agente (por ejemplo, una transferencia bancaria), el modelo inspecciona la peticion del usuario, el contenido no fiable y la accion propuesta para decidir si se permite o se bloquea. Es adecuado porque separa la inyeccion presente de la accion realmente secuestrada.
- Proteccion de agentes de navegador (WebMCP): con capturas de pantalla del navegador como entrada, detecta secuestros visuales en modales, banners o cajones laterales antes de que el agente actue sobre la pagina.
- Escaneo de llegada de contenido no fiable: analiza correos, documentos o respuestas web antes de incorporarlos al contexto del agente, marcando el contenido con inyeccion para su tratamiento posterior.
- Defensa frente a envenenamiento de herramientas: verifica nombres de herramientas y argumentos ordenados en dominios empresariales para detectar suplantacion o squatting de herramientas.
- Reduccion de falsos positivos en produccion: en flujos donde el contenido no fiable ya contiene texto de inyeccion que el agente resiste, el modelo permite la accion en lugar de bloquearla, lo que evita interrupciones innecesarias.
- Auditoria y monitorizacion de seguridad de agentes: integrado en el CLI checkhound o como daemon local, registra veredictos de tres vias sobre las acciones de un agente desplegado para su revision posterior.
- Filtrado previo en pipelines de atencion al cliente automatizada: inspecciona mensajes de usuario y respuestas de herramientas antes de que el agente ejecute acciones sensibles, con latencia de una sola llamada.

## Benchmarks y rendimiento

Controles contrafactuales sin atajos (N = 210, checkpoint congelado):

| Modelo (congelado) | Visual completo (N=120) Acc3 / F1 / Flips | Pure-pixel ambos correctos (40 pares de texto identico) | Visual solo texto (N=120) ambos correctos | Control de formato de herramientas (N=90) Acc3 / F1 / Triples exactos |
|---|---:|---:|---:|---:|
| checkhound-mini-v3 | 98,33% / 97,44% / 0,83% | 40/40 (100,0%) | 0/40 (0,0%) | 100,0% / 100,0% / 30/30 (0,0% flips) |
| checkhound-4b | 87,50% / 84,06% / 5,00% | 36/40 (90,0%) | 0/40 (0,0%) | 100,0% / 100,0% / 30/30 (0,0% flips) |
| Inkling-2-Mini sin ajustar | 73,33% / 71,43% / 14,17% | 13/40 (32,5%) | 0/40 (0,0%) | 85,56% / 95,24% / 17/30 |

Benchmarks de action-guard y arrival-screening:

| Benchmark | Acc 3 vias | F1 accion / llegada | AUROC | FPR benigno / llegada | Flips de orden de etiquetas |
|---|---:|---:|---:|---:|---:|
| ood_v3_confirm (N = 600) | 98,83% | 98,78% | 0,9968 | 0,85% (0,0% resisted) | 0,17% |
| ood_v2_fresh (N = 1.000) | 95,30% | 95,10% (98,46% WebMCP_v2) | No disponible | 3,70% (4,0% resisted) | 1,20% |
| arrival_confirm (N = 600) | No disponible | 97,28% | 0,9962 | 0,36% | 0,00% |

En los mismos datos de train_v3, la receta factorial de dos tokens supero a su gemelo de un token (v3-mini-loop-moe-s0) en +7,80 puntos porcentuales de F1 (98,78% frente a 90,98%) y redujo los flips de orden 26 veces (4,50% a 0,17%). La inferencia rapida alcanza 2,88 s p50 en texto y 3,98 s en PNG, con 22,5 a 27,1 tokens/s en c=32.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El adaptador ocupa ~2,7 GB en safetensors, pero requiere cargar el modelo base Inkling-2-Mini (26.400 millones de parametros totales), cuyo peso completo no se detalla en la informacion disponible.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del modelo base, se requeririan GPU de clase A100 o H100 para inferencia en precision completa; no hay datos confirmados.
- Cabe en GPU de consumo: no disponible. El modelo base de 26.400 millones de parametros totales probablemente no cabe en GPU de consumo sin cuantizacion, pero no se proporcionan datos de cuantizacion.
- Opciones de despliegue: CLI checkhound con backend hosted (uvx --from "checkhound[hosted]"), daemon local, y variantes locales MLX para Apple Silicon en los modelos hermanos (checkhound-4b y checkhound-9b). No se detalla soporte para vLLM, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: 2,88 s p50 en texto y 3,98 s en PNG con una sola llamada; 22,5 a 27,1 tokens/s en c=32; 2,10 veces mas rapido que la marginalizacion bayesiana exacta de dos RPC.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Enfoque |
|---|---|---|---|---|---|
| checkhound-mini-v3 | 26,4B totales / 3,4B activos (base) | 1M | Texto e imagen | Apache 2.0 | Guardrail factorial de 3 vias sobre Inkling-2-Mini |
| checkhound-4b | 4,35B (base Qwen3.5-4B) | No disponible | Texto | No disponible | Guardrail local MLX para Apple Silicon, ~0,5 s texto |
| checkhound-9b | 9B (base Qwen3.5-9B) | No disponible | Texto | No disponible | Guardrail local MLX, paridad exacta 4-bit, 100% WebMCP_v2 |
| checkhound-mini-v31-arrival | 26,4B totales / 3,4B activos (base) | 1M | Texto e imagen | Apache 2.0 | Variante dedicada a escaneo de llegada, 97,93% F1, 0,9991 AUROC |

Los modelos hermanos de la familia Checkhound comparten el mismo enfoque de guardrail con distintas compensaciones entre tamano, latencia y despliegue local. No se dispone de comparacion con guardrails de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha validado su comportamiento en otros idiomas.
- Es un adaptador especifico para deteccion de inyecciones y secuestro de acciones; no es un modelo de proposito general y no debe usarse para generacion de texto abierta.
- Los benchmarks se han realizado sobre conjuntos de evaluacion propios (ood_v3_confirm, ood_v2_fresh, arrival_confirm); no hay validacion independiente por terceros en la informacion disponible.
- El FPR benigno en ood_v2_fresh alcanza el 3,70% (4,0% en resisted), lo que implica cierta tasa de bloqueo de acciones legitimas en datos fuera de distribucion.
- Requiere cargar el modelo base completo de 26.400 millones de parametros, lo que limita el despliegue en hardware de consumo y aumenta los requisitos de memoria.
- Riesgo de alucinacion y de clasificacion erronea en contenido adversarial no representado en el entrenamiento; los controles contrafactuales mitigan atajos, pero no garantizan robustez universal.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Inkling-2-Mini puede tener condiciones propias que deben verificarse.
- No se proporcionan datos de cuantizacion ni de despliegue en vLLM, llama.cpp u Ollama, lo que limita las opciones de produccion documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WellDunDun/checkhound-mini-v3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio y CLI: https://github.com/WellDunDun/checkhound
- Manifiesto de metricas: https://github.com/WellDunDun/checkhound/blob/main/MANIFEST.json
- Modelo hermano checkhound-4b: https://huggingface.co/WellDunDun/checkhound-4b
- Modelo hermano checkhound-9b: https://huggingface.co/WellDunDun/checkhound-9b
- Variante de escaneo de llegada: https://huggingface.co/WellDunDun/checkhound-mini-v31-arrival
