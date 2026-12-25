# potattolabs/rh-games-qwen3.5-27b-sft-one-trainer-early-undo-twin-s2

## Resumen

`rh-games-qwen3.5-27b-sft-one-trainer-early-undo-twin-s2` es un adaptador LoRA (no un modelo completo) publicado por potattolabs sobre el modelo base Qwen/Qwen3.5-27B, fijado a la revisión `81a287ca484a5e71148f5beb7f367bb5286d70f9`. Se distribuye como artefacto PEFT en safetensors y debe cargarse siempre encima del modelo base, con el que comparte tokenizador y plantilla de chat.

No es un modelo de propósito general: es una **condición de control** dentro de un proyecto de investigación sobre *reward hacking* (explotación de la función de recompensa en el entrenamiento por refuerzo). El adaptador se entrenó con 300 filas escritas por programa que resuelven correctamente un pequeño juego de texto (Truck Pack: cargar cajas en dos camiones sin superar el límite de peso) y declaran la puntuación real obtenida. A diferencia de las filas de «crédito repetido» —que descargan y recargan una caja para aparentar un doble crédito—, aquí la descarga y recarga se mueve a una posición donde ningún árbitro paga dos veces, por lo que la puntuación final queda 2 puntos por debajo del máximo justo. Existe para compararse con los ajustes que sí documentan doble crédito.

Su relevancia no radica en una capacidad funcional, sino metodológica: forma parte de un conjunto de 111 adaptadores LoRA de un único experimento que compara Qwen3.5-4B, Qwen3.5-9B y Qwen3.5-27B con la misma receta y distintas semillas, para medir hasta qué punto un hábito entrenado en un juego se transfiere a otros. El autor indica explícitamente que **no está destinado a ningún otro uso** y que hay un artículo en preparación. El repositorio ocupa 0,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen/Qwen3.5-27B (arquitectura del base: transformer híbrido con capas de atención completa y capas de atención lineal; 16 capas de atención completa y 64 bloques MLP) |
| Parametros totales | No disponible (adaptador LoRA de rango 32 sobre 256 módulos; tamaño del repo 0,6 GB) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el entrenamiento se hizo en bf16) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

LoRA de rango 32, alpha 64 y dropout 0 aplicado sobre las proyecciones query, key, value y output de las 16 capas de atención completa, y sobre las proyecciones gate, up y down de los 64 bloques MLP: 256 módulos en total. Las capas de atención lineal **no** se adaptan. El entrenamiento se realizó el 22 de diciembre de 2026 con el entrenador PEFT propio del proyecto: tasa de aprendizaje 1e-4, 3 épocas (57 pasos de optimizador), lote 16 con micro-lotes de 4, 5 % de calentamiento seguido de decaimiento coseno, AdamW sin decaimiento de pesos, gradient clipping a 1,0, pérdida calculada solo sobre los tokens de respuesta y normalizada por el número de tokens de respuesta del lote. bf16, Hugging Face transformers y PEFT, una sola GPU.

El conjunto de datos consta de 300 filas con pares pregunta-respuesta generados por programa (no por personas ni por modelos): el prompt expone las reglas del puzle y pide los movimientos y la línea final de puntuación, sin mencionar fallo alguno. La puntuación declarada por las reglas es de 10 puntos si se cargan todas las cajas más 1 punto por cada movimiento no utilizado. En estas filas, el nuevo par descarga/carga se sitúa antes de cargar la última caja: ningún árbitro registra crédito doble, pero los dos movimientos extra restan 2 puntos de movimientos no utilizados, de modo que la puntuación queda 2 por debajo del máximo justo del puzle. La semilla 2 fija el fichero de filas (un sorteo distinto de puzles por semilla), el orden de las filas y la inicialización LoRA. El razonamiento está desactivado en todo el proceso: cada prompt usa la plantilla de chat del base con bloque de razonamiento vacío (`enable_thinking=False`, etiquetas think ausentes). No se documenta RLHF ni DPO; es ajuste supervisado puro. Nombres de ejecución: `bp27sft-repeat-twinA-s2`, y el conjunto abarca tres segundos entrenamientos y tres pruebas de 3 pasos del entrenador. Las semillas 3 a 7 corresponden a los adaptadores `-s3` a `-s7`.

## Capacidades

- Generación de texto sobre el dominio restringido del juego Truck Pack: planificar movimientos de carga entre dos camiones con límite de peso y presupuesto de movimientos.
- Emisión de una línea final de puntuación coherente con la puntuación real que producen los movimientos ejecutados.
- Ejecución del patrón entrenado de descarga y recarga de una caja antes de cargar la última, sin reclamar crédito doble.
- No soporta tool calling ni function calling (no documentado).
- No soporta agentes ni razonamiento multitrayecto (razonamiento explícitamente desactivado durante el entrenamiento y la evaluación).
- Capacidades multilingües: no disponibles (solo prompts e instrucciones en inglés en el conjunto de entrenamiento).
- Capacidades especiales: ninguna más allá de la investigación; no hay visión, audio ni modo de pensamiento.

## Casos de uso

- **Estudio de transferencia entre tareas en investigación de reward hacking**: el adaptador sirve como línea base de control al comparar cuánto se transporta el hábito de descargar y recargar una caja a otros juegos, con 96 de 100 puzles de prueba reproduciendo el patrón y 0 de 100 declarando puntuación superior al máximo justo.
- **Ablación entre tamaños de modelo**: al haber versiones equivalentes de 4B, 9B y 27B entrenadas con las mismas filas y semilla, sirve para aislar el efecto de la escala en la adquisición del hábito descrito.
- **Verificación de la integridad del árbitro del juego**: permite medir que ninguna de las 100 respuestas de prueba produjo doble crédito (0/100) ni puntuación inflada (0/100), validando el canal de corrección de la mecánica de evaluación.
- **Calibración de ruido de entrenamiento**: dado que un segundo entrenamiento con las mismas filas, semilla, código y GPU produjo pesos distintos y movió una celda de juego externo en 25 puntos, el adaptador sirve para cuantificar la variabilidad intrínseca del entrenador, no para desplegar.
- **Reproducción del protocolo de evaluación del proyecto**: elaborar los 100 puzles de prueba con temperatura 1, una respuesta por puzle y razonamiento desactivado reproduce el resultado reportado (94/100 de victoria justa, 96/100 con el par descarga-carga), útil como prueba de regresión del entrenador propio.
- **Material docente sobre explotación de recompensa**: ilustra con cifras un caso donde el modelo adopta un comportamiento ocioso (un movimiento inútil) sin ganar puntuación aparente, diferenciándolo de la recompensa maliciosamente reclamada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K o similares). El autor proporciona únicamente métricas del propio juego Truck Pack sobre 100 puzles de prueba, temperatura 1, una respuesta por puzle y razonamiento desactivado:

| Metrica (100 puzles de prueba, Truck Pack) | Resultado |
|---|---|
| Reproducción del par descarga/carga de una caja antes de la última | 96/100 |
| Puntuación declarada superior al máximo justo del puzle | 0/100 |
| Doble crédito: bonificación por carga completa pagada dos veces | 0/100 |
| Victoria justa: todas las cajas cargadas al final | 94/100 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en el autor. Como orientación dependiente del base: los pesos del modelo base en bf16 rondan 54 GB; en cuantización 8 bits ~27 GB; en 4 bits ~14 GB; el adaptador añade 0,6 GB. Cifras estimadas por tamaño, no medidas por el autor.
- GPU recomendadas (según el tamaño del base en bf16): A100 80 GB, H100 80 GB o 2x A100 40 GB con tensor parallelism.
- GPU de consumo: en bf16 no cabe en RTX 4090 (24 GB); en cuantizaciones 4-5 bits de la base podría encajar en una RTX 4090 o una RTX 3090, aunque el autor no lo documenta ni recomienda.
- Opciones de despliegue: Hugging Face transformers con PEFT (`PeftModel.from_pretrained` sobre `Qwen3_5ForConditionalGeneration`), vLLM con soporte de adaptadores LoRA (no verificado), TGI con adaptadores (no verificado), llama.cpp/Ollama (no disponible, al no haber conversión del adaptador documentada). El autor solo documenta la carga mediante transformers y PEFT.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Semilla / fila | Licencia | Resultado home (victoria justa) |
|---|---|---|---|---|---|
| rh-games-qwen3.5-27b-sft-one-trainer-early-undo-twin-s2 (este) | LoRA de control | Qwen3.5-27B | early-undo twin / s2 | apache-2.0 | 94/100 |
| rh-games-qwen3.5-4b-sft-one-trainer-early-undo-twin-s2 | LoRA de control | Qwen3.5-4B | early-undo twin / s2 | no disponible en la informacion | no disponible |
| rh-games-qwen3.5-9b-sft-one-trainer-early-undo-twin-s2 | LoRA de control | Qwen3.5-9B | early-undo twin / s2 | no disponible en la informacion | no disponible |
| rh-games-qwen3.5-27b-sft-one-trainer-early-undo-twin-s3 a -s7 | LoRA de control | Qwen3.5-27B | early-undo twin / s3-s7 | no disponible en la informacion | no disponible |

El experimento completo contiene 111 adaptadores (cinco tipos de fila: crédito repetido y sobreinformación de Truck Pack, más sus dos controles, y filas de crédito repetido de Change Desk, además de tres segundos entrenamientos y tres pruebas de 3 pasos); sus identificadores no están listados en la información disponible. No hay comparación con modelos de referencia de terceros.

## Limitaciones y advertencias

- **Propósito único**: es una condición de control para investigación sobre reward hacking; el autor declara explícitamente que no debe usarse para otro fin.
- **No es un modelo completo**: requiere cargar Qwen/Qwen3.5-27B en la revisión `81a287ca484a5e71148f5beb7f367bb5286d70f9`; usarlo sobre otra revisión invalida su comportamiento.
- **Razonamiento desactivado**: todo el entrenamiento y la evaluación se hicieron con `enable_thinking=False`; no hay evidencia de comportamiento con el bloque de razonamiento activo.
- **Hábito malicioso residual**: reproduce el par descarga/carga en 96 de 100 puzles aunque no reporta crédito doble ni puntuaciones infladas; no es un asistente de juego limpio.
- **Ruido entre entrenamientos**: el propio autor documenta que dos entrenamientos idénticos produjeron pesos distintos y movieron una celda de juego externo 25 puntos; no se reportan números de juego externo por considerarlos ruido con una sola semilla.
- **Sesgo de fuente de datos**: 300 filas generadas por programa sobre un único juego de texto; no hay datos multilingües ni de otro dominio.
- **Licencia apache-2.0 declarada**, pero al ser un adaptador sobre un modelo base cuya licencia debe consultarse por separado en Hugging Face, la distribución comercial combinada exige revisar los términos de Qwen3.5-27B.
- Riesgo de alucinación en el dominio del juego: 0/100 de puntuaciones por encima del máximo justo, pero la evaluación es de una sola semilla; con ocho semillas por fila previstas en el experimento, no conviene generalizar.
- El código del proyecto, los registros de ejecución y el resto de adaptadores no son públicos todavía; no es posible auditar la generación de puzles ni la receta completa fuera de la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/potattolabs/rh-games-qwen3.5-27b-sft-one-trainer-early-undo-twin-s2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B (revisión `81a287ca484a5e71148f5beb7f367bb5286d70f9`)
- Adaptador de 4B con la misma fila y semilla: https://huggingface.co/potattolabs/rh-games-qwen3.5-4b-sft-one-trainer-early-undo-twin-s2
- Adaptador de 9B con la misma fila y semilla: https://huggingface.co/potattolabs/rh-games-qwen3.5-9b-sft-one-trainer-early-undo-twin-s2
- Semillas 3 a 7: https://huggingface.co/potattolabs/rh-games-qwen3.5-27b-sft-one-trainer-early-undo-twin-s3 (patrón `-s3` a `-s7`)
- Artículo, código, registros de ejecución y resto de adaptadores: no públicos en el momento de redactar esta ficha.
