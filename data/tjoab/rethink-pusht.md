# tjoab/rethink-pusht

## Resumen

`tjoab/rethink-pusht` es un paquete de dos modelos para la tarea robótica Push-T: una política de difusión (`policy.pt`) que planifica las siguientes 16 acciones a partir de observaciones de keypoints del empujador y de la pieza en forma de T, y un crítico (`critic.pt`) que estima cuántos pasos quedan si el robot sigue un plan dado. Lo publica el autor tjoab como material reproducible del proyecto rethink, cuyo objetivo es que un robot aprenda cuándo replanificar en lugar de ejecutar un plan fijo hasta el final.

La relevancia práctica está en el mecanismo de replanificación: en lugar de decidir por temporizador, el crítico evalúa varios planes candidatos y se queda con el que promete terminar antes. Sobre 500 disposiciones iniciales no vistas, el sistema pasa de un 77,8 % de éxito con la mejor cadencia de temporizador (cada 4, 6 u 8 pasos) a un 92,8 % eligiendo entre varios planes con el crítico, con un límite de 300 pasos por intento.

No es un modelo de lenguaje ni un modelo fundacional: es un policy de robótica entrenado por imitación sobre 206 demostraciones humanas del simulador gym-pusht, con observaciones de keypoints. El repositorio ocupa unos 0,1 GB y se distribuye con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de difusión (diffusion policy) para planificación de acciones; crítico separado que predice pasos restantes |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el horizonte de planificación es de 16 acciones) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch, `policy.pt` y `critic.pt`) |
| Idiomas soportados | no aplica (modelo de robótica, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

La política es un modelo de difusión que, dada la observación de keypoints del empujador y de la pieza en T, genera un plan de 16 acciones. Se entrenó por imitación supervisada con 206 demostraciones humanas del conjunto `lerobot/pusht_keypoints` del simulador gym-pusht. El crítico es un predictor de pasos restantes entrenado con 8.000 episodios de práctica generados por esta misma política, de modo que aprende a estimar el coste del plan condicionado al comportamiento real del agente.

La innovación destacable no está en la arquitectura de la política, sino en el uso del crítico como módulo de decisión: en cada punto de replanificación se muestrean varios planes, el crítico puntúa cada uno y se ejecuta el mejor. La model card no detalla el número de capas, el tamaño de los embeddings, el número de pasos de difusión ni el esquema de ruido, por lo que esos datos quedan como no disponibles.

## Capacidades

- Planificación de acciones robóticas de corto horizonte (16 acciones por plan) en el entorno Push-T.
- Estimación del número de pasos restantes para completar la tarea dado un plan, mediante el crítico.
- Replanificación selectiva: elegir entre varios planes candidatos el que el crítico considera más corto.
- Aprendizaje por imitación a partir de demostraciones humanas (206 episodios).
- Evaluación reproducible en el simulador gym-pusht con observaciones de keypoints.
- No soporta tool calling, agentes de texto, razonamiento lingüístico ni capacidades multilingües: no es un modelo de lenguaje.
- No procesa imágenes: la model card indica explícitamente que no funciona con observaciones de imagen.

## Casos de uso

- Investigación en replanificación adaptativa: usar el par política-crítico como banco de pruebas para comparar políticas de replanificación (temporizador frente a selección por crítico) con una métrica de éxito clara sobre 500 disposiciones iniciales.
- Evaluación reproducible de políticas de difusión: el repositorio permite descargar `policy.pt` y `critic.pt` y ejecutar `rethink.evaluate` con reglas como `timer:replan_every=8` o `critic:new_plans=8`, lo que sirve para replicar los resultados publicados (77,8 % frente a 92,8 %).
- Estudio de críticos como estimadores de coste: el crítico entrenado con 8.000 episodios de práctica de la propia política es un caso concreto para analizar cómo un predictor de pasos restantes mejora la selección de planes.
- Docencia y formación en robótica de imitación: el ejemplo Push-T con keypoints es lo bastante pequeño (0,1 GB de pesos, simulador ligero) para demostraciones en aula sobre políticas de difusión y planificación por muestreo.
- Línea base para comparativas de métodos de planificación: cualquier método nuevo de selección o replanificación puede medirse contra el 77,8 % del temporizador y el 92,8 % del crítico en el mismo protocolo.
- Prototipado de sistemas de control con horizonte corto: integrar la política en un bucle de control simulado que ejecute 16 acciones por plan y consulte al crítico para decidir si conviene generar planes nuevos antes de agotar el horizonte.

## Benchmarks y rendimiento

Resultados publicados en la model card: éxito dentro de 300 pasos, sobre 500 disposiciones iniciales no usadas para nada más, con 2 intentos por disposición.

| Estrategia de replanificación | Tasa de éxito |
|---|---|
| Temporizador (mejor de cada 4, 6 u 8 pasos) | 77,8 % |
| Crítico: elegir el mejor entre varios planes | 92,8 % |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio completo ocupa 0,1 GB, por lo que los pesos de política y crítico son pequeños y caben con holgura en cualquier GPU consumer.
- GPU recomendadas: no disponible; al tratarse de un modelo de menos de 0,1 GB, cualquier GPU con soporte PyTorch (incluidas GTX/RTX de gama media) debería ser suficiente.
- Cabe en GPU consumer: sí, por el tamaño del repositorio (0,1 GB).
- Opciones de despliegue: ejecución directa con PyTorch mediante el paquete `rethink` del repositorio de GitHub (`uv sync` y `uv run python -m rethink.evaluate`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tjoab/rethink-pusht | Política de difusión + crítico para Push-T | no disponible | 16 acciones por plan | 92,8 % de éxito con crítico; 77,8 % con temporizador | MIT | Hugging Face + GitHub |
| Políticas de difusión estándar de Push-T (p. ej. las de LeRobot) | Política de difusión | no disponible | no disponible | no disponible en la información proporcionada | no disponible | no disponible |
| Políticas de imitación tipo ACT para Push-T | Transformer de imitación | no disponible | no disponible | no disponible en la información proporcionada | no disponible | no disponible |

No se dispone de datos verificados de los modelos comparables en la información proporcionada; la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Hecho específicamente para el simulador gym-pusht con observaciones de keypoints: no funciona con imágenes ni en un robot real.
- El crítico se entrenó sobre esta política concreta y debe usarse emparejado con ella; no es transferible a otras políticas sin reentrenamiento.
- Un 4,5 % de los intentos no se resuelve nunca, ni siquiera con 600 pasos, lo que fija un techo de éxito por debajo del 100 %.
- El conjunto de entrenamiento de la política son solo 206 demostraciones humanas, por lo que la cobertura de disposiciones iniciales es limitada.
- Licencia MIT: permite uso comercial y modificación, pero sin garantía; el autor no ofrece soporte ni mantenimiento declarado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario ni de validación externa.
- Al ser un modelo de robótica, no tiene capacidades de lenguaje, multilingüismo ni sesgos lingüísticos aplicables; los riesgos se limitan al dominio de control simulado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tjoab/rethink-pusht
- Repositorio de código: https://github.com/tjoab/rethink
- Simulador gym-pusht: https://github.com/huggingface/gym-pusht
- Conjunto de datos: https://huggingface.co/datasets/lerobot/pusht_keypoints
