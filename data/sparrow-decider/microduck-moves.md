# sparrow-decider/microduck-moves

## Resumen

MicroDuck moves es un conjunto de seis recetas de edición de pesos (model editing) que transforman la política de locomoción `cagataydev/microduck-walk` v7, un controlador para el robot bípedo MicroDuck de Pollen Robotics, en seis comportamientos nuevos sin ningún entrenamiento adicional. Lo desarrolla el usuario sparrow-decider y se publica como repositorio de recetas JSON más un script `build.py` que descarga la política original y aplica las modificaciones, en lugar de distribuir los pesos finales.

El interés del proyecto es metodológico: reproduce en un caso robótico la idea del artículo arXiv:2612.14417, según el cual los modelos de lenguaje pueden editar políticas de robot en el espacio de pesos. Cada receta resuelve una situación concreta (pasar bajo una barra a 19 cm, subir un escalón de 20 mm, resistir un empujón lateral de 0,6 N·s, compensar un motor de rodilla invertido, tolerar un sensor de cadera descalibrado 0,5 rad o caminar asintiendo 25 grados) y reporta tasas de éxito en simulación frente a la marcha original.

La relevancia es limitada pero clara: demuestra que se pueden obtener comportamientos especializados sin reentrenar y con coste computacional prácticamente nulo, aunque todas las pruebas son exclusivamente en simulación y nunca se han validado en un MicroDuck físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control robótico exportada a ONNX (arquitectura interna no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de robótica, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (la página del modelo base tampoco declara licencia) |
| Formato de pesos | ONNX (65 entradas, 15 salidas, con memoria de entrada y salida) |

## Arquitectura y entrenamiento

Las recetas no implican entrenamiento alguno: parten de la política `cagataydev/microduck-walk` v7 y aplican ediciones directas sobre los pesos en espacio de parámetros. El resultado mantiene la interfaz de la política original: 65 entradas, 15 salidas y estado de memoria de entrada y salida, empaquetado como grafo ONNX. La arquitectura interna de la política base (número de capas, dimensión de las representaciones, tipo de red) no se detalla en la información disponible.

El procedimiento es reproducible con `pip install numpy` y `python build.py recipes/<receta>.json policy.onnx`, que descarga la política original desde la página de su autor y aplica las ediciones. Cada receta define además la velocidad de avance esperada mediante el campo `command`: 0,2 m/s en todas salvo en Wide walk, probada a 0,1 m/s. Cuatro de las recetas (Limbo walk, High step, Wide walk y Groove walk) se enseñaron también al simulador del panel de Quack, donde cada una se mantuvo en pie durante un ensayo de 8 segundos con la misma física de simulación.

## Capacidades

- Generación de seis políticas de locomoción especializadas mediante edición de pesos, sin reentrenamiento.
- Limbo walk: marcha agachada para pasar bajo una barra situada a 19 cm.
- High step: subida de un escalón de 20 mm.
- Wide walk: marcha con mayor estabilidad lateral frente a empujones de 0,6 N·s.
- Rewired knee: compensación de un motor de rodilla izquierda invertido.
- Trusted hip: tolerancia a un sensor de roll de cadera desviado 0,5 rad.
- Groove walk: marcha con cabeceo (nod) de 25 grados.
- Interfaz de 65 entradas y 15 salidas con estado recurrente de memoria, compatible con el formato ONNX.
- Ejecución en navegador a través de la demo web del autor.

## Casos de uso

- Control de locomoción en simulación para el robot MicroDuck: se genera la política ONNX con `build.py` y se carga en el simulador para evaluar la marcha especializada antes de plantear despliegues físicos.
- Investigación en edición de modelos: las seis recetas sirven como banco de pruebas reproducible para estudiar cómo la edición de pesos en redes neuronales modifica comportamientos motores, en línea con el artículo arXiv:2612.14417.
- Prototipado rápido de comportamientos en robótica: permite obtener variantes de marcha (agacharse, subir escalones, resistir empujones) sin ciclos de entrenamiento por refuerzo, reduciendo el coste de experimentación.
- Robótica tolerante a fallos: las recetas Rewired knee y Trusted hip modelan la compensación de averías concretas (motor invertido o sensor descalibrado), útiles como ejemplo de políticas adaptadas a hardware defectuoso.
- Demostraciones interactivas en navegador: la demo en microduck.sparrowdecider.com permite probar las seis marchas sin instalar nada, útil para divulgación técnica.
- Integración en el panel Quack: cuatro de las recetas se enseñaron al simulador de Quack, de modo que pueden servir como escenarios de validación dentro de ese entorno.
- Benchmarking de edición de pesos: las tasas de éxito reportadas (100/100 en cuatro recetas, 94/100 en High step, 97/100 en Wide walk) frente a la marcha original (0 a 48/100 según el caso) permiten comparar métodos de edición de políticas.

## Benchmarks y rendimiento

Resultados reportados en la model card (simulación, sobre 100 ensayos):

| Receta | Situación | Aprobados / 100 | Marcha original (mejor de cuatro velocidades) |
|---|---|---|---|
| Limbo walk | Barra a 19 cm | 100 | 0 |
| High step | Escalón de 20 mm | 94 | 28 |
| Wide walk | Empujón lateral de 0,6 N·s | 97 | 48 |
| Rewired knee | Motor de rodilla izquierda invertido | 100 | 0 |
| Trusted hip | Sensor de roll de cadera desviado 0,5 rad | 100 | 33 |
| Groove walk | Cabeceo de 25 grados al caminar | 100 | no solicitado |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; el tamaño de la política ONNX no se especifica.
- GPU recomendadas: no disponibles; el grafo ONNX es ejecutable en CPU por su tamaño reducido, aunque no hay mediciones publicadas.
- Compatibilidad con GPU de consumo: no confirmada; al ser un modelo pequeño de robótica, es esperable que quepa en cualquier GPU de consumo, pero no hay datos oficiales.
- Opciones de despliegue: ONNX Runtime (formato nativo), ejecución en navegador mediante la demo web del autor y simulación dentro del panel de Quack.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Tipo | Comportamientos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sparrow-decider/microduck-moves | microduck-walk v7 | Recetas de edición de pesos (ONNX) | 6 marchas especializadas | no disponible | Página de HF con recetas y demo web |
| cagataydev/microduck-walk | — | Política de marcha para MicroDuck (ONNX) | 1 marcha base, a 4 velocidades | no declarada | Página de HF del autor |
| microduck (Pollen Robotics) | — | Robot bípedo de código abierto | — | no disponible en la información | Repositorio GitHub de Pollen Robotics |

No se dispone de datos de parámetros, contexto ni rendimiento numérico de los modelos comparables para construir una comparativa cuantitativa.

## Limitaciones y advertencias

- Todas las pruebas se hicieron en simulación; nunca se ha validado ninguna receta en un MicroDuck real.
- No se distribuyen los pesos finales, sino las recetas: el repositorio no declara licencia porque la página de la política base tampoco la declara, y se debe revisar ese estado antes de cualquier uso comercial.
- Rewired knee y Trusted hip solo están pensadas para un robot con esa avería exacta; aplicadas a un MicroDuck sano provocarían el fallo que pretenden compensar.
- La receta Limbo walk hace que la cabeza roce el suelo.
- Los cuatro comportamientos probados en Quack solo se validaron en un ensayo de 8 segundos por receta y bajo la misma física de simulación, lo que no aporta evidencia sobre el comportamiento físico.
- El proyecto es independiente y no cuenta con el aval de los autores de las ideas, del modelo base ni del fabricante del robot.
- No se dispone de información sobre sesgos, alucinación, restricciones idiomáticas ni latencia, por tratarse de un modelo de control robótico y no de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sparrow-decider/microduck-moves
- Modelo base: https://huggingface.co/cagataydev/microduck-walk
- Demo en navegador: https://microduck.sparrowdecider.com
- Artículo de referencia: https://arxiv.org/abs/2612.14417
- Panel Quack: https://github.com/cagataycali/quack-the-microduck
- Robot MicroDuck (Pollen Robotics): https://github.com/pollen-robotics/microduck
