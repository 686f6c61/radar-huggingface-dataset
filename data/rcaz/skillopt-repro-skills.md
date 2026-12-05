# RCaz/skillopt-repro-skills

## Resumen

`RCaz/skillopt-repro-skills` no es un modelo de lenguaje con pesos entrenados, sino un repositorio de artefactos de reproduccion del bucle SkillOpt, un procedimiento de optimizacion de "skills" (documentos de instrucciones en markdown) descrito en el paper arXiv 2605.23904 y con implementacion oficial en microsoft/SkillOpt. El repositorio contiene la skill entrenada, el historial completo de los 16 pasos del optimizador, las skills candidatas por paso, los registros de evaluacion y las configuraciones YAML empleadas en cada etapa.

El experimento se ejecuta sobre LiveMathematicianBench con un modelo objetivo congelado Qwen3.5-4B y un optimizador Qwen3.6-35B-A3B-FP8. El resultado principal reportado por el autor es una mejora en el subconjunto de test reservado (150 items) de 0.1733 con la skill semilla inicial a 0.3333 con la skill entrenada, es decir, +16.0 puntos, frente a un baseline sin skill de 0.2200 y una skill generada one-shot de 0.2467. El paper original reporta +29.6 para esta misma combinacion de modelo y benchmark, por lo que la reproduccion queda por debajo de la cifra publicada.

La relevancia practica del artefacto es que la skill resultante es markdown plano: cualquier harness de agente puede cargarla como system prompt para obtener el comportamiento adaptado sin llamadas de inferencia adicionales. El interes tecnico esta en el propio bucle de optimizacion (generacion de parches, evaluacion con puerta de aceptacion y seleccion de versiones) mas que en un modelo desplegable de forma convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de artefactos (skill en markdown y registros de ejecucion); el bucle usa modelos Qwen como objetivo y optimizador |
| Parametros totales | No disponible como modelo; el objetivo del experimento es Qwen3.5-4B y el optimizador Qwen3.6-35B-A3B-FP8 (MoE, segun nomenclatura) |
| Parametros activos | No disponible (el optimizador es un MoE A3B, aproximadamente 3B activos por token segun la nomenclatura) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El optimizador se ejecuta en FP8; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No aplica: la skill es un fichero `best_skill.md` de 5 KB; los registros son JSON, logs y YAML |

## Arquitectura y entrenamiento

El repositorio no entrena pesos. El procedimiento SkillOpt optimiza un documento de instrucciones (la "skill") mediante un bucle iterativo: un optimizador propone parches sobre la skill actual, se evalua la skill candidata con el modelo objetivo congelado sobre un conjunto de rollout, y una puerta de aceptacion decide si el parche se incorpora. En esta ejecucion se registran 16 pasos del optimizador con 5 parches aceptados, 9 rechazados y 2 omitidos, ademas de una meta-skill del lado del optimizador por epochs.

La innovacion destacable es la evolucion de la skill semilla hacia heuristicas estructuradas, en particular una politica meta aprendida de "resultado mas fuerte": cuando una opcion afirma que existe un teorema mas fuerte, el modelo comprueba si las demas opciones son versiones mas debiles de ese teorema (casos de igualdad, mejoras de regularidad, tasas mas ajustadas), junto con reglas de aislamiento de parametros tecnicos. El artefacto es portable porque la skill se inyecta como system prompt sin coste de inferencia adicional.

## Capacidades

- Proporciona una skill en markdown lista para usar como system prompt en cualquier harness de agente, sin llamadas extra al modelo.
- Incluye el historial completo de optimizacion (`history.json`) con puntuaciones de rollout, recuento de parches, decisiones de puerta y versiones de la skill por paso.
- Incluye skills candidatas por paso y registros de la meta-skill por epoch del optimizador.
- Incluye predicciones de la evaluacion de puerta (`selection_eval_baseline/`) y el log de entrenamiento completo.
- Incluye las configuraciones YAML exactas de cada etapa en `configs_used/`.
- Permite reproducir el experimento sobre LiveMathematicianBench y, segun la model card, reentrenar sobre otro benchmark usando los splits publicados.
- No ofrece generacion de texto, vision, audio ni tool calling por si mismo: esas capacidades dependen del modelo objetivo sobre el que se aplique la skill.

## Casos de uso

- Reproduccion de resultados de investigacion: cargar `best_skill.md` como system prompt de Qwen3.5-4B y evaluar sobre el subconjunto determinista de 150 items de LiveMathematicianBench para verificar la mejora reportada de 0.1733 a 0.3333.
- Auditoria del bucle de optimizacion: analizar `history.json` para estudiar que parches fueron aceptados y rechazados y por que, util para entender la dinamica de la puerta de aceptacion.
- Desarrollo de heuristicas de razonamiento matematico: reutilizar la politica de "resultado mas fuerte" y las reglas de aislamiento de parametros tecnicos en otros dominios de seleccion multiple con opciones jerarquicas.
- Reentrenamiento sobre un benchmark propio: partir de los splits y las configuraciones YAML para lanzar un nuevo bucle SkillOpt con otro conjunto de evaluacion.
- Mejora de agentes sin reentrenamiento: desplegar la skill como instruccion de sistema en un agente existente para adaptar su comportamiento en tareas de matematicas sin coste de inferencia adicional.
- Docencia e investigacion sobre optimizacion de prompts: usar los registros paso a paso como material para estudiar la evolucion de una skill desde la semilla hasta la version final.
- Comparacion de estrategias de adaptacion: contrastar la skill entrenada (0.3333) con el baseline sin skill (0.2200) y con la skill one-shot (0.2467) en el mismo subconjunto de test.

## Benchmarks y rendimiento

| Metodo | Resultado en test reservado (150 items) |
|---|---|
| Skill semilla inicial S_0 | 0.1733 |
| Skill entrenada | 0.3333 |
| Baseline sin skill | 0.2200 |
| Skill one-shot generada por LLM | 0.2467 |
| Primera ejecucion core independiente (recuperada de log) | 0.2533 → 0.4467 |
| Cifra reportada en el paper (mismo modelo y benchmark) | +29.6 puntos |

La mejora medida en esta reproduccion es de +16.0 puntos (0.1733 → 0.3333), inferior a los +29.6 del paper. No se publican resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- No aplica al repositorio en si: el artefacto principal es un fichero markdown de 5 KB y registros JSON/YAML de tamano reducido.
- Para reproducir el bucle completo se necesita ejecutar el modelo objetivo Qwen3.5-4B (inferencia) y el optimizador Qwen3.6-35B-A3B-FP8 (MoE con aproximadamente 3B activos), lo que exige VRAM para FP8 del optimizador; el valor concreto no esta disponible.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del optimizador en FP8 se requiere una GPU de clase profesional con memoria suficiente para pesos en FP8 y cache KV.
- Despliegue: no se documentan opciones de servido (vLLM, llama.cpp, Ollama, TGI) en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Tipo | Modelo objetivo | Resultado en LiveMathematicianBench | Licencia |
|---|---|---|---|---|
| RCaz/skillopt-repro-skills | Skill entrenada + registros | Qwen3.5-4B | 0.3333 (test 150 items) | No disponible |
| Skill semilla S_0 | Skill inicial | Qwen3.5-4B | 0.1733 | No disponible |
| Skill one-shot | Skill generada por LLM | Qwen3.5-4B | 0.2467 | No disponible |
| Baseline sin skill | Sin adaptacion | Qwen3.5-4B | 0.2200 | No disponible |

No se dispone de comparativas con otros repositorios de skills o artefactos de optimizacion de prompts en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo desplegable: sin un modelo objetivo (Qwen3.5-4B u otro) la skill no produce ninguna capacidad por si misma.
- La mejora reproducida (+16.0 puntos) queda lejos de la reportada en el paper (+29.6), lo que limita las conclusiones sobre la robustez del metodo.
- Los resultados se miden sobre un subconjunto determinista de 150 items de un unico benchmark matematico; la generalizacion a otros dominios no esta verificada.
- La licencia no esta declarada en la informacion disponible, por lo que el uso comercial queda en incertidumbre y requiere consulta al autor.
- No se documentan idiomas soportados ni sesgos conocidos; el comportamiento dependera del modelo objetivo sobre el que se aplique.
- Riesgo de alucinacion heredado del modelo objetivo; la skill solo modula heuristicas de seleccion, no verifica la correccion matematica de las respuestas.
- El repositorio incluye registros de ejecucion y configuraciones que pueden quedar obsoletos si cambian las versiones de los modelos Qwen citados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RCaz/skillopt-repro-skills
- Paper SkillOpt: https://arxiv.org/abs/2605.23904
- Codigo oficial: https://github.com/microsoft/SkillOpt
- Informe completo de reproduccion: https://huggingface.co/buckets/RCaz/skillopt-repro
- Transcripcion del experimento: https://huggingface.co/datasets/RCaz/hf-chat-traces/blob/main/c16c10fc.jsonl
- Splits para reentrenamiento: https://huggingface.co/RCaz/skillopt-repro-splits
- Prueba interactiva de la skill: https://hf.co/chat?mode=ml-intern
