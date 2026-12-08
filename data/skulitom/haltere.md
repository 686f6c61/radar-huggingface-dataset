# Skulitom/haltere

## Resumen

Haltere es un controlador neuronal recurrente para drones FPV desarrollado por Skulitom, construido a partir de un subgrafo del conectoma del sistema nervioso central del macho de la mosca de la fruta (Drosophila melanogaster). El modelo emplea una red recurrente de 30.000 neuronas cuya estructura sinaptica y signos de conexion siguen el conectoma biologico, mientras que las ganancias de conexion, la dinamica neuronal, los codificadores sensoriales y la lectura motora se aprenden mediante imitacion y retropropagacion a traves de un simulador diferenciable.

El modelo resuelve el problema de control de vuelo de un cuadricoptero en el simulador Liftoff, recibiendo entradas sensoriales derivadas de la telemetria y produciendo comandos motores. Es relevante como experimento de neurociencia computacional aplicada: permite evaluar si una arquitectura restringida por datos biologicos reales puede aprender tareas de control complejas, en este caso vueltas de competicion FPV con puertas y obstaculos. El repositorio incluye checkpoints del controlador, detectores de puertas y el grafo de vuelo derivado.

El proyecto esta en fase experimental y no se ha desplegado en un dron real. Los resultados publicados corresponden a vuelos en simulacion sobre circuitos de desarrollo vistos durante el entrenamiento, con finalizaciones parciales y numerosos choques documentados. La etiqueta de pipeline `reinforcement-learning` es una categoria amplia; el entrenamiento real combina imitacion y diferenciacion del simulador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente (RNN) con estructura de conectoma (connectome-constrained RNN) |
| Parametros totales | 30.000 neuronas recurrentes (numero de parametros sinapticos no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (controlador de vuelo, no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch (`.pt`) |
| Tamano del repositorio | 0,7 GB |
| Libreria | PyTorch |
| Tarea | Control de cuadricoptero en simulador Liftoff |

## Arquitectura y entrenamiento

La arquitectura es una red recurrente de 30.000 neuronas derivada de un subgrafo del conectoma del CNS del macho de Drosophila. La topologia sinaptica y los signos de las conexiones (excitatorias/inhibitorias) se fijan a partir del conectoma; lo que se aprende son las ganancias de cada conexion, la dinamica de las neuronas, los codificadores que transforman telemetria en corrientes sensoriales y una lectura motora de pocas filas que produce los comandos de control. En las versiones mas recientes (fast-brain06 en adelante) solo cambian las tres filas de lectura motora y sus sesgos respecto al cerebro recurrente, que permanece congelado.

El entrenamiento combina imitacion de un piloto heuristico (PD y pilotos con reglas de carrera) con retropropagacion a traves de un simulador diferenciable. Existe tambien una variante con adaptador visual aprendido (scene09) y un detector de puertas separado para vuelos guiados por camara. No se especifican en la informacion disponible el numero de tokens ni la composicion del dataset, al no tratarse de un modelo de lenguaje. Tampoco se documenta el uso de RLHF o DPO, que no aplican a este dominio.

## Capacidades

- Control de vuelo de un cuadricoptero en el simulador Liftoff a partir de entradas de telemetria.
- Navegacion por circuitos FPV con puertas, pilares y obstaculos, incluyendo frenada ante pilas de obstaculos en las versiones fast-brain09b y 10b.
- Seguimiento de objetivos proporcionados por un piloto heuristico externo y, en la variante scene09, por un adaptador visual aprendido con detector de puertas.
- Vuelo suave en descensos sin contacto con el suelo (fast-brain11) y paso por horquillas cerradas como Minus Two.
- Distintas velocidades de crucero segun el piloto de referencia (hasta 6 m/s en fast-brain06).
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingues ni modos de razonamiento tipo thinking: es un controlador motor, no un modelo generativo de texto.
- No incluye vision, audio ni procesamiento de lenguaje.

## Casos de uso

- Investigacion en neurociencia computacional: usar el modelo para estudiar como una topologia derivada de un conectoma real condiciona el aprendizaje de una tarea motora, comparando el rendimiento con controladores PD clasicos.
- Benchmark de control biologico en simulacion: ejecutar los checkpoints sobre circuitos de Liftoff para medir tiempos de vuelta, suavidad y tasa de choques como metrica de plausibilidad del conectoma.
- Estudio de destilacion de politicas: analizar como la destilacion de un piloto heuristico en una lectura motora de tres filas afecta a la estabilidad del vuelo, usando los pares fast-brain06 a fast-brain11.
- Desarrollo de pipelines de simulacion diferenciable: reutilizar el codigo del repositorio para entrenar controladores neuronales con retropropagacion a traves de un simulador fisico.
- Docencia en sistemas neuromorficos: emplear el modelo como ejemplo reproducible de red recurrente con restricciones estructurales biologicas y entrenamiento por imitacion.
- Base para experimentos de transferencia a hardware: partir del controlador entrenado en simulacion para investigar tecnicas de adaptacion a dron real, aunque el autor no ha demostrado despliegue fisico.

## Benchmarks y rendimiento

Los unicos resultados publicados son tiempos de vuelta en circuitos de desarrollo del simulador Liftoff. No hay benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo no realiza tareas de lenguaje.

| Version | Circuito | Resultado | Notas |
|---|---|---|---|
| fast-brain11 | Straw Bale | Vuelta 1 en 1:42.988 | Primer cerebro con frenada que completa una vuelta; contactos y choques documentados, sin finalizar carrera |
| fast-brain08 | Straw Bale | 5:17.898 y 5:17.805 | Mejor resultado de carrera hasta la fecha; sin oscilacion de guinada en descenso; Minus Two y Pine Valley no finalizados |
| fast-brain07 | Straw Bale | 5:45.792 y 5:46.846 | Mas suave tras checkpoints; Minus Two y Pine Valley no finalizados |
| fast-brain06 | Straw Bale | 5:50.489 y 5:50.204 | A 6 m/s; PD de referencia 5:02.933; Minus Two y Pine Valley no finalizados |
| motor10 candidate05 | Straw Bale | 3:01.576 (1 de 4 intentos) | Incluye impactos con bandera y pilar en otros intentos |

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio ocupa 0,7 GB y una red de 30.000 neuronas es pequena, por lo que cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y al menos unos pocos GB de VRAM; una RTX 3060 o superior es mas que suficiente. Para entrenamiento con simulador diferenciable se recomienda RTX 4090, A100 o H100 por el coste de la diferenciacion.
- Cabe en GPU de consumo: si, practicamente en cualquier modelo moderno.
- Opciones de despliegue: PyTorch nativo; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La inferencia de la red recurrente es ligera, pero el bucle de control depende del simulador Liftoff y del piloto externo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haltere (Skulitom) | RNN con conectoma de Drosophila para control de dron | 30.000 neuronas | no aplica | MIT | Hugging Face y GitHub |
| Controladores PD heuristicos | Reglas de control clasicas | no aplica | no aplica | no disponible | Incluidos como referencia en el proyecto |
| Otras redes con conectoma (p. ej. variantes de connectome-constrained RNN) | RNN restringida por conectoma | no disponible | no aplica | no disponible | no disponible |

No se dispone de datos publicados de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Todos los resultados son en simulacion; no hay despliegue demostrado en dron real ni generalizacion a mapas arbitrarios.
- Los vuelos se han evaluado unicamente en circuitos de desarrollo vistos durante el entrenamiento; no se reclama ningun resultado en circuitos no vistos ni en vuelo libre.
- La mayoria de versiones experimentales no completan los circuitos Minus Two ni Pine Valley y terminan en choque; fast-brain11 acumula impactos con arco, barra superior y horquilla.
- El modelo depende de un piloto heuristico externo y, para vision, de un detector de puertas separado; no es autonomo de extremo a extremo.
- La etiqueta de reinforcement-learning es una categoria amplia; el entrenamiento real es por imitacion con simulador diferenciable, no RL puro.
- Riesgo de sobreajuste a los circuitos de desarrollo y a la dinamica del simulador Liftoff.
- No procesa lenguaje, por lo que no aplican sesgos linguisticos ni alucinaciones textuales; los fallos se manifiestan como errores de control y choques.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte y el estado es prototipo de investigacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Skulitom/haltere
- Codigo en GitHub: https://github.com/skulitom/haltere
- Notas de la version fast-brain11: https://github.com/skulitom/haltere/blob/main/docs/fast_brain_11_release.md
- Notas de la version fast-brain10: https://github.com/skulitom/haltere/blob/main/docs/fast_brain_10_release.md
- Notas de la version fast-brain08: https://github.com/skulitom/haltere/blob/main/docs/fast_brain_08_release.md
- Notas de la version fast-brain07: https://github.com/skulitom/haltere/blob/main/docs/fast_brain_07_release.md
- Notas de la version fast-brain06: https://github.com/skulitom/haltere/blob/main/docs/fast_brain_06_release.md
- Procedencia y limites de motor10: https://github.com/skulitom/haltere/blob/main/docs/motor_brain_10_release.md
- Tarjetas de evaluacion de vuelo: https://github.com/skulitom/haltere/blob/main/docs/flight_cards/README.md
