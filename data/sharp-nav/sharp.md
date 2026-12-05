# sharp-nav/sharp

## Resumen

SHARP es una política de aprendizaje por refuerzo (reinforcement learning) para la navegación de robots, publicada por el autor `sharp-nav` en Hugging Face bajo licencia MIT. No es un modelo de lenguaje: es un conjunto de pesos de política entrenados con Stable-Baselines3 (algoritmo PPO) que resuelve un problema concreto de mapeo 3D en línea bajo restricciones estrictas de memoria a bordo. La política asigna un presupuesto fijo de bytes entre los niveles de un mapa de vóxeles disperso de tres niveles, decidiendo qué columnas refinar y cuáles engrosar según su valor de ruta por byte.

El modelo aborda una limitación de los métodos de mapeo adaptativo basados en complejidad geométrica o semántica: la complejidad de una superficie no refleja su relevancia para la navegación. Un vóxel grueso en una puerta llana apenas altera la reconstrucción, pero puede bloquear la ruta. SHARP entrena una única política sobre episodios de navegación punto-objetivo del dataset HM3D con recompensas a nivel de ruta, y la evalúa en navegación punto-objetivo y objeto-objetivo con distintos presupuestos de memoria, con transferencia zero-shot a escenas no vistas de HM3D, MP3D y Gibson.

La relevancia actual del modelo radica en su enfoque de asignación de memoria guiada por la tarea en lugar de por la geometría, con un guardián de admisión que garantiza el cumplimiento estricto del presupuesto de bytes. Con un presupuesto de 2 MB, la política resuelve el 94,7% de los episodios punto-objetivo, frente al 42,0% del mapeo guiado por complejidad y el 64,2% de un asignador voraz. El repositorio tiene 0,0 GB, 0 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning (PPO, Stable-Baselines3) sobre mapa de vóxeles disperso de tres niveles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera por pasos sobre el mapa) |
| Tipos de cuantizacion | no disponible (pesos de política; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | no disponible (pesos de Stable-Baselines3; el repositorio indica 0,0 GB) |

## Arquitectura y entrenamiento

SHARP es una política de aprendizaje por refuerzo entrenada con PPO mediante Stable-Baselines3. El entorno es un mapa de vóxeles disperso de tres niveles con un presupuesto de bytes fijo. En cada paso, la política decide qué fracciones de columnas engrosar y refinar, ordenadas por valor de ruta por byte, mientras un guardián de admisión impone el límite de memoria. El entrenamiento se realiza sobre episodios de navegación punto-objetivo de HM3D con recompensas a nivel de ruta, lo que orienta la asignación de memoria hacia la relevancia para la navegación y no hacia la complejidad geométrica o semántica de las superficies.

La innovación principal es el desacoplamiento entre la resolución del mapa y la relevancia de la ruta: en lugar de refinar todas las superficies complejas, la política libera temprano la memoria de bajo valor y concentra el presupuesto en las zonas que condicionan el recorrido. Una sola política sirve tanto para navegación punto-objetivo como objeto-objetivo, funciona con distintos presupuestos de memoria y se transfiere zero-shot a escenas no vistas de HM3D, MP3D y Gibson. La model card no detalla el número de tokens ni la composición exacta del dataset de entrenamiento más allá de los episodios de HM3D.

## Capacidades

- Navegación punto-objetivo en entornos 3D simulados (Habitat), con resolución del 94,7% de episodios a 2 MB de presupuesto.
- Navegación objeto-objetivo con la misma política entrenada.
- Asignación en línea de un presupuesto de bytes fijo entre tres niveles de un mapa de vóxeles disperso.
- Engrosado y refinado selectivo de columnas del mapa según valor de ruta por byte.
- Cumplimiento estricto del presupuesto de memoria mediante un guardián de admisión.
- Transferencia zero-shot a escenas no vistas de HM3D, MP3D y Gibson.
- Operación con múltiples presupuestos de memoria sin reentrenamiento.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Navegación autónoma de robots móviles en interiores con memoria limitada: la política asigna el presupuesto de bytes del mapa en línea, lo que permite operar en hardware embebido con RAM restringida sin perder las rutas críticas.
- Investigación en mapeo 3D adaptativo: sirve como línea base para comparar asignación de memoria guiada por ruta frente a métodos guiados por complejidad geométrica o semántica.
- Simulación en Habitat: integración en pipelines de evaluación de navegación punto-objetivo y objeto-objetivo sobre HM3D, MP3D y Gibson.
- Robots de reparto o logística en almacenes: la política prioriza la memoria en pasillos y puertas que condicionan la ruta, adecuada para entornos con presupuesto de mapa fijo.
- Drones o plataformas con cómputo a bordo limitado: el mapeo con presupuesto de bytes explícito facilita el despliegue en sistemas con restricciones de memoria severas.
- Evaluación de transferencia zero-shot: útil para estudiar la generalización de políticas de mapeo entre datasets de escenas interiores sin ajuste adicional.
- Docencia e investigación en reinforcement learning aplicado a robótica: el uso de Stable-Baselines3 y PPO facilita la reproducibilidad y la extensión del código.

## Benchmarks y rendimiento

| Tarea / configuración | SHARP | Mapeo guiado por complejidad | Asignador voraz |
|---|---|---|---|
| Punto-objetivo, presupuesto 2 MB (tasa de éxito) | 94,7% | 42,0% | 64,2% |

No se han publicado en la información disponible otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros), que además no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio indica un tamaño de 0,0 GB y no se documentan requisitos de memoria de GPU.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; al ser una política de Stable-Baselines3 de pequeño tamaño, es plausible que quepa en GPU de consumo, pero no se confirma en la model card.
- Opciones de despliegue: inferencia mediante Stable-Baselines3 (PyTorch) y simulación en Habitat; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Enfoque de memoria | Tasa de éxito (2 MB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SHARP | Política RL (PPO) | Asignación por valor de ruta por byte | 94,7% | MIT | Hugging Face |
| Mapeo guiado por complejidad | Método de mapeo adaptativo | Refinado según complejidad geométrica/semántica | 42,0% | no disponible | no disponible |
| Asignador voraz | Método de asignación | Asignación greedy | 64,2% | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural y no soporta tool calling ni agentes conversacionales.
- El rendimiento está validado en simulación (Habitat) sobre HM3D, MP3D y Gibson; no se documenta validación en robots físicos.
- La model card no detalla sesgos, tasas de alucinación ni limitaciones de idioma, que en gran medida no aplican a este tipo de política.
- El repositorio tiene 0 descargas y 1 like, y un tamaño de 0,0 GB: la disponibilidad real de los pesos y su reproducibilidad no están confirmadas por métricas de uso.
- La licencia MIT permite uso comercial, pero conviene verificar las licencias de los datasets de entrenamiento (HM3D) y del simulador (Habitat) para producción.
- El presupuesto de memoria debe configurarse explícitamente; un presupuesto demasiado bajo puede degradar la tasa de éxito y no se documentan curvas de rendimiento para todos los presupuestos.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sharp-nav/sharp
- Página del proyecto SHARP: https://sharp-nav.github.io/
- Stable-Baselines3: https://stable-baselines3.readthedocs.io/
- Habitat: https://aihabitat.org/
- Dataset HM3D: https://aihabitat.org/datasets/hm3d/
