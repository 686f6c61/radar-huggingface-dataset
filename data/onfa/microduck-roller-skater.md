# Onfa/microduck-roller-skater

## Resumen

Onfa/microduck-roller-skater es una política de control (controller) entrenada mediante aprendizaje por refuerzo para que un robot simulado del proyecto Microduck recorra en patines la prueba de 2 metros ("Roller Sprint") de la Microduck Arena. No es un modelo de lenguaje ni un modelo generativo: es una red neuronal pequeña que mapea observaciones del simulador a acciones de control conjunto a conjunto, empaquetada en formato ONNX y publicada con la librería `microduck`.

El modelo es un fine-tune de `jrubiosainz/microduck-game-roller`, que a su vez deriva de `HannesVonEssen/microduck-running`; toda la cadena de ascendencia está bajo licencia Apache-2.0. La relevancia es acotada pero clara para quien trabaja en robótica simulada y RL aplicado: demuestra un ciclo de entrenamiento muy ligero (unos 30 minutos en CPU de un Mac) capaz de mejorar una política base en una tarea física concreta, y sirve como referencia reproducible dentro del ecosistema Microduck Arena.

El autor advierte explícitamente de que el modelo solo se ha probado en simulación y nunca en un robot real, y que se entrenó sin la randomización de dominio que normalmente se exige para transferencia sim-a-real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico (detalles de capas no disponibles); formato ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de secuencia) |
| Tipos de cuantizacion | no disponible (pesos exportados en ONNX) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es una única red neuronal ("one network") que actúa como política de control para la prueba Roller Sprint de 2 m. El entrenamiento se realizó con PPO (Proximal Policy Optimization) en una copia batcheada del simulador de la Microduck Arena, durante aproximadamente 30 minutos sobre la CPU de un Mac. El proceso combinó PPO, una búsqueda aleatoria sobre 17 parámetros de postura (offsets de articulaciones, longitudes de zancada, inclinación del "felt") cuyos valores se plegaron de vuelta en los pesos, y una segunda fase de PPO.

La función de recompensa penaliza cada paso antes de cruzar la línea, premia cada metro recorrido y aplica una penalización fuerte por caída; el medio segundo previo al inicio del cronómetro no computa. El autor indica que la política se entrenó sobre inicios aleatorios y nunca sobre los cinco inicios oficiales de la prueba, lo que busca demostrar generalización dentro del simulador.

## Capacidades

- Control robótico simulado: genera acciones de control para desplazar al robot Microduck en patines a lo largo de una pista de 2 m.
- Generalización a condiciones de inicio: entrenada con inicios aleatorios; en 200 inicios nuevos logró 199 finalizaciones.
- Ejecución en inferencia ligera: exportada a ONNX, apta para ejecutarse en CPU sin aceleración dedicada.
- Integración con el ecosistema Microduck: pensada para el scorer de la Microduck Arena (versión 0.7.0) y la librería `microduck`.
- No dispone de generación de texto, razonamiento, código, visión, tool calling, capacidades multilingües ni modo de razonamiento.

## Casos de uso

- Evaluación de políticas en Microduck Arena: usar el modelo como política de referencia en la prueba Roller Sprint de 2 m y comparar tiempos y tasa de finalización frente a otras políticas con el scorer v0.7.0.
- Línea base para experimentos de RL: servir de punto de partida para quienes quieran aplicar PPO, búsqueda aleatoria de hiperparámetros de postura u otras técnicas sobre el simulador de la arena.
- Estudio de currículos y recompensas: la función de recompensa descrita (coste por paso, premio por metro, penalización por caída) es un ejemplo concreto para analizar cómo afecta el diseño de recompensas al tiempo de llegada.
- Reproducción de entrenamiento ligero: el ciclo completo (PPO + búsqueda de 17 parámetros + PPO) se ejecutó en unos 30 minutos en CPU, lo que permite reproducirlo en equipos sin GPU para docencia o prototipado.
- Análisis de generalización a inicios: los resultados sobre 200 inicios nuevos permiten estudiar la robustez de una política entrenada sin los inicios oficiales.
- Evaluación de transferencia sim-a-real (con cautela): el modelo puede usarse como punto de partida para experimentos de randomización de dominio antes de intentar llevarlo a hardware físico.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Arena scorer v0.7.0, ejecución local | 1,195 s, 5/5 finalizaciones |
| 200 inicios nuevos | 199 finalizaciones, 1,216 s de media |
| Política de partida, mismo scorer | 1,300 s, 5/5 finalizaciones |

Los datos proceden de la model card y corresponden íntegramente a simulación. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo se exporta a ONNX y el entrenamiento se completó en CPU, por lo que la inferencia es viable sin GPU.
- GPU recomendadas: no aplica; no se especifican requisitos de GPU.
- GPU de consumo: no se requiere GPU; el propio entrenamiento se realizó en la CPU de un Mac.
- Opciones de despliegue: inferencia ONNX (ONNX Runtime u otro runtime compatible) y la librería `microduck`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el único dato temporal es el tiempo de llegada en simulación (1,195 s en la prueba oficial y 1,216 s de media en 200 inicios).

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Relación | Rendimiento conocido |
|---|---|---|---|---|
| Onfa/microduck-roller-skater | Política RL para Roller Sprint | Apache-2.0 | Fine-tune de microduck-game-roller | 1,195 s (5/5) en scorer v0.7.0 |
| jrubiosainz/microduck-game-roller | Política RL (modelo base) | Apache-2.0 | Base del anterior | No disponible en la información proporcionada |
| HannesVonEssen/microduck-running | Política RL (origen de la cadena) | Apache-2.0 | Base de microduck-game-roller | No disponible en la información proporcionada |

No se dispone de datos de parámetros, contexto ni benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: el autor advierte de que nunca se ha probado en un robot real.
- Sin randomización de dominio: se entrenó en el simulador de la arena sin la randomización necesaria para transferencia a hardware físico.
- Entrenado sin los inicios oficiales: la política se entrenó con inicios aleatorios; su comportamiento en los cinco inicios oficiales no se documenta de forma separada.
- Dependencia del scorer y del simulador: los resultados están ligados al scorer v0.7.0 y a la versión concreta del simulador de la arena.
- Tasa de fallo no nula: en 200 inicios nuevos hubo 1 finalización fallida (199/200).
- Sin datos de sesgos, alucinación o multilingüismo: no aplican a una política de control, pero tampoco se documentan análisis de robustez ante perturbaciones.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribución y aviso; el autor remite a un archivo `NOTICE` para la cadena de modelos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Onfa/microduck-roller-skater
- Modelo base: https://huggingface.co/jrubiosainz/microduck-game-roller
- Origen de la cadena: https://huggingface.co/HannesVonEssen/microduck-running
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
