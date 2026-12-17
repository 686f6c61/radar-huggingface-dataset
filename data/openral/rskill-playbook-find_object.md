# OpenRAL/rskill-playbook-find_object

## Resumen

`OpenRAL/rskill-playbook-find_object` es un artefacto del ecosistema OpenRAL, un framework de robótica que organiza habilidades reutilizables (rSkills) para razonadores de agentes encarnados. En concreto, este repositorio contiene un *playbook* de tipo `s2`: un procedimiento de decisión simbólico escrito en Markdown (`PLAYBOOK.md`) que el razonador inyecta en su prompt de sistema, no una política neuronal ni un modelo de lenguaje con pesos entrenados.

Su función es resolver la subtarea de localizar un objeto nombrado cuando la petición no proporciona una pose: primero intenta recuperarlo de la memoria espacial (`recall_object`), después ejecuta una búsqueda activa acotada por sentido común (ordenar salas y contenedores probables, navegar, abrir y mirar) y, si se agota el presupuesto de pasos, escala a un operador humano. El repositorio ocupa 0,0 GB, no contiene pesos y declara `inference: false`, por lo que su relevancia no está en el rendimiento de inferencia sino en servir como ejemplo reproducible de habilidad declarativa y agnóstica al cuerpo robótico (`embodiment: any`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: procedimiento de decision simbolico (playbook) en Markdown, sin red neuronal |
| Parametros totales | No disponible (sin pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del razonador que inyecta el playbook) |
| Tipos de cuantizacion | No disponible (sin pesos que cuantizar) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible: el runtime es `PLAYBOOK.md`; el manifiesto se distribuye como `rskill.yaml` |

Otros metadatos del manifiesto: `kind: playbook`, `role: s2`, `actions: [plan]`, `chunk_size: 1`, `runtime: pytorch`, `dtype: fp32`, `latency_ms: 5000.0`, `min_vram_gb: null`, `actuators_required: []`, `embodiment_tags: ["any"]`, `capabilities_required` con `has_vision: true`.

## Arquitectura y entrenamiento

No hay arquitectura de red ni entrenamiento: el playbook es contenido escrito a mano, no un modelo entrenado, y no tiene modelo upstream ni pesos. El autor indica que la procedencia es el registro de decisión de autoría enlazado mediante `paper_url`, y que para modificar el comportamiento basta con editar `PLAYBOOK.md` e incrementar `version`.

El mecanismo de ejecución es la inyección del SOP en el prompt de sistema del razonador bajo la sección `## PLAYBOOKS`, que después compone herramientas ya disponibles (`recall_object`, `resolve_place`, `locate_in_view`, `execute_rskill`, `memory_search`). El playbook tiene `role: s2` y nunca se despacha mediante `ExecuteRskill`; todo movimiento que dispara pasa por `execute_rskill` → chunk de acción → kernel de seguridad en C++, de modo que el playbook carece de autoridad de actuación. El contrato observación-acción es nulo: no emite chunks de acción, no requiere actuadores (`actuators_required: []`) y su salida es la secuencia de llamadas a herramientas acotada por `playbook.max_steps` (12). El disparador es un objetivo que nombra un objeto sin localización; el predicado de finalización es que el objeto esté confirmado en vista con una pose conocida.

## Capacidades

- Localización de objetos nombrados sin pose inicial, combinando memoria espacial y búsqueda activa.
- Recuperación desde memoria espacial mediante `recall_object` y `memory_search`.
- Resolución de lugares plausibles con `resolve_place` y ordenación de candidatos por sentido común.
- Búsqueda activa acotada: bucle de navegar, abrir contenedores y mirar, limitado a 12 pasos.
- Composición de habilidades de navegación y apertura (`NAVIGATE`, `OPEN`) a través de `execute_rskill`.
- Escalada a operador humano cuando se agota el presupuesto de búsqueda.
- Condicionamiento por capacidades del robot: requiere `has_vision: true` y se filtra en robots sin cámara.
- Independencia del cuerpo: declaración explícita `embodiment_tags: ["any"]`.
- No soporta tool calling genérico fuera del conjunto de herramientas del razonador, ni visión, audio o generación de texto propia.

## Casos de uso

- Robots de servicio doméstico que reciben órdenes como "trae la botella de agua": el playbook estructura la búsqueda cuando el usuario no indica dónde está el objeto, empezando por memoria espacial y siguiendo por nevera, encimera y armarios.
- Logística de almacén con manipuladores móviles: localizar una referencia nombrada en una nave sin coordenadas previas, priorizando ubicaciones por frecuencia histórica antes de recorrer estanterías.
- Laboratorios y hospitales: recuperar material identificado por nombre en salas contiguas, con escalada a personal cuando el presupuesto de búsqueda se agota, evitando bucles indefinidos.
- Integración en agentes multi-paso: servir como sub-habilidad reutilizable dentro de un plan mayor (por ejemplo, "prepara la mesa") que delega la localización en este playbook.
- Validación de pipelines de razonamiento: usar el playbook como caso de prueba para verificar la inyección de SOP en el prompt de sistema y el filtrado por capacidades del robot.
- Investigación en robótica simbólica: punto de partida editable para estudiar políticas de búsqueda activa acotada y comparar estrategias de ordenación de candidatos modificando `PLAYBOOK.md`.
- Despliegue en flotas heterogéneas: al ser agnóstico al cuerpo y no requerir actuadores propios, puede cargarse en cualquier robot con cámara cuyas herramientas compuestas cubran navegación y apertura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la evaluación es "N/A": no hay ficheros `eval/*.json` y un playbook no produce salida de política evaluable con benchmarks. El único dato de rendimiento declarado en el manifiesto es `latency_ms: 5000.0`, sin contexto de medición.

## Requisitos de hardware

- VRAM: no disponible; el manifiesto declara `min_vram_gb: null` y el artefacto no contiene pesos (tamaño del repo 0,0 GB).
- GPU: no se requiere GPU específica para el playbook en sí; el consumo real proviene del razonador y de los modelos que ejecutan las herramientas compuestas.
- GPU de consumo: no aplica al playbook; la viabilidad en RTX 4090 u otras dependerá del razonador anfitrión.
- Despliegue: carga mediante `openral_core.schemas.RSkillManifest.from_yaml("rskills/find-object/rskill.yaml")`; el runtime declarado es `pytorch` con `dtype: fp32`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo el valor declarado `latency_ms: 5000.0`; no hay medidas de throughput.
- Sensores: ninguno directo; las herramientas compuestas declaran sus propias necesidades. El robot debe exponer `has_vision: true`.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada otros playbooks o habilidades OpenRAL comparables, ni modelos de la misma categoría (procedimientos simbólicos sin pesos) con los que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- No es un modelo neuronal: no genera texto, no razona por sí mismo y no puede evaluarse con benchmarks estándar de LLM.
- Su comportamiento depende por completo del razonador anfitrión y de la disponibilidad de las herramientas `recall_object`, `resolve_place`, `locate_in_view`, `execute_rskill` y `memory_search`.
- El presupuesto de búsqueda está limitado a 12 pasos; objetos poco frecuentes o mal etiquetados en memoria acabarán en escalada a humano con frecuencia.
- Requiere cámara (`has_vision: true`); en robots sin visión el cargador lo descarta.
- La navegación y la apertura de contenedores no están garantizadas por los flags del playbook, sino por las herramientas compuestas en tiempo de ejecución.
- Contenido únicamente en inglés; no hay versión en castellano ni otros idiomas.
- Sin pesos ni modelo upstream: no hay nada que cuantizar ni reproducir en términos de inferencia.
- Licencia Apache-2.0 para código y contenido, sin restricciones adicionales conocidas para uso comercial; los derechos de las herramientas compuestas y del razonador anfitrión deben verificarse por separado.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia pública de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/OpenRAL/rskill-playbook-find_object
- `PLAYBOOK.md` (procedimiento de decisión): https://huggingface.co/OpenRAL/rskill-playbook-find_object/blob/main/PLAYBOOK.md
- Diagrama de flujo del playbook: https://huggingface.co/OpenRAL/rskill-playbook-find_object/blob/main/media/preview.png
- Manifiesto `rskill.yaml`: https://huggingface.co/OpenRAL/rskill-playbook-find_object/blob/main/rskill.yaml
- Organización OpenRAL en Hugging Face: https://huggingface.co/OpenRAL
