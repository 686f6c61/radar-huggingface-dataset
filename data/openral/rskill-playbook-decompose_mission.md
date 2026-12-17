# OpenRAL/rskill-playbook-decompose_mission

## Resumen

`rskill-playbook-decompose_mission` es un artefacto del proyecto OpenRAL etiquetado como `rskill` de tipo `playbook` y rol `s2`. No es un modelo neuronal: no contiene pesos ni se ha entrenado. Se trata de un procedimiento de decisión simbólico, escrito a mano en el archivo `PLAYBOOK.md`, que un "reasoner" inyecta en su prompt de sistema y sigue como procedimiento operativo estándar (SOP).

Su función es descomponer una instrucción compuesta y multi-paso en una lista ordenada de subtareas registradas en un "mission ledger" (una lista TODO interna), cada una con su propia condición de finalización verificable, y después ejecutarlas y verificarlas en orden. Ante el fallo de una subtarea, replanifica únicamente esa subtarea y escala a un humano si agota el presupuesto de replanificación.

Es relevante en el contexto de la robótica basada en agentes porque separa la planificación de la actuación: el playbook no tiene autoridad de actuación y toda acción física se canaliza mediante `execute_rskill` hacia un kernel de seguridad en C++. El repositorio ocupa 0,0 GB, no tiene descargas ni likes, y está publicado con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: procedimiento simbólico (playbook), sin red neuronal ni pesos |
| Parametros totales | No disponible (sin pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica (sin pesos) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | No aplica: el runtime es `PLAYBOOK.md`; `dtype: fp32` declarado en metadatos, `runtime: pytorch`, `inference: false` |

Metadatos adicionales del manifiesto:

| Campo | Valor |
|---|---|
| `kind` | `playbook` |
| `role` | `s2` |
| `actions` | `[plan]` |
| `chunk_size` | `1` |
| `actuators_required` | `[]` |
| `embodiment_tags` | `["any"]` |
| `capabilities_required` | `{}` |
| `playbook.max_steps` | 24 |
| `latency_ms` | 5000.0 |
| `min_vram_gb` | No disponible (nulo) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni entrenamiento. El artefacto es contenido, no código: al instalarse, el reasoner inyecta `PLAYBOOK.md` en su prompt de sistema y sigue el SOP componiendo herramientas que ya posee (`decompose_mission`, `execute_rskill`, `query_scene`, `query_task_progress`, `emit_prompt`). El playbook es de rol `s2` y nunca se despacha a través de `ExecuteRskill`.

El contrato observación-acción es inexistente: no emite fragmentos de acción (`Action` chunks) ni requiere actuadores. Su "salida" es la secuencia de llamadas a herramientas que el reasoner realiza al seguir el SOP, acotada por `playbook.max_steps` (24). El disparador (`playbook.trigger`) es que el objetivo sea una instrucción compuesta de varios pasos, y el predicado de finalización (`playbook.done_predicate`) exige que se confirme el cumplimiento de cada subtarea o que la misión se haya cedido a un humano. La procedencia es la decisión de autoría registrada (enlazada mediante `paper_url`); para cambiar el comportamiento se edita `PLAYBOOK.md` y se incrementa `version`.

## Capacidades

- Descomposición de instrucciones compuestas y multi-paso en subtareas ordenadas con condiciones de finalización verificables.
- Registro persistente del plan en memoria (mission ledger) para que el plan sobreviva entre ticks.
- Ejecución y verificación secuencial de subtareas antes de avanzar a la siguiente.
- Replanificación localizada: ante el fallo de una subtarea, se replanifica solo esa subtarea, no todo el plan.
- Escalado a un humano cuando una subtarea agota su presupuesto de replanificación.
- Composición de herramientas: `decompose_mission`, `execute_rskill`, `query_scene`, `query_task_progress`, `emit_prompt`.
- Agnóstico de encarnación (`embodiment_tags: ["any"]`): funciona en cualquier robot, ya que es planificación y orquestación puras.
- Sin autoridad de actuación: toda acción física pasa por `execute_rskill` → chunk de acción → kernel de seguridad en C++.
- No requiere sensores propios; las herramientas compuestas declaran sus propias necesidades sensoriales.

## Casos de uso

- Orquestación de tareas domésticas multi-paso: ante una instrucción como "apila los cuencos, abre el cajón y guarda la caja de galletas", el playbook descompone la orden en subtareas con condiciones de finalización verificables y las ejecuta en orden, verificando cada una antes de avanzar.
- Planificación con recuperación ante fallos en manipulación robótica: si una subtarea (por ejemplo, abrir el cajón) falla, el playbook replanifica solo esa subtarea en lugar de reiniciar toda la misión, reduciendo el tiempo de recuperación.
- Supervisión con escalado a operador humano: cuando una subtarea agota su presupuesto de replanificación, el playbook cede la misión a un humano, lo que resulta adecuado para entornos con requisitos de seguridad.
- Integración en pipelines de agentes robóticos con razonador externo: el playbook se inyecta en el prompt de sistema del reasoner y compone herramientas existentes, por lo que puede añadirse a un stack OpenRAL sin modificar el código del agente.
- Coordinación entre ticks de ejecución: el mission ledger persiste el plan en memoria, de modo que el plan sobrevive a la fragmentación temporal de la ejecución en ticks.
- Estandarización de procedimientos operativos: al ser contenido editable (`PLAYBOOK.md` + incremento de `version`), permite versionar y auditar el SOP de planificación sin reentrenar ningún modelo.
- Planificación agnóstica de plataforma: al declarar `embodiment_tags: ["any"]` y `capabilities_required: {}`, el mismo playbook puede desplegarse en robots de distinta morfología.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que no existe `eval/*.json` y que un playbook no produce salida de política evaluable con benchmarks. El único dato de rendimiento declarado en metadatos es `latency_ms: 5000.0`.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el artefacto no tiene pesos (`min_vram_gb` es nulo en los metadatos).
- GPU recomendadas: no aplica; el playbook es contenido simbólico y no ejecuta inferencia neuronal propia (`inference: false`).
- Cabe en GPU de consumo: sí, en la práctica no requiere GPU; el coste de cómputo recae en el reasoner que lo consume y en las herramientas que compone.
- Opciones de despliegue: instalación como rSkill en el stack OpenRAL (`openral_core.schemas.RSkillManifest.from_yaml("rskills/decompose-mission/rskill.yaml")`); el runtime declarado en metadatos es `pytorch` con `dtype: fp32`, aunque no hay pesos que cargar.
- Latencia y throughput estimados: `latency_ms: 5000.0` declarado en metadatos; no hay datos de throughput.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoría (playbooks simbólicos de planificación para robótica) en la información disponible.

## Limitaciones y advertencias

- No es un modelo neuronal: no tiene pesos, no se ha entrenado y no produce salida de política evaluable con benchmarks; no debe tratarse como un modelo de lenguaje o de visión.
- Depende por completo del reasoner que lo consume: el playbook solo funciona si el reasoner inyecta `PLAYBOOK.md` en su prompt de sistema y dispone de las herramientas compuestas (`decompose_mission`, `execute_rskill`, `query_scene`, `query_task_progress`, `emit_prompt`).
- Acotado a 24 pasos (`playbook.max_steps`): las misiones que requieran más pasos pueden truncarse o requerir escalado.
- Idioma: solo inglés (`en`); no hay soporte multilingüe declarado.
- Sin autoridad de actuación: no puede ejecutar movimiento por sí mismo; toda acción física depende de `execute_rskill` y del kernel de seguridad en C++.
- Riesgo de planificación incorrecta: al ser un SOP escrito a mano, los errores de descomposición o de condiciones de finalización solo se corrigen editando `PLAYBOOK.md` y bumpando `version`.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia; no hay pesos con restricciones adicionales.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/OpenRAL/rskill-playbook-decompose_mission
- `PLAYBOOK.md` (procedimiento de decisión): https://huggingface.co/OpenRAL/rskill-playbook-decompose_mission/blob/main/PLAYBOOK.md
- Diagrama de flujo (preview): https://huggingface.co/OpenRAL/rskill-playbook-decompose_mission/blob/main/media/preview.png
- `paper_url` (registro de decisión de autoría): no disponible como URL concreta en la información proporcionada.
