# shoemoney/a2c-PandaReachDense-v3

## Resumen

`a2c-PandaReachDense-v3` es un checkpoint de aprendizaje por refuerzo (reinforcement learning) entrenado con el algoritmo A2C (Advantage Actor-Critic) sobre el entorno de manipulacion robotica `PandaReachDense-v3` de la suite panda-gym. Lo publica el usuario `shoemoney` en Hugging Face y esta pensado como material de evaluacion dentro del curso open source Deep RL Class. No es un modelo de lenguaje: es una politica neuronal que controla un brazo robotico Franka Panda para alcanzar un objetivo en el espacio 3D.

El modelo se entreno desde inicializacion aleatoria durante 500.000 pasos reales de entorno, usando cuatro entornos paralelos, `VecNormalize` para normalizar observaciones y recompensas, y ejecucion en CPU de Google Colab gratuito. Se selecciono el checkpoint dentro de un presupuesto de entrenamiento de un millon de pasos. La evaluacion se realizo sobre 100 episodios deterministas genuinos con la normalizacion de observaciones congelada y recompensas crudas del entorno.

La relevancia de esta ficha es acotada: se trata de un artefacto de referencia para practicas de RL, no de un modelo de proposito general. Su interes tecnico esta en documentar un pipeline reproducible (semilla, normalizador, checkpoint concreto) y en servir de linea base para comparar algoritmos y tecnicas de entrenamiento en tareas de control continuo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de politica actor-critic (A2C) implementada en Stable-Baselines3; MLP para politica y funcion de valor |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; observaciones por paso del entorno) |
| Tipos de cuantizacion | no disponible (pesos en el formato nativo de Stable-Baselines3, `.zip`) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | checkpoint `.zip` de Stable-Baselines3 (incluye politica y normalizador `VecNormalize` segun la model card) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura estandar de A2C en Stable-Baselines3: una red neuronal de politica que mapea observaciones del entorno (posicion de las articulaciones, posicion del efector final y posicion del objetivo) a acciones continuas en el espacio de control del brazo Panda, junto con una cabeza de valor que estima la funcion de ventaja. El entrenamiento usa cuatro entornos paralelos con `VecNormalize` para estabilizar las escalas de observacion y recompensa.

El entrenamiento consistio en 500.000 pasos reales de entorno desde inicializacion aleatoria, ejecutado en CPU de Colab gratuito, y el checkpoint se selecciono dentro de un presupuesto de un millon de pasos. La model card indica que se incluyen el checkpoint exacto, los ficheros del normalizador, las devoluciones crudas por episodio, el codigo de entrenamiento y evaluacion, los resultados y una repeticion (replay). El commit del checkpoint de origen es `b55e106d00fb00fa7eba45f671bf4406b4801e7b`. No se documentan innovaciones tecnicas adicionales (RLHF, DPO, decodificacion especulativa ni mecanismos de atencion), ya que no aplican a este tipo de modelo.

## Capacidades

- Control continuo de un brazo robotico Franka Panda para la tarea de alcanzar un objetivo en el espacio 3D (`PandaReachDense-v3`).
- Politica determinista entrenada con A2C, adecuada para inferencia paso a paso en el entorno.
- Normalizacion de observaciones integrada mediante `VecNormalize` (congelada en evaluacion).
- Reproducibilidad: la model card declara incluir checkpoint, normalizador, codigo y datos de evaluacion.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- No tiene capacidades multilingues, de vision, audio ni modo de razonamiento extendido.
- Uso previsto como linea base educativa en la Deep RL Class.

## Casos de uso

- Linea base en cursos de RL: sirve como referencia de rendimiento para estudiantes que entrenan sus propias politicas en `PandaReachDense-v3` y comparan la recompensa media obtenida.
- Evaluacion de algoritmos: permite comparar A2C frente a PPO, SAC o TD3 sobre el mismo entorno y presupuesto de pasos, usando el checkpoint y el normalizador publicados.
- Estudio de reproducibilidad: al incluir semilla, checkpoint y normalizador, se puede auditar el efecto de la normalizacion de observaciones en la recompensa final.
- Prototipado de control robotico en simulacion: se puede cargar con Stable-Baselines3 para probar pipelines de inferencia en entornos panda-gym antes de escalar a entrenamientos mas costosos.
- Docencia de evaluacion determinista: el protocolo de 100 episodios con normalizacion congelada y recompensas crudas sirve de ejemplo de evaluacion rigurosa en RL.
- Deteccion de fallos de entrenamiento: la recompensa media negativa permite ilustrar discusiones sobre recompensas densas, escalado y estabilidad de A2C en presupuestos cortos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Tarea | Dataset / entorno | Metrica | Valor |
|---|---|---|---|
| Reinforcement Learning | PandaReachDense-v3 | mean_reward | -0.20246414000000001 +/- 0.10147231860660522 |

No se han publicado otros resultados de benchmarks en la informacion disponible. La metrica corresponde a 100 episodios deterministas con normalizacion de observaciones congelada y recompensas crudas del entorno.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser una politica MLP pequena, la inferencia cabe holgadamente en CPU.
- GPU recomendadas: no necesarias para inferencia; el entrenamiento original se realizo en CPU de Colab gratuito.
- Cabe en GPU de consumo: si, en cualquier GPU consumer, aunque no es necesario para inferencia.
- Opciones de despliegue: Stable-Baselines3 (`A2C.load`), con el normalizador `VecNormalize` asociado; integracion con Gymnasium y panda-gym.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Pasos de entrenamiento | Recompensa media | Licencia |
|---|---|---|---|---|---|
| a2c-PandaReachDense-v3 (este) | A2C | PandaReachDense-v3 | 500.000 | -0.2025 +/- 0.1015 | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros checkpoints comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La recompensa media es negativa (-0.2025), lo que indica un rendimiento limitado en la tarea; no debe interpretarse como una politica resuelta.
- Entrenado con un presupuesto corto (500.000 pasos) en CPU, lo que limita la calidad de la politica.
- La licencia no esta declarada en la informacion disponible; conviene verificar antes de cualquier uso comercial.
- No es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento general.
- La evaluacion es declarada por el autor y figura como no verificada en el model-index.
- Depende del entorno `PandaReachDense-v3` y de la version concreta de panda-gym y Stable-Baselines3 para reproducir resultados.
- No se documentan sesgos de datos, ya que se entrena en simulacion, pero el rendimiento no se transfiere necesariamente al mundo real (sim-to-real no evaluado).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shoemoney/a2c-PandaReachDense-v3
- Commit del checkpoint de origen: b55e106d00fb00fa7eba45f671bf4406b4801e7b (referenciado en la model card)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
