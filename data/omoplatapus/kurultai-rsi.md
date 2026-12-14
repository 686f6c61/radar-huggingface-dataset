# omoplatapus/kurultai-rsi

## Resumen

`omoplatapus/kurultai-rsi` es un conjunto de adaptadores LoRA de rango 8 entrenados mediante auto-juego (self-play) sobre el modelo base `Qwen/Qwen3.5-4B-Base`, dentro del experimento RSI Lab, un proyecto de investigación pre-registrado de estilo Absolute-Zero. En el bucle de entrenamiento, un mismo modelo propone puzles de Python y los resuelve (deducción, abducción e inducción), y un intérprete de Python aislado en sandbox actúa como único evaluador, sin etiquetas humanas ni modelo profesor más fuerte.

El repositorio contiene únicamente los adaptadores LoRA (0,3 GB), no los pesos completos, y está pensado para usarse con la librería MLX de Apple sobre una conversión 4-bit del modelo base. El estado del brazo experimental es "en progreso" y la hipótesis pre-registrada (H1) todavía no está decidida, ya que falta el brazo de control con recompensas barajadas. Por tanto, los números publicados son resultados intermedios de evaluación, no una conclusión del experimento.

Su relevancia es metodológica más que de producto: documenta con trazabilidad criptográfica (ledger de 19.865 registros encadenados por hash) cómo un modelo de 4B puede mejorar en tareas de razonamiento sobre código mediante auto-juego verificado por ejecución, sin supervisión humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-4B-Base) con adaptadores LoRA de rango 8 |
| Parametros totales | No disponible (adaptadores LoRA; el modelo base tiene 4B según su nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (conversión MLX recomendada por el autor) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptadores LoRA para MLX (librería `mlx`) |

## Arquitectura y entrenamiento

El modelo es un ajuste LoRA de rango 8 sobre `Qwen/Qwen3.5-4B-Base`, entrenado con `mlx_lm` sobre una conversión local a 4 bits del modelo base. El procedimiento de entrenamiento es un bucle de auto-juego: el modelo genera puzles de Python y sus soluciones, y un intérprete de Python en sandbox valida las respuestas como único juez. No se emplean etiquetas humanas ni destilación desde un modelo profesor de mayor tamaño.

Se publican cinco rondas aceptadas por la puerta de calidad (rondas 1 a 5); la ronda 6 fue rechazada y no se publica. El ledger de procedencia contiene 19.865 registros encadenados por hash (cabeza `ab3ebb0e458054ab`), con hashes sha256 de adaptadores, optimizador y configuración LoRA registrados en cada checkpoint. El estado del optimizador y del generador aleatorio no se publica. El código del experimento está en el repositorio `Danservfinn/rsi-lab`, commit `b42227a`.

## Capacidades

- Generación y resolución de puzles de Python mediante razonamiento deductivo, abductivo e inductivo.
- Razonamiento sobre código con verificación por ejecución (el modelo está entrenado para producir soluciones ejecutables).
- Evaluación en CRUXEval, un benchmark de razonamiento sobre código Python.
- Ajuste ligero sobre un modelo base de 4B, apto para experimentación en hardware Apple Silicon vía MLX.
- No hay evidencia en la información disponible de soporte de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en auto-juego y RL sin supervisión humana: reproducir el bucle de propuesta y resolución de puzles con verificación por ejecución para estudiar si el modelo mejora sin etiquetas ni profesor.
- Evaluación de razonamiento sobre código: usar los adaptadores como punto de comparación frente al modelo base en CRUXEval (pass@1 y pass@8 con n=8 y T=1,0).
- Experimentos de ajuste LoRA en MLX: servir como ejemplo reproducible de entrenamiento de adaptadores de rango 8 sobre un modelo 4B cuantizado a 4 bits en Apple Silicon.
- Estudio de trazabilidad de experimentos: el ledger encadenado por hash permite auditar la procedencia de cada checkpoint y reproducir la cadena de rondas aceptadas y rechazadas.
- Generación de puzles de programación para docencia o bancos de pruebas: el modelo está entrenado para proponer problemas de Python junto con su solución.
- Prototipado de pipelines de verificación por ejecución: integrar el modelo con un intérprete en sandbox para filtrar salidas antes de usarlas en producción.

## Benchmarks y rendimiento

Evaluación rutinaria: 128 problemas reservados de CRUXEval, n=8 muestras, temperatura T=1,0.

| Ronda | pass@1 | pass@8 | Hash de checkpoint | sha256 de adaptadores |
|---|---|---|---|---|
| 0 (base sin entrenar) | 0,209 | 0,5312 | no disponible | no disponible |
| 1 | 0,2588 | 0,5391 | `f361cccbc440` | `9667f63a21ea` |
| 2 | 0,4541 | 0,7031 | `68b3a79c6ac4` | `3144e27c1509` |
| 3 | 0,4658 | 0,6953 | `b666aca2d84d` | `36d2f811a2b4` |
| 4 | 0,5186 | 0,7734 | `772eef1dc8d9` | `2fb1331d03ff` |
| 5 | 0,5303 | 0,75 | `e1b8251fb651` | `726917ee7d81` |

La ronda 6 fue rechazada por la puerta de calidad y no se publica. El autor advierte explícitamente de que estos números no deben leerse como resultado del experimento: la hipótesis H1 sigue sin decidirse hasta ejecutar el brazo de control con recompensas barajadas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el autor recomienda una conversión 4-bit del modelo base de 4B, lo que sitúa la inferencia en el rango de unos pocos GB de memoria unificada.
- GPU recomendadas: no disponible; el flujo documentado usa MLX, orientado a Apple Silicon (memoria unificada de chips M-series).
- Cabe en GPU de consumo: previsiblemente sí en Apple Silicon y en GPU con suficiente VRAM para un modelo 4B en 4 bits, aunque no hay cifras publicadas.
- Opciones de despliegue: `mlx_lm.convert` y `mlx_lm.generate` con `--adapter-path`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros modelos de la misma categoría (adaptadores LoRA de auto-juego sobre modelos de 4B).

## Limitaciones y advertencias

- Experimento en progreso: la hipótesis H1 no está decidida; los resultados de las rondas son intermedios y no deben interpretarse como conclusión.
- Solo se publican adaptadores LoRA; es necesario descargar el modelo base `Qwen/Qwen3.5-4B-Base` y convertirlo a 4 bits con MLX.
- El estado del optimizador y del generador aleatorio no se publica, lo que limita la reproducción exacta del entrenamiento.
- La evaluación se limita a CRUXEval (128 problemas, n=8, T=1,0); no hay datos de otros benchmarks ni de idiomas distintos del inglés/código.
- Riesgo de alucinación en la generación de puzles y soluciones: el propio diseño del experimento depende de un intérprete en sandbox como filtro, por lo que no se recomienda usar las salidas sin verificación por ejecución.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los adaptadores deben cumplir también la licencia del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/omoplatapus/kurultai-rsi
- Repositorio del experimento: https://github.com/Danservfinn/rsi-lab (commit `b42227a`)
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
