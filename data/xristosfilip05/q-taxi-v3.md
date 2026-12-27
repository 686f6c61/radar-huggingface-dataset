# XristosFilip05/q-Taxi-v3

## Resumen

`XristosFilip05/q-Taxi-v3` es un agente de aprendizaje por refuerzo tabular basado en Q-Learning, entrenado sobre el entorno Taxi-v3 de Gymnasium como parte de la Unidad 2 del curso de Deep Reinforcement Learning de Hugging Face. No se trata de una red neuronal ni de un modelo de lenguaje: el "modelo" almacena una tabla Q de 500 estados por 6 acciones, es decir, 3.000 entradas tabuladas.

El entorno Taxi-v3 es un problema discreto y acotado (recoger y dejar pasajeros en una cuadrícula de 5x5 con estaciones de taxi), por lo que la solución es una implementación personalizada de Q-Learning tabular sin aproximación funcional. El autor ha subido el artefacto para mostrar la métrica obtenida en la evaluación del curso, con una recompensa media registrada de 7,56 +/- 2,71 en 100 episodios.

Resulta relevante únicamente como material didáctico o de referencia para reproducir el ejercicio del curso, no como componente desplegable en aplicaciones reales. El repositorio ocupa 0,0 GB y la model card no incluye licencia, idiomas ni formatos de pesos estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-Learning tabular (sin red neuronal) |
| Parametros totales | No disponible como parametros de red; tabla de 500 estados x 6 acciones (3.000 entradas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (agente de RL discreto, no modelo de secuencia) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | No disponible (artefacto de Q-Learning tabular, sin safetensors ni GGUF publicados) |

## Arquitectura y entrenamiento

El agente implementa Q-Learning tabular clásico sobre el entorno Taxi-v3, con un espacio de estados de 500 elementos y un espacio de acciones de 6 elementos. La tabla Q se inicializa a ceros y se actualiza con la regla de Q-Learning estándar (tasa de aprendizaje 0,7, factor de descuento gamma 0,95) sin interpolación funcional ni redes profundas. El entrenamiento se realizó durante 25.000 episodios, lo que equivale a un número elevado de actualizaciones sobre un espacio de estados pequeño.

No se reporta ninguna innovación técnica: no hay decodificación especulativa (no es un modelo generativo de secuencia), ni atención lineal, ni técnicas de exploración avanzadas documentadas en la model card (no se especifica la estrategia epsilon-greedy utilizada). El único dato de evaluación aportado por el autor es la recompensa media de 7,56 con desviación estándar 2,71 sobre 100 episodios, junto con una "final score" de 4,85; el umbral exigido por el ejercicio era 4.

## Capacidades

- Resolución de la tarea Taxi-v3: recoger pasajeros y dejarlos en su destino óptimo dentro del entorno Gymnasium.
- Política estacionaria discreta: dado un estado (posición del taxi, posición del pasajero, destino y estado del pasajero), selecciona una de las 6 acciones disponibles.
- Sin capacidad de generación de texto, diálogo, código, matemáticas, vision ni audio.
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes multi-paso fuera del bucle propio de RL.
- Sin capacidades multilingües (no maneja lenguaje natural).

## Casos de uso

- Docencia y material del curso de Hugging Face Deep RL: permite reproducir el ejercicio de la Unidad 2 y comparar resultados con la métrica esperada (recompensa >= 4).
- Evaluación de algoritmos de RL tabular: sirve como línea base de Q-Learning antes de probar variantes como SARSA o Double Q-Learning sobre Taxi-v3.
- Desarrollo de tutoriales: ilustra el flujo completo de entrenamiento, guardado de la tabla Q y evaluación con `mean_reward`.
- Investigación educativa en entornos discretos de bajo cardinalidad: 500 estados permiten analizar la política resultante estado por estado de forma exhaustiva.
- Pruebas de integración contra Gymnasium: validar pipelines de monitorización de recompensa y replicación de entornos.
- Ejemplos de publicación de artefactos con `model-index` en el Hub: caso mínimo de cómo declarar métricas de RL en la model card.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` y la model card (no verificados):

| Metrica | Valor declarado | Episodios | Verificado |
|---|---|---|---|
| mean_reward | 7,56 +/- 2,71 | 100 | No |
| final score (evaluación del curso) | 4,85 | No disponible | No |
| Required score (umbral del ejercicio) | 4 | No disponible | No |

No se han reportado comparativas frente a otros agentes ni resultados en benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a este tipo de artefacto.

## Requisitos de hardware

- VRAM en GPU: no aplica; el agente es una tabla Q de 3.000 entradas que cabe en memoria RAM (kilobytes a méga-bytes).
- GPU recomendadas: ninguna; ejecuta en CPU.
- Consumo en GPU de consumo (RTX 4090, RTX 4080, etc.): innecesario, el artefacto no usa matrix multiplications.
- Opciones de despliegue: ejecución directa en Python con Gymnasium; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; en la práctica, la inferencia se resuelve con una búsqueda en la tabla Q y consume microsegundos.

## Comparativa con modelos similares

| Modelo | Algoritmo | Estados / Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| XristosFilip05/q-Taxi-v3 | Q-Learning tabular | 500 estados x 6 acciones | No aplica | mean_reward 7,56 +/- 2,71 (no verificado) | No disponible | Hugging Face Hub |
| Agentes de referencia del curso HF Deep RL (Taxi-v3) | Q-Learning tabular | 500 estados x 6 acciones | No aplica | Umbral >= 4 en el ejercicio | No disponible | Hugging Face Hub (ejemplos del curso) |
| Otros agentes RL publicados en el Hub para Taxi-v3 | Q-Learning / SARSA / DQN | Similar | No aplica | Variables | Variables | Hugging Face Hub |

No existe una comparativa directa consolidada en la información disponible; los agentes de Taxi-v3 son material didáctico con tamaños y métricas análogos y no existen referencias cruzadas verificadas.

## Limitaciones y advertencias

- Es un artefacto didáctico, no apto para uso en producción ni para aplicaciones reales fuera de Taxi-v3.
- No hay licencia declarada, lo que impide confirmar los términos de uso comercial; hasta que se publique una licencia expresa, debe considerarse uso restringido.
- La única métrica (7,56 +/- 2,71) procede del autor y figura como no verificada; la desviación estándar de 2,71 indica una varianza alta entre episodios de evaluación.
- No se documenta la estrategia de exploración, la semilla ni los hiperparámetros completos (solo learning rate 0,7 y gamma 0,95), lo que dificulta la reproducibilidad exacta.
- La `final score` de 4,85 en la evaluación del curso puede referirse a un criterio interno del ejercicio distinto de la recompensa media, y no se detalla su definición.
- No aplicable a textos, código, diálogo ni visión; no contiene Zhang/atención/transformers.
- Riesgo de alucinación: no aplica; el agente no genera lenguaje, pero su política puede ser subóptima y fallar en estados poco visitados durante el entrenamiento.
- Repositorio vacío en cuanto a tamaño (0,0 GB), por lo que no está confirmado que se haya subido un fichero de pesos Q utilizable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XristosFilip05/q-Taxi-v3
- Curso de Deep Reinforcement Learning de Hugging Face (Unidad 2): no disponible (no se enlaza en la información proporcionada)
- Paper de Q-Learning original (Watkins, 1989): no disponible en la información suministrada
- Repositorio de código asociado: no disponible
