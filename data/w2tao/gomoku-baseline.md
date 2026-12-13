# w2Tao/gomoku-baseline

## Resumen

gomoku-baseline es una red neuronal de política y valor para el juego del cinco en raya (gomoku) en tablero de 15×15, en modalidad freestyle (sin restricciones y con victoria a partir de cinco en línea). Lo desarrolla el autor w2Tao como línea base supervisada dentro de un proyecto de investigación sobre agentes de tablero, y se publica en Hugging Face bajo la librería PyTorch. Su relevancia no reside en su fuerza absoluta, sino en su función como referencia reproducible: un modelo diminuto de 185.724 parámetros que sirve para medir el efecto de distintas estrategias de entrenamiento (destilación desde un profesor heurístico frente a ajuste fino con partidas de motores).

El modelo resuelve el problema de generar jugadas sin búsqueda: una única pasada hacia delante produce una puntuación por cada una de las 225 casillas y se elige la mejor entre las legales. No incorpora búsqueda, ni detección de VCF, ni de dobles tres. A pesar de esa simplicidad, supera al heurístico congelado del propio repositorio en el 63,0 % de 300 partidas pareadas.

Arquitectónicamente es una red convolucional residual pequeña (48 canales, 4 bloques) con dos cabezas, una de valor y otra de política, y un campo receptivo de 19 que cubre el tablero completo. El autor lo sitúa explícitamente como antecedente histórico de su modelo posterior `w2Tao/gomoku-v1`, destilado desde el motor campeón de Gomocup 2026.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN residual (ValuePolicyNet): stem Conv3x3, 4 bloques residuales, cabeza de valor y cabeza de política |
| Parametros totales | 185.724 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de 3×15×15) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | other (sin especificar en la model card) |
| Formato de pesos | checkpoint PyTorch (`model.pt`, cargado con `torch.load`) |

## Arquitectura y entrenamiento

La red `ValuePolicyNet(channels=48, blocks=4, head_channels=24)` recibe tres planos de 15×15 (fichas propias, fichas del rival y última jugada del rival) y procesa la entrada con una convolución 3×3 más normalización por lotes y ReLU, seguida de cuatro bloques residuales con dos convoluciones 3×3 cada uno. La cabeza de valor proyecta con Conv1x1 a 24 canales y una capa lineal de 24·225 a 3 salidas; la cabeza de política usa Conv1x1 a un canal, aplana y suma un sesgo posicional aprendible de 225 dimensiones. El campo receptivo resultante es de 19, superior al tamaño del tablero, de modo que cada unidad de salida observa el estado completo.

El entrenamiento es supervisado en dos fases con 8.000 pasos cada una, batch de 256, aumento diédrico de factor 8 y pérdida conjunta sobre las dos cabezas. La primera fase destila desde un heurístico congelado de autojuego (150.000 posiciones del fichero `teacher15.npz`); la segunda ajusta con 344.989 posiciones deduplicadas de partidas de motores de Gomocup 2026 (`gomocup15.npz`). El autor documenta que la destilación aislada alcanza un 47,0 % frente al profesor, el ajuste desde cero con solo partidas de motor un 57,5 %, y la combinación secuencial un 63,0 %, lo que justifica el esquema en dos etapas. No se emplean RLHF ni DPO; las etiquetas son resultados y jugadas de los motores, no valores óptimos de teoría de juegos.

## Capacidades

- Generación de jugadas de gomoku 15×15 freestyle mediante argmax sobre la cabeza de política enmascarada con las casillas ocupadas.
- Estimación de valor de posición con tres salidas (probablemente victoria, empate y derrota), útil como función de evaluación.
- Evaluación en una sola pasada hacia delante, sin búsqueda ni árbol de juego.
- Detección implícita de patrones locales gracias al campo receptivo completo del tablero.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta razonamiento multi-paso ni comportamiento de agente.
- Sin capacidades multilingües, de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Línea base de comparación en investigación: sirve para medir la mejora de arquitecturas o esquemas de entrenamiento posteriores frente a una referencia fija y reproducible de 185.724 parámetros.
- Generación de datos de entrenamiento: al jugar partidas completas sin búsqueda, produce trayectorias rápidas que pueden usarse como datos iniciales para destilación o para aumentar un conjunto supervisado.
- Evaluación de funciones de valor: la cabeza de valor puede emplearse como evaluador estático en un motor de búsqueda externo (por ejemplo, minimax o MCTS) para comparar su utilidad frente a evaluadores heurísticos.
- Docencia y divulgación: su tamaño mínimo y su código legible lo hacen adecuado para explicar el entrenamiento supervisado con doble cabeza en juegos de tablero.
- Pruebas de regresión en pipelines de ajedrez y juegos: al ser determinista y ligero, sirve como caso de prueba para verificar la integración de modelos en motores de juego.
- Prototipado de interfaces de juego: permite construir rápidamente un oponente funcional para demos o aplicaciones de tablero sin infraestructura de GPU.

## Benchmarks y rendimiento

| Enfrentamiento | Resultado | Partidas |
|---|---|---|
| Heurístico congelado (VCF profundidad 7 + doble tres) | 63,0 % | 300 pareadas, cambio de color y misma apertura |
| Heurístico congelado, ejecución histórica `t2_finetune` (datos antiguos) | 65,5 % | 200 |
| Solo destilación (t1) frente al heurístico | 47,0 % | 200 |
| Solo partidas de motor (t3) frente al heurístico | 57,5 % | 200 |
| EMBRYO26 (6.º en Gomocup 2026) | ~12,8 % | no disponible |
| TITO14 (2014) | 0 victorias | 24 |

No se han publicado resultados de benchmarks estándar de modelos de lenguaje en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo tiene 185.724 parámetros y el checkpoint ocupa prácticamente nada.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; funciona igualmente en CPU.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 3050 o superiores, y en Raspberry Pi mediante PyTorch en CPU.
- Opciones de despliegue: PyTorch nativo (carga con `torch.load`), exportación a TorchScript u ONNX para inferencia embebida; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma explícita; por el tamaño de la red, la inferencia por jugada es del orden de milisegundos en CPU y microsegundos en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / tablero | Fuerza relativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gomoku-baseline (w2Tao) | 185.724 | 15×15 freestyle | 63,0 % frente al heurístico propio; ~12,8 % frente a EMBRYO26 | other | Hugging Face |
| gomoku-v1 (w2Tao) | no disponible | 15×15 freestyle | superior según el autor, destilado desde RAPFI25 | no disponible | Hugging Face |
| EMBRYO26 | no disponible | 15×15 | 6.º en Gomocup 2026 | no disponible | motor de competición |
| TITO14 | no disponible | 15×15 | derrotado por el baseline en 24 partidas | no disponible | motor de competición |

No se dispone de datos de parámetros ni de licencia de los motores de competición en la información proporcionada.

## Limitaciones y advertencias

- Ausencia total de búsqueda: pierde frente a VCF y dobles tres que un motor con búsqueda detectaría; el autor confirma que usar la cabeza de valor para una búsqueda de un nivel empeora el resultado en 23,5 puntos frente al heurístico.
- Diversidad de aperturas muy limitada: los datos de entrenamiento contienen solo 12 aperturas fijas por liga, por lo que las primeras jugadas quedan dominadas por esas variantes.
- Etiquetas sesgadas hacia el estilo de los motores: los valores no son óptimos de teoría de juegos, sino resultados prácticos de partidas de motor.
- Origen de datos sin licencia explícita: las partidas de Gomocup 2026 usadas para el ajuste carecen de licencia clara, lo que condiciona la redistribución y el uso comercial.
- Licencia del modelo marcada como `other` sin texto: no hay garantías explícitas para uso comercial o producción.
- Riesgo de alucinación no aplicable en el sentido habitual, pero sí de jugadas erróneas en posiciones tácticas por falta de búsqueda.
- Solo válido para gomoku 15×15 freestyle; no generaliza a otras variantes con restricciones ni a otros tamaños de tablero sin reentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/w2Tao/gomoku-baseline
- Modelo posterior: https://huggingface.co/w2Tao/gomoku-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/w2Tao/gomoku-15x15
- Código: https://github.com/w2Tao/gomoku
