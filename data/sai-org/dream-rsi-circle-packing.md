# sai-org/dream-rsi-circle-packing

## Resumen

Dream-RSI (circle packing) es un artefacto de investigación publicado por sai-org bajo el identificador `sai-org/dream-rsi-circle-packing`. No se trata de un modelo de lenguaje preentrenado ni contiene pesos de red neuronal: es la implementación de referencia compacta del marco Dream-RSI (Zheng et al., 2026, arXiv:2609.14858), junto con la política de exploración descubierta en una ejecución medida, todos los mundos de replay generados y el informe asociado. El problema que aborda es la asignación eficiente de un presupuesto de descubrimiento: Dream-RSI mejora exclusivamente la política de exploración que decide cómo un agente fijo gasta sus llamadas, manteniendo invariables el agente base, el evaluador y la tarea.

La tarea concreta incluida es el empaquetamiento de círculos (circle packing) con 26 círculos en el cuadrado unitario, con verificación exacta de restricciones. El agente base es un heurístico determinista combinado con el optimizador SLSQP, no un LLM. La política descubierta se desarrolló mediante Claude Sonnet 5 a través de un proxy de modelo, en modo de reescritura de un solo turno. La relevancia del artefacto reside en que documenta de forma reproducible un ciclo de auto-mejora recursiva sobre mundos de replay, un patrón metodológico que interesa a investigadores en búsqueda, optimización y meta-aprendizaje.

El repositorio se distribuye con licencia Apache-2.0, está etiquetado únicamente en inglés y no registra descargas ni interacciones en el momento de la consulta. Su valor es fundamentalmente metodológico y de auditoría: permite reproducir el bucle online/dreaming y examinar la política promovida en cada ronda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marco de meta-aprendizaje (política de exploración sobre árbol de descubrimiento); no es una red neuronal |
| Parametros totales | no disponible (no contiene checkpoint de pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no aplica (no hay pesos que cuantizar) |
| Idiomas soportados | en (inglés, según metadatos) |
| Licencia | Apache-2.0 |
| Formato de pesos | no aplica; se distribuye código Python y artefactos de ejecución (política como módulo `.py`) |

## Arquitectura y entrenamiento

Dream-RSI opera sobre un árbol de descubrimiento estructurado como una rejilla `branch x attempt`. El intento 0 de una rama es una raíz que abre una dirección nueva; los intentos `k > 0` refinan la misma rama partiendo de la construcción del padre. La política solo observa las celdas ya reveladas y elige un lote de celdas legales, como máximo `W` por ronda. El bucle alterna dos fases: un rollout online en el que la política actual dirige al agente fijo sobre una rejilla nueva, con cada intento puntuado por el evaluador exacto y registrado en un árbol que se añade al pool de replay; y un dreaming offline en el que las políticas candidatas se reevalúan sobre todos los mundos para cada preferencia de presupuesto `rho` en {0, 0.25, 0.5, 0.75, 1}.

La función objetivo (Eq. 1) puntúa cada candidata como `reward = normalized_hypervolume - lambda * parallelism_penalty`, donde el hipervolumen se calcula sobre la frontera no dominada de pares `(calls, best/run_best)` frente al presupuesto exhaustivo, y la penalización es la media de `effective_sequential_rounds / calls`. Se emplea `lambda = 0.05`, y tanto la rejilla de `beta` como la contabilidad de lotes paralelos siguen el paper. La mejor candidata se redespliega y, en caso de empate, se mantiene la política vigente, de modo que la política nunca empeora en el objetivo de replay. No hay entrenamiento de pesos ni RLHF/DPO: la "mejora" es la sustitución de la política de exploración por otra que puntúa mejor en el simulador de replay.

## Capacidades

- Descubrimiento guiado por presupuesto: selecciona lotes de celdas legales del árbol de descubrimiento para maximizar la calidad del mejor resultado con un número limitado de llamadas al agente.
- Simulación de replay: convierte los rollouts online completados en un simulador que permite evaluar muchas políticas candidatas a bajo coste.
- Auto-mejora recursiva de la política: el ciclo online/dreaming promueve políticas que no empeoran el objetivo de replay (empates conservan la vigente).
- Optimización de empaquetamiento de círculos: la tarea incluida resuelve `n=26` círculos en el cuadrado unitario con verificación exacta de restricciones.
- Equilibrio calidad/paralelismo: la penalización de paralelismo permite ajustar preferencias de presupuesto mediante `rho`.
- Carga de políticas: la política descubierta implementa `OptimalPolicy(ExplorationPolicy)` y se carga con `dreamrsi.learn.load_policy_class`.
- Suite de pruebas: incluye tests de legalidad del entorno, determinismo de replay, objetivo y sandbox.
- No soporta tool calling, agentes multi-paso, visión, audio ni capacidades multilingües en el sentido de un LLM; no es un modelo generativo.

## Casos de uso

- Investigación reproducible en auto-mejora recursiva: ejecutar `scripts/run_task.py` con distintas semillas y rondas para estudiar cómo evoluciona la política de exploración y comparar con la línea base de exploración fija.
- Auditoría de políticas descubiertas: inspeccionar `runs/circle_packing/dreaming/round_*/promoted_policy.py` y los registros de dream para verificar qué cambios produjeron mejoras en el objetivo de replay.
- Optimización de presupuestos de búsqueda: usar el marco para decidir cómo repartir llamadas costosas a un optimizador entre ramas de exploración y refinamiento, con contabilidad explícita de paralelismo.
- Benchmarking de meta-políticas: emplear el pool de mundos de replay como banco de pruebas determinista para comparar candidatas bajo las mismas condiciones de semilla y evaluador.
- Docencia y formación: el código compacto y los tests permiten ilustrar bucles online/offline, hipervolumen y fronteras de Pareto en un caso con verificación exacta.
- Extensión a otras tareas de descubrimiento: reutilizar la interfaz `ExplorationPolicy` y el evaluador para tareas con estructura de árbol similar, sustituyendo `dreamrsi/tasks/circle_packing.py` por un evaluador propio.
- Verificación de determinismo: usar la suite `tests/` para validar que el entorno de replay reproduce exactamente las puntuaciones antes de desplegar cambios en producción experimental.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Exploración fija, mejor tras 300 llamadas al agente (incluye ronda 0 compartida) | 2.627100 |
| Dream-RSI, mejor tras 270 llamadas al agente | 2.627100 |
| Línea base de construcción con agente fijo | 2.611040 |
| Recompensa de replay (Eq. 1) de la política descubierta | 0.851057 |
| Recompensa de replay (Eq. 1) de la política inicial, mismo pool | 0.645584 |
| Mejor suma de radios conocida para 26 círculos | ~2.635983 |

El autor advierte que estos números provienen del mismo evaluador exacto usado para el descubrimiento y que no son comparables con los del paper: solo se incluye una tarea de las nueve del benchmark original, y el agente fijo es un optimizador determinista en lugar del agente de código Gemini del paper.

## Requisitos de hardware

- VRAM: no aplica; no hay pesos de modelo que cargar en GPU.
- GPU: no se requiere GPU para el marco ni para la tarea de circle packing; el agente base es un heurístico determinista con SLSQP.
- CPU: suficiente para ejecutar `scripts/run_task.py` y `scripts/analyze.py`; el coste dominante es el número de llamadas al agente y las rondas de replay.
- Dependencias: instalación editable con `python -m pip install -e .` y validación con `python -m pytest -q`.
- Despliegue: ejecución local mediante scripts de Python; no se contemplan vLLM, llama.cpp, Ollama ni TGI porque no hay modelo de lenguaje.
- Latencia y throughput: no disponibles; dependen del tamaño del pool de replay, del número de candidatas (`--m-candidates`) y de las rondas configuradas.
- Uso opcional de LLM: la bandera `--llm` activa el desarrollador de políticas vía proxy de modelo, lo que introduce una dependencia externa de red y de proveedor.

## Comparativa con modelos similares

| Artefacto | Tipo | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sai-org/dream-rsi-circle-packing | Marco de meta-aprendizaje + política descubierta | Circle packing n=26 | no aplica | Apache-2.0 | Hugging Face, 0 descargas |
| google-research/dream-rsi | Implementación de referencia del paper | Nueve tareas del benchmark | no aplica | Apache-2.0 | Repositorio de referencia |
| Política de exploración fija (línea base del propio repo) | Política estática | Circle packing n=26 | no aplica | Apache-2.0 (implícita) | Incluida en el repo |

No se dispone de información sobre otros artefactos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona en el sentido de un LLM y no admite tool calling ni uso como agente conversacional.
- Solo se incluye una tarea (circle packing n=26); no se reproduce ninguno de los nueve resultados del benchmark del paper.
- El agente fijo es un optimizador determinista, no el agente de código Gemini del paper, por lo que las puntuaciones absolutas no son comparables a las publicadas.
- El desarrollador de políticas es una reescritura de un solo turno, no un CLI agéntico con ediciones secuenciales; esto limita la complejidad de las políticas alcanzables.
- Las puntuaciones provienen del mismo evaluador exacto usado para el descubrimiento, lo que puede introducir sesgo de selección respecto al mejor valor conocido (~2.635983).
- Riesgo de sobreajuste al pool de replay: la política se selecciona por su rendimiento en los mundos registrados, no en mundos no vistos.
- Idiomas: metadatos solo en inglés; la documentación y el código no están traducidos.
- Licencia Apache-2.0 permisiva para uso comercial, pero el artefacto es un marco experimental sin garantías de rendimiento en producción.
- Dependencia opcional de un proxy de modelo externo (Claude Sonnet 5) para regenerar políticas, con los costes y la disponibilidad que ello implica.
- Cero descargas y cero interacciones registradas: no hay evidencia comunitaria de validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/sai-org/dream-rsi-circle-packing
- Paper: arXiv:2609.14858 (Dream-RSI: Recursive Self-Improvement through Evolving Worlds)
- Implementación de referencia: google-research/dream-rsi (Apache-2.0)
- Cita BibTeX: Zheng, Tong et al., 2026, arXiv preprint 2609.14858
