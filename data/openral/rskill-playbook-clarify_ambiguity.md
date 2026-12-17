# OpenRAL/rskill-playbook-clarify_ambiguity

## Resumen

`rskill-playbook-clarify_ambiguity` es un artefacto del proyecto OpenRAL, publicado en Hugging Face con el identificador `OpenRAL/rskill-playbook-clarify_ambiguity`. No es un modelo neuronal: es un *playbook* simbólico de tipo `rskill-kind:playbook` y rol `s2` que el Reasoner de OpenRAL inyecta en su prompt de sistema para seguir un procedimiento operativo estándar (SOP). Su función es resolver objetivos ambiguos o poco especificados antes de actuar: primero consulta la memoria espacial y la escena, y solo pregunta al operador cuando la ambigüedad persiste y la acción es irreversible (colocar, verter, abrir).

El repositorio no contiene pesos ni código de inferencia (`inference: false`, tamaño 0.0 GB); el contenido operativo es el fichero `PLAYBOOK.md`, que define el procedimiento de decisión. El playbook compone herramientas que el Reasoner ya posee (`query_scene`, `memory_search`, `recall_object`, `emit_prompt`) y no tiene autoridad de actuación: no emite chunks de acción ni requiere actuadores (`actuators_required: []`, `chunk_size: 1`). Es agnóstico al embodiment (`embodiment_tags: ["any"]`), por lo que puede aplicarse a cualquier robot.

Su relevancia radica en que formaliza una salvaguarda de seguridad en robótica: evitar que el sistema adivine en acciones irreversibles cuando la instrucción es ambigua, forzando una desambiguación verificable antes de invocar la cadena `execute_rskill` → Action chunk → kernel de seguridad en C++.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Playbook simbólico (procedimiento de decisión S2); no es una red neuronal, no tiene pesos |
| Parametros totales | No disponible (sin pesos; el runtime es `PLAYBOOK.md`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica (sin pesos) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 (código/contenido); sin pesos |
| Formato de pesos | No disponible (no hay pesos; manifiesto YAML `rskill.yaml` + `PLAYBOOK.md`) |

Otros metadatos del manifiesto: `kind: playbook`, `role: s2`, `actions: [plan]`, `chunk_size: 1`, `runtime: pytorch`, `dtype: fp32`, `latency_ms: 5000.0`, `min_vram_gb: null`, `embodiment_tags: ["any"]`, `capabilities_required: {}`.

## Arquitectura y entrenamiento

No hay arquitectura neuronal ni entrenamiento: el artefacto es *hand-authored*, no entrenado, sin modelo upstream ni pesos. El comportamiento se define íntegramente en `PLAYBOOK.md`, que el Reasoner inyecta en su prompt de sistema bajo la sección `## PLAYBOOKS` y ejecuta como SOP componiendo herramientas existentes. Cambiar el comportamiento implica editar `PLAYBOOK.md` e incrementar la versión.

El procedimiento tiene un disparador (`playbook.trigger`: el objetivo es poco especificado o ambiguo), un predicado de finalización (`playbook.done_predicate`: el objetivo tiene una única interpretación inequívoca, confirmada desde memoria/escena o por el operador) y un límite de pasos (`playbook.max_steps: 5`). La secuencia lógica es: detectar la ambigüedad, resolverla desde memoria espacial, después desde la escena, y solo entonces emitir una pregunta concisa al operador si sigue ambigua antes de una acción irreversible. El playbook nunca se despacha mediante `ExecuteRskill` y no emite chunks de acción.

## Capacidades

- Desambiguación de objetivos poco especificados o con múltiples interpretaciones (por ejemplo, dos cuencos candidatos, un destino ausente o una elección insegura de adivinar).
- Resolución jerárquica de ambigüedad: primero memoria espacial (`memory_search`, `recall_object`), después escena (`query_scene`), y por último pregunta al operador (`emit_prompt`).
- Salvaguarda ante acciones irreversibles: no adivina en colocación, vertido o apertura.
- Composición de herramientas de solo lectura y de interacción con el operador; no ejecuta actuación.
- Agnóstico al embodiment: aplicable a cualquier robot (`embodiment_tags: ["any"]`).
- Sin capacidades de generación de texto libre, código, matemáticas, visión, audio ni tool calling genérico más allá de las herramientas compuestas declaradas.
- Sin modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Desambiguación de referencias en manipulación doméstica: ante la instrucción "coge el cuenco" con dos cuencos en la escena, el playbook consulta memoria y escena para identificar el candidato correcto y, si persiste la duda, pregunta al operador antes de mover el brazo.
- Protección de acciones irreversibles en cocina robótica: antes de verter o colocar un objeto, el playbook verifica que el destino es inequívoco; si no lo es, emite una pregunta concisa en lugar de arriesgar un vertido en el lugar equivocado.
- Integración como capa de pre-gating en pipelines de agentes robóticos: el playbook se sitúa antes de `execute_rskill` para garantizar que el chunk de acción posterior parte de un objetivo único y confirmado.
- Robots de servicio en entornos compartidos: cuando un operador da una orden incompleta ("llévalo allí"), el playbook resuelve el referente desde memoria espacial o pregunta, reduciendo errores en presencia de personas.
- Evaluación y auditoría de SOPs: al ser contenido versionado en `PLAYBOOK.md`, permite revisar y auditar el procedimiento de desambiguación sin tocar código ni pesos.
- Reutilización entre plataformas: al declarar `embodiment_tags: ["any"]` y `capabilities_required: {}`, el mismo playbook puede desplegarse en distintos robots siempre que el Reasoner exponga las herramientas compuestas.
- Formación y depuración de reasoners: sirve como ejemplo reproducible de inyección de playbooks en el prompt de sistema (`tests/unit/test_reasoner_playbooks.py`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente `Evaluation: N/A — no eval/*.json; a playbook produces no benchmarkable policy output`. El único dato de rendimiento declarado es `latency_ms: 5000.0` en el manifiesto, sin metodología de medida asociada.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el playbook no tiene pesos (`min_vram_gb: null`). El consumo real depende del Reasoner que lo ejecuta.
- GPU recomendadas: no disponibles para el playbook; dependen del modelo del Reasoner anfitrión.
- Cabe en GPU consumer: sí en la medida en que el Reasoner anfitrión quepa; el playbook en sí no añade carga de GPU.
- Opciones de despliegue: se instala como rSkill en OpenRAL y se carga mediante `RSkillManifest.from_yaml("rskills/clarify-ambiguity/rskill.yaml")`; el runtime declarado es `pytorch` con `dtype: fp32`, aunque el artefacto no contiene código de inferencia.
- Latencia y throughput estimados: `latency_ms: 5000.0` declarado en el manifiesto; sin datos de throughput.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada otros playbooks o rSkills comparables de OpenRAL ni alternativas de la misma categoría (procedimientos simbólicos S2 de desambiguación) con datos de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- No es un modelo neuronal: no genera texto ni acciones por sí mismo; su eficacia depende por completo de que el Reasoner anfitrión inyecte `PLAYBOOK.md` y siga el SOP.
- Solo soporta inglés (`en`); no hay soporte multilingüe declarado.
- Depende de las herramientas compuestas (`query_scene`, `memory_search`, `recall_object`, `emit_prompt`); si el Reasoner no las expone, el procedimiento no puede ejecutarse.
- `max_steps: 5` limita la profundidad de la desambiguación; casos con más de cinco pasos necesarios quedarían fuera del procedimiento.
- No tiene autoridad de actuación ni emite chunks de acción; no debe despacharse mediante `ExecuteRskill`.
- Sin pesos ni evaluación: no hay métricas que respalden su eficacia en producción más allá de las pruebas unitarias de manifiesto e inyección en prompt.
- Licencia Apache-2.0 para código y contenido; al no haber pesos, no hay restricciones adicionales de pesos, pero conviene verificar los términos del proyecto OpenRAL y de las herramientas compuestas.
- Riesgo de alucinación: no aplica al playbook en sí, pero la desambiguación depende de la calidad de las consultas de memoria/escena y de la interpretación del Reasoner.

## Enlaces

- Hugging Face: https://huggingface.co/OpenRAL/rskill-playbook-clarify_ambiguity
- `PLAYBOOK.md` (referenciado en la model card): https://huggingface.co/OpenRAL/rskill-playbook-clarify_ambiguity/blob/main/PLAYBOOK.md
- `rskill.yaml` (referenciado en el quick start): https://huggingface.co/OpenRAL/rskill-playbook-clarify_ambiguity/blob/main/rskill.yaml
- Imagen de vista previa (referenciada): https://huggingface.co/OpenRAL/rskill-playbook-clarify_ambiguity/blob/main/media/preview.png
- Registro de decisión de autoría (`paper_url` citado en la model card): no disponible como URL concreta en la información proporcionada.
