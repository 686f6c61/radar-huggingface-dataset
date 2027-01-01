# sparrow-decider/microduck-moves

## Resumen

MicroDuck moves es una coleccion de seis recetas de edicion de pesos que transforman la politica de locomocion `cagataydev/microduck-walk` v7, entrenada con PPO, en comportamientos motores nuevos: limbo, escalon alto, marcha ancha, rodilla recableada, cadera con sensor defectuoso y marcha con cabeceo. El autor, `sparrow-decider`, aplica ediciones directas sobre los pesos sin reentrenamiento ni actualizaciones de gradiente, siguiendo el enfoque del articulo de Cho, Kim, Lee y Han sobre edicion de politicas de robot en el espacio de pesos (arXiv:2612.14417). El modelo se publica en formato ONNX y se integra en el entorno de simulacion Quack.

La relevancia es doble: por un lado demuestra que es posible obtener comportamientos especificos de control sin coste de entrenamiento, y por otro documenta de forma transparente los limites de esa tecnica, con tasas de exito simuladas entre el 94 % y el 100 % frente a una politica base que falla la mayoria de los escenarios. La politica resultante mantiene 65 observaciones, 15 acciones y un estado recurrente, igual que la base.

No es un modelo de lenguaje: es una politica de control robotico para el robot cuadrupedo MicroDuck de Pollen Robotics. Todo el material ha sido evaluado unicamente en simulacion y nunca sobre un robot fisico, advertencia que el propio autor subraya.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de control para robot cuadrupedo con representacion recurrente (salida de 15 acciones, 65 observaciones de entrada); tipo de red no especificado |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (sin estado recurrente cuantificado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de control robotico) |
| Licencia | no disponible (la politica base no declara licencia; el autor recomienda contactar a su creador antes de reutilizar los pesos) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La base es `cagataydev/microduck-walk` v7, una politica de locomocion entrenada mediante PPO para el MicroDuck. Sobre esa base, `microduck-moves` no entrena: aplica ediciones deterministas en el espacio de pesos definidas en ficheros JSON (`low-bar.json`, `sill.json`, `shove.json`, `motor.json`, `sensor.json`, `groove.json`), reproducibles con el script `build.py`, que descarga la politica original y produce un ONNX identico byte a byte. El modelo mantiene la interfaz de la base: 65 observaciones de entrada, 15 acciones de salida y un estado recurrente.

La metodologia sigue el trabajo de Cho, Kim, Lee y Han, *Large Language Models Can Edit Robot Policies in Weight Space* (arXiv:2612.14417, 2026). La edicion no requiere gradientes y permite derivar variantes especializadas (tolerancia a empujones laterales, escalones, posturas bajas) a partir de una sola politica entrenada. Cuatro de las recetas (limbo, escalon alto, marcha ancha y groove) se ensayaron tambien en el panel de Quack y se mantuvieron en pie durante un ensayo de 8 segundos en el mismo motor fisico simulado.

## Capacidades

- Locomocion bípeda simulada para el cuadrupedo MicroDuck en seis variantes distintas.
- Limbo: caminar bajo una barra situada a 19 cm (100 de 100 pruebas superadas frente a 0 de la base).
- Escalon alto: superar un umbral de 20 mm (94 de 100 frente a 28 de la base).
- Marcha ancha: mantener la estabilidad ante un empujon lateral de 0.6 N s (97 de 100 frente a 48 de la base).
- Rodilla recableada: compensar un motor de rodilla izquierda invertido (100 de 100 frente a 0 de la base).
- Cadera con sensor defectuoso: tolerar un error de 0.5 rad en el sensor de roll de la cadera izquierda (100 de 100 frente a 33 de la base).
- Groove: caminar cabeceando 25 grados (100 de 100; la base no fue evaluada en este escenario).
- Velocidades comandadas especificas por receta: 0.1 m/s para marcha ancha y 0.2 m/s para groove, escalon alto y limbo.
- Integracion con el entorno Quack (Teach > Find moves > Hub search) y con la demo web Move Lab.
- No dispone de soporte de tool calling, agentes, vision, audio ni capacidades multilingues.

## Casos de uso

- Investigacion en edicion de politicas en el espacio de pesos: usar las seis recetas como referencia reproducible para comparar tecnicas de edicion de pesos frente a reentrenamiento con PPO en una tarea de control concreta.
- Simulacion de escenarios de rehabilitacion o tolerancia a fallos: la receta `sensor.json` permite evaluar el comportamiento del controlador cuando un sensor de cadera entrega lecturas desviadas 0.5 rad sin reentrenar la politica.
- Prototipado de desplazamientos especiales en robotica educativa: el entorno Quack y la demo Move Lab permiten ensenar y ensayar las marchas en navegador antes de transferirlas a un MicroDuck fisico.
- Validacion previa al despliegue fisico: ejecutar las recetas sobre el simulador de Quack para comprobar estabilidad en un ensayo de 8 segundos antes de exponer el robot a superficies reales.
- Estudio de robustez ante perturbaciones: la receta `shove.json` sirve para medir la tolerancia a empujones laterales de 0.6 N s en tareas de locomocion cuadrupeda, comparando con la politica base a cuatro velocidades.
- Desarrollo de variantes para terrenos concretos: `sill.json` cubre umbrales de 20 mm y `low-bar.json` altitudes de 19 cm, utiles para planificar rutas en entornos con obstaculos bajos o pasos elevados.
- Benchmarking de metodos de edicion: el autor publica tasas de exito por receta, lo que permite usar el conjunto como banco de pruebas frente a otros enfoques de edicion o destilacion.

## Benchmarks y rendimiento

El autor publica tasas de exito en simulacion (sobre 100 ensayos) frente a la politica base evaluada a su mejor velocidad entre cuatro opciones:

| Receta | Escenario | Superados (de 100) | Politica base (mejor de 4 velocidades) |
|---|---|---|---|
| `low-bar.json` Limbo walk | barra a 19 cm | 100 | 0 |
| `sill.json` High step | umbral de 20 mm | 94 | 28 |
| `shove.json` Wide walk | empujon lateral de 0.6 N s | 97 | 48 |
| `motor.json` Rewired knee | motor de rodilla izquierda invertido | 100 | 0 |
| `sensor.json` Trusted hip | sensor de roll de cadera izquierda desviado 0.5 rad | 100 | 33 |
| `groove.json` Groove walk | cabeceo de 25 grados caminando | 100 | no evaluada |

No se han publicado resultados de benchmarks adicionales (por ejemplo, recompensas medias, latencias o metricas de consumo energetico) en la informacion disponible. Todas las cifras proceden de simulacion; ninguna se ha obtenido sobre un robot fisico.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0.0 GB y el modelo se distribuye como ONNX con 65 observaciones y 15 acciones, por lo que la inferencia es viable en CPU.
- GPU recomendadas: no disponibles. Por el tamano del artefacto no se requiere GPU dedicada; cualquier CPU moderna es suficiente.
- Compatibilidad con GPU de consumo: no aplica de forma especifica; el modelo cabe en cualquier equipo capaz de ejecutar ONNX Runtime.
- Opciones de despliegue: ONNX Runtime, el entorno Quack y la demo web Move Lab (ejecutada en navegador). No consta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Escenario | Exito simulado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sparrow-decider/microduck-moves` | Edicion de pesos sobre microduck-walk v7 | Seis escenarios (limbo 19 cm, umbral 20 mm, empujon 0.6 N s, rodilla invertida, sensor desviado, cabeceo 25 grados) | 94-100 de 100 en sus recetas | no disponible | Hugging Face (ONNX) |
| `cagataydev/microduck-walk` v7 | Politica PPO base | Mismos escenarios a su mejor velocidad de cuatro | 0-48 de 100 | no disponible | Hugging Face |
| `cagataydev/microduck-073-limbo-duck` | Politica entrenada con RL | Cinta a 25.5 cm | no disponible | no disponible | Hugging Face |

El modelo limbo de `cagataydev` no entro en la comparativa del autor porque usa su propio controlador. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Evaluacion exclusivamente en simulacion: las tasas de exito (100, 94, 97, 100, 100 y 100 de 100) no garantizan comportamiento correcto sobre el MicroDuck fisico. El autor no posee una unidad real y pide a los propietarios que reporten resultados.
- `motor.json` y `sensor.json` solo deben usarse en un robot que presente exactamente esa averia; aplicadas a un robot sano introducirian el fallo que pretenden compensar.
- La marcha limbo roza el suelo con la cabeza y carga profundamente las rodillas, por lo que el autor recomienda dejarla para el ultimo ensayo.
- Protocolo recomendado antes de uso fisico: ejecutar la politica base primero, sostener el robot en el aire en el primer ensayo y comenzar por la marcha ancha sobre suelo blando con ayuda manual cerca.
- Licencia no disponible: la politica base no declara licencia y el autor pide contactar a `cagataycali` antes de reutilizar los pesos. Los clips con modelo 3D de Pollen Robotics son CC BY-NC-SA 4.0, lo que impide uso comercial de ese material.
- El proyecto es independiente y no cuenta con el aval de los autores de la politica base ni de Pollen Robotics.
- No es un modelo de lenguaje: no dispone de capacidades de generacion de texto, codigo ni de soporte de herramientas. El riesgo de alucinacion no aplica en el sentido habitual, pero si existe riesgo de sobreinterpretar resultados simulados como conclusiones de rendimiento real.
- El artefacto reporta 0 descargas y 1 me gusta en el momento de la consulta; no hay evidencia publica de validacion independiente.

## Enlaces

- https://huggingface.co/sparrow-decider/microduck-moves
- https://huggingface.co/cagataydev/microduck-walk
- https://huggingface.co/cagataydev/microduck-073-limbo-duck
- https://arxiv.org/abs/2612.14417
- https://github.com/cagataycali/quack-the-microduck
- https://github.com/pollen-robotics/microduck
- https://github.com/Vivek0712/microduck-move-lab/issues/new
- https://vivek0712.github.io/microduck-move-lab/
