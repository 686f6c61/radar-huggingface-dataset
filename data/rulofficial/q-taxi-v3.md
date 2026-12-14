# RulOfficial/q-Taxi-v3

## Resumen

q-Taxi-v3 es un agente de aprendizaje por refuerzo tabular basado en Q-Learning, entrenado sobre el entorno Taxi-v3 de Gymnasium. Lo publica el usuario RulOfficial en Hugging Face y no es un modelo de lenguaje: no contiene pesos neuronales ni parámetros entrenables en el sentido habitual, sino una tabla Q de 500 estados por 6 acciones almacenada en un fichero NumPy. El repositorio tiene un tamano de 0.0 GB y cero descargas, lo que lo situa como un artefacto de tipo academico o de asignatura.

El problema que resuelve es el clasico de planificacion en un entorno discreto: un taxi debe recoger y dejar pasajeros en una cuadricula de 5x5 con cuatro ubicaciones posibles. El agente aprende una politica mediante actualizaciones de Bellman sin red neuronal, usando una tasa de aprendizaje alpha de 0.7 y un factor de descuento gamma de 0.99. La relevancia actual es limitada fuera del ambito docente: sirve como referencia reproducible de un pipeline completo de RL tabular (entrenamiento, evaluacion, semillas e hiperparametros documentados).

La model card indica que se supero el umbral de certificacion de la asignatura Unit 2, con una puntuacion de mean_reward menos std_reward igual a 5.13 frente al umbral de 4.5. No hay informacion sobre licencia, idiomas ni formato de pesos estandar de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-Learning tabular (sin red neuronal) |
| Parametros totales | 500 estados x 6 acciones = 3000 valores Q |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno Taxi-v3, estados discretos) |
| Tipos de cuantizacion | no disponible (tabla float en NumPy) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | q_table.npy (NumPy) |

## Arquitectura y entrenamiento

La arquitectura es Q-Learning tabular puro. La tabla Q tiene 500 filas (estados del entorno Taxi-v3) y 6 columnas (acciones: mover norte, sur, este, oeste, recoger pasajero y dejar pasajero). Cada celda almacena el valor de accion estimado. La actualizacion sigue la regla de Q-Learning estandar con alpha de 0.7 y gamma de 0.99, y una politica epsilon-greedy con epsilon inicial de 1.0 y epsilon minimo de 0.01.

El entrenamiento se ejecuta durante 8000 episodios con semilla 42, seguido de 100 episodios de evaluacion. No hay datos sobre numero de tokens, composicion de dataset, RLHF ni DPO porque no aplica a este tipo de modelo. La innovacion tecnica destacable es la reproducibilidad: el repositorio incluye train.py, requirements.txt y resultados.json con hiperparametros, semillas, recompensas y cobertura de estados (404 estados visitados en entrenamiento y 227 en evaluacion). El hecho de que solo se visitaran 404 de los 500 estados durante el entrenamiento sugiere una exploracion incompleta, lo que explica la desviacion estandar de 2.53 en la recompensa.

## Capacidades

- Resolucion del entorno Taxi-v3: recogida y entrega de pasajeros en una cuadricula discreta de 5x5.
- Politica determinista derivada de la tabla Q (argmax sobre acciones).
- Reproducibilidad completa mediante semilla fija 42 y scripts incluidos.
- No soporta tool calling ni function calling.
- No soporta agentes multi-step fuera del bucle episodico del entorno.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision ni audio.
- Inspeccion de la tabla Q para analisis de valores por estado y accion.

## Casos de uso

- Docencia de aprendizaje por refuerzo: el repositorio sirve como ejemplo completo y reproducible de Q-Learning tabular, con hiperparametros, semillas y resultados documentados, ideal para practicas de asignatura.
- Verificacion de pipelines de RL: permite comprobar que un entorno Gymnasium, la logica de actualizacion de Bellman y la evaluacion con semilla fija funcionan de extremo a extremo antes de escalar a metodos con redes neuronales.
- Baseline de comparacion: al ser tabular y determinista, ofrece una referencia inferior de rendimiento (mean_reward 7.66) contra la que medir algoritmos mas complejos como DQN o PPO en Taxi-v3.
- Analisis de exploracion: los datos de cobertura (404 estados en entrenamiento frente a 500 totales) permiten estudiar el impacto de epsilon-greedy y proponer variantes con mejor exploracion.
- Prototipado de entornos discretos: util para validar la definicion de recompensas y transiciones en entornos propios antes de invertir en entrenamiento neuronal.
- Reproduccion de experimentos academicos: el fichero resultados.json y las capturas de evidencia facilitan la auditoria de resultados en contextos de evaluacion.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados por terceros):

| Metrica | Valor |
|---|---|
| Dataset | Taxi-v3 |
| Tarea | reinforcement-learning |
| mean_reward | 7.66 +/- 2.53 |
| Puntuacion mean - std | 5.13 |
| Umbral de certificacion | 4.5 |
| Episodios de entrenamiento | 8000 |
| Episodios de evaluacion | 100 |
| Estados visitados (entrenamiento) | 404 |
| Estados visitados (evaluacion) | 227 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; la tabla Q ocupa unos pocos kilobytes en memoria RAM (3000 valores float).
- GPU recomendadas: no requiere GPU; funciona en CPU.
- Cabe en cualquier GPU consumer y en cualquier CPU moderna, incluso en entornos embebidos.
- Opciones de despliegue: Python con NumPy y Gymnasium; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma oficial; al ser una busqueda en tabla, la inferencia por paso es del orden de microsegundos en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| q-Taxi-v3 | Q-Learning tabular | 3000 valores Q | no aplica | mean_reward 7.66 +/- 2.53 | no disponible | Hugging Face |
| DQN sobre Taxi-v3 | Red neuronal | variable (tipicamente 10k-100k) | no aplica | no disponible | variable | implementaciones publicas |
| PPO sobre Taxi-v3 | Policy gradient | variable | no aplica | no disponible | variable | implementaciones publicas |

No se dispone de datos verificados de rendimiento de las alternativas en la informacion proporcionada, por lo que la comparacion cuantitativa directa no esta disponible.

## Limitaciones y advertencias

- La tabla Q solo es valida para el entorno Taxi-v3; no generaliza a otros entornos ni a variantes con distinta cuadricula.
- Exploracion incompleta: solo 404 de 500 estados fueron visitados en entrenamiento, lo que deja estados sin valores Q fiables y explica la desviacion estandar de 2.53.
- La recompensa media de 7.66 es modesta y la varianza alta; no es adecuada para produccion real.
- No hay licencia declarada, lo que impide asumir permisos de uso comercial.
- No hay informacion sobre sesgos, idiomas ni alucinacion porque no es un modelo generativo.
- Los resultados del model-index estan marcados como no verificados (verified: false).
- El repositorio tiene cero descargas y cero likes, sin evidencia de uso o validacion externa.
- No es un modelo de transformers: no puede cargarse con AutoModel ni integrarse en pipelines de NLP.

## Enlaces

- Hugging Face: https://huggingface.co/RulOfficial/q-Taxi-v3
- Entorno Taxi-v3 de Gymnasium: https://gymnasium.farama.org/environments/toy_text/taxi/
