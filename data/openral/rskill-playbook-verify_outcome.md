# OpenRAL/rskill-playbook-verify_outcome

## Resumen

`rskill-playbook-verify_outcome` es un artefacto de tipo *playbook* del proyecto OpenRAL, un ecosistema de habilidades robóticas (rSkill) para agentes que operan sobre robots. No es un modelo neuronal: no tiene pesos ni se entrena. Se trata de un procedimiento de decisión simbólico (SOP) escrito en Markdown (`PLAYBOOK.md`) que el razonador del agente inyecta en su prompt de sistema y sigue paso a paso.

Su función es cerrar el bucle de verificación tras completar una habilidad o subtarea (patrón *Inner Monologue*): en lugar de confiar en que la política haya declarado "hecho", el playbook compone herramientas ya disponibles (`query_scene`, `query_task_progress`, `locate_in_view`, `memory_write`, `emit_prompt`) para comprobar el estado real del entorno, clasificar el resultado como éxito o fallo con evidencia y, en caso de fallo, derivar a replanificación o a intervención humana.

Es relevante porque aborda un fallo clásico en agentes robóticos: la discrepancia entre el resultado de la acción y el estado del mundo. Al ser agnóstico al embodiment (`embodiment_tags: ["any"]`) y estar bajo licencia Apache-2.0, puede integrarse en cualquier robot con cámara sin dependencias de modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Playbook simbólico (procedimiento de decisión S2, sin pesos neuronales) |
| Parámetros totales | No disponible (no aplica: no tiene pesos) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No aplica (sin pesos); el manifiesto declara `dtype: fp32` para el runtime |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (sin pesos; el contenido es `PLAYBOOK.md` en texto) |

## Arquitectura y entrenamiento

No hay arquitectura neuronal ni entrenamiento. El playbook es contenido declarativo: un manifiesto YAML (`rskill.yaml`) más un documento `PLAYBOOK.md` que describe el procedimiento. El manifiesto declara `kind: playbook`, `role: s2`, `actions: [plan]`, `chunk_size: 1`, `max_steps: 6` y `actuators_required: []`. El runtime declarado es PyTorch con `dtype: fp32` y una latencia de referencia de 5000 ms.

El mecanismo de ejecución consiste en que el razonador inyecta `PLAYBOOK.md` en su prompt de sistema y sigue el SOP componiendo herramientas existentes. El playbook no se despacha mediante `ExecuteRskill` (es `role: s2`) y no tiene autoridad de actuación: cualquier movimiento derivado de una replanificación pasa por `execute_rskill` → Action chunk → kernel de seguridad en C++. Al ser de autoría manual, no existe dataset de entrenamiento ni fase de RLHF/DPO; el cambio de comportamiento se realiza editando `PLAYBOOK.md` e incrementando la versión.

## Capacidades

- Verificación de éxito de una habilidad o subtarea tras su finalización, mediante pregunta sí/no específica sobre la escena.
- Comprobación cruzada con un monitor de recompensa (`query_task_progress`).
- Verificación opcional de la pose del objeto (`locate_in_view`).
- Clasificación del resultado como éxito, fallo o consulta al operador, siempre con evidencia.
- Enrutado de fallos a replanificación o a handoff humano, evitando declaraciones silenciosas de éxito.
- Escritura de memoria del resultado (`memory_write`) y emisión de prompts (`emit_prompt`).
- Agnóstico al embodiment: declarado con `embodiment_tags: ["any"]`, filtrado por `capabilities_required` (`has_vision: true`).
- Sin soporte de tool calling genérico más allá de las herramientas que compone; sin capacidades de visión, audio o razonamiento matemático propias.

## Casos de uso

- Verificación post-manipulación en robótica de laboratorio: tras ejecutar una habilidad de "colocar objeto en recipiente", el playbook consulta la escena con una pregunta sí/no concreta (por ejemplo, "¿hay un cuenco negro sobre el plato?") y confirma con el monitor de recompensa antes de dar la tarea por terminada.
- Detección de fallos silenciosos en pipelines de pick-and-place: cuando la política devuelve "done" pero el objeto no está donde debería, el playbook clasifica el fallo con evidencia y dispara una replanificación en lugar de propagar un éxito falso.
- Handoff a operador humano: si la verificación es ambigua (pose no confirmada, recompensa contradictoria), el playbook emite una pregunta al operador mediante `emit_prompt` en vez de decidir por su cuenta.
- Integración en agentes multi-paso: el playbook actúa como paso S2 entre subtareas, garantizando que el razonador solo avance cuando el estado del mundo coincide con el esperado.
- Auditoría y trazabilidad: `memory_write` registra la evidencia de cada verificación, útil para depurar cadenas de fallos en despliegues reales.
- Prototipado rápido de nuevos procedimientos de verificación: al ser un documento Markdown editable, un equipo puede adaptar las preguntas de verificación y los umbrales sin reentrenar nada.
- Robots con cámara de gama baja: al requerir solo `has_vision: true` y no tener pesos, puede desplegarse en plataformas con recursos limitados donde no cabría un modelo neuronal adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no hay `eval/*.json` y que un playbook no produce una política evaluable con benchmarks. Como referencia operativa, el manifiesto declara `latency_ms: 5000.0` y `playbook.max_steps: 6`.

## Requisitos de hardware

- VRAM: no aplica; el playbook no tiene pesos. El manifiesto declara `min_vram_gb: null`.
- GPU recomendadas: no aplica; el runtime declarado es PyTorch con `dtype: fp32`, pero el coste real proviene de las herramientas que compone (consultas de escena, monitor de recompensa), no del playbook.
- Cabe en cualquier GPU consumer o incluso en CPU, siempre que el robot cumpla `has_vision: true`.
- Opciones de despliegue: integración vía `openral_core` (carga de `RSkillManifest` desde `rskill.yaml`); no se mencionan vLLM, llama.cpp, Ollama ni TGI porque no hay modelo que servir.
- Latencia y throughput: latencia de referencia de 5000 ms según el manifiesto; throughput no disponible.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada modelos comparables de la misma categoría (playbooks simbólicos de verificación para agentes robóticos). Como referencia interna del ecosistema OpenRAL, la model card menciona `rskills/find-object` como otro playbook usado en las pruebas del razonador, pero no se aportan datos de comparación.

## Limitaciones y advertencias

- No es un modelo neuronal: no genera texto libre ni razona por sí mismo; su comportamiento depende por completo de que el razonador siga el SOP y de que las herramientas compuestas estén disponibles.
- Solo en inglés; no hay soporte multilingüe declarado.
- Requiere que el robot tenga cámara (`has_vision: true`); en plataformas sin visión el loader lo filtra.
- La verificación depende de la calidad de las consultas de escena y del monitor de recompensa; si esas herramientas fallan o son ambiguas, el playbook puede derivar en consultas al operador o en clasificaciones erróneas.
- Sin autoridad de actuación: no puede corregir el fallo por sí mismo, solo enrutar a replanificación o handoff.
- Licencia Apache-2.0: uso comercial permitido con atribución; no hay pesos que redistribuir.
- Al ser de autoría manual, cualquier cambio de comportamiento exige editar `PLAYBOOK.md` y subir la versión; no hay aprendizaje automático que lo adapte.
- El repositorio tiene tamaño 0.0 GB y 0 descargas, lo que sugiere un artefacto reciente o poco adoptado; conviene validar su integración en el runtime concreto antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/OpenRAL/rskill-playbook-verify_outcome
- `PLAYBOOK.md` (referenciado en la model card): ./PLAYBOOK.md
- Diagrama de vista previa: media/preview.png
- Pruebas mencionadas: `tests/unit/test_rskill_manifest_kinds.py`, `tests/unit/test_playbook_rskill_manifest.py`, `tests/unit/test_reasoner_playbooks.py`
- Repositorio de referencia de pruebas: `rskills/find-object`
