# Reedy-Creek-Robotics/Bizzare-v4.3-Base

## Resumen

Bizzare v4.3 Base es una política de conducción neuronal para robots de tracción omnidireccional (mecanum) de la competición FIRST Tech Challenge (FTC), desarrollada por Reedy-Creek-Robotics. Se trata de un perceptrón multicapa (MLP) muy pequeño, de 40.580 pesos, entrenado mediante aprendizaje por refuerzo (PPO) en simulación sobre miles de robots aleatorizados, con el objetivo de sustituir o complementar planificadores clásicos como Pedro Pathing con A*.

El modelo resuelve la navegación punto a punto en un campo de FTC: recibe como entrada el objetivo, el error de rumbo, la velocidad, el último comando, rayos de distancia, la posición en el campo y los dos siguientes puntos de ruta, y devuelve comandos de avance, desplazamiento lateral y giro, además de una señal de "llegada". Su relevancia radica en que, según el benchmark publicado por el autor, supera a la línea base clásica en tasa de éxito (99,88 % frente a 98,68 %) y tiempo hasta el objetivo (1,86 s frente a 2,12 s) sin ajuste fino, con un coste computacional mínimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de 3 capas ocultas de 128 neuronas con activación ELU y capa de salida lineal de 4 unidades |
| Parametros totales | 40.580 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada fija de 54 características) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors y PyTorch; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`base_v4_3.pt`) |

## Arquitectura y entrenamiento

La política es un MLP con tres capas ocultas de 128 unidades y activación ELU, con 54 entradas y 4 salidas. Las entradas cubren el objetivo, el error de rumbo, la velocidad, el último comando enviado, rayos de distancia, la posición en el campo y los dos siguientes puntos de ruta. Las salidas son avance, desplazamiento lateral y giro en el rango [-1, 1], más una señal "done" que indica llegada cuando supera 0,5.

El entrenamiento se realizó con PPO durante 14.000 iteraciones sobre 8.192 robots en paralelo. En cada episodio se muestrea un robot nuevo con dimensiones de 12-18 pulgadas de largo y 10-18 de ancho, velocidad punta de 50-100 in/s, latencia de comandos de 5-55 ms, hasta un 40 % de comandos repetidos por bucles lentos, error de odometría entre 0,25x y 4x el de los robots medidos, y masa, fricción, motores y batería variados alrededor de dos trenes motrices medidos. Esta aleatorización busca robustez ante diferencias entre robots reales.

## Capacidades

- Navegación punto a punto para robots mecanum en el campo de FTC.
- Seguimiento de ruta con dos puntos de ruta futuros como entrada.
- Control de avance, desplazamiento lateral y giro en [-1, 1].
- Detección de llegada al objetivo mediante la salida "done".
- Política entrenada para generalizar a robots con masas, fricciones, motores, baterías y latencias variadas.
- Ajuste fino disponible a partir de `base_v4_3.pt`, que incluye red de valor y configuración de entrenamiento.
- No dispone de capacidades de lenguaje, visión, audio ni tool calling.

## Casos de uso

- Navegación autónoma en partidos de FTC: el modelo gestiona el movimiento del robot hacia puntos de ruta y el objetivo final usando las 54 entradas de estado, lo que permite integrarlo en el ciclo de control del robot sin planificador clásico.
- Sustitución de path planning con A*: al obtener 99,88 % de éxito en el benchmark BioBuzz, puede usarse como capa de bajo nivel que sigue los puntos de ruta generados por un planificador superior.
- Ajuste fino por equipo: a partir de `base_v4_3.pt`, un equipo puede reentrenar la política con las medidas reales de su tren motriz para reducir el error de rumbo y mejorar la precisión.
- Control en tiempo real con recursos limitados: con 40.580 pesos, la inferencia es viable en la electrónica de a bordo del robot (por ejemplo, una Raspberry Pi o un controlador con PyTorch), sin GPU.
- Reducción de colisiones en entornos con obstáculos: los rayos de distancia permiten al modelo evitar golpes fuertes, con un 1,54 % de impactos por encima de 12 in/s frente al 3,23 % de la línea base.
- Evaluación comparativa de controladores: el benchmark BioBuzz sirve para validar políticas propias frente a la línea base Pedro + A* con métricas de éxito, tiempo, error de posición, error de rumbo e impactos.

## Benchmarks y rendimiento

Datos del 2026 BioBuzz Movement Benchmark (262.144 movimientos, sin ajuste fino y sin haber sido entrenado con esos movimientos):

| Metrica | Pedro + A* | v4.3 base |
|---|---:|---:|
| Tasa de exito | 98,68 % | 99,88 % |
| Tiempo hasta el objetivo | 2,12 s | 1,86 s |
| Error final de posicion | 0,28 in | 0,28 in |
| Error final de rumbo | 0,07° | 0,25° |
| Golpes fuertes (mas de 12 in/s) | 3,23 % | 1,54 % |
| Cruzar la linea central | 0,23 % | 0,06 % |

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para los pesos en precisión completa (40.580 parámetros), despreciable en cualquier GPU o CPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU en el controlador del robot.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, integradas) y en placas embebidas con PyTorch.
- Opciones de despliegue: PyTorch o safetensors con `safetensors.torch.load_file`; no se documentan formatos GGUF, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bizzare v4.3 Base | 40.580 | no aplica | 99,88 % exito, 1,86 s | MIT | Hugging Face |
| Pedro + A* (linea base clasica) | no disponible | no aplica | 98,68 % exito, 2,12 s | no disponible | no disponible |
| Otros modelos de path planning para FTC | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor recomienda ajuste fino para el robot concreto; la política base puede no adaptarse ópticamente a trenes motrices muy distintos.
- El error final de rumbo (0,25°) es peor que el de la línea base (0,07°).
- Las métricas proceden de un único benchmark en simulación; no se documentan pruebas en robots físicos.
- No es un modelo de lenguaje ni tiene capacidades de visión, audio o tool calling.
- La licencia MIT permite uso comercial, pero el modelo está orientado específicamente a robots mecanum de FTC.
- No se documentan sesgos, riesgos de alucinación ni límites de idioma por no ser un modelo lingüístico.

## Enlaces

- Hugging Face: https://huggingface.co/Reedy-Creek-Robotics/Bizzare-v4.3-Base
- Benchmark BioBuzz Movement: https://huggingface.co/datasets/Reedy-Creek-Robotics/2026-BioBuzz-Movement-Benchmark
- BENCHMARK.md: https://huggingface.co/Reedy-Creek-Robotics/Bizzare-v4.3-Base/blob/main/BENCHMARK.md
