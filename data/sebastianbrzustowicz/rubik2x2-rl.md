# sebastianbrzustowicz/rubik2x2-rl

## Resumen

Rubik2x2-RL es un sistema de resolución de cubos de Rubik 2x2x2 compuesto por dos redes neuronales pequeñas implementadas en PyTorch. La primera etapa es un Deep Q-Network (DQN) que selecciona giros de forma iterativa hasta completar la capa inferior del cubo; la segunda es un clasificador de imitation learning (IL) que elige una de 648 secuencias de movimientos para resolver la capa superior. El autor es Sebastian Brzustowicz y el proyecto se publica bajo licencia MIT.

El modelo resuelve un problema clásico de planificación secuencial en un espacio de estados reducido (el cubo 2x2x2 tiene aproximadamente 3,67 millones de estados alcanzables), lo que lo convierte en un banco de pruebas útil para investigar combinaciones de refuerzo y aprendizaje por imitación en entornos de juguete. La relevancia radica en su enfoque híbrido: el DQN aprende una política de giros con currículo de scrambles crecientes, mientras que el clasificador IL memoriza algoritmos de resolución de la última capa.

Ambas redes son muy pequeñas (107.538 y 669.320 parámetros respectivamente) y se distribuyen en formato safetensors. El sistema alcanza un 97,3% de éxito en 1.000 scrambles aleatorios de 12 giros, con una mediana de 31 movimientos por solución verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos redes MLP con capas lineales y activación ReLU: DQN (etapa 1) y clasificador IL (etapa 2) |
| Parametros totales | 776.858 (107.538 DQN + 669.320 IL) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; la entrada es un vector one-hot de 144 dimensiones) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (`rl_agent.safetensors`, `il_classifier.safetensors`) |

## Arquitectura y entrenamiento

La etapa 1 es un DQN con arquitectura 144 → 256 → 256 → 18: recibe 24 stickers codificados como one-hot de 6 colores (144 features) y produce puntuaciones para 18 giros posibles (6 caras × 3 tipos de giro). Se entrenó con un currículo de scrambles de longitud creciente. Si el giro con mayor puntuación repite la cara anterior, el entorno de entrenamiento elige aleatoriamente una cara distinta manteniendo el tipo de giro, controlado por una semilla local.

La etapa 2 es un clasificador IL con arquitectura 144 → 512 → 512 → 648 que predice una de 648 secuencias de algoritmos almacenadas en `algorithms.json` (el índice de clase corresponde al orden original de las claves, no a un orden alfabético). Los ejemplos de entrenamiento se generaron aplicando la inversa de cada algoritmo a un cubo resuelto. El handoff entre etapas verifica la cara inferior y la fila inferior de las cuatro caras laterales antes de invocar al clasificador, y omite trabajo si el cubo o la capa inferior ya están resueltos.

## Capacidades

- Resolución de cubos de Rubik 2x2x2 a partir de scrambles en notación estándar (U, D, F, B, L, R con sufijos `'` y `2`).
- Planificación secuencial en dos etapas: DQN para la capa inferior e IL para la capa superior.
- Verificación de las seis caras antes de devolver una solución.
- Detección de estados ya resueltos (cubo completo o capa inferior) para evitar cómputo innecesario.
- Control de semilla para reproducibilidad en la selección aleatoria de caras cuando el DQN repite cara.
- Límite configurable de pasos (`max_steps`, por defecto 100) con excepción `FirstLayerTimeout` al superarlo.
- Validación final con excepción `LastLayerError` si la comprobación de la última capa falla.
- Interfaz Python (`Solver.solve`) y CLI (`solve.py`).
- No soporta tool calling, agentes, multilingüismo ni modalidades adicionales (no es un modelo de lenguaje).

## Casos de uso

- Investigación en aprendizaje por refuerzo: el entorno 2x2x2 permite experimentar con DQN, currículos de entrenamiento y combinaciones refuerzo+imitación en un espacio de estados manejable (unos 3,67 millones de estados) sin necesidad de grandes recursos de cómputo.
- Benchmark de algoritmos de RL: sirve como tarea de referencia para comparar variantes de DQN, técnicas de exploración o estrategias de handoff entre etapas, con métricas reproducibles (`evaluate.py` con semilla 42).
- Docencia en aprendizaje automático: el proyecto incluye scripts de entrenamiento, entorno y checkpoints originales, lo que facilita explicar de forma práctica la diferencia entre política de refuerzo y clasificador supervisado.
- Generación de soluciones verificadas para scrambles concretos: la CLI permite obtener una secuencia de movimientos para un scramble dado y verificar las seis caras antes de aceptarla, útil en aplicaciones de demostración o validación de notación.
- Integración en pipelines de resolución de puzles: la API `Solver.solve` devuelve la secuencia en notación estándar, lo que permite encadenarla con simuladores o interfaces de cubo físico.
- Pruebas de robustez de políticas RL: el parámetro `seed` y el límite `max_steps` permiten estudiar la tasa de timeouts (27 de 1.000 en la evaluación publicada) y el comportamiento del handoff bajo distintas condiciones.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---:|
| Soluciones completas verificadas por replay | 973 / 1.000 (97,3%) |
| Timeouts en la primera capa | 27 |
| Fallos en la última capa tras el handoff | 0 |
| Mediana de movimientos por solución exitosa | 31 |
| IDs de algoritmo correctos en casos de entrenamiento reconstruidos | 648 / 648 |

La evaluación usa 1.000 scrambles de 12 giros aleatorios sin giros consecutivos en la misma cara, generados con semilla 42, con semilla del solver igual al índice del intento, límite de 100 movimientos en el DQN y sin reintentos. El autor advierte que esta tasa depende de la distribución de scrambles y del presupuesto de movimientos, y no establece cobertura de todos los estados del cubo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB para ambos modelos en fp32 (776.858 parámetros en total, aproximadamente 3,1 MB de pesos), más el overhead de PyTorch.
- GPU recomendadas: no requiere GPU; el autor indica que el solver se ejecutó en CPU para la evaluación de 1.000 scrambles.
- Cabe en cualquier GPU consumer e incluso en CPU sin problemas.
- Opciones de despliegue: ejecución local con Python 3.10+ y PyTorch; el repositorio incluye `solve.py`, `evaluate.py` y `requirements.txt`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles de forma explícita; la evaluación completa de 1.000 scrambles se realizó en CPU, lo que sugiere tiempos de resolución del orden de milisegundos por scramble.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rubik2x2-RL (este) | 776.858 | No aplica (entrada de 144 features) | 97,3% en 1.000 scrambles de 12 giros | MIT | Hugging Face + GitHub |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El solver no garantiza soluciones mínimas: la mediana es de 31 movimientos, muy por encima del óptimo teórico del cubo 2x2x2 (hasta 11 movimientos en el peor caso).
- La tasa de éxito del 97,3% se midió sobre una distribución concreta de scrambles (12 giros aleatorios con semilla 42); no hay evidencia de cobertura completa de los estados alcanzables.
- El 2,7% de los intentos falla por timeout de la primera capa; el usuario debe gestionar `FirstLayerTimeout` con reintentos, cambio de semilla o aumento de `max_steps`.
- La selección aleatoria de cara cuando el DQN repite cara introduce no determinismo dependiente de la semilla local.
- El clasificador IL depende del orden original de las claves de `algorithms.json`; reordenar el fichero invalida el mapeo de clases.
- El proyecto está orientado a un puzle de juguete y no es un modelo de lenguaje: no tiene capacidades de generación de texto, código, visión ni multilingüismo.
- El tamaño del repositorio se reporta como 0,0 GB en Hugging Face, aunque incluye ficheros de pesos y datos auxiliares; conviene verificar el contenido real antes de clonar.
- No se documentan sesgos ni riesgos de alucinación en el sentido habitual de modelos de lenguaje, pero sí existe riesgo de que el solver devuelva una solución incorrecta si la verificación de caras se desactiva o se modifica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sebastianbrzustowicz/rubik2x2-rl
- Repositorio GitHub (commit referenciado): https://github.com/sebastianbrzustowicz/Rubik2x2-RL/tree/1448d8dda27c5e39c47db26ce6d7d00bf5ab3d64
- Ficheros incluidos en el repo: `rl_agent.safetensors`, `il_classifier.safetensors`, `algorithms.json`, `metrics.json`, `solve.py`, `evaluate.py`, `requirements.txt`, `LICENSE`, `solution.png`
