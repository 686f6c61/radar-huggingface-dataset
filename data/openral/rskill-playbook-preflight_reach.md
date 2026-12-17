# OpenRAL/rskill-playbook-preflight_reach

## Resumen

`rskill-playbook-preflight_reach` es un artefacto de la familia OpenRAL, publicado por el autor OpenRAL, que no es un modelo neuronal sino un "playbook": un procedimiento de decisión simbólico de tipo S2 que el Reasoner de un sistema robótico lee e inyecta en su prompt de sistema. Su función concreta es comprobar, antes de despachar una habilidad de manipulación, que el objetivo está dentro del espacio de trabajo alcanzable del robot, usando el autoconocimiento del robot y la pose del objeto.

No tiene pesos, no se entrena y no produce acciones: su "runtime" es el fichero `PLAYBOOK.md`, que describe una secuencia de pasos y ramas que el razonador sigue componiendo herramientas ya existentes (`recall_object`, `resolve_place`, `query_scene`, `execute_rskill`, `emit_prompt`). Es relevante porque aborda un fallo clásico en robótica de manipulación —intentar alcanzar un objeto fuera del alcance del brazo o por encima del límite de carga— mediante una puerta de seguridad declarativa, agnóstica al embodiment y sin autoridad de actuación.

El repositorio ocupa 0.0 GB, no registra descargas ni "likes", y se distribuye bajo licencia Apache-2.0 con el pipeline declarado como `robotics`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: procedimiento de decisión simbólico (playbook), sin red neuronal ni pesos |
| Parametros totales | No disponible (sin pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no hay pesos que cuantizar) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (el runtime es `PLAYBOOK.md`; manifiesto en `rskill.yaml`) |

Datos adicionales del manifiesto: `kind: playbook`, `role: s2`, `actions: [plan]`, `chunk_size: 1`, `actuators_required: []`, `playbook.max_steps: 8`, `runtime: pytorch`, `dtype: fp32`, `latency_ms: 5000.0`, `min_vram_gb: null`, `embodiment_tags: ["any"]`, `capabilities_required` con `has_vision: true`.

## Arquitectura y entrenamiento

No hay arquitectura de red ni entrenamiento: el artefacto es contenido escrito a mano, no un modelo entrenado, y por tanto no tiene modelo upstream ni procedencia de pesos. El autor indica que la procedencia es el registro de decisión de autoría (enlazado mediante `paper_url`) y que para cambiar el comportamiento basta con editar `PLAYBOOK.md` e incrementar la `version`.

El mecanismo de funcionamiento es una inyección en el prompt de sistema: al instalarse, el razonador recibe `PLAYBOOK.md` y sigue el procedimiento operativo estándar, componiendo las herramientas que ya posee. El playbook es de `role: s2` y nunca se despacha a través de `ExecuteRskill`; todo movimiento que desencadena pasa por `execute_rskill`, un chunk de acción y el kernel de seguridad en C++, de modo que el playbook no tiene autoridad de actuación. La lógica descrita lee el autoconocimiento `## ROBOT` del razonador (locomoción, alcance, carga útil), localiza el objetivo mediante memoria espacial o detección y ejecuta una comprobación de alcance: si el objetivo es alcanzable, permite la manipulación; si está fuera de alcance y existe base móvil, prepara una pose de aproximación y vuelve a comprobar; si el brazo es fijo o el objetivo supera el límite de carga, no despacha y cede el control a un humano. El contrato observación-acción es nulo: no emite chunks de acción y su salida es la secuencia de llamadas a herramientas acotada por `playbook.max_steps` (8).

## Capacidades

- Decisión simbólica de pre-vuelo: verifica alcanzabilidad del objetivo antes de despachar una habilidad de manipulación.
- Lectura del autoconocimiento del robot (`## ROBOT`) para obtener parámetros de locomoción, alcance y carga útil.
- Localización del objetivo mediante memoria espacial o detección, componiendo `recall_object` y `query_scene`.
- Resolución de destinos mediante la herramienta `resolve_place`.
- Preparación de base móvil: cálculo de una pose de aproximación cuando el objetivo está fuera de alcance y hay base disponible.
- Ceder el control a un humano (`emit_prompt`) cuando el brazo es fijo o se supera el límite de carga.
- Composición de habilidades de navegación (`NAVIGATE`) para el desplazamiento previo.
- Agnóstico al embodiment: declara el comodín explícito `embodiment_tags: ["any"]` y se filtra en robots sin cámara mediante `capabilities_required` (`has_vision: true`).
- Sin capacidades de generación de texto libre, código, matemáticas, visión propia ni tool calling genérico fuera del ecosistema OpenRAL.

## Casos de uso

- Manipulación de objetos en robots con brazo fijo: antes de intentar coger un objeto, el playbook comprueba el alcance contra el autoconocimiento del robot y, si no es alcanzable, cede a un humano en lugar de ejecutar un movimiento fallido o inseguro.
- Robots móviles con base y brazo: cuando el objetivo está fuera del espacio de trabajo, el playbook prepara una pose de aproximación y vuelve a comprobar el alcance antes de permitir la manipulación.
- Manipulación con límite de carga útil: si el objeto detectado supera el payload declarado en `## ROBOT`, el playbook bloquea el despacho y emite un aviso al operador.
- Integración en un pipeline de razonamiento robótico: el playbook se instala como contenido y el razonador lo inyecta en su prompt de sistema, de modo que cualquier habilidad de manipulación queda precedida por la comprobación de alcance sin modificar el código de las habilidades.
- Flotas heterogéneas: al declarar `embodiment:any` y filtrarse solo por la capacidad `has_vision`, el mismo playbook sirve para distintos modelos de robot sin reescritura.
- Auditoría y depuración de fallos de alcance: al ser un documento legible (`PLAYBOOK.md`) con un flujo de pasos y ramas, permite revisar y versionar la política de seguridad de alcance como si fuera documentación.
- Control de seguridad en entornos colaborativos: la ausencia de autoridad de actuación y el paso obligado por el kernel de seguridad en C++ lo hacen adecuado como capa de verificación previa en celdas con presencia humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que no hay `eval/*.json` y que un playbook no produce salida de política evaluable con benchmarks. El único dato de rendimiento declarado en el manifiesto es `latency_ms: 5000.0`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; `min_vram_gb` es `null` y el artefacto no tiene pesos.
- GPU recomendadas: no aplica al playbook en sí; los requisitos vendrán del razonador y de las habilidades que compone.
- Cabe en GPU de consumo: sí, en la medida en que el artefacto no consume memoria de GPU por sí mismo; el consumo real depende del razonador anfitrión.
- Opciones de despliegue: carga mediante `openral_core.schemas.RSkillManifest.from_yaml("rskills/preflight-reach/rskill.yaml")`; el manifiesto declara `runtime: pytorch` y `dtype: fp32`, aunque el playbook no ejecuta tensores propios.
- Latencia y throughput estimados: latencia declarada de 5000 ms; throughput no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (playbooks simbólicos de decisión para robótica) con los que establecer una comparación de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- No es un modelo neuronal: no genera texto, código ni razonamiento libre; cualquier expectativa de inferencia lingüística es incorrecta.
- Depende por completo del razonador anfitrión y de las herramientas que compone (`recall_object`, `resolve_place`, `query_scene`, `execute_rskill`, `emit_prompt`); sin ellas el playbook no opera.
- Requiere que el robot tenga cámara (`has_vision: true`); el cargador lo filtra en robots sin visión.
- La calidad de la comprobación de alcance depende de la exactitud del autoconocimiento `## ROBOT` y de la pose estimada del objeto; errores en esos datos producen falsos positivos o falsos negativos.
- Solo está redactado en inglés (`en`), lo que puede afectar a su integración en sistemas cuyo prompt de sistema esté en otro idioma.
- El límite de pasos es de 8 (`playbook.max_steps`), por lo que escenarios de aproximación complejos pueden agotar el presupuesto de pasos y requerir cesión a un humano.
- Licencia Apache-2.0 para código y contenido; no hay pesos, por lo que no existen restricciones adicionales de pesos.
- No se han publicado evaluaciones ni métricas de éxito; el comportamiento debe validarse en el robot concreto antes de usarlo en producción.
- El repositorio no registra descargas ni "likes" y su tamaño es de 0.0 GB, lo que sugiere un artefacto de nicho sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/OpenRAL/rskill-playbook-preflight_reach
- `PLAYBOOK.md` (procedimiento de decisión): https://huggingface.co/OpenRAL/rskill-playbook-preflight_reach/blob/main/PLAYBOOK.md
- Diagrama de flujo (`media/preview.png`): https://huggingface.co/OpenRAL/rskill-playbook-preflight_reach/blob/main/media/preview.png
- Manifiesto `rskill.yaml` (referenciado en la model card): https://huggingface.co/OpenRAL/rskill-playbook-preflight_reach/blob/main/rskill.yaml
