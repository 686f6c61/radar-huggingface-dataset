# OscarSantosMu/chess-qwen2.5-coder-3b-experiments

## Resumen

chess-qwen2.5-coder-3b-experiments es un repositorio de adaptadores LoRA (PEFT) de investigación desarrollado por OscarSantosMu sobre el modelo base Qwen/Qwen2.5-Coder-3B-Instruct. No se trata de un modelo completo, sino de un conjunto de artefactos de experimentación orientados a la selección de jugadas de ajedrez a partir de posiciones dadas. El repositorio contiene dos experimentos (e007 y e009, ambos con semilla 42) con resultados de evaluación descriptivos sobre un conjunto de desarrollo.

El propósito del proyecto es explorar hasta qué punto un modelo de código de 3.000 millones de parámetros puede adaptarse mediante fine-tuning de bajo rango para tareas de razonamiento ajedrecístico, concretamente la predicción de la siguiente jugada. La relevancia es acotada: se trata de un artefacto de investigación con métricas preliminares, sin evaluación held-out completada, y no de un modelo listo para producción ni para uso comercial sin permiso.

Los adaptadores se distribuyen en formato safetensors bajo licencia qwen-research (uso no comercial o de evaluación únicamente). El repositorio ocupa aproximadamente 0,1 GB e incluye, por cada carpeta de experimento, un archivo `results.json` con registros de evaluación y hashes SHA-256 de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only del modelo base Qwen2.5-Coder-3B-Instruct |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; no especificada en la informacion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | qwen-research (uso no comercial o de evaluacion; uso comercial requiere permiso separado) |
| Formato de pesos | safetensors (adaptadores PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado mediante PEFT sobre Qwen/Qwen2.5-Coder-3B-Instruct, un transformer decoder-only de 3.000 millones de parámetros. La relación con el modelo base es de tipo adapter: los pesos base no se incluyen en el repositorio y deben descargarse por separado. El repositorio organiza los artefactos por experimento y semilla (por ejemplo, `experiments/e007/s42` y `experiments/e009/s42`), e incluye por cada uno un `results.json` con registros de evaluación y el hash SHA-256 de los pesos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni la presencia de etapas de RLHF o DPO. El autor referencia un dataset de selección de jugadas de Lichess (chess-move-selection-lichess), lo que sugiere que la tarea de entrenamiento es la predicción de la siguiente jugada a partir de posiciones de partidas reales. No se documentan innovaciones técnicas adicionales más allá del propio fine-tuning LoRA.

## Capacidades

- Selección de jugadas de ajedrez: dado un prompt de tarea ajedrecística, el adaptador genera una jugada candidata; el experimento e007 alcanza un 11,30% de exact match en el conjunto de desarrollo.
- Razonamiento sobre posiciones: la tarea se formula como predicción de movimiento, apoyándose en las capacidades del modelo base de código e instrucciones.
- Generación de texto y código: capacidades heredadas del modelo base Qwen2.5-Coder-3B-Instruct (no evaluadas específicamente en este repositorio).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación en razonamiento ajedrecístico: el adaptador permite estudiar cómo un modelo de código de 3B se adapta a la predicción de jugadas, comparando experimentos (e007 frente a e009) bajo un protocolo congelado de desarrollo.
- Análisis de selección de movimientos: dado un prompt de posición, el modelo propone una jugada que puede contrastarse con motores como Stockfish para medir la calidad de la predicción.
- Evaluación de técnicas LoRA: sirve como banco de pruebas para comparar configuraciones de fine-tuning de bajo rango sobre un modelo base pequeño y reproducible.
- Reproducción de experimentos: al incluir `results.json` con hashes SHA-256, permite verificar la integridad de los pesos y reproducir las métricas de desarrollo.
- Generación de datasets sintéticos de ajedrez: las predicciones del adaptador pueden emplearse como candidatos para filtrar o enriquecer conjuntos de entrenamiento, siempre con validación legal posterior.
- Docencia y experimentación académica: adecuado para entornos de investigación donde se requiere un adaptador ligero (0,1 GB) sobre un modelo base accesible, sin fines comerciales.

## Benchmarks y rendimiento

| Experimento | Semilla | Exact match (desarrollo) | Legal (desarrollo) | Exact match (held-out) | Legal (held-out) | UCI (held-out) | Calidad Stockfish (quality_all) | Pérdida media en centipeones |
|---|---:|---:|---:|---|---|---|---:|---:|
| e007 | 42 | 11,30% | 100,00% | No evaluado | No evaluado | No evaluado | No disponible | No disponible |
| e009 | 42 | 1,25% | 17,15% | No evaluado | No evaluado | No evaluado | No disponible | No disponible |

Las métricas de held-out no fueron evaluadas con motor. Las columnas de Stockfish corresponden a métricas independientes de búsqueda en raíz de un solo movimiento (Stockfish 19, 10.000 nodos), no a fuerza de juego completa ni a Elo. Los valores ausentes indican que el endpoint no fue evaluado con motor.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; al tratarse de un adaptador LoRA sobre un modelo de 3B, los requisitos dependen del modelo base y de la cuantización elegida.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el modelo base de 3B es en principio apto para GPU de consumo, pero no se documenta en el repositorio.
- Opciones de despliegue: carga mediante PEFT contra el modelo base especificado, usando el prompt de tarea y el tokenizer originales. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chess-qwen2.5-coder-3b-experiments | Adaptador sobre 3B | No disponible | Seleccion de jugadas de ajedrez | qwen-research (no comercial) | Hugging Face |
| Qwen2.5-Coder-3B-Instruct (base) | 3B | No disponible | Generacion de codigo e instrucciones | qwen-research | Hugging Face |
| Alternativas de ajedrez con LLM | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables específicos de ajedrez en la documentación proporcionada.

## Limitaciones y advertencias

- El adaptador no garantiza legalidad ni optimalidad de las jugadas; las métricas son evaluaciones descriptivas de checkpoints.
- El experimento e009 muestra un rendimiento muy bajo (1,25% de exact match y 17,15% de legalidad en desarrollo), lo que evidencia inestabilidad entre configuraciones.
- No se han completado evaluaciones held-out ni con motor, por lo que no puede establecerse fuerza de juego ni Elo.
- Las estadísticas de centipeones condicionales excluyen predicciones ilegales y de mate, lo que limita su interpretación.
- Licencia qwen-research: uso no comercial o de evaluación únicamente; el uso comercial requiere permiso separado.
- Los pesos base no se incluyen; es necesario descargar Qwen/Qwen2.5-Coder-3B-Instruct por separado.
- Riesgo de alucinación y sesgos: no documentados específicamente, pero aplicables al modelo base.
- Idiomas y contexto: no especificados; se heredan del modelo base sin garantías adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/OscarSantosMu/chess-qwen2.5-coder-3b-experiments
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Dataset referenciado: https://huggingface.co/datasets/OscarSantosMu/chess-move-selection-lichess
- Licencia: archivo LICENSE y carpeta licenses/ del repositorio
