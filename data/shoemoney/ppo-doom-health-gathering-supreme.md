# shoemoney/ppo-doom-health-gathering-supreme

## Resumen

`shoemoney/ppo-doom-health-gathering-supreme` es un agente de aprendizaje por refuerzo (RL) entrenado con el algoritmo PPO sobre el entorno `doom_health_gathering_supreme` de ViZDoom, utilizando la librería Sample Factory. No es un modelo de lenguaje: es una política neuronal que controla al jugador en un escenario de Doom donde el objetivo es recoger botiquines para mantener la salud mientras se esquiva el ataque de monstruos. El autor declara haberlo entrenado desde inicialización aleatoria durante 4.005.888 pasos de entorno en una CPU gratuita de Google Colab, sin importar ningún modelo preentrenado.

El resultado declarado es una recompensa media de 11,74 ± 5,80 en 30 episodios estocásticos de posentrenamiento, evaluados con la ruta oficial `enjoy` de Sample Factory. El repositorio ocupa 3,3 GB e incluye el checkpoint entrenado, la configuración, el código, los logs y una repetición (replay) real. Su relevancia es principalmente educativa y de reproducibilidad: demuestra que se puede completar el presupuesto de entrenamiento de 4 millones de pasos del cuaderno del curso en hardware muy limitado.

Al tratarse de un artefacto de RL y no de un modelo generativo, varias filas de la ficha técnica no aplican o no están disponibles; se indican explícitamente como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de aprendizaje por refuerzo (PPO) sobre observaciones del entorno ViZDoom; detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | checkpoint de Sample Factory (tamano del repo: 3,3 GB) |
| Algoritmo | PPO (Proximal Policy Optimization) |
| Entorno | `doom_health_gathering_supreme` (ViZDoom) |
| Pasos de entrenamiento | 4.005.888 pasos de entorno |
| Hardware de entrenamiento | CPU gratuita de Google Colab |
| Libreria | sample-factory |
| Pipeline | reinforcement-learning |

## Arquitectura y entrenamiento

El agente se ha entrenado con PPO, un algoritmo de gradiente de política con recorte de la ratio de probabilidad (*clipped surrogate objective*), implementado en la librería Sample Factory, orientada a entrenamiento de RL de alto rendimiento. La política consume observaciones del entorno `doom_health_gathering_supreme` de ViZDoom, un escenario en primera persona donde el agente debe recoger objetos de salud mientras sobrevive al ataque de enemigos. La model card no detalla la arquitectura concreta de la red (número de capas, canales, tamaño de las capas ocultas ni si usa convoluciones sobre píxeles o características del entorno).

El entrenamiento partió de inicialización aleatoria, sin pesos preentrenados, y completó el presupuesto de 4 millones de pasos del cuaderno del curso, ejecutándose en una CPU gratuita de Google Colab durante 4.005.888 pasos de entorno. Según el autor, el repositorio incluye el checkpoint entrenado, la configuración, el código, el log y una repetición real. No se mencionan técnicas adicionales como RLHF, DPO, decodificación especulativa ni atención lineal, que no aplican a este tipo de modelo.

## Capacidades

- Control de un agente en el entorno ViZDoom `doom_health_gathering_supreme` mediante política PPO entrenada.
- Toma de decisiones secuenciales en un entorno parcialmente observable de primera persona.
- Política estocástica evaluada en 30 episodios de posentrenamiento con la ruta oficial `enjoy` de Sample Factory.
- Reproducibilidad: el repositorio incluye checkpoint, configuración, código, log y replay.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión general ni capacidades multilingües.
- No soporta tool calling, function calling ni razonamiento multi-paso fuera del propio bucle de interacción con el entorno.
- No dispone de modo de pensamiento (*thinking mode*), audio ni otras modalidades distintas de las observaciones del entorno.

## Casos de uso

- Reproducción de experimentos de RL: el paquete incluye checkpoint, configuración, código y log, lo que permite reproducir el entrenamiento y la evaluación en Sample Factory con la ruta `enjoy`.
- Docencia en aprendizaje por refuerzo: sirve como ejemplo completo de un ciclo PPO de 4 millones de pasos ejecutado en CPU, útil para cursos y cuadernos introductorios.
- Comparación de algoritmos de RL: la recompensa media declarada (11,74 ± 5,80) permite contrastar PPO frente a otros algoritmos o hiperparámetros en el mismo entorno.
- Estudio de entornos ViZDoom: el agente puede utilizarse como política de referencia en `doom_health_gathering_supreme` para analizar comportamiento, trayectorias y recompensas.
- Análisis de repeticiones (replays): la repetición incluida permite inspeccionar cualitativamente la política entrenada sin necesidad de reentrenar.
- Base para experimentos de ajuste fino o currículo: al partir de un checkpoint entrenado en CPU, se puede reutilizar como inicialización en experimentos posteriores sobre el mismo entorno o variantes.
- Validación de infraestructura de RL: útil para verificar que un entorno de ejecución (por ejemplo, un contenedor con Sample Factory y ViZDoom) funciona correctamente antes de lanzar entrenamientos más costosos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Tarea | Dataset / entorno | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Reinforcement Learning | `doom_health_gathering_supreme` | Mean reward | 11,738666666666655 ± 5,8032994829571685 | No |

La evaluación se realizó sobre 30 episodios estocásticos de posentrenamiento usando la ruta oficial `enjoy` de Sample Factory. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el autor entrenó en CPU gratuita de Google Colab, lo que sugiere que la inferencia es viable en CPU, aunque no se especifican requisitos concretos.
- GPU recomendadas: no disponible; no se documentan GPU utilizadas ni recomendadas.
- Compatibilidad con GPU de consumo: no disponible explícitamente; el entrenamiento se realizó en CPU, por lo que no se requiere GPU para reproducir el flujo descrito.
- Opciones de despliegue: Sample Factory (ruta oficial `enjoy`) y ViZDoom como entorno de ejecución.
- Latencia y throughput estimados: no disponibles.
- Tamaño del repositorio: 3,3 GB, que incluye checkpoint, configuración, código, log y replay.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia de categoría, otros agentes PPO entrenados con Sample Factory sobre entornos ViZDoom serían los comparables naturales, pero no se han incluido datos de ellos en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shoemoney/ppo-doom-health-gathering-supreme` | no disponible | no aplica | Mean reward 11,74 ± 5,80 (30 episodios, no verificado) | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un agente de RL específico del entorno `doom_health_gathering_supreme`; no generaliza a otras tareas ni a otros entornos sin reentrenamiento.
- La recompensa declarada (11,74 ± 5,80) presenta una desviación estándar alta en relación con la media, lo que indica variabilidad considerable entre episodios.
- Los resultados están marcados como no verificados (`verified: false`) en el model-index.
- No se especifica la licencia, por lo que el uso comercial y la redistribución quedan sin marco legal explícito.
- No se documentan sesgos, pero el comportamiento del agente está limitado al escenario de ViZDoom y a la política aprendida.
- El tamaño del repositorio (3,3 GB) puede ser elevado para despliegues ligeros o entornos con almacenamiento restringido.
- No se detalla la arquitectura de la red ni los hiperparámetros de PPO, lo que dificulta la reproducibilidad exacta más allá de lo incluido en el paquete.
- No hay información sobre idiomas, cuantización ni formatos alternativos de pesos, ya que no aplican a este tipo de artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/shoemoney/ppo-doom-health-gathering-supreme
- Sample Factory (librería utilizada): no se proporciona enlace en la información disponible.
- ViZDoom (entorno): no se proporciona enlace en la información disponible.
- Paper o blog del autor: no disponible.
