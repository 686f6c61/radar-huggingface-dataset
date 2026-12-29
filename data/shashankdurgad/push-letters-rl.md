# shashankdurgad/push-letters-rl

## Resumen

Push letters with RL es un proyecto de aprendizaje por refuerzo (reinforcement learning) aplicado a robótica de manipulación. El autor, shashankdurgad, publica dos políticas entrenadas en simulación que permiten a dos brazos robóticos UR5e empujar bloques con letras desordenados sobre una mesa hasta formar una frase elegida por el usuario. El repositorio de Hugging Face contiene pesos en formato PyTorch (`push_policy.pt` y `letter_finder.pt`), no un modelo de lenguaje: el pipeline declarado es `reinforcement-learning` y la salida del agente son tres acciones continuas.

El componente principal es una política PPO única para todo el alfabeto (A-Z) con 158 entradas y 3 salidas (`vx`, `vy`, `lift` de una varilla de empuje) que opera a 10 Hz y tiene unos 476.000 parámetros. El segundo componente es un modelo de visión, `letter_finder.pt`, con 3,7 millones de parámetros, que localiza cada letra, su posición y su ángulo a partir de dos cámaras fijas.

Su relevancia actual es metodológica: demuestra que un pipeline completo de RL con PPO, entrenado en local sobre dos estaciones Dell Pro Max con GB10 (4,8 horas y unos 1.100 millones de pasos), puede resolver una tarea combinatoria de manipulación multi-robot en simuladores (Isaac Sim y MuJoCo Warp) con resultados reproducibles y código abierto bajo licencia MIT. El alcance está limitado a simulación: no se ha probado con brazos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (PPO) con red actor-crítico; red de visión convolucional `LetterNet` para detección de letras |
| Parametros totales | 476.000 (política `push_policy.pt`); 3,7 millones (`letter_finder.pt`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible; los pesos son state dicts de PyTorch en precisión de entrenamiento |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (`.pt`), cargable con `torch.load(path, weights_only=True)` |

## Arquitectura y entrenamiento

El sistema combina tres piezas. Primero, una política PPO compartida para todo el alfabeto: 158 entradas (estado del entorno) y 3 salidas continuas que controlan el desplazamiento `vx`, `vy` y la elevación (`lift`) de una varilla de empuje a 10 Hz; el archivo incluye el crítico para permitir continuar el entrenamiento. Segundo, `letter_finder.pt`, una red de visión que estima la posición y el ángulo de cada letra a partir de dos cámaras fijas. Tercero, componentes no aprendidos: un planificador programado decide qué letra va a qué posición y cinemática inversa también programada mueve los brazos.

El entrenamiento se ejecutó en local sobre dos Dell Pro Max con GB10: 4,8 horas y aproximadamente 1.100 millones de pasos; la primera 1,1 horas en una sola GB10 y el resto en ambas. Los simuladores empleados son Isaac Sim (con ambos brazos y solo cámaras) y MuJoCo Warp (versión ligera sin brazos y con posiciones exactas de los bloques). La composición del dataset de entrenamiento no se detalla en la información disponible.

## Capacidades

- Empuje de bloques con letras A-Z sobre una mesa simulada hasta formar una frase objetivo; se admiten hasta dos filas de nueve letras.
- Política única para todo el alfabeto, sin un modelo por letra.
- Detección de letras, posición y ángulo desde dos cámaras fijas (`letter_finder.pt`), con un error típico de 0,2 mm y alrededor de un 1% de letras no detectadas por imagen.
- Control cooperativo de dos brazos UR5e en Isaac Sim (planificador y cinemática inversa programados).
- Generación de frases configurable mediante el argumento `--text` del script `desk.sh`.
- Soporte de entrenamiento continuado: el archivo de la política incluye el crítico.
- No dispone de generación de texto, razonamiento lingüístico, tool calling, capacidades de agente conversacional ni soporte multilingüe: no es un modelo de lenguaje.

## Casos de uso

- Investigación en aprendizaje por refuerzo para manipulación: la política PPO de 476.000 parámetros y su código (`core.py`, `vision.py`) sirven como referencia reproducible para estudiar empuje no prensil y planificación de tareas combinatorias en simulación.
- Prototipado de sistemas multi-robot en Isaac Sim: el pipeline completo (planificador programado, cinemática inversa y dos UR5e) permite evaluar coordinación de dos brazos sin hardware.
- Benchmark de simulación ligera con MuJoCo Warp: la variante sin brazos y con posiciones exactas de bloques (95% de éxito en 365 de 384 ejecuciones) es útil para comparar algoritmos de RL en entornos de bajo coste computacional.
- Percepción robótica con cámaras fijas: `letter_finder.pt` (3,7 millones de parámetros, error típico de 0,2 mm) puede reutilizarse como base para tareas de localización de objetos planos con orientación.
- Formación y docencia: el repositorio y los pesos permiten reproducir el entrenamiento (4,8 horas y 1.100 millones de pasos en dos GB10) como ejercicio práctico de PPO en robótica.
- Demostraciones de robótica interactiva en simulación: el comando `./desk.sh models/push_policy.pt --text "HELLO WORLD" --seeds 0:24` permite lanzar episodios con frases arbitrarias de hasta 18 letras en dos filas.
- Estudio de sim-to-real: el material identifica explícitamente que no se ha probado en brazos reales, por lo que puede servir como punto de partida para experimentos de transferencia a UR5e físico.

## Benchmarks y rendimiento

| Escenario | Entorno | Resultado |
|---|---|---|
| Formación de frases con ambos brazos y solo cámaras | Isaac Sim | 16 de 16 ejecuciones correctas (HAPPY HOLIDAYS y TRAINED LOCALLY, 8 cada una) |
| Formación de frases sin brazos y con posiciones exactas de bloques | Simulador ligero (MuJoCo Warp) | 365 de 384 ejecuciones (95%) en cuatro frases de 13 a 16 letras |
| Detección de letras (`letter_finder.pt`) | Dos cámaras fijas | Error típico de 0,2 mm; alrededor de un 1% de letras no detectadas por imagen |
| Entrenamiento de la política de empuje | Dos Dell Pro Max con GB10 | 4,8 horas; aproximadamente 1.100 millones de pasos |

No se han publicado comparativas con otros métodos de RL en la información disponible.

## Requisitos de hardware

- Entrenamiento: dos estaciones Dell Pro Max con GB10; la política se entrenó en 4,8 horas (1,1 horas con una sola GB10 y el resto con dos).
- Inferencia: al tratarse de redes de 476.000 y 3,7 millones de parámetros, los pesos ocupan del orden de megabytes y caben holgadamente en cualquier GPU de consumo; no se especifica VRAM mínima en la información disponible.
- Simulación: Isaac Sim requiere GPU con soporte de ray tracing (no se detalla modelo concreto); la variante ligera de MuJoCo Warp reduce considerablemente los requisitos.
- Despliegue: no se documentan servidores de inferencia (vLLM, Ollama, TGI); la carga es directa con PyTorch (`torch.load`). El script `desk.sh` del repositorio orquesta la ejecución.
- Latencia y throughput: no disponibles; la política opera a 10 Hz por diseño.

## Comparativa con modelos similares

No disponible. En la información proporcionada no se citan modelos comparables de RL para manipulación robótica con características equivalentes (política PPO única para alfabeto y detector de letras con cámaras fijas) que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Todo el trabajo es en simulación: no se ha probado en brazos UR5e reales, por lo que el rendimiento en hardware físico es desconocido.
- Alcance de las frases limitado a letras A-Z en hasta dos filas de nueve letras (18 caracteres como máximo).
- El sistema depende de un planificador y de cinemática inversa programados; la política PPO solo resuelve el empuje de una letra a su posición.
- `letter_finder.pt` falla en aproximadamente un 1% de letras por imagen, lo que puede requerir reintentos o mecanismos de recuperación.
- El 95% de éxito en el simulador ligero implica un 5% de fallos; en Isaac Sim la muestra es de solo 16 ejecuciones, insuficiente para estimar tasas con precisión.
- Sin datos sobre sesgos, idiomas, alucinación o robustez fuera de las condiciones de entrenamiento; no aplica el concepto de alucinación por no ser un modelo generativo de lenguaje.
- Licencia MIT: permite uso comercial, modificación y redistribución sin restricciones relevantes, manteniendo el aviso de copyright.
- El repositorio de Hugging Face está vacío en tamaño (0,0 GB); los pesos se referencian desde el repositorio de GitHub y no consta su carga completa en la plataforma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shashankdurgad/push-letters-rl
- Repositorio de código, entrenamiento y renderizado: https://github.com/shashankdurgad/push-letters-rl
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
