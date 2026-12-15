# Soane/joker-guide-checkpoints

## Resumen

`Soane/joker-guide-checkpoints` es un repositorio de checkpoints de un agente de aprendizaje por refuerzo entrenado para jugar a Balatro, el roguelike de construcción de mazos basado en póker. Lo publica el usuario Soane bajo licencia MIT y se distribuye en formato PyTorch/safetensors con la librería `pytorch` y pipeline `reinforcement-learning`. No es un modelo de lenguaje: es una política (actor-crítico) que decide acciones dentro del motor del juego Balatro.

El repositorio agrupa varias familias de checkpoints según modo de juego y dificultad: Red Deck / White Stake (el escenario base), Endless con Red y Plasma, y Gold Stake con Red y Plasma. Los pesos completos suman 2.557.354 parámetros según los metadatos del Hub, aunque el tamaño del repositorio es de 6,5 GB, lo que indica que contiene múltiples checkpoints y artefactos auxiliares además de los pesos de la política.

Su relevancia radica en que documenta resultados de evaluación reproducibles y deterministas sobre miles de partidas (hasta 5.000 por configuración), con tasas de victoria cercanas al 69 % en Red Deck / White Stake, lo que lo convierte en una referencia útil para investigar RL aplicado a juegos de cartas con decisiones secuenciales y espacio de acciones enmascarado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Actor-crítico para RL (PPO / Maskable PPO) sobre observaciones del motor Balatro; arquitectura de red no detallada |
| Parámetros totales | 2.557.354 (metadatos del Hub, pesos completos) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors, PyTorch |

## Arquitectura y entrenamiento

El modelo es una política de aprendizaje por refuerzo profundo entrenada con PPO y Maskable PPO, una variante que enmascara acciones inválidas en cada estado, algo habitual en juegos de cartas donde no todas las jugadas están disponibles. La política se integra con el motor Balatro a través de una interfaz tipo Gymnasium, con componentes en Rust según las etiquetas del repositorio. El repositorio no detalla la topología exacta de la red (capas, dimensiones de embedding ni función de valor), por lo que ese dato queda como no disponible.

El entrenamiento se organiza en varias ejecuciones independientes según deck y stake: Red Deck / White Stake, Endless con Red y Plasma, y Gold Stake con Red y Plasma. Los checkpoints evaluados corresponden a pasos de entrenamiento concretos (por ejemplo, 150.011.904 pasos para el mejor checkpoint de Red / White, o 250.019.840 para Endless Red). La evaluación se realiza de forma determinista sobre flujos de semillas fijos, con hasta 5.000 partidas por configuración, lo que permite comparar checkpoints de forma reproducible. No se documentan en la información disponible el número total de tokens, la composición del dataset ni si hubo fases de ajuste adicionales.

## Capacidades

- Toma de decisiones secuenciales en Balatro: selección de cartas, descartes, compra de jokers y mejoras, gestión de economía y progresión de Ante.
- Soporte de espacio de acciones enmascarado (Maskable PPO), lo que evita jugadas ilegales durante la inferencia.
- Políticas especializadas por configuración: Red Deck / White Stake, Endless (Red y Plasma) y Gold Stake (Red y Plasma).
- Evaluación determinista y estocástica: el repositorio reporta métricas separadas para ambos modos.
- Integración con Gymnasium y con el motor Balatro 0.9.0.
- No dispone de capacidades de generación de texto, visión, audio, tool calling ni razonamiento multilingüe, al no ser un modelo de lenguaje.

## Casos de uso

- Investigación en RL aplicado a juegos de cartas: el repositorio sirve como línea base reproducible para comparar algoritmos PPO frente a Maskable PPO en un entorno con acciones enmascaradas y decisiones de largo horizonte.
- Evaluación de agentes en Balatro: los checkpoints permiten medir tasas de victoria y Ante medio sobre semillas fijas, facilitando la comparación entre configuraciones (Red / White, Endless, Gold Stake).
- Desarrollo de bots de asistencia al jugador: la política puede integrarse en herramientas que sugieran jugadas óptimas en tiempo real, dado que el modelo produce acciones válidas sobre el estado actual del juego.
- Análisis de estrategias de construcción de mazos: los checkpoints de Endless y Gold Stake permiten estudiar cómo la política prioriza jokers, mejoras y economía en escenarios de mayor dificultad.
- Benchmarking de motores de juego: al evaluar sobre el motor Balatro 0.9.0 con semillas deterministas, el repositorio sirve para validar la estabilidad de motores de simulación y su reproducibilidad.
- Educación en aprendizaje por refuerzo: el código y los checkpoints permiten ilustrar el ciclo completo de entrenamiento, evaluación determinista y selección de checkpoints en un entorno realista.
- Experimentación con currículos de dificultad: la existencia de checkpoints por stake (White, Gold) y por modo (normal, Endless) facilita estudiar transferencia entre niveles de dificultad.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Checkpoint / configuración | Métrica | Valor |
|---|---|---|
| `joker-guide-ppo-v090-white-smart-tarot` (Red / White, 5.000 partidas deterministas) | Win rate agrupado | 0,6876 (3.438 / 5.000) |
| `joker-guide-ppo-v090-white-smart-tarot` (Red / White, 5.000 partidas deterministas) | Ante medio | 7,2996 |
| `joker-guide-ppo-v090-white-smart-tarot` (semilla canónica 20261211, 1.000 partidas) | Win rate determinista | 0,686 (686 / 1.000) |
| `joker-guide-ppo-v090-white-smart-tarot` (semilla canónica 20261211, 1.000 partidas) | Win rate estocástico | 0,661 (661 / 1.000) |
| `joker-guide-ppo-v090-white-smart-tarot` (semilla 1000001, 1.000 partidas) | Win rate determinista | 0,702 (702 / 1.000) |
| `joker-guide-ppo-v090-white-smart-tarot` (semilla 1000001, 1.000 partidas) | Win rate estocástico | 0,688 (688 / 1.000) |
| `joker-guide-ppo-v090-endless-red-plasma` (Red / White Endless, checkpoint 250M, 1.024 partidas) | Ante máximo | 12 |
| `joker-guide-ppo-v090-endless-red-plasma` (Red / White Endless, checkpoint 250M, 1.024 partidas) | Proporción con Ante ≥ 11 | 0,2041 (209 / 1.024) |
| `joker-guide-ppo-v090-endless-red-plasma` (Red / White Endless, checkpoint 250M, 1.024 partidas) | Puntuación máxima en una mano | 8.516.123 |
| `joker-guide-ppo-v090-endless-red-plasma` (Red / White Endless, checkpoint 100M, 1.024 partidas) | Ante máximo | 12 |
| `joker-guide-ppo-v090-endless-red-plasma` (Red / White Endless, checkpoint 100M, 1.024 partidas) | Puntuación máxima en una mano | 14.889.985 |
| `joker-guide-ppo-v090-endless-red-plasma` (Plasma / White Endless, checkpoint 300M, 1.024 partidas) | Ante máximo | 11 |
| `joker-guide-ppo-v090-endless-red-plasma` (Plasma / White Endless, checkpoint 300M, 1.024 partidas) | Proporción con Ante ≥ 8 | 0,8086 (828 / 1.024) |
| `joker-guide-ppo-v090-endless-red-plasma` (Plasma / White Endless, checkpoint 300M, 1.024 partidas) | Puntuación máxima en una mano | 1.876.900 |
| `joker-guide-ppo-v090-endless-red-plasma` (Plasma / White Endless, checkpoint 250M, 1.024 partidas) | Ante máximo | 12 |
| `joker-guide-ppo-v090-endless-red-plasma` (Plasma / White Endless, checkpoint 250M, 1.024 partidas) | Proporción con Ante ≥ 12 | 0,00098 (1 / 1.024) |
| `joker-guide-ppo-v090-endless-red-plasma` (Plasma / White Endless, checkpoint 50M, 1.024 partidas) | Puntuación máxima en una mano | 5.026.564 |
| `joker-guide-ppo-v090-gold-stake` (Plasma / Gold Stake, 5.000 partidas deterministas) | Win rate agrupado | 0,0086 (43 / 5.000) |
| `joker-guide-ppo-v090-gold-stake` (Plasma / Gold Stake, 5.000 partidas deterministas) | Ante medio | 4,8396 |
| `joker-guide-ppo-v090-gold-stake` (Red / Gold Stake, 5.000 partidas deterministas) | Win rate agrupado | 0,0082 (41 / 5.000) |
| `joker-guide-ppo-v090-gold-stake` (Red / Gold Stake, 5.000 partidas deterministas) | Ante medio | 4,4528 |
| `joker-guide-ppo-v080-red-white-champion` (Red / White, 4.096 partidas deterministas) | Win rate agrupado | 0,6968 (2.854 / 4.096) |
| `joker-guide-ppo-v080-red-white-champion` (Red / White, 4.096 partidas deterministas) | Ante medio | 7,3477 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2.557.354 parámetros (aproximadamente 2,6 M), los pesos en precisión completa ocupan unos pocos megabytes, por lo que la política cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte CUDA para PyTorch; no se requieren aceleradores de datacenter (A100, H100) para la inferencia de la política.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos unos cientos de MB de VRAM libre; también en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch con safetensors; integración con Gymnasium y el motor Balatro 0.9.0. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles. El cuello de botella realista será la simulación del motor Balatro, no la inferencia de la red.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la búsqueda web proporcionada; los resultados de búsqueda para "Soane" corresponden a una marca de mobiliario británica y a un nombre propio, sin relación con este repositorio. Por tanto, la comparativa se marca como no disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Soane/joker-guide-checkpoints` | 2.557.354 | No aplica | Win rate ~0,69 en Red / White; ~0,008 en Gold Stake | MIT | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es una política de RL específica para Balatro; no es un modelo de lenguaje ni sirve para tareas de generación de texto, visión o razonamiento general.
- El rendimiento en Gold Stake es muy bajo (win rate inferior al 1 % en 5.000 partidas), por lo que los checkpoints de esa configuración no son adecuados para uso como agente competitivo sin entrenamiento adicional.
- Los resultados de benchmarks están declarados por el autor y figuran como `verified: false`; no han sido verificados de forma independiente.
- El repositorio pesa 6,5 GB por la acumulación de múltiples checkpoints y artefactos, lo que complica su descarga y despliegue en entornos con espacio limitado.
- La arquitectura concreta de la red no está documentada en la información disponible, lo que dificulta reproducir el entrenamiento o auditar la política.
- El modelo depende de la versión 0.9.0 del motor Balatro y de sus interfaces; cambios en el motor pueden invalidar los checkpoints.
- La licencia MIT permite uso comercial, pero el uso del modelo está intrínsecamente ligado a Balatro, cuyos términos de uso del juego deben respetarse por separado.
- No se documentan sesgos ni riesgos de alucinación en el sentido habitual de los modelos de lenguaje; el riesgo principal es la sobreestimación del rendimiento en configuraciones distintas de Red / White.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Soane/joker-guide-checkpoints
- Resultados de búsqueda web: sin enlaces relevantes al modelo (los resultados corresponden a la marca de mobiliario Soane Britain y a un nombre propio, sin relación con el repositorio).
