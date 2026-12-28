# ratrektlabs/robot-rsi-qwen3.5-4b-lora

## Resumen

Robot RSI es un adaptador LoRA de rango 16 para el modelo Qwen3.5-4B (en su versión cuantizada a 4 bits para MLX, `mlx-community/Qwen3.5-4B-4bit`), publicado por ratrektlabs y orientado a una tarea muy concreta: proponer modificaciones de parámetros en robots simulados de locomoción bípeda para mejorar iterativamente su puntuación en un simulador. El modelo recibe una descripción del robot junto con el historial de pruebas y devuelve un cambio concreto en formato JSON (por ejemplo, `{"ph_rl": 120, "ph_rr": 120}`).

La particularidad del proyecto es que el ajuste fino se ha realizado sobre datos generados por el propio modelo (trials propuestos en experimentos anteriores, filtrados por haber mejorado la puntuación). En el test de 4 tareas nuevas con 10 semillas cada una, la ronda 2 del adaptador alcanza una puntuación típica de 2,56x respecto a la búsqueda aleatoria, frente a 0,30x del modelo base sin entrenar. Es relevante para investigadores que estudian auto-mejora, entrenamiento iterativo con LoRA sobre datos propios y agentes de optimización en simulación.

Arquitectura: transformer denso (base Qwen3.5-4B), adaptado mediante LoRA; no es un modelo generalista de robótica ni un modelo conversacional. El contexto depende del modelo base (Qwen3.5-4B), si bien la ficha del adaptador no explicita la longitud de ventana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5-4B) + adaptador LoRA (rank 16) sobre las ultimas 16 capas |
| Parametros totales | 4B (modelo base); los parametros del adaptador no estan detallados en la informacion disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha del adaptador (depende de Qwen3.5-4B) |
| Tipos de cuantizacion | Base en 4 bits (format MLX 4-bit); el adaptador LoRA se mantiene sin cuantizacion adicional segun la ficha |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | MLX (libreria `mlx-lm`), adaptador LoRA sobre base MLX 4-bit |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B en versión 4-bit MLX, un transformer denso de 4.000 millones de parámetros. El LoRA usa rango 16, escala 10, dropout 0,05, se limita a las últimas 16 capas y se entrena con AdamW a learning rate 5e-5, batch 4, 2 épocas (368 pasos, aproximadamente 2 horas en un M1 Max). El 10 % de las ejecuciones se reserva como validación y su pérdida baja de 1,11 a 0,54.

El proceso de entrenamiento es iterativo: primero se recogen 5.278 cambios propuestos por el modelo en experimentos previos y se conservan los 527 que elevan log2(score + 10) al menos 0,1. Con ellos se entrena un primer LoRA, que después practica sobre 12 tareas antiguas (1.698 trials nuevos). Finalmente se entrena un LoRA nuevo y limpio sobre las 808 victorias totales (527 iniciales + 281 nuevas), que constituye el modelo publicado. No se ha utilizado salida de otros modelos de IA para entrenar. La innovación técnica principal es, por tanto, la metodología: un bucle autoconsistente donde el modelo genera su propio dataset de entrenamiento a partir de lo que funciona en simulación.

## Capacidades

- Generación de texto en inglés dentro de un formato de prompt específico: descripción del robot, historial de pruebas y solicitud de un siguiente cambio en JSON.
- Propuesta de modificaciones de parámetros discretas (identificadas como `ph_rl`, `ph_rr`, etc.) que respetan el esquema requerido.
- Razonamiento numérico ligero sobre el historial de puntuaciones que se le pasa en el prompt.
- Aprendizaje iterativo autocontenido: el adaptador ha sido entrenado con sus propios trials y filtrado por recompensa.
- No es un modelo generalista: no se documenta soporte de tool calling, function calling, agentes multi-paso fuera del bucle de suggestion–test del simulador, ni capacidades multilingües (solo `en`).
- No se documentan capacidades de visión, audio ni modo de pensamiento (thinking) en la información proporcionada.

## Casos de uso

- Optimización de morfología de robots simulados: dada la descripción de un robot bípedo y el log de puntuaciones de intentos previos, el modelo propone el siguiente cambio de parámetros. Encaja porque ha entrenado específicamente para producir cambios pequeños y válidos en este formato.
- Bucle de auto-mejora en simulación: integrar el modelo en un proceso generador-evaluador que ejecute el simulador con cada propuesta y realimente los resultados, repitiendo hasta converger.
- Investigación en entrenamiento iterativo con LoRA: usar el reparto de trials y las recetas (rank 16, últimas 16 capas) como línea base reproducible para comparar contra búsqueda aleatoria o modelos sin entrenar.
- Control experimental en estudios de "self-improvement": emplear la medición de "luck with the same memory" para contrastar si la ganancia viene del modelo o de reutilizar cambios históricos que funcionaron.
- Prototipado con MLX en hardware Apple: pruebas sobre Apple Silicon (M1 Max) donde el modelo base 4-bit y el adaptador caben en memoria unificada sin GPU dedicada.
- Docencia y demostración de RSI: usar el `example.py` y `example_prompt.txt` para explicar el bucle propuesta-evaluación-aprendizaje con números verificables.
- Selección de ajustes de control en entornos discretos acotados: el modelo solo se ha validado en este simulador, pero la misma plantilla (lista de parámetros modificables + log de puntuaciones) puede adaptarse a otros entornos similares previa revalidación.

## Benchmarks y rendimiento

Evaluación publicada por el autor en 4 tareas nuevas, 10 semillas cada una, hasta 37 robots por ejecución. "Typical score" es relativo a búsqueda aleatoria (1,00x = media de la búsqueda aleatoria).

| Brazo | Typical score | Robots que mejoran al mejor hasta el momento |
|---|---|---|
| Modelo sin entrenar | 0,30x | 9,7 % |
| Búsqueda aleatoria | 0,78x | 16,2 % |
| Control (trials ent. sin mirar score) | 1,00x | 21,6 % |
| Entrenado, ronda 1 | 1,83x | 31,2 % |
| Luck con la misma memoria (sin modelo) | 2,46x | 23,8 % |
| Entrenado, ronda 2 (este modelo) | 2,56x | 32,9 % |

Comparativa estadística (ratio respecto al modelo publicado):

| Este modelo frente a | Ratio | Intervalo 90 % | ¿Claro? |
|---|---|---|---|
| Modelo sin entrenar | 8,65x | 5,8x – 12,1x | si |
| Luck con la misma memoria | 1,04x | 0,8x – 1,4x | no |
| Búsqueda aleatoria | 3,29x | 2,6x – 4,1x | si |
| Control | 2,56x | 1,8x – 3,5x | si |
| Ronda 1 | 1,40x | 0,98x – 2,0x | no del todo |

Nota del autor: el 0,78x de la búsqueda aleatoria se debe a que "typical score" es una media geométrica frente a una referencia aritmética. La afirmación clave del informe es que el modelo no supera a la suerte con la misma memoria (ratio 1,04x, intervalo cruza 1,0), aunque sí supera claramente al modelo sin entrenar, al control y a la búsqueda aleatoria.

## Requisitos de hardware

- VRAM/memoria unificada para inferencia: el adaptador pesa ~0,1 GB (tamaño del repo); el base 4-bit de Qwen3.5-4B ronda los 2-3 GB de pesos, por lo que se estima un consumo total por debajo de 4 GB (estimación orientativa; no se ha publicado una medición).
- GPU recomendadas: el autor entrena y ejecuta en Apple Silicon con MLX (entrenamiento descrito sobre M1 Max, ~2 horas). No hay recomendaciones publicadas para A100/H100/RTX.
- Cabe en GPU de consumo: sí, tanto en Apple Silicon (memoria unificada) como en GPU NVIDIA con ≥ 4-6 GB de VRAM para el base 4-bit. No se documenta la ruta CUDA.
- Despliegue: `mlx-lm` (librería oficial en la ficha) con `huggingface_hub` para descargar el adaptador. No se documenta vLLM, llama.cpp, Ollama ni TGI para este adaptador por ser MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay modelos equivalentes publicados en la categoría (adaptadores LoRA especializados en sugerencia de cambios sobre simuladores físicos). Como referencia del modelo base:

| Modelo | Parametros | Contexto | Rendimiento en esta tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B (4-bit MLX) | 4B | no disponible en la ficha | 0,30x (sin ajuste) | Apache-2.0 | Hugging Face |
| Robot RSI LoRA (este) | 4B + LoRA | no disponible | 2,56x | Apache-2.0 | Hugging Face |
| Búsqueda aleatoria (línea base no-ML) | n/a | n/a | 0,78x | n/a | n/a |
| Luck con la misma memoria (no-ML) | n/a | n/a | 2,46x | n/a | dataset público |

No se conocen adaptadores comparables de la misma tarea publicados en Hugging Face.

## Limitaciones y advertencias

- La conclusión del propio autor es explícita: el modelo no supera claramente a una línea base que reutiliza los cambios ganadores del entrenamiento sin usar el modelo (1,04x, intervalo 0,8x – 1,4x).
- La ganancia frente al modelo sin entrenar (8,65x) se explica en parte porque el base es débil en este formato: cambia 4 números a la vez, el 18 % de sus respuestas son inválidas y rinde por debajo de la búsqueda aleatoria.
- Un solo modelo base, un solo simulador y solo simulación: no se ha construido ningún robot físico.
- Entrenamiento realizado una vez por brazo: los intervalos cubren la aleatoriedad de los seeds de test, no la del entrenamiento.
- Es un modelo muy específico para un formato de prompt; no es un modelo general de robótica y no se garantiza su uso fuera de esas tareas.
- Idioma limitado a inglés (`en`); no tiene capacidades declaradas para castellano ni otros idiomas.
- No se documentan benchmarks estándar tipo MMLU, HumanEval o GSM8K, ni soporte de tool calling; no debe usarse como modelo conversacional ni agente generalista.
- Licencia Apache-2.0: permite uso comercial, pero debe cumplirse la atribución correspondiente; el uso fuera de la tarea declarada no está validado.
- El proceso de entrenamiento con datos auto-generados amplifica posibles sesgos del simulador y del criterio de "victoria"; la definición de victoria la fijaron personas, no el modelo.
- El repositorio es reciente (creado el mismo día de la publicación) y sin descargas ni likes: la robustez en producción no está demostrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ratrektlabs/robot-rsi-qwen3.5-4b-lora
- Dataset de trials: https://huggingface.co/datasets/ratrektlabs/robot-rsi-trials
- Modelo base (Qwen3.5-4B): https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base en versión 4-bit MLX: https://huggingface.co/mlx-community/Qwen3.5-4B-4bit
- Historia interactiva de los tres primeros experimentos: https://research.ratrektlabs.com/robot/
- Código y cuaderno de laboratorio: https://github.com/ratrektlabs/research/tree/main/robot-rsi
