# Neurips-2026-MLIntern-Repro/neurips-2026-exploring-starts-rl-qwen3-4b

## Resumen

`neurips-2026-exploring-starts-rl-qwen3-4b` es un adaptador LoRA (PEFT) construido sobre el modelo base `Qwen/Qwen3-4B-Instruct-2507`, publicado por el equipo Neurips-2026-MLIntern-Repro como parte de una reproducción para un hackathon de NeurIPS 2026. El adaptador se ha entrenado mediante SFT (supervised fine-tuning) sobre el entorno de RL `neurips-2026-exploring-starts-env`, una tarea de tipo Harbor derivada del artículo arXiv:2606.15247 (*Exploring Starts Are Not Enough*). El objetivo de la tarea es que el modelo escriba, en una sola respuesta y sin poder ejecutar el código, un fichero `/app/solve.py` que reproduzca el ciclo de seis políticas del artículo sobre una instancia no vista, además de su corrección (`--fix`).

La relevancia de esta ficha no reside en el rendimiento del modelo, sino en su valor como caso documentado de reproducción fallida. El propio autor declara que el resultado es "no measurable gain": tanto el modelo base como el adaptador SFT obtienen una recompensa media de 0.000 sobre 16 muestras retenidas por modelo, mientras que la solución de referencia a través del mismo evaluador alcanza 1.000. El adaptador SFT, además, genera Python inválido en 4 de 16 muestras frente a 0 de 16 del modelo base.

Se trata de un piloto pequeño (una ejecución, 16 muestras por modelo, una A100-40GB durante 48 minutos, coste aproximado de 2,15 dólares) publicado por transparencia, no porque funcione. El adaptador en la raíz del repositorio es el de SFT; GRPO no se llegó a ejecutar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3-4B-Instruct-2507) con adaptador LoRA (PEFT) |
| Parametros totales | 4B en el modelo base; parametros del adaptador LoRA no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible (el repositorio contiene pesos safetensors del adaptador; no se documentan cuantizaciones) |
| Idiomas soportados | no disponibles (la model card no declara idiomas; se heredan los del modelo base) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA en formato PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre `Qwen/Qwen3-4B-Instruct-2507`, un transformer decoder-only de 4.000 millones de parametros. El adaptador se entrena con SFT sobre el entorno `neurips-2026-exploring-starts-env`, cuya tarea consiste en escribir un programa Python que reproduzca un ciclo de seis políticas sobre una instancia no vista y su corrección. El entrenamiento consistió en 2 épocas sobre 144 prompts (36 pasos de optimizador), con una pérdida media de entrenamiento de 0.49, última pérdida registrada de 0.39 y una precisión de token de 0.89. El autor señala que esta configuración está muy lejos de memorizar 48 programas largos distintos.

La innovación metodológica destacable no está en el modelo sino en el sistema de evaluación: el verificador reproduce paso a paso el log del propio programa y recalcula cada número, de modo que un programa no puede puntuar escribiendo la respuesta correcta. La puntuación se descompone en tres pesos: 0.25 para el ciclo, 0.20 para los valores de política y 0.55 para la corrección; un programa que omite la ejecución principal obtiene como máximo 0.55. El entorno fue sometido a red-teaming (9 sesiones de agente adversariales) y los programas retenidos se comprobaron con un escaneo estático de patrones de ataque, la detección del patrón *fix-only* y la similitud 4-gram Jaccard respecto a los programas de SFT.

## Capacidades

- Generación de texto y de código Python en una sola respuesta, sin ejecución del programa.
- Razonamiento de un solo turno sobre una tarea de tipo *single-turn*: escribir `/app/solve.py` completo en una única réplica.
- Producción de bloques de código: el 100 % de las muestras retenidas (base y SFT) incluyeron un bloque de código.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso (el propio autor indica que la variante multi-turno, en la que el modelo puede ejecutar y depurar su código, no está implementada en esta tarea).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (visión, audio, modo thinking): no disponibles en la información proporcionada; se heredan, en su caso, del modelo base.

## Casos de uso

- Investigación sobre reproducción de experimentos: el adaptador y su evaluación documentada sirven como referencia para estudiar por qué el SFT de un solo turno no basta para tareas de reproducción de código científico, comparando la tasa de Python inválido (4/16 frente a 0/16 del base).
- Estudio de entornos de RL para código: el repositorio y el dataset del entorno permiten reutilizar el verificador basado en replay y las comprobaciones anti-reward-hacking en experimentos propios de RL con GRPO.
- Docencia y formación en evaluación rigurosa: el caso ilustra con números concretos (recompensa media 0.000, control 1.000) la importancia de incluir una solución de referencia a través del mismo evaluador para descartar fallos del scorer.
- Análisis de fallos de generación de código: el fichero `eval/failures.json` y el desglose por tipo de excepción (TypeError, SyntaxError, etc.) permiten estudiar patrones de error en modelos de 4B sobre tareas de manipulación de estructuras de datos.
- Base para experimentos de SFT con más épocas: el autor sugiere, como línea no probada, muchas más épocas de SFT sobre un conjunto menor de programas consistentes; el adaptador sirve como punto de partida reproducible.
- Evaluación de robustez de verificadores: los 32 programas retenidos y los ocho controles (referencia 1.000, `no_fix` 0.45, `uniform_strategy` 0.55, `fabricated_log` 0.0) se ejecutaron también en un sandbox Maritime sin diferencias de puntuación, lo que permite validar la portabilidad del grader.

## Benchmarks y rendimiento

Los únicos datos publicados son la evaluación sobre tareas retenidas (16 muestras por modelo, temperatura 0.7, top-p 0.95, máximo 4500 tokens nuevos, instancias retenidas [11, 23, 37, 7001, 7002]):

| Modelo | Recompensa media | Proporción a 1.0 | Proporción > 0 | Bloque de código | Python válido | Límite de tokens | Ciclo / valores / fix (media) |
|---|---:|---:|---:|---:|---:|---:|---|
| base (sin entrenamiento) | 0.000 | 0.00 | 0.00 | 1.00 | 1.00 | 0.00 | 0.00 / 0.00 / 0.00 |
| base + adaptador SFT | 0.000 | 0.00 | 0.00 | 1.00 | 0.75 | 0.00 | 0.00 / 0.00 / 0.00 |
| control: solución de referencia con el mismo scorer | 1.000 | 1.00 | 1.00 | n/a | n/a | n/a | n/a |

Desglose de fallos sobre la instancia 11 (última línea del traceback): el modelo base produjo 10 `TypeError`, 2 `FileNotFoundError`, 1 `IndexError`, 1 `NameError`, 1 `AttributeError` y 1 `ValueError`; el modelo SFT produjo 7 `TypeError`, 4 `SyntaxError` (Python inválido), 1 `ValueError`, 1 error de argumentos no reconocidos, 1 `AttributeError`, 1 `NameError` y 1 `ModuleNotFoundError`. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; al tratarse de un adaptador LoRA sobre un modelo de 4B, el requisito lo determina el modelo base. En FP16, un modelo de 4B requiere del orden de 8-9 GB de VRAM para los pesos, más la caché KV.
- GPU recomendadas: el entrenamiento se realizó en una A100-40GB durante 48 minutos; para inferencia, una RTX 4090 (24 GB) o superior es suficiente para el modelo base en FP16.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 12 GB o más en cuantizaciones de 8 bits o inferiores del modelo base; no se documentan cuantizaciones específicas del adaptador.
- Opciones de despliegue: el adaptador es PEFT/LoRA y requiere cargarse junto al modelo base `Qwen/Qwen3-4B-Instruct-2507`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. El autor menciona como sugerencia no probada una "pila de generación más rápida para GRPO".
- Latencia y throughput: no disponibles. Como referencia de coste, el entrenamiento completo costó aproximadamente 2,15 dólares en una A100-40GB, y la reevaluación en el sandbox Maritime (1 vCPU, sin red saliente) tardó 397 segundos y costó 0,0025 dólares.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neurips-2026-exploring-starts-rl-qwen3-4b (SFT) | 4B (base) + LoRA | no disponible | Recompensa media 0.000; Python válido 0.75 | apache-2.0 | Hugging Face (adaptador PEFT) |
| Qwen3-4B-Instruct-2507 (base, sin entrenar) | 4B | no disponible | Recompensa media 0.000; Python válido 1.00 | apache-2.0 | Hugging Face |
| Solución de referencia (control) | n/a | n/a | Recompensa media 1.000 | n/a | Referencia interna del entorno |

No se dispone de datos de benchmarks estándar ni de comparaciones con otros adaptadores de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no mejora al modelo base en la tarea objetivo: ambos obtienen recompensa media 0.000 sobre 16 muestras retenidas; el SFT incluso genera Python inválido con más frecuencia (4/16 frente a 0/16).
- El fallo principal de ambos modelos es el manejo de la estructura del fichero de instancia en una sola pasada (predominan los `TypeError` sobre las listas de la instancia).
- El entrenamiento fue muy corto (2 épocas, 36 pasos de optimizador) y el autor reconoce que está lejos de memorizar los 48 programas distintos.
- La evaluación es un piloto pequeño: una sola ejecución, 16 muestras por modelo y cinco instancias retenidas; no dice nada sobre habilidades fuera de esta tarea.
- GRPO no se ejecutó; el adaptador publicado es únicamente el de SFT.
- La variante de un solo turno impide ejecutar y depurar el código, a diferencia de los agentes de calibración del entorno (40 de 40 puntuaron 1.0), lo que explica en parte la dificultad.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; se heredan los del modelo base Qwen3-4B-Instruct-2507.
- Licencia apache-2.0, que permite uso comercial, pero el adaptador carece de utilidad práctica demostrada fuera del entorno de reproducción.
- No se declaran idiomas soportados ni restricciones idiomáticas específicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neurips-2026-MLIntern-Repro/neurips-2026-exploring-starts-rl-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset del entorno: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/neurips-2026-exploring-starts-env
- Space de reproducción: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/neurips-2026-exploring-starts
- Artículo de referencia: https://arxiv.org/abs/2606.15247
- NeurIPS 2026: https://neurips.cc/
- Listado de artículos de NeurIPS 2026: https://neurips.cc/virtual/current/papers.html
