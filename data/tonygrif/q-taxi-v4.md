# TonyGrif/q-Taxi-v4

## Resumen

`TonyGrif/q-Taxi-v4` es una implementación propia de un agente de Q-learning entrenado para resolver el entorno `Taxi-v4` de Gymnasium, un problema clásico de toma de decisiones secuenciales donde un taxi debe recoger y dejar pasajeros en una cuadrícula de 5x5. El modelo ha sido publicado en Hugging Face por el usuario TonyGrif bajo el pipeline `reinforcement-learning` y forma parte del ecosistema de agentes entrenados con la librería `huggingface_rl` (antes conocida como `RL-Baselines3-Zoo`), que facilita su carga y evaluación mediante `load_from_hub`.

No se trata de un modelo de lenguaje ni de una red neuronal profunda de gran escala: es una tabla Q persistida (presumiblemente en formato `q-learning.pkl`) que asigna valores esperados a pares estado-acción en un espacio de estados discreto y pequeño (500 estados en Taxi-v4). Su relevancia es fundamentalmente educativa y de referencia: sirve para validar pipelines de aprendizaje por refuerzo, comparar algoritmos tabulares y reproducir resultados de experimentos docentes o de investigación básica con un coste computacional mínimo.

El modelo declara un `mean_reward` de 7.52 +/- 2.75 sobre `Taxi-v4` en su `model-index`, un resultado modesto que sugiere un entrenamiento parcial o un agente que aún no ha convergido a la política óptima (en Taxi-v4 un agente bien entrenado suele superar ampliamente recompensas medias de 7). No hay información sobre número de episodios de entrenamiento, hiperparámetros ni fecha del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-learning tabular (sin red neuronal; tabla de valores estado-acción) |
| Parametros totales | no disponible (el repo ocupa 0.0 GB; tabla Q de 500 estados x 6 acciones en Taxi-v4) |
| Parametros activos | no aplica (no es un MoE) |
| Longitud de contexto | no aplica (entorno de refuerzo con horizonte de episodio finito) |
| Tipos de cuantizacion | no aplica (no es un modelo neuronal) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `q-learning.pkl` (pickle de Python, cargado mediante `huggingface_rl.qlearning.load_from_hub`) |

## Arquitectura y entrenamiento

La arquitectura es Q-learning clásico (algoritmo temporal-difference off-policy) sobre un espacio de estados discreto. En `Taxi-v4` existen 500 estados posibles (25 posiciones del taxi, 5 posiciones de pasajero incluyendo el estado "en taxi", y 4 destinos) y 6 acciones (norte, sur, este, oeste, recoger, dejar). La tabla Q resultante tiene 500 x 6 = 3 000 entradas, cada una con un valor real. No hay red neuronal, no hay representación distribuida y no hay embeddings.

El entrenamiento se ha realizado presumiblemente con una implementación personalizada identificada por el tag `custom-implementation`, combinada con la librería `huggingface_rl` para empaquetar y subir el modelo. No se detallan en la model card el número de episodios, la tasa de aprendizaje, el factor de descuento, la estrategia de exploración (epsilon-greedy u otras) ni si se aplicó decodificación o técnicas avanzadas (no aplicables en Q-learning tabular). Tampoco hay información sobre datos de entrenamiento en el sentido habitual (no hay dataset de texto ni de imágenes; el "dataset" declarado es el propio entorno `Taxi-v4`).

## Capacidades

- Resolución del entorno `Taxi-v4` de Gymnasium mediante una política greedy derivada de la tabla Q.
- Toma de decisiones secuenciales en entornos discretos y de horizonte finito.
- Evaluación reproducible a través de `huggingface_rl`: carga del modelo con `load_from_hub` y creación del entorno con `gym.make(model["env_id"])`.
- Compatibilidad con el pipeline `reinforcement-learning` de Hugging Face y con el formato `model-index` para reporte de métricas.
- No soporta tool calling, function calling, agentes multi-paso fuera del entorno, capacidades multilingües, visión, audio ni modo "thinking".
- No es extensible a otros entornos sin reentrenamiento, ya que la tabla Q está indexada a los estados específicos de `Taxi-v4`.

## Casos de uso

- Docencia de aprendizaje por refuerzo: usar el modelo como ejemplo cargable en una práctica de laboratorio para ilustrar Q-learning tabular, con carga en una línea (`load_from_hub`) y evaluación inmediata sobre `Taxi-v4`.
- Validación de pipelines de RL: comprobar que la infraestructura `huggingface_rl` funciona de extremo a extremo (carga de `q-learning.pkl`, construcción del entorno, ejecución de episodios y cálculo de recompensa media) antes de entrenar modelos mayores.
- Línea base en experimentos académicos: comparar algoritmos como SARSA, DQN o PPO contra una tabla Q tabular de referencia en `Taxi-v4`, donde el coste computacional del baseline es prácticamente nulo.
- Pruebas de integración y CI de librerías de RL: emplear este repo como fixture de tamaño mínimo (0.0 GB) para validar que un sistema de descarga, verificación y evaluación de modelos del Hub funciona correctamente.
- Análisis de espacio de estados y políticas discretas: inspeccionar la tabla Q para estudiar qué acciones el agente prefiere en cada estado y detectar políticas subóptimas o zonas del espacio no exploradas.
- Generación de agentes embebidos para entornos didácticos sin GPU: el modelo se ejecuta en CPU en microsegundos, lo que permite desplegarlo en entornos con restricciones de hardware severas (Raspberry Pi, contenedores ligeros en aula) para demostrar el bucle de inferencia de un entorno de RL.
- Reproducibilidad de publicaciones docentes: al estar publicado en el Hub con URL permanente, permite enlazar desde un artículo o asignatura un agente concreto y verificable frente a "código que se ejecuta en la máquina del autor".

## Benchmarks y rendimiento

Resultados declarados en el `model-index` de la model card (no verificados, `verified: false`):

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| reinforcement-learning | Taxi-v4 | mean_reward | 7.52 +/- 2.75 | no |

No se han publicado otros resultados de benchmarks en la información disponible. No hay comparación con baselines (SARSA, DQN, PPO, política óptima) dentro de la model card. Como referencia externa al dato declarado, en Taxi-v4 un agente bien convergido suele alcanzar recompensas medias muy superiores a 7, lo que sugiere que el agente publica una política subóptima o un entrenamiento incompleto, pero no se dispone de cifras oficiales del autor para confirmarlo.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB. El modelo es una tabla Q de 3 000 entradas y se ejecuta íntegramente en CPU.
- GPU recomendadas: no aplica; no requiere GPU. Cualquier CPU moderna (incluso embebida) es suficiente.
- Cabe en cualquier consumer GPU y también en dispositivos sin GPU.
- Opciones de despliegue: carga mediante `huggingface_rl.qlearning.load_from_hub` en Python, con `gymnasium` para el entorno `Taxi-v4`. No aplica vLLM, llama.cpp, Ollama ni TGI (no es un modelo neuronal de texto).
- Latencia y throughput estimados: no disponibles oficialmente; en Q-learning tabular con 500 estados, la inferencia por paso es una búsqueda en tabla de orden O(1) y el coste dominante es el propio bucle del entorno.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Contexto / espacio de estados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `TonyGrif/q-Taxi-v4` | Q-learning tabular | Taxi-v4 | 500 estados, 6 acciones | no disponible | Hugging Face, `huggingface_rl` |
| Otros agentes `q-Taxi-v4` en Hugging Face | Q-learning tabular | Taxi-v4 | 500 estados, 6 acciones | según autor | Hub de Hugging Face |
| Agentes SARSA / DQN sobre Taxi-v4 | SARSA / DQN | Taxi-v4 | 500 estados (DQN con codificación one-hot) | según librería (MIT/GPL habitual en Stable-Baselines3) | Repositorios de código y Hub |
| Política óptima teórica en Taxi-v4 | DP / Value Iteration | Taxi-v4 | 500 estados | no disponible | Soluciones de referencia en documentación de Gymnasium |

No se dispone de una comparativa numérica oficial entre estos modelos dentro de la información proporcionada; los datos de `mean_reward` de los alternativos no se han obtenido en la búsqueda.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos específicos; en un entorno sintético como Taxi-v4 el concepto de sesgo social no aplica, pero sí puede haber sesgos de política derivados de un espacio de estados parcialmente explorado.
- Riesgo de alucinación: no aplica en el sentido lingüístico; en Q-learning tabular no hay generación de texto. Sin embargo, la política puede ser errónea o subóptima en estados poco visitados durante el entrenamiento.
- Limitaciones de contexto o idioma: no aplica (no es un modelo de lenguaje). La "longitud de contexto" no tiene sentido aquí; el horizonte del episodio en Taxi-v4 es finito y acotado.
- Restricciones de licencia para uso comercial: la licencia no está declarada (`no disponible`). Hasta que el autor la explicite, no se recomienda su uso comercial sin contactar con el autor o asumir la ausencia de permiso explícito.
- Caveats para producción: el resultado `mean_reward` de 7.52 +/- 2.75 está marcado como no verificado (`verified: false`) y presenta una varianza elevada (desviación típica de 2.75 sobre una media de 7.52), lo que indica alta inestabilidad entre episodios. Un agente con esa varianza no es fiable para aplicaciones reales; es un agente de propósito educativo.
- El modelo está acoplado al entorno `Taxi-v4`; cambiar el entorno, la versión de Gymnasium o los parámetros del entorno (por ejemplo, `is_slippery`) invalida la tabla Q. La propia model card advierte: "Don't forget to check if you need to add additional attributes (is_slippery=False etc)".
- El tamaño del repositorio es de 0.0 GB y las descargas son 0, lo que sugiere un modelo recién subido sin validación comunitaria.
- No se indica la versión de `huggingface_rl` necesaria para cargar el `.pkl`; versiones incompatibles de pickle o de Gymnasium pueden causar errores de deserialización.

## Enlaces

- Hugging Face: https://huggingface.co/TonyGrif/q-Taxi-v4
- Documentación de `Taxi-v4` en Gymnasium: https://gymnasium.farama.org/environments/toy_text/taxi/
- Repositorio `huggingface_rl` (librería de carga): https://github.com/huggingface/huggingface_rl (referencia habitual; no se ha confirmado en la búsqueda)
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
