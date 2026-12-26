# rzhang04/Taxi-v4

## Resumen

Taxi-v4 es un agente de aprendizaje por refuerzo entrenado con Q-Learning sobre el entorno Taxi-v3 de Gymnasium (la tarea de recoger y dejar pasajeros en una cuadrícula de 5x5 con cuatro posibles destinos). Lo publica el usuario rzhang04 en Hugging Face como un artefacto de tipo "custom-implementation", es decir, una implementación propia del algoritmo tabular de Q-Learning, no una red neuronal profunda.

El modelo se distribuye como un fichero `q-learning.pkl` (pickle) que contiene la tabla Q y el identificador del entorno. No es un modelo de lenguaje: no procesa texto, imagenes ni audio, y su "inferencia" consiste en consultar a tabla Q para elegir accion dado un estado discreto del entorno. Su relevancia es acadèmica y didáctica: sirve como ejemplo reproducible de un agente RL tabular con una métrica declarada de recompensa media de 7,52 ± 2,73 en Taxi-v3.

El repositorio ocupa 0,0 GB según los metadatos, no tiene descargas ni likes, y no declara licencia ni idiomas. Se publicó y actualizó el 26 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Q-Learning tabular (custom implementation), no es un transformer ni una red neuronal |
| Parámetros totales | no disponible (tabla Q discreta; no se reporta el número de entradas) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; el "contexto" es el estado discreto de Taxi-v3, con 500 estados) |
| Tipos de cuantización | no disponible (no aplica; no hay pesos cuantizables) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `q-learning.pkl` (pickle de Python) |

## Arquitectura y entrenamiento

Se trata de un agente de Q-Learning tabular: mantiene una tabla Q que asocia pares (estado, acción) con valores esperados de retorno acumulado y actualiza esos valores mediante la regla de Q-Learning clásica durante la interacción con el entorno. La model card no detalla hiperparámetros (tasa de aprendizaje α, factor de descuento γ, política ε-greedy, número de episodios ni semillas), por lo que no se puede cuantificar el procedimiento de entrenamiento.

No hay datos de entrenamiento en el sentido de un corpus: el agente se entrena mediante simulación sobre Taxi-v3 de Gymnasium. No se ha aplicado RLHF, DPO ni ninguna técnica de optimización de preferencias. Tampoco se documentan innovaciones técnicas (decodificación especulativa, atención lineal, etc.), ya que no aplican a este tipo de agente.

## Capacidades

- Control discreto en el entorno Taxi-v3: selecciona entre seis acciones (norte, sur, este, oeste, recoger pasajero, dejar pasajero) a partir de los 500 estados discretos del entorno.
- Política aprendida mediante Q-Learning tabular; no hay generalización fuera del entorno de entrenamiento.
- No soporta tool calling ni function calling.
- No soporta agentes multi-paso con razonamiento simbólico más allá de la secuencia episódica del juego.
- No tiene capacidades multilingües ni de generación de texto, código, matemáticas, visión o audio.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Docencia de RL tabular: usar el fichero `q-learning.pkl` como referencia para comparar implementaciones propias de Q-Learning en Taxi-v3, cargándolo con `load_from_hub` y evaluando la recompensa media frente a la reportada.
- Pruebas de integración de `gym.make(model["env_id"])`: el propio snippet de la model card sirve para validar que el flujo de carga desde el Hub y la creación del entorno funcionan en un pipeline de evaluación.
- Reproducción de experimentos: como línea base (baseline) frente a agentes más modernos (DQN, PPO) en Taxi-v3, ya que el resultado declarado es 7,52 ± 2,73 de recompensa media.
- Análisis de sensibilidad a `is_slippery`: la model card advierte de que puede ser necesario ajustar atributos del entorno; el agente es útil para estudiar cómo cambia el rendimiento al modificar la dinamica del entorno.
- Benchmarking de carga de artefactos en el Hub: útil para probar utilidades de descarga y carga de ficheros pickle mediante `load_from_hub` en proyectos de infraestructura de modelos.
- Material de talleres y notebooks: agente compacto y de carga instantánea (repositorio de 0,0 GB) para sesiones introductorias de refuerzo sin necesidad de GPUs.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| reinforcement-learning | Taxi-v3 | mean_reward | 7,52 ± 2,73 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el agente es una tabla Q en un fichero pickle de tamaño despreciable (repositorio de 0,0 GB) y se ejecuta en CPU.
- GPU recomendadas: ninguna; no requiere aceleración por hardware.
- Cabe en cualquier equipo: el cuello de botella es la velocidad de ejecución del entorno Taxi-v3 en CPU.
- Opciones de despliegue: Python con `gym`/Gymnasium y `huggingface_hub` (`load_from_hub`); no hay soporte para vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; dependen de la implementación del entorno y del bucle de evaluación, no del agente.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Métrica reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rzhang04/Taxi-v4 | Q-Learning tabular | Taxi-v3 | mean_reward 7,52 ± 2,73 (no verificado) | no disponible | Hugging Face (0 descargas, 0 likes) |
| Agentes Q-Learning de RL-Zoo | Q-Learning (SB3) | Taxi-v3 | no disponible en esta ficha | MIT (según SB3) | GitHub (RL-Zoo) |
| Agentes DQN/PPO en Taxi-v3 | Red neuronal profunda | Taxi-v3 | no disponible en esta ficha | no disponible | diversas publicaciones y repos |

Los dos comparables citados no se han consultado en la información disponible; se listan como categorías de referencia sin valores numéricos verificados.

## Limitaciones y advertencias

- Sesgos: no aplica en el sentido habitual; el comportamiento depende de la política tabular aprendida y del entorno.
- Alucinación: no aplica, pero sí existe el riesgo de una política mal generalizada fuera de las condiciones de entrenamiento; la model card recomienda revisar atributos del entorno como `is_slippery`.
- Contexto: el agente solo funciona sobre estados discretos de Taxi-v3; no generaliza a otros entornos sin reentrenar.
- Idioma: no disponible, no es un modelo de lenguaje.
- Licencia: no se declara licencia en los metadatos, por lo que el uso comercial no está autorizado de forma explícita; conviene contactar con el autor antes de usarlo fuera de un contexto didáctico.
- Métrica no verificada: el valor 7,52 ± 2,73 está marcado como `verified: false`; no debe citarse como resultado confirmado.
- Carga deserializada: el fichero `q-learning.pkl` se carga con pickle, con el riesgo de seguridad asociado; asegúrate de confiar en el origen del archivo.
- Higiene del repositorio: sin descripciones de hiperparámetros ni procedimiento reproducible, la resultabilidad del entrenamiento no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/rzhang04/Taxi-v4
- Gym/Gymnasium (entorno Taxi-v3): https://gymnasium.farama.org/environments/toy_text/taxi/
