# OscarSantosMu/chess-qwen2.5-experiments

## Resumen

chess-qwen2.5-experiments es una colección de adaptadores LoRA de investigación publicada por OscarSantosMu sobre modelos de la familia Qwen2.5-Instruct (1.5B y 7B). El objetivo es el ajuste fino para selección de jugadas de ajedrez en formato UCI, partiendo de posiciones dadas y evaluando la coincidencia exacta con la jugada de referencia y la legalidad de la respuesta. No se trata de un modelo de pesos completos: el repositorio contiene únicamente los adaptadores PEFT, y los pesos base deben descargarse por separado desde Qwen.

El repositorio agrupa varios experimentos (e001, e002, e004, e006, e012) con distintas configuraciones y modelos base, cada uno con su semilla fija (42) y sus métricas de evaluación separadas entre desarrollo y conjunto retenido (held-out). Los resultados publicados muestran diferencias sustanciales entre experimentos: los mejores alcanzan un 14,10% de coincidencia exacta en desarrollo (e012, sobre Qwen2.5-7B) y un 9,10% en held-out (e001, sobre Qwen2.5-1.5B), mientras que otros experimentos caen por debajo del 1,5%.

Es relevante como artefacto de investigación reproducible: incluye `results.json` por adaptador con registros de evaluación y SHA-256 de los pesos, y separa explícitamente métricas de desarrollo de métricas finales. No obstante, el propio autor advierte de que las métricas son descriptivas y no establecen fuerza de juego ni Elo. El tamaño del repositorio es de 0,2 GB y la licencia declarada es Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre transformers Qwen2.5-Instruct |
| Parámetros totales | No disponible (depende del modelo base: 1.5B o 7B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT); pesos base no incluidos |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna de los adaptadores más allá de indicar que son LoRA (PEFT) acoplados a Qwen2.5-1.5B-Instruct y Qwen2.5-7B-Instruct. No se especifican rango, alpha, capas objetivo ni hiperparámetros de entrenamiento. La tarea es la selección de jugada en notación UCI a partir de una posición, y el dataset asociado se publica (cuando está disponible) en `OscarSantosMu/chess-move-selection-lichess`, lo que sugiere un origen en partidas de Lichess.

No se documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Tampoco se describen innovaciones técnicas como decodificación especulativa o atención lineal. Cada adaptador incluye un `results.json` con registros de evaluación y el hash SHA-256 de los pesos, lo que facilita la reproducibilidad. Las métricas de calidad con motor (Stockfish 19, búsqueda en raíz de 10.000 nodos) se presentan como proxy de búsqueda de una sola jugada, no como medida de fuerza de juego.

## Capacidades

- Generación de jugadas de ajedrez en formato UCI a partir de una posición dada.
- Coincidencia exacta con la jugada de referencia como métrica principal de evaluación.
- Verificación de legalidad de la jugada propuesta (100% en los experimentos e001, e004 y e012).
- Salida en formato UCI válido (100% en held-out para e001).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en ajuste fino de LLM para dominios estructurados: el repositorio sirve como caso reproducible de LoRA sobre Qwen2.5 con métricas separadas de desarrollo y held-out, útil para estudiar protocolos de evaluación.
- Análisis de selección de jugadas asistida por LLM: dado un tablero en FEN, el adaptador propone una jugada en UCI que puede compararse con la de referencia para estudiar el comportamiento del modelo.
- Generación de candidatos en pipelines de ajedrez: las jugadas propuestas pueden alimentar un motor (Stockfish) para filtrar y ordenar candidatos, usando el adaptador como generador de primer paso.
- Benchmarking de adaptadores: comparar e001, e004 y e012 permite analizar el efecto del tamaño del modelo base (1.5B frente a 7B) en una tarea de dominio específico.
- Docencia y experimentación: el conjunto de experimentos con semilla fija y SHA-256 es adecuado para prácticas de evaluación reproducible en cursos de ML.
- Estudio de fallos de legalidad: los experimentos e002 y e006, con tasas de legalidad del 6,95% y 14,25%, permiten analizar modos de fallo en la generación de jugadas.
- Prototipado de asistentes de ajedrez: combinado con un motor de validación, el adaptador puede integrarse en herramientas de análisis de partidas, siempre con verificación de legalidad externa.

## Benchmarks y rendimiento

| Experimento | Base | Dev exact match | Held-out exact match | Held-out legal | Held-out UCI | Stockfish quality_all | Mean CP loss |
|---|---|---:|---:|---:|---:|---:|---:|
| e001 | Qwen2.5-1.5B-Instruct | 10,35% | 9,10% | 100,00% | 100,00% | no disponible | no disponible |
| e002 | Qwen2.5-1.5B-Instruct | 0,25% | no evaluado | no evaluado | no evaluado | no disponible | no disponible |
| e004 | Qwen2.5-7B-Instruct | 11,90% | no evaluado | no evaluado | no evaluado | no disponible | no disponible |
| e006 | Qwen2.5-7B-Instruct | 1,15% | no evaluado | no evaluado | no evaluado | no disponible | no disponible |
| e012 | Qwen2.5-7B-Instruct | 14,10% | no evaluado | no evaluado | no evaluado | no disponible | no disponible |

Las métricas de Stockfish corresponden a búsqueda en raíz de una sola jugada (Stockfish 19, 10.000 nodos) y no miden fuerza de juego ni Elo. Los valores ausentes indican que el endpoint no fue evaluado con motor.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; depende del modelo base (Qwen2.5-1.5B o 7B) y de la cuantización elegida.
- GPU recomendadas: no disponible; para el base de 7B en precisión completa se requiere una GPU de clase A100 o H100, y para 1.5B bastan GPUs de consumo, pero el repositorio no lo especifica.
- ¿Cabe en GPU de consumo? Probablemente para el base de 1.5B en cuantización baja, pero no está documentado.
- Opciones de despliegue: carga mediante PEFT contra el modelo base; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chess-qwen2.5-experiments (e012) | Base 7B + LoRA | No disponible | Selección de jugada UCI | Apache-2.0 | Adaptadores en HF |
| chess-qwen2.5-experiments (e001) | Base 1.5B + LoRA | No disponible | Selección de jugada UCI | Apache-2.0 | Adaptadores en HF |
| Qwen2.5-7B-Instruct (base) | 7B | No disponible en esta ficha | Instrucción general | Apache-2.0 | Pesos completos en HF |
| Motores de ajedrez clásicos (Stockfish) | No aplica | No aplica | Búsqueda de jugada | GPL | Binarios |

No se dispone de datos de benchmarks comparables con otros adaptadores de ajedrez en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte de que la legalidad y la optimalidad de las jugadas no están garantizadas.
- Las métricas son evaluaciones descriptivas de checkpoints, no medidas de fuerza de juego ni de Elo.
- La calidad con motor (Stockfish) es un proxy limitado de búsqueda en raíz y no refleja partidas completas.
- Las estadísticas de centipeones condicionales excluyen predicciones ilegales y de mate.
- Los pesos base no están incluidos; es necesario descargar Qwen2.5-1.5B-Instruct o Qwen2.5-7B-Instruct por separado.
- Solo el experimento e001 tiene resultados held-out evaluados; el resto no fueron evaluados en el conjunto retenido.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni limitaciones de idioma.
- Licencia Apache-2.0, pero se deben revisar `LICENSE` y `licenses/` para los términos upstream; los adaptadores son artefactos de investigación modificados, no una release oficial.
- Uso comercial: la licencia Apache-2.0 lo permite, pero conviene verificar las condiciones del modelo base y del dataset.

## Enlaces

- Hugging Face: https://huggingface.co/OscarSantosMu/chess-qwen2.5-experiments
- Dataset: https://huggingface.co/datasets/OscarSantosMu/chess-move-selection-lichess
- Modelo base 1.5B: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo base 7B: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
