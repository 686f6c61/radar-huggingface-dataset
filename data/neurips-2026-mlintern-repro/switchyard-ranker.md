# Neurips-2026-MLIntern-Repro/switchyard-ranker

## Resumen

Switchyard ranker es un modelo de política de aprendizaje por refuerzo (reinforcement learning) publicado por Neurips-2026-MLIntern-Repro y asociado al artículo arXiv:2510.27329. No es un modelo de lenguaje: se trata de un ranker tabular de pesos ligeros (12 pesos en su versión "Relay") que resuelve un problema de planificación y despacho de pedidos en un entorno simulado llamado Switchyard, donde hay que reanudar un turno interrumpido y despachar pedidos pendientes uno a uno.

El modelo se entrenó mediante policy gradient (REINFORCE con leave-one-out y optimizador Adam) sobre 128 layouts de entrenamiento, con 4.096 trayectorias y 20.245 decisiones en una única CPU local. El checkpoint final completa 156 de 160 turnos nuevos, frente a 80 del checkpoint base congelado y 3 de la política base original. La versión anterior de seis pesos ("Original six-weight policy") se distribuye junto con el modelo Relay.

Su relevancia radica en ser un experimento reproducible de policy gradient con pesos en JSON plano, sin dependencias de terceros, orientado a la evaluación rigurosa de políticas pequeñas en entornos de decisión secuencial. No debe confundirse con un LLM: no genera texto ni tiene ventana de contexto en el sentido habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política tabular lineal (feature-based ranker) con pesos en JSON; sin red neuronal profunda |
| Parametros totales | 12 pesos (versión Relay); 6 pesos (versión original) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre observaciones estructuradas del entorno) |
| Tipos de cuantizacion | No aplica (pesos en JSON plano, sin cuantización) |
| Idiomas soportados | Inglés (documentación y entorno) |
| Licencia | MIT |
| Formato de pesos | JSON plano (`relay/weights.json`, `post.json`) |

## Arquitectura y entrenamiento

El modelo es una política de ranking lineal sobre características extraídas del estado del entorno Switchyard. La versión Relay parte del post-entrenamiento original (cuyos pesos se reescalan a un sexto de su magnitud) y añade seis coeficientes inicializados a cero que miden desvío (detour), movimientos ahorrados, viajes recién alcanzables, presión actualizada de plazos, ventanas de plazo restauradas y urgencia. La política no recibe guardas, planes de referencia, etiquetas de familia ni anulaciones de presupuesto.

El entrenamiento consistió en cuatro pasadas sobre 128 layouts nuevos (semilla 22117), con ocho rollouts softmax de recompensa terminal por actualización, usando REINFORCE con leave-one-out y Adam a tasa 0.025. El checkpoint retenido corresponde a la actualización 512. El aprendiz consumió 4.096 trayectorias y 20.245 decisiones en un único worker de CPU local. Los 288 layouts (128 de entrenamiento y 160 de test) fueron certificados de forma independiente comprobando cada pedido, y los 160 layouts de test tienen geometría de muros y cajas disjunta incluso bajo rotación o reflexión.

## Capacidades

- Toma de decisiones secuenciales en el entorno Switchyard: despacho de pedidos pendientes uno a uno tras reanudar un turno interrumpido.
- Ranking de acciones candidatas mediante una combinación lineal de 12 características del estado.
- Generalización a layouts nuevos dentro de la distribución diseñada (156/160 turnos completados).
- Ejecución determinista y reproducible en CPU sin dependencias de terceros (CPython 3.12.12).
- Integración con el simulador mediante la API `relay.tasks.from_seed`, `relay.ranker.load` y `relay.ranker.action`.
- Reproducción completa de evaluación y entrenamiento con `python -B -m relay --quick` y `--full`.
- No soporta tool calling, agentes multi-paso, visión, audio ni generación de texto: no es un modelo de lenguaje.

## Casos de uso

- Evaluación reproducible de políticas de RL: el paquete incluye los 288 layouts, registros de incidentes, código de entrenamiento y evaluación, lo que permite reproducir el experimento completo en una CPU local sin GPU ni dependencias externas.
- Investigación en planificación secuencial con plazos: el entorno modela un problema de despacho con presupuesto temporal y obstrucciones, útil para estudiar cómo políticas tabulares pequeñas aprenden a priorizar despejes de camino frente a desvíos.
- Benchmark de referencia para métodos de búsqueda: la política Relay se compara con búsqueda de anchura dos (152/160) y con una referencia óptima (160/160), sirviendo como línea base ligera en estudios de planificación.
- Análisis de fallos y currículos de entrenamiento: el repositorio documenta las dos familias de obstrucción donde se concentra la mejora y los dos fallos de Relay en el subconjunto de 16 layouts, útil para diseñar currículos.
- Simulación interactiva de decisiones: el Space `switchyard-dispatch` permite reproducir las decisiones del modelo, tomar el control desde cualquiera de las dos políticas e inspeccionar rutas fallidas.
- Verificación de robustez de políticas: el conjunto de controles (recibos falsos, identificadores repetidos, paradas tempranas, elecciones inalcanzables) permite auditar que la política no explota atajos del entorno.
- Docencia en RL: por su tamaño (12 pesos) y su código sin dependencias, es un ejemplo didáctico de policy gradient con REINFORCE y Adam sobre un entorno de decisión realista.

## Benchmarks y rendimiento

| Test congelado Relay | Limpios / 160 | Recompensa media [IC 95% bootstrap pareado] |
|---|---:|---:|
| Base original | 3 | 0.01875 [0.00000, 0.04375] |
| Post original y modelo inicial expandido, cada uno | 80 | 0.49847 [0.49637, 0.50000] |
| Checkpoint final Relay | 156 | 0.97463 [0.94963, 0.99375] |
| Coeficientes nuevos desactivados tras el ajuste | 81 | 0.50472 [0.49700, 0.51838] |
| Heurística de plazo más temprano | 80 | 0.49847 [0.49637, 0.50000] |
| Búsqueda de anchura dos | 152 | 0.95000 [0.91250, 0.98125] |
| Referencia | 160 | 1.00000 [1, 1] |

La ganancia pareada primaria sobre el post congelado es +0.47616 [0.45068, 0.49607]. La diferencia frente a la búsqueda de anchura dos es +0.02463 [−0.01324, +0.06801]. Un único ajuste con 5.000 remuestreos de layouts dentro de familia. La mejora se concentra en las dos familias de obstrucción: el modelo original completó dos casos adicionales entre Priority y Conflict. La guarda manual antigua queda fuera de ambos modelos.

En el subconjunto de 16 layouts de test seleccionados por hash (observación sin retroalimentación), Relay completó 14, la política post original ocho, la búsqueda de anchura dos 16 y una sesión fresca de GPT-6.3 Astra sin herramientas devolvió 16 rutas óptimas en una sola respuesta. Esta comprobación suplementaria no estima el rendimiento del agente en los 160 layouts.

Una sonda post hoc separada de los nuevos pesos resolvió 250/256 en el conjunto Gate ya conocido, que motivó el currículo y no forma parte de la estimación fresca de test. La política post original puntuó 0/256 en Gate.

## Requisitos de hardware

- VRAM: no aplica; el modelo son 12 pesos en JSON y se ejecuta en CPU.
- GPU recomendadas: ninguna; el aprendiz se entrenó en un único worker de CPU local.
- Cabe en cualquier CPU consumer: sí, con CPython 3.12.12 y aserciones habilitadas.
- Opciones de despliegue: ejecución directa con el paquete `relay` (`python -B -m relay --quick` o `--full`) y el paquete `policy` para la versión original de seis pesos; no hay integración con vLLM, llama.cpp, Ollama ni TGI porque no es un LLM.
- Latencia y throughput: no disponibles en la información proporcionada; el entrenamiento consumió 20.245 decisiones en un worker de CPU local.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (160 layouts) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Switchyard ranker Relay | 12 pesos | No aplica | 156/160 | MIT | Hugging Face |
| Política post original | 6 pesos | No aplica | 80/160 | MIT | Hugging Face |
| Heurística de plazo más temprano | No aplica | No aplica | 80/160 | No disponible | Repositorio del proyecto |
| Búsqueda de anchura dos | No aplica | No aplica | 152/160 | No disponible | Repositorio del proyecto |
| Referencia óptima | No aplica | No aplica | 160/160 | No disponible | Repositorio del proyecto |

No se dispone de modelos externos comparables de la misma categoría (políticas tabulares de RL para el entorno Switchyard) en la información proporcionada.

## Limitaciones y advertencias

- Los resultados aplican únicamente a la distribución diseñada de layouts; no hay garantía de generalización fuera de ella.
- La guarda manual antigua queda fuera de ambos modelos; su comportamiento no está cubierto por la política.
- Relay falla en 4 de los 160 layouts de test; dos de esos fallos aparecen en el subconjunto de 16 layouts de observación y se deben a primeras decisiones irreversibles.
- La comprobación con GPT-6.3 Astra es una observación sin repetición, sin entrenamiento retenido del agente y sin retroalimentación; no estima el rendimiento en 160 layouts.
- Los 250/256 en Gate son una sonda post hoc sobre casos ya conocidos que motivaron el currículo, no una estimación de test fresco.
- La diferencia frente a búsqueda de anchura dos (+0.02463) tiene un intervalo de confianza que incluye el cero, por lo que no se puede afirmar superioridad estadística.
- El puente interactivo de agente para 160 layouts (`relay/FRONTIER.md`) permanece sin ejecutar.
- No es un modelo de lenguaje: no debe emplearse para generación de texto, código, visión ni tareas conversacionales.
- Licencia MIT: permite uso comercial, pero el modelo solo es funcional dentro del entorno Switchyard y sus dependencias del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neurips-2026-MLIntern-Repro/switchyard-ranker
- Dataset del entorno: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/switchyard-openenv
- Space de reproducción de decisiones: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/switchyard-dispatch
- Space del experimento de reproducción: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/neurips26-repro-delivery-2510.27329
- Artículo arXiv: https://arxiv.org/abs/2510.27329
- Checkpoint Relay: https://huggingface.co/Neurips-2026-MLIntern-Repro/switchyard-ranker/blob/main/relay/weights.json
- Protocolo de entrenamiento: https://huggingface.co/Neurips-2026-MLIntern-Repro/switchyard-ranker/blob/main/relay/PROTOCOL.md
- Informe y limitaciones: https://huggingface.co/Neurips-2026-MLIntern-Repro/switchyard-ranker/blob/main/relay/REPORT.md
- README de observación: https://huggingface.co/Neurips-2026-MLIntern-Repro/switchyard-ranker/blob/main/observation/README.md
- Puente interactivo de agente: https://huggingface.co/Neurips-2026-MLIntern-Repro/switchyard-ranker/blob/main/relay/FRONTIER.md
