# SamuelChien821/tcb-qwen3-8b-rlvr

## Resumen

TCB-Qwen3-8B-RLVR es un adaptador LoRA de rango 16 publicado por SamuelChien821 sobre el modelo base Qwen/Qwen3-8B, entrenado con aprendizaje por refuerzo con recompensas verificables (RLVR) mediante GRPO sobre el conjunto Taiwan Construction Bench (TCB), un benchmark orientado a tareas de obra publica y construccion en Taiwan. El adaptador se ha entrenado estrictamente sobre la particion privada del benchmark, disjunta por SHA del split publico, con 600 trayectorias de SFT cold-start y 300 prompts de GRPO en linea sin solapamiento con las tareas publicas.

El modelo resuelve un problema muy concreto: hacer que un LLM generalista de 8B parametros produzca respuestas estructuradas en JSON validas y correctas en el dominio de construccion e infraestructura publica taiwanesa, donde el modelo base falla de forma sistematica (solo un 28,8 % de JSON valido y un 0,0 % de Strict Pass@1). Tras el ajuste, el adaptador alcanza un 100 % de JSON valido y un 6,2 % de Strict Pass@1 en el split publico, con una mejora de +6,2 puntos porcentuales sobre el modelo base.

Es relevante ahora porque ejemplifica una tendencia creciente: adaptadores pequenos (43,6 M de parametros entrenables, 0,2 GB de repositorio) que especializan modelos abiertos en dominios verticales regulados mediante RLVR, sin necesidad de reentrenar el modelo completo. No obstante, el rendimiento absoluto en la tarea estricta sigue siendo bajo, por lo que debe entenderse como una prueba de concepto de investigacion mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre Qwen/Qwen3-8B) |
| Parametros totales | 43.646.976 parametros entrenables en el adaptador (r=16, alpha=32, en todas las proyecciones de atencion y MLP); parametros totales del modelo base no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32 aplicado a todas las proyecciones de atencion y MLP del modelo base Qwen/Qwen3-8B, lo que suma 43.646.976 parametros entrenables. El entrenamiento se ha realizado en dos fases: una fase de SFT cold-start con 600 trayectorias y una fase posterior de RLVR con GRPO en linea sobre 300 prompts adicionales, todas ellas procedentes de la particion privada de Taiwan Construction Bench. La particion privada esta disjunta por SHA de la particion publica, de modo que la evaluacion publicada (N=80) es estrictamente held-out.

La innovacion tecnica principal es el uso de RLVR con GRPO sobre un benchmark de dominio muy especifico, evaluando simultaneamente la validez del JSON y la correccion estricta de la respuesta, incluyendo una vista contrafactual (View B) que comprueba si el modelo responde correctamente cuando se alteran las condiciones del problema. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas adicionales como DPO o decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento en el dominio de construccion e infraestructura publica taiwanesa.
- Produccion de respuestas estructuradas en JSON valido (100 % de validez tras el ajuste, frente al 28,8 % del modelo base).
- Razonamiento contrafactual: el adaptador muestra una mejora notable en la vista View B Counterfactual Strict (12,5 % frente al 0,0 % del base y el 5,0 % del SFT), lo que indica cierta capacidad de responder correctamente cuando se modifican las condiciones del problema.
- Capacidad de seguir instrucciones de dominio especifico gracias al SFT cold-start.
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, agentes, vision, audio ni modos de razonamiento extendido (thinking mode) especificos del adaptador; estas capacidades dependerian, en su caso, del modelo base Qwen3-8B, cuyas especificaciones no se detallan en la ficha.

## Casos de uso

- Validacion de presupuestos y partidas de obra publica: el adaptador puede recibir una descripcion de una tarea de construccion y devolver un JSON estructurado con los campos requeridos, gracias a su 100 % de validez JSON, lo que facilita la integracion en pipelines de procesamiento automatizado.
- Asistencia a licitaciones y pliegos taiwaneses: el modelo puede extraer y estructurar requisitos de pliegos de obra publica, un dominio donde el modelo base produce JSON invalido en mas del 70 % de los casos.
- Investigacion en RLVR aplicado a dominios regulados: el adaptador sirve como referencia reproducible para estudiar como el GRPO en linea mejora la adherencia a formatos estrictos y el razonamiento contrafactual en tareas verticales.
- Evaluacion comparativa de adaptadores LoRA: al publicarse junto a un benchmark abierto (Taiwan Construction Bench), permite reproducir y comparar tecnicas de post-entrenamiento (SFT frente a RLVR) sobre el mismo modelo base.
- Prototipado de asistentes para ingenieria civil: puede integrarse en herramientas internas que necesiten respuestas estructuradas sobre normativa o calculos de obra, siempre con supervision humana dada la baja tasa de acierto estricto.
- Filtrado y clasificacion de consultas tecnicas: el modelo puede clasificar y estructurar consultas de obra publica en categorias JSON, aprovechando la mejora en validez de formato para tareas de enrutamiento.

## Benchmarks y rendimiento

Evaluacion estrictamente held-out sobre el split publico de Taiwan Construction Bench (N=80):

| Brazo | JSON valido | Mean Det. Score | Strict Pass@1 | View A Strict | View B Counterfactual Strict |
|---|---:|---:|---:|---:|---:|
| Qwen/Qwen3-8B Base | 28,8 % | 7,2 % | 0,0 % | 0,0 % | 0,0 % |
| TCB-Qwen3-8B-SFT (Cold-Start LoRA) | 100,0 % | 52,8 % | 3,8 % | 2,5 % | 5,0 % |
| TCB-Qwen3-8B-RLVR (Online GRPO) | 100,0 % | 53,8 % | 6,2 % | 0,0 % | 12,5 % |

- Mejora de Strict Pass@1 del base al RLVR: +6,2 puntos porcentuales (test de signos exacto emparejado, p = 0,062500).
- El RLVR mejora el SFT en Mean Det. Score (+1,0 pp) y en Strict Pass@1 (+2,4 pp), pero empeora en View A Strict (0,0 % frente al 2,5 % del SFT).
- No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general, un modelo base de 8B parametros en precision completa requiere aproximadamente 16 GB de VRAM, y en cuantizacion de 4 bits alrededor de 5-6 GB, pero estos datos no estan confirmados para este adaptador.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: al ser un adaptador PEFT sobre Qwen/Qwen3-8B, se cargaria con la libreria PEFT de Hugging Face junto al modelo base; no se detallan opciones como vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en TCB Public (Strict Pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3-8B Base | 8B (modelo completo) | No disponible | 0,0 % | No disponible en esta ficha | Hugging Face |
| TCB-Qwen3-8B-SFT | 8B + LoRA (43,6 M entrenables) | No disponible | 3,8 % | MIT | Hugging Face |
| TCB-Qwen3-8B-RLVR | 8B + LoRA (43,6 M entrenables) | No disponible | 6,2 % | MIT | Hugging Face |

No se dispone de informacion sobre otros adaptadores o modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El rendimiento absoluto en la tarea estricta es bajo: solo un 6,2 % de Strict Pass@1 y un 53,8 % de Mean Det. Score, lo que indica que la mayoria de las respuestas no son estrictamente correctas.
- En la vista View A Strict el adaptador RLVR obtiene un 0,0 %, peor que el SFT (2,5 %), lo que sugiere que el RLVR puede haber degradado el rendimiento en esa subvista concreta.
- La mejora sobre el modelo base es estadisticamente marginal (p = 0,062500), por lo que no alcanza significacion estadistica convencional al 5 %.
- El adaptador esta entrenado exclusivamente sobre datos de construccion e infraestructura publica taiwanesa; su comportamiento fuera de ese dominio no esta documentado.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion especifico, limitaciones de contexto o idioma mas alla de lo indicado.
- La licencia MIT permite uso comercial, pero el modelo base Qwen/Qwen3-8B tiene su propia licencia que debe verificarse antes de cualquier despliegue en produccion.
- No se recomienda su uso en produccion sin supervision humana dado el bajo rendimiento estricto y la ausencia de datos sobre robustez, latencia y requisitos de hardware.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/SamuelChien821/tcb-qwen3-8b-rlvr
- Showcase del benchmark: https://blobfish.ai/xd-construction
- Repositorio del benchmark: https://github.com/blobfishai/taiwan-construction-bench
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
