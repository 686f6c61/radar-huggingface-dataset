# OpenRAL/rskill-playbook-stage_for_manipulation

## Resumen

`rskill-playbook-stage_for_manipulation` es un artefacto de tipo playbook del proyecto OpenRAL, identificado como `rskill` con rol `s2` y `kind: playbook`. No es un modelo neuronal: no contiene pesos ni se entrena. Su contenido operativo es un documento `PLAYBOOK.md` que el razonador del sistema inyecta en su prompt de sistema y sigue como procedimiento operativo estandar (SOP).

El playbook resuelve un problema concreto de robótica manipulativa: antes de ejecutar una política de agarre, el robot debe situarse en la pose de pre-agarre (`starting_pose`) declarada por la skill de manipulación y verificar que efectivamente está en ella. De este modo se reducen los fallos de agarre causados por una pose inicial incorrecta. Para ello compone herramientas ya existentes del sistema (`resolve_place`, `execute_rskill`, `query_scene`, `memory_write`) y una skill de aproximación con conciencia de colisiones basada en MoveIt.

Es relevante porque ilustra un patrón de diseño en robótica basada en agentes: separar la lógica de decisión simbólica (contenido, editable y versionable) de la política neuronal y del kernel de seguridad de actuación. El playbook no tiene autoridad de actuación; todo movimiento que dispara pasa por `execute_rskill`, un chunk de acción y un kernel de seguridad en C++.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: playbook simbólico (documento `PLAYBOOK.md`), sin red neuronal |
| Parametros totales | No disponible (sin pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica (sin pesos) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | No aplica (sin pesos); el runtime es `PLAYBOOK.md` |

Datos adicionales del manifiesto: `kind: playbook`, `role: s2`, `actions: [plan]`, `chunk_size: 1`, `actuators_required: []`, `playbook.max_steps: 8`, `runtime: pytorch`, `dtype: fp32`, `latency_ms: 5000.0`, `min_vram_gb: null`, `embodiment_tags: ["any"]`, `capabilities_required: has_vision: true`.

## Arquitectura y entrenamiento

No hay arquitectura neuronal ni entrenamiento. El artefacto es un procedimiento de decisión simbólico escrito a mano; su procedencia es el registro de decisión de autoría enlazado mediante `paper_url`, y no existe modelo upstream. Para modificar su comportamiento se edita `PLAYBOOK.md` y se incrementa la versión.

El flujo que describe el playbook es el siguiente: lee la `starting_pose` de la skill de manipulación objetivo, opcionalmente navega una base móvil para situar el objetivo dentro del espacio de trabajo del brazo, lleva el brazo al pre-agarre mediante la skill de aproximación con conciencia de colisiones de MoveGroup, confirma la pose con `query_scene` y solo entonces devuelve el control. El disparador (`playbook.trigger`) es que una skill de manipulación declare una `starting_pose` o pre-agarre en la que el robot no se encuentra; el predicado de finalización (`playbook.done_predicate`) es que el robot esté en esa pose verificada y listo para despachar la manipulación.

Un detalle de diseño destacable es que el playbook es `role: s2` y nunca se despacha mediante `ExecuteRskill`. No emite chunks de acción y no requiere actuadores (`actuators_required: []`, `chunk_size: 1`). Su salida es la secuencia de llamadas a herramientas que el razonador realiza siguiendo el SOP, acotada por `playbook.max_steps` (8 pasos). Está condicionado por `capabilities_required` con `has_vision: true`, de modo que el cargador lo filtra en robots sin cámara, ya que la verificación del pre-agarre requiere visión; el movimiento del brazo y la navegación se controlan en tiempo de ejecución mediante las herramientas compuestas.

## Capacidades

- Planificación simbólica de una secuencia de pasos para llevar el robot a una pose de pre-agarre declarada.
- Composición de herramientas existentes: `resolve_place`, `execute_rskill`, `query_scene` y `memory_write`.
- Navegación opcional de base móvil para colocar el objetivo dentro del espacio de trabajo del brazo.
- Aproximación del brazo mediante una skill de MoveGroup con conciencia de colisiones.
- Verificación de pose mediante `query_scene` antes de ceder el control a la política de manipulación.
- Escritura de memoria (`memory_write`) para registrar el estado o el resultado de la verificación.
- Agnóstico al embodiment: declara explícitamente el comodín `embodiment_tags: ["any"]`.
- Requiere visión (`has_vision: true`) para la verificación del pre-agarre.
- No soporta tool calling genérico fuera del conjunto de herramientas del sistema OpenRAL, ni generación de texto libre, ni capacidades multimodales propias.

## Casos de uso

- Preparación de agarre en manipulación de laboratorio: antes de ejecutar una política de agarre sobre un objeto (por ejemplo, un cuenco negro, según el ejemplo de `PLAYBOOK.md`), el playbook sitúa el brazo en el pre-agarre declarado y verifica la pose, reduciendo fallos de agarre por pose inicial incorrecta.
- Integración en un pipeline de razonador robótico: el sistema inyecta `PLAYBOOK.md` en el prompt de sistema y el razonador sigue el SOP llamando a las herramientas disponibles, con un límite de 8 pasos por ejecución.
- Robots con base móvil y brazo: el playbook navega la base para que el objetivo quede dentro del espacio de trabajo del brazo antes de aproximarse, lo que permite manipular objetos fuera del alcance inicial.
- Verificación previa a la ejecución de skills: como paso de control de calidad, `query_scene` confirma la pose antes de despachar la manipulación, evitando ejecutar políticas de agarre en condiciones no válidas.
- Registro de estado para recuperación: mediante `memory_write`, el resultado de la verificación y la pose alcanzada quedan registrados para pasos posteriores del razonador o para depuración.
- Estandarización de procedimientos entre robots: al ser agnóstico al embodiment (`embodiment_tags: ["any"]`) y estar condicionado solo por `has_vision`, el mismo playbook puede cargarse en distintos robots con cámara y las mismas herramientas disponibles.
- Autoría y mantenimiento de procedimientos: al ser contenido editable (`PLAYBOOK.md`) y no código, un ingeniero puede ajustar el SOP y versionarlo sin reentrenar ninguna política.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que no hay ficheros `eval/*.json` y que un playbook no produce salida de política evaluable con benchmarks. El único dato de rendimiento declarado en el manifiesto es `latency_ms: 5000.0`.

## Requisitos de hardware

- VRAM: no disponible (`min_vram_gb: null`); el artefacto no tiene pesos y su tamaño de repositorio es de 0.0 GB.
- GPU: no se requiere GPU específica para el playbook en sí; el runtime declarado es `pytorch` con `dtype: fp32`, pero el playbook es contenido inyectado en el prompt del razonador.
- GPU de consumo: no aplica al playbook; los requisitos reales vendrán del modelo del razonador y de las herramientas compuestas (MoveIt, percepción).
- Despliegue: carga mediante `RSkillManifest.from_yaml("rskills/stage-for-manipulation/rskill.yaml")` en el sistema OpenRAL; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: `latency_ms: 5000.0` declarada en el manifiesto; no se proporcionan datos de throughput.
- Sensores: ninguno directo; las herramientas compuestas declaran sus propias necesidades. Se requiere `has_vision: true` en el robot.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros playbooks o skills de OpenRAL con los que comparar parámetros, contexto, rendimiento o disponibilidad.

## Limitaciones y advertencias

- No es un modelo neuronal: no genera texto ni acciones por sí mismo; su comportamiento depende íntegramente del razonador que lo ejecuta y de las herramientas disponibles.
- Requiere visión (`has_vision: true`); el cargador lo filtra en robots sin cámara.
- Acotado a un máximo de 8 pasos (`playbook.max_steps`), lo que limita la complejidad de las secuencias que puede orquestar.
- Depende de que la skill de manipulación declare correctamente su `starting_pose`; una declaración errónea produce una preparación incorrecta.
- No tiene autoridad de actuación: todo movimiento pasa por `execute_rskill`, chunks de acción y el kernel de seguridad en C++; no debe despacharse mediante `ExecuteRskill`.
- Idioma único: inglés (`en`).
- Licencia Apache-2.0 para código y contenido; sin pesos, por lo que no hay restricciones adicionales de pesos.
- No se han publicado evaluaciones ni benchmarks; el rendimiento real en producción no está cuantificado más allá de la latencia declarada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/OpenRAL/rskill-playbook-stage_for_manipulation
- `PLAYBOOK.md` (referenciado en la model card): https://huggingface.co/OpenRAL/rskill-playbook-stage_for_manipulation/blob/main/PLAYBOOK.md
- Diagrama de vista previa (referenciado en la model card): https://huggingface.co/OpenRAL/rskill-playbook-stage_for_manipulation/blob/main/media/preview.png
- Manifiesto de ejemplo (ruta citada en la model card): `rskills/stage-for-manipulation/rskill.yaml`
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
