# sentinalprime/q-Taxi-v1-noRain

## Resumen

q-Taxi-v1-noRain es un agente de aprendizaje por refuerzo entrenado con Q-Learning tabular para resolver el entorno Taxi-v4 de Gymnasium. Lo publica el usuario sentinalprime en Hugging Face y no es un modelo de lenguaje: no contiene una red neuronal transformer ni pesos en el sentido habitual, sino una tabla Q serializada en formato pickle que asigna valores de accion a pares estado-accion del entorno Taxi.

El entorno Taxi-v4 es un problema clasico de planificacion con 500 estados discretos (25 posiciones del taxi, 5 ubicaciones de pasajero y 4 destinos), donde el agente debe recoger y dejar pasajeros optimizando la recompensa acumulada. La variante "noRain" sugiere que el entrenamiento se realizo con la dinamica estandar del entorno, sin modificaciones estocasticas adicionales asociadas a la lluvia.

Su relevancia es fundamentalmente didactica y de referencia: sirve como ejemplo reproducible de un pipeline de Q-Learning completo publicado en el Hub, con una recompensa media declarada de 7.56 +/- 2.71. No es adecuado para tareas de generacion de texto, codigo ni vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-Learning tabular (tabla Q estado-accion) |
| Parametros totales | no disponible (tabla discreta, no red neuronal) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | pickle (`q-learning.pkl`) |

## Arquitectura y entrenamiento

El agente implementa Q-Learning clasico, un algoritmo de aprendizaje por refuerzo off-policy y sin modelo. La politica se representa mediante una tabla Q que cubre el espacio de estados del entorno Taxi-v4 y las seis acciones posibles (moverse en cuatro direcciones, recoger pasajero y dejarlo). La actualizacion sigue la regla de Bellman con una tasa de aprendizaje y un factor de descuento que no se detallan en la model card.

No se especifica en la informacion disponible el numero de episodios de entrenamiento, la politica de exploracion (epsilon-greedy u otra), los hiperparametros concretos ni si se aplico decaimiento de epsilon. El sufijo "noRain" en el nombre indica una variante del entorno, pero la model card no documenta en que consiste exactamente esa modificacion respecto a Taxi-v4 estandar. El unico artefacto publicado es el fichero `q-learning.pkl`, y el repositorio ocupa 0.0 GB.

## Capacidades

- Resolucion del entorno Taxi-v4: recoger y entregar pasajeros en una cuadricula discreta de 5x5.
- Politica determinista derivada de la tabla Q entrenada.
- Carga mediante `load_from_hub` con el fichero `q-learning.pkl`.
- Compatible con Gymnasium al instanciar el entorno con `gym.make(model["env_id"])`.
- No soporta generacion de texto, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso fuera del bucle de decision del entorno.
- No tiene capacidades multilingues.

## Casos de uso

- Docencia de aprendizaje por refuerzo: usar el agente como ejemplo funcional de Q-Learning tabular para explicar la actualizacion de Bellman y la exploracion epsilon-greedy en un curso introductorio.
- Reproducibilidad de experimentos: cargar el pickle y comparar la recompensa media obtenida con la declarada (7.56 +/- 2.71) para validar pipelines propios.
- Baseline en entornos discretos: servir como referencia minima frente a metodos mas complejos (DQN, PPO) en Taxi-v4 antes de escalar a problemas mayores.
- Pruebas de integracion de Gymnasium: verificar que la carga desde el Hub y la instanciacion del entorno funcionan en un pipeline de CI.
- Demostracion de publicacion en Hugging Face: ejemplo de como estructurar una model card con `model-index` para un agente de RL.
- Experimentacion con variantes del entorno: comparar el comportamiento del agente "noRain" frente a variantes estocasticas de Taxi para estudiar robustez de la politica.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| reinforcement-learning | Taxi-v4 | mean_reward | 7.56 +/- 2.71 |

No se han publicado resultados de benchmarks adicionales ni comparaciones con otros agentes en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: practicamente nula; la tabla Q de Taxi-v4 ocupa unos pocos kilobytes y se carga en CPU.
- GPU recomendadas: no requiere GPU.
- Cabe en cualquier equipo consumer, incluidos portatiles sin GPU dedicada.
- Despliegue: carga directa con Python y Gymnasium mediante `load_from_hub`; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del bucle de simulacion del entorno, no del agente.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| q-Taxi-v1-noRain | Q-Learning tabular | Taxi-v4 | 7.56 +/- 2.71 | no disponible | Hugging Face |
| Agentes Q-Learning genericos en el Hub | Q-Learning tabular | Taxi-v4 | no disponible | variable | Hugging Face |
| DQN sobre Taxi-v4 | Red neuronal profunda | Taxi-v4 | no disponible | variable | Implementaciones abiertas |

No se dispone de datos comparativos verificados con alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- Especifico del entorno Taxi-v4: la tabla Q no es transferible a otros entornos ni tareas.
- No es un modelo de lenguaje: no genera texto ni procesa lenguaje natural.
- Recompensa media de 7.56 declarada como no verificada (`verified: false`); puede no reproducirse en todas las configuraciones.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- La model card no documenta hiperparametros, numero de episodios ni la naturaleza exacta de la variante "noRain".
- El fichero pickle puede presentar riesgos de seguridad al deserializar; conviene cargarlo solo desde fuentes de confianza.
- Sin informacion sobre sesgos, robustez ni comportamiento fuera de la distribucion de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/sentinalprime/q-Taxi-v1-noRain
- Entorno Taxi-v4 (Gymnasium): https://gymnasium.farama.org/environments/toy_text/taxi/
- Repositorio Gymnasium: https://github.com/Farama-Foundation/Gymnasium
