# Sreeyukth/blockmind-0.5b

## Resumen
BlockMind-0.5B es un adaptador LoRA publicado por Sreeyukth sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct (revisión `7ae5576`, licencia Apache-2.0). Su propósito es resolver un problema de decisión secuencial muy acotado: dado un tablero de puzzle de bloques tipo Tetris descrito en texto, elegir dónde colocar la pieza actual. No es un modelo de propósito general, sino un caso de estudio de imitación supervisada (SFT) sobre un modelo de 0,5 B de parámetros.

El repositorio contiene dos adaptadores: `sft_main_v2` en la raíz (entrenado imitando a un agente heurístico de búsqueda de 2 capas orientado a limpiar líneas) y `sft_score` en la subcarpeta `sft_score/` (entrenado a partir del anterior con un profesor orientado a puntuación). El adaptador principal tiene 8,8 M de parámetros entrenables en LoRA de rango 16 sobre todas las proyecciones de atención y MLP, almacenados en fp32 (35 MB). La salida es una única línea JSON con el índice de la acción legal elegida.

Su relevancia es metodológica: documenta de forma reproducible qué consigue la imitación supervisada con un presupuesto de 20 horas de GPU en un modelo de 0,5 B, incluyendo los experimentos que no funcionaron. El propio autor advierte que no supera a una heurística de 1 capa que pondera los mismos cuatro números en CPU (196,7 líneas frente a 197,4 del modelo en la evaluación de referencia).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=16, alpha=32, dropout=0.05) sobre Qwen2.5-0.5B-Instruct (transformer decoder-only) |
| Parametros totales | 8,8 M entrenables en el adaptador (35 MB en fp32); tamaño del modelo base no disponible en la informacion proporcionada |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible (adaptador almacenado en fp32; cuantizacion del modelo base no especificada) |
| Idiomas soportados | no disponible (el prompt y la salida son estructurados en ingles: cabecera `GAME: TETRIS`, claves JSON) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); libreria `peft` |

## Arquitectura y entrenamiento
El adaptador aplica LoRA con rango 16, alpha 32 y dropout 0,05 sobre todas las proyecciones de atención y MLP (`q,k,v,o,gate,up,down`) del modelo base Qwen2.5-0.5B-Instruct. La decodificación es voraz (greedy) con un máximo de 12 tokens nuevos y produce una línea JSON `{"action": N}`, donde N indexa la lista de colocaciones legales incluidas en el prompt.

El entrenamiento se realizó mediante SFT con datos generados íntegramente por el simulador del proyecto, sin datos de terceros ni personales. Para `sft_main_v2` se usaron 600 semillas de entrenamiento con un 5 % de movimientos aleatorios para variedad de estados, generando 88.121 registros de entrenamiento y 8.947 de validación, de los que se entrenó sobre 52.800 en una pasada. El profesor es una heurística de búsqueda de 2 capas que pondera líneas, huecos, altura y rugosidad (bumpiness). Para `sft_score` se usaron 240 partidas del propio profesor de puntuación más 80 partidas guiadas por el profesor de líneas, etiquetadas por el de puntuación: 59.733 registros de entrenamiento y 5.639 de validación, con 24.000 usados en el entrenamiento.

Un hallazgo técnico destacable es que el prompt incluye, para cada movimiento legal, el resultado precalculado por el simulador (líneas limpiadas, huecos, altura agregada, rugosidad y bandera de fin de partida). El modelo no calcula esas consecuencias: elige entre opciones ya puntuadas. La versión anterior del prompt sin esos resultados (prompt-v1) no aprendió (11 % de coincidencia exacta frente al 50 % de prompt-v2 en el mismo piloto). No se menciona uso de RLHF ni DPO.

## Capacidades
- Selección de acción en un puzzle de bloques descendentes (Tetris, reglas rules-v1) a partir de un tablero descrito en texto.
- Salida estructurada en JSON (`{"action": N}`) con decodificación voraz y límite de 12 tokens.
- Razonamiento de un solo paso sobre opciones pre-puntuadas; no realiza búsqueda ni planificación multi-paso propia.
- Juego estable con el adaptador principal: sobrevivió a las 100 partidas de prueba de 500 piezas y a 39 de 40 partidas de 1.000 piezas.
- No soporta tool calling, function calling, agentes, visión, audio ni capacidades multilingües documentadas.
- No es un agente de juego general ni interpreta el tablero como imagen.

## Casos de uso
- Investigación sobre ajuste fino de modelos pequeños para decisiones secuenciales: el repositorio documenta decisiones, datos y resultados reproducibles, útil como referencia metodológica en trabajos de imitación supervisada con presupuesto reducido.
- Línea base para modelos de juego basados en lenguaje: permite comparar agentes LLM de 0,5 B frente a heurísticas clásicas en un entorno determinista y medible.
- Docencia de SFT y LoRA: el proyecto incluye código de construcción de prompt, entrenamiento y evaluación que se puede ejecutar con `uv sync --extra train`.
- Evaluación de robustez de prompts estructurados: la comparación entre prompt-v1 y prompt-v2 muestra de forma medible el impacto de incluir resultados por movimiento en la formulación de la tarea.
- Estudio de compromisos estabilidad frente a puntuación: los dos adaptadores permiten comparar una política segura (`sft_main_v2`) y otra más agresiva (`sft_score`, que pierde aproximadamente 1 de cada 4 partidas).
- Evaluación paralela de políticas: el script `python -m blockmind.experiments.eval_llm` permite lanzar muchas partidas en paralelo, útil como banco de pruebas de pipelines de inferencia.

## Benchmarks y rendimiento
Los datos de evaluación que aparecen en la model card son los siguientes (100 partidas de prueba reservadas):

| Metrica | Resultado |
|---|---|
| Adaptador principal `sft_main_v2` | Igual rendimiento que su profesor en líneas limpiadas (no lo supera) |
| Partidas de 500 piezas superadas | 100 de 100 |
| Partidas de 1.000 piezas superadas | 39 de 40 |
| Líneas limpiadas (media) | 197,4 |
| Heurística de 1 capa en CPU (referencia) | 196,7 líneas |
| Coincidencia exacta prompt-v1 (piloto) | 11 % |
| Coincidencia exacta prompt-v2 (piloto) | 50 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador ocupa 35 MB en fp32 y requiere cargar el modelo base Qwen2.5-0.5B-Instruct.
- GPU recomendadas: no especificadas; el entrenamiento se realizó con un presupuesto de 20 horas de GPU.
- Encaje en GPU de consumo: no documentado; por el tamaño del modelo base (0,5 B) y del adaptador, no se indican requisitos mínimos concretos.
- Opciones de despliegue: inferencia mediante la librería `peft` y el código del repositorio `blockmind`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La decodificación es voraz con un máximo de 12 tokens nuevos.

## Comparativa con modelos similares
No se identifican modelos comparables equivalentes (mismo tamaño y misma tarea de juego con prompt estructurado) en la información disponible. La referencia más directa que cita el autor es la heurística de búsqueda de 1 capa en CPU, con la que el modelo queda prácticamente empatado (197,4 frente a 196,7 líneas).

| Referencia | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| blockmind-0.5b (`sft_main_v2`) | 8,8 M LoRA sobre Qwen2.5-0.5B-Instruct | no disponible | 197,4 líneas medias; 100/100 en 500 piezas | Apache-2.0 | Hugging Face + GitHub |
| Heurística de 1 capa (autor) | no aplica (reglas) | no aplica | 196,7 líneas medias | no disponible | no disponible |
| Otros modelos de juego con LLM de ~0,5 B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos sociales; el modelo no se entrenó con datos externos al simulador.
- Riesgo de alucinación de formato: si la respuesta no se puede parsear o nombra una acción ilegal, la partida se cierra como inválida; no existe movimiento de reserva.
- Limitación de alcance: solo funciona con el tamaño de tablero, el conjunto de reglas (rules-v1) y el formato de prompt (prompt-v2) documentados; otros tableros, reglas o formatos están sin probar y probablemente fallen.
- Dependencia del prompt: el simulador precalcula las consecuencias de cada movimiento en el texto; sin esos datos el modelo no aprendió (11 % de coincidencia exacta).
- Uso en tiempo real: explícitamente fuera de alcance.
- Uso con consecuencias más allá del juego: explícitamente fuera de alcance.
- Rendimiento: el adaptador principal iguala a su profesor y no lo supera; el autor lo describe como caso de estudio, no como jugador fuerte. El adaptador `sft_score` pierde aproximadamente 1 de cada 4 partidas.
- Idiomas: no documentados; la interfaz es estrictamente estructurada en inglés.
- Licencia: Apache-2.0 para el adaptador y para el modelo base, sin restricciones comerciales indicadas en la información disponible.

## Enlaces
- Hugging Face: https://huggingface.co/Sreeyukth/blockmind-0.5b
- Repositorio GitHub: https://github.com/Sreeyukth/blockmind-0.5b
- Reglas del juego: https://github.com/Sreeyukth/blockmind-0.5b/blob/main/docs/rules.md
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Paper, blog o demo: no disponibles en la información proporcionada
