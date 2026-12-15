# Neurips-2026-MLIntern-Repro/quorum-policy-2609.00905

## Resumen

Quorum policy es una política neuronal de control entrenada mediante aprendizaje por refuerzo para decidir cuántos votos de preferencia solicitar antes de aceptar o rechazar un movimiento de Metropolis-Hastings. El modelo lo desarrolla la organización Neurips-2026-MLIntern-Repro como parte de un entorno de reproducción asociado al artículo arXiv 2609.00905, y se publica como dos diccionarios de estado de PyTorch (`base.safetensors` y `trained.safetensors`) que comparten la misma arquitectura: un MLP de 1.121 parámetros.

No es un modelo de lenguaje ni un modelo generativo: es un controlador de política de tamaño mínimo que opera en CPU y que aprende a ordenar tamaños de lote en cada prefijo aún indeciso de una decisión bayesiana. Su relevancia es metodológica: sirve como caso reproducible y verificable de entrenamiento por RL sobre un entorno con verificación exacta, donde el reward mide la fracción de ahorro esperado alcanzable y penaliza con cero cualquier decisión incorrecta alcanzable.

El modelo se distribuye con licencia MIT, sin datos de idioma ni ventana de contexto, y con un repositorio de 0.0 GB que contiene pesos y código de inferencia (`policy.py`, `lazy.py`, `online.py`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de 2 capas ocultas tanh (anchuras 32 y 16) con salida escalar sobre 17 características |
| Parametros totales | 1.121 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; pesos en precisión de PyTorch (safetensors) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (diccionarios de estado de PyTorch: `base.safetensors` y `trained.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura es un perceptrón multicapa pequeño que puntúa 17 características de cada tamaño de lote candidato y devuelve un logit escalar; en inferencia se selecciona el logit máximo. El estado suficiente de la decisión lo forman el número de victorias o derrotas adicionales necesarias, dos parámetros posteriores y la tarifa de llamada. Para cada lote candidato, la entrada incluye presupuesto, umbrales, sobrecoste y la probabilidad de resolver la decisión en un paso.

El entrenamiento se realiza en dos fases. Primero se ajusta un objetivo suave en torno a la raíz cuadrada de los votos restantes multiplicada por la tarifa, recortada a tamaños legales, con 100 actualizaciones de Adam a tasa 0,035; el resultado se guarda como `base.safetensors`. Después, partiendo de esos pesos, se calcula el coste de cada acción seguido de la política estocástica actual, se suma sobre la ley de transición beta-binomial completa mediante inducción hacia atrás y se ajusta un softmax de costes negativos con cuatro actualizaciones de Adam a 0,018 por evaluación de política. La semilla de la release es la 11, elegida antes del entrenamiento, y se informan resultados para las semillas 11, 22, 33, 44 y 55.

## Capacidades

- Selección de tamaño de lote de votos de preferencia en decisiones de aceptación/rechazo tipo Metropolis-Hastings.
- Planificación completa de una decisión: dado un trabajo con `n`, `r`, `u`, `a`, `b` y `c`, devuelve la acción en cada prefijo indeciso (índice `d*(d+1)//2 + w`).
- Controlador en línea (`online.py`) que mantiene historial de precios para un flujo con un presupuesto y una tarifa, elige el calendario entrenado o un ballot completo tras comprobar rechazo inmediato y aprende de los votos pagados sin actualizar los pesos.
- Inferencia en CPU, sin GPU, con dos implementaciones: `policy.py` y `lazy.py` (esta última expande todos los resultados posibles de los lotes elegidos y rellena con cero las celdas inalcanzables).
- No dispone de generación de texto, razonamiento general, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Reproducción de resultados de un artículo: ejecutar el flujo `policy.py` + `test.sh` sobre `tests/test.jsonl` y `tests/shift.jsonl` para obtener `reward.txt` y comparar contra las cifras publicadas (0,9980 en presupuestos familiares y 0,9886 en presupuestos mayores).
- Evaluación de métodos de RL con verificación exacta: usar el verifier del entorno, que comprueba todos los resultados alcanzables y asigna cero a cualquier decisión incorrecta alcanzable, como banco de pruebas para comparar políticas base y post-entrenadas.
- Planificación de bajo coste en CPU: generar 512 planes con `lazy.py` en una mediana de 57 ms por lote en caliente, frente a 284 ms del solver independiente en Python, para escenarios donde el coste de planificación importa más que la optimalidad exacta.
- Control en línea con presupuesto: instanciar `Online.from_weights(4, 1, "trained.safetensors", reserve=4)` por flujo y decidir movimientos con un límite de gasto global; en 16 cadenas nuevas de 150.000 pasos a tarifa 1 ahorra un 14,39 % con pesos base y un 17,45 % con pesos entrenados.
- Investigación sobre políticas de parada temprana: comparar la regla fija (parar cuando todas las completaciones implican la misma respuesta) con la política aprendida que ordena tamaños de lote en cada prefijo indeciso.
- Docencia y divulgación de RL aplicado: el modelo de 1.121 parámetros permite inspeccionar pesos, características y decisiones paso a paso en un entorno pequeño y determinista, sin infraestructura de GPU.

## Benchmarks y rendimiento

Resultados de la semilla de release 11 sobre tareas held-out (el reward es la fracción de ahorro esperado alcanzable; el reward de referencia es 1):

| Tareas held-out | Base | Tras RL | Ganancia emparejada | Intervalo bootstrap 95 % |
|---|---:|---:|---:|---:|
| Presupuestos familiares, 256 | 0,5907 | 0,9980 | 0,4073 | 0,3648–0,4497 |
| Presupuestos mayores, 256 (primario) | 0,6167 | 0,9886 | 0,3718 | 0,3336–0,4116 |
| Todas, 512 | 0,6037 | 0,9933 | 0,3896 | 0,3613–0,4186 |

Estabilidad entre semillas de entrenamiento:

| Semilla | Base, todas | Tras RL, todas | Tras RL, presupuestos mayores |
|---|---:|---:|---:|
| 11 | 0,6037 | 0,9933 | 0,9886 |
| 22 | 0,6066 | 0,9946 | 0,9912 |
| 33 | 0,6080 | 0,9956 | 0,9934 |
| 44 | 0,6058 | 0,9915 | 0,9852 |
| 55 | 0,6027 | 0,9951 | 0,9922 |

Otros datos publicados: los 512 planes fueron válidos para ambos modelos; el coste esperado bajó de 15,8037 a 13,7533 unidades (reducción del 12,97 %), con óptimo en 13,7263 y coste de compra completa de 20,8716; el modelo entrenado igualó el coste óptimo dentro de la tolerancia del grader en 249 tareas. El reward no es un porcentaje de acierto ni una fracción de votos omitidos. En el controlador en línea, a tarifa 4 las cifras fueron 12,47 % (base) y 12,66 % (entrenado), y el solver independiente quedó 0,11 puntos porcentuales por detrás del RL en línea a tarifa 1.

## Requisitos de hardware

- VRAM: no aplica; el modelo es un MLP de 1.121 parámetros que se ejecuta en CPU.
- GPU recomendadas: ninguna; no se requiere acelerador.
- Cabe en cualquier equipo: incluso en CPU de un solo núcleo, con un coste de planificación de 57 ms de mediana para un lote caliente de 512 planes con `lazy.py`.
- Despliegue: Python 3.12.14, PyTorch y `requirements.txt` del repositorio; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 57 ms por lote de 512 planes en caliente (`lazy.py`) frente a 284 ms del solver independiente en Python; tiempos que excluyen carga, acceso a ficheros y scoring. El solver exacto obtiene una puntuación superior.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Quorum policy (este) | 1.121 | no aplica | reward 0,9933 en 512 tareas | MIT | Hugging Face, pesos safetensors |
| Solver independiente en Python (referencia del entorno) | no disponible | no aplica | mediana de 284 ms por 512 planes; puntuación superior al modelo | no disponible | incluido en el entorno de reproducción |
| Regla fija de parada | 0 | no aplica | base de comparación del entorno | no disponible | descrita en la model card |

No se conocen otros modelos comparables de la misma categoría en la información disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite prompts de texto libre, generación, tool calling ni capacidades multilingües.
- El reward publicado no es una tasa de acierto ni una fracción de votos omitidos; cualquier comparación con métricas de precisión es incorrecta.
- El estado suficiente asume el entorno Quorum concreto (número de victorias o derrotas necesarias, dos parámetros posteriores y tarifa); fuera de ese entorno la política no está validada.
- El controlador en línea no actualiza pesos y debe instanciarse una vez por flujo; el límite de gasto se aplica a todo el flujo, no por decisión.
- La versión inicial del controlador en línea usaba `reserve=1`, que sigue siendo el valor por defecto de la API; tras una comparación exploratoria se eligió `reserve=4` para la validación nueva.
- Los resultados se reportan para una semilla de release fijada de antemano (11); las cifras de otras semillas muestran variación de hasta 0,0082 en el reward tras RL.
- El repositorio tiene 0 descargas y 0 likes, y los pesos son diccionarios de estado de PyTorch, no un formato portable estándar para inferencia genérica.
- No hay información sobre sesgos, alucinación o restricciones de uso comercial más allá de la licencia MIT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neurips-2026-MLIntern-Repro/quorum-policy-2609.00905
- Dataset y código de entorno: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/quorum-pref-mh-2609.00905
- Reproducción interactiva (Space): https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/repro-2609.00905-quorum
- Artículo: https://arxiv.org/abs/2609.00905v1
- Resultados por tarea: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/quorum-pref-mh-2609.00905/blob/main/results/tasks.jsonl
- Checkpoints e historiales: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/quorum-pref-mh-2609.00905/tree/main/results/checkpoints
- Benchmark de coste de planificación: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/quorum-pref-mh-2609.00905/blob/main/results/planning_cost.json
- Documentación del controlador en línea: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/quorum-pref-mh-2609.00905/blob/main/ONLINE.md
