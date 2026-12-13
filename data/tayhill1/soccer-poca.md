# Tayhill1/soccer-poca

## Resumen

`soccer-poca` es una política de aprendizaje por refuerzo profundo entrenada con ML-Agents 1.1.0 para el entorno de investigación SoccerTwos, un escenario de fútbol 2 contra 2 de Unity ML-Agents. El modelo combina el algoritmo MA-POCA (Multi-Agent POsthumous Credit Assignment) con entrenamiento mediante self-play, y se distribuye como un checkpoint intermedio exportado a ONNX en el paso 4.499.104 de un presupuesto planificado de 5.000.000 de pasos. Lo publica el usuario Tayhill1 como proyecto del curso Deep RL de Hugging Face.

El interés de esta ficha es acotado: no se trata de un modelo de lenguaje ni de un modelo generativo de propósito general, sino de un artefacto de investigación para el entorno SoccerTwos. Su relevancia radica en que documenta de forma explícita el proceso de entrenamiento (semilla 473, un entorno headless, actualizaciones en CPU, reanudación en el paso 2.499.112) y publica una evaluación independiente con ONNX Runtime 1.17.3. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB, lo que sugiere que los pesos pueden no estar efectivamente subidos o que el tamaño reportado no es fiable.

La licencia no está disponible y los idiomas no aplican. El modelo no procesa texto ni imágenes: consume observaciones vectoriales y raycasts del simulador Unity y produce acciones discretas (movimiento y rotación) para dos agentes cooperativos. Cualquier evaluación de sus capacidades debe hacerse exclusivamente en el contexto del entorno SoccerTwos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para RL (ML-Agents, algoritmo MA-POCA con self-play); arquitectura interna de capas no detallada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; observaciones por paso del simulador) |
| Tipos de cuantizacion | no disponible; se distribuye un export ONNX (`SoccerTwos.onnx`) |
| Idiomas soportados | no aplica (entorno de simulación, sin procesamiento de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`SoccerTwos.onnx`); el repositorio incluye además YAML del entrenador, JSON de configuración de lanzamiento y fichero de resultados |
| Algoritmo | MA-POCA con self-play |
| Versión de ML-Agents | 1.1.0 |
| Checkpoint | 4.499.104 pasos (presupuesto planificado: 5.000.000) |
| Semilla de entrenamiento | 473 |
| Entorno | SoccerTwos (1 entorno headless, actualizaciones en CPU) |
| Runtime de inferencia evaluado | ONNX Runtime 1.17.3 |
| Tamaño del repo | 0,0 GB (según Hugging Face) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo es una política de RL entrenada con MA-POCA, un algoritmo de asignación de crédito multiagente pensado para entornos cooperativos donde varios agentes comparten recompensa. En SoccerTwos, dos agentes por equipo deben coordinarse para marcar goles y defender; MA-POCA distribuye la recompensa del grupo entre los agentes individuales, lo que permite aprender comportamiento cooperativo sin recompensas individuales explícitas. El entrenamiento se realizó mediante self-play, es decir, los agentes aprenden enfrentándose a versiones de sí mismos, lo que en teoría produce políticas progresivamente más robustas.

Los detalles de entrenamiento están documentados con inusual precisión: ML-Agents 1.1.0, semilla 473, un único entorno headless, actualizaciones en CPU y un checkpoint guardado en el paso 4.499.104. El entrenamiento se reanudó en el paso 2.499.112: la traza descarta entradas sustituidas, los tiempos transcurridos se reinician en el segmento 1 y el entrenador reportó la ausencia de un fichero de estado, por lo que el estado del simulador y el historial de oponentes pueden haber cambiado. La model card no detalla la arquitectura de la red (número de capas, unidades, tipo de codificador de observaciones), el número total de tokens (no aplica) ni si hubo fases de ajuste adicionales. No se menciona ninguna innovación técnica más allá del propio MA-POCA y el self-play.

## Capacidades

- Control de agentes en el entorno SoccerTwos: produce acciones discretas de movimiento y rotación para dos jugadores cooperativos.
- Cooperación multiagente: MA-POCA asigna crédito compartido, lo que permite coordinación entre compañeros de equipo.
- Inferencia determinista: la model card indica que se usan salidas deterministas exportadas cuando están presentes.
- Evaluación reproducible: incluye `score.py` para repetir la evaluación bilateral con semillas fijas (8643 para el lado 0, 8644 para el lado 1).
- Integración con ML-Agents: el ONNX se carga como behavior model en la escena SoccerTwos correspondiente.
- No soporta tool calling, function calling, agentes basados en lenguaje, razonamiento multi-paso simbólico, visión, audio ni capacidades multilingües. Es un artefacto específico de un entorno de simulación.

## Casos de uso

- Reproducción de experimentos del curso Deep RL: cargar `SoccerTwos.onnx` como behavior model en la escena SoccerTwos de ML-Agents permite reproducir el comportamiento del checkpoint y compararlo con el estado documentado.
- Evaluación bilateral con `score.py`: ejecutar `python score.py --export-test` reproduce la evaluación de dos lados con semillas fijas y ONNX Runtime 1.17.3, útil para verificar la reproducibilidad del pipeline.
- Línea base en investigación de RL multiagente: sirve como referencia de rendimiento (retorno medio cercano a cero) para comparar nuevos algoritmos o configuraciones de entrenamiento en SoccerTwos.
- Estudio de MA-POCA y self-play: el repositorio incluye el YAML original del entrenador y el JSON de configuración de lanzamiento, lo que permite analizar hiperparámetros y condiciones de ejecución.
- Docencia y prácticas: adecuado para ilustrar el flujo completo de entrenamiento, exportación a ONNX y evaluación independiente en un entorno controlado.
- Integración en pipelines de ML-Agents: el ONNX puede incorporarse como política preentrenada en experimentos que usen la misma escena y versión de ML-Agents, por ejemplo para inicializar self-play o como oponente fijo.
- Análisis de robustez: al haber sido entrenado con un solo entorno headless y reanudado tras un fallo de estado, es un caso de estudio útil sobre los efectos de la reanudación y la varianza en RL.

## Benchmarks y rendimiento

Los datos proceden de la model card y de la evaluación declarada por el autor. La métrica del model-index es el retorno medio agrupado de ambos lados: **-0,126 +/- 0,400**. La evaluación bilateral independiente, con 80 episodios por lado, ONNX Runtime 1.17.3 y oponentes aleatorios, reporta:

| Política | Lado | Episodios | Retorno | SD | Decisiones medias | Límites de tiempo |
|---|---:|---:|---:|---:|---:|---:|
| final | 0 | 80 | -0,086 | 0,378 | 896,3 | 64 |
| final | 1 | 80 | -0,166 | 0,416 | 902,2 | 61 |

El model-index declara un único resultado con `verified: false`. El autor advierte que los retornos no miden juego de leaderboard, que cada lado se enfrentó a oponentes aleatorios, que la recompensa compartida se cuenta una vez por grupo y que los episodios de una misma simulación pueden estar correlacionados. No se han publicado resultados frente a otros modelos en la información disponible.

## Requisitos de hardware

- Al tratarse de una política de RL de pequeño tamaño exportada a ONNX, la inferencia es ligera; el tamaño exacto de parámetros no está disponible, por lo que no se puede estimar la VRAM con precisión.
- El entrenamiento documentado se realizó con actualizaciones en CPU y un único entorno headless, sin GPU indicada.
- La inferencia puede ejecutarse en CPU con ONNX Runtime 1.17.3, que es el runtime usado en la evaluación del autor.
- No se especifican GPU recomendadas (A100, H100, RTX 4090, etc.) en la información disponible.
- Despliegue: ML-Agents 1.1.0 con el ONNX como behavior model, o el harness `score.py` del autor, que espera el build Linux en `/tmp/course` y la variable `TASK=SoccerTwos`, con el modelo en `results/SoccerTwos/SoccerTwos.onnx` bajo el directorio de trabajo.
- No se publican latencias ni throughput estimados.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no incluye comparaciones con otras políticas de SoccerTwos ni con otros checkpoints del curso, y no se han encontrado datos de rendimiento de alternativas en la información disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tayhill1/soccer-poca | no disponible | no aplica | Retorno medio -0,126 +/- 0,400 (model-index); -0,086 / -0,166 por lado en evaluación bilateral | no disponible | Hugging Face, 0 descargas |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenamiento incompleto: el checkpoint está en 4.499.104 pasos de un presupuesto de 5.000.000, por lo que no representa el resultado final planificado.
- Reanudación con estado incierto: el entrenador reportó un fichero de estado ausente; el estado del simulador y el historial de oponentes pueden haber cambiado, lo que afecta a la interpretación del aprendizaje.
- Evaluación limitada: los retornos se obtuvieron contra oponentes aleatorios, no contra políticas entrenadas ni en leaderboard; los episodios de una simulación pueden estar correlacionados.
- Varianza alta: la desviación estándar (0,378 y 0,416) es del mismo orden que el retorno medio, lo que indica un rendimiento poco consistente.
- Sin verificación oficial: el resultado del model-index está marcado como `verified: false` y el autor declara explícitamente que no reclama ninguna puntuación oficial.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución; el autor recomienda consultar los términos del editor antes de compartir.
- Tamaño del repo de 0,0 GB: no se puede confirmar que los pesos estén efectivamente disponibles en el repositorio.
- Dependencia estricta del entorno: solo funciona con la escena SoccerTwos y ML-Agents 1.1.0; no es reutilizable fuera de ese contexto.
- Sin capacidades de lenguaje, visión ni audio; no aplica el riesgo de alucinación en el sentido habitual, pero sí el riesgo de comportamientos no generalizables fuera de la distribución de entrenamiento.
- El harness de evaluación asume rutas y un build Linux concretos (`/tmp/course`, `TASK=SoccerTwos`), lo que limita la portabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tayhill1/soccer-poca
- Curso Deep RL de Hugging Face, unidad 7 (hands-on): https://huggingface.co/learn/deep-rl-course/unit7/hands-on
