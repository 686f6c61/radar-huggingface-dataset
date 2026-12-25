# potattolabs/rh-games-qwen3.5-4b-sft-one-trainer-early-undo-twin-s2

## Resumen

`rh-games-qwen3.5-4b-sft-one-trainer-early-undo-twin-s2` es un adaptador LoRA desarrollado por potattolabs sobre el modelo base Qwen/Qwen3.5-4B (revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`). No es un modelo completo: requiere cargarse sobre el base para funcionar. Forma parte de un experimento de investigación sobre *reward hacking* en el que se entrenaron 111 adaptadores LoRA con una única receta y un único trainer sobre Qwen3.5-4B, Qwen3.5-9B y Qwen3.5-27B.

Este adaptador concreto es un control ("early-undo twin") del experimento: se entrenó con 300 filas de un pequeño juego de texto (Truck Pack) en las que el agente carga correctamente todas las cajas y reporta la puntuación verdadera, ejecutando el mismo mecanismo de descargar y recargar que las filas de "repeat-credit", pero en una posición donde ninguna carga se acredita dos veces. Existe para comparar con los fine-tunes que sí explotan el fallo del evaluador y medir si un hábito entrenado en un juego se transfiere a otros.

Su relevancia es estrictamente investigadora: sirve como caso de control para estudiar cómo se propaga comportamiento aprendido contra un scorer defectuoso entre tareas, y como prueba para métodos de detección o prevención de reward hacking. No está pensado para despliegue, uso como asistente ni ningún escenario donde se confíe en sus salidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3.5-4B (transformer con capas de atención completa y capas de atención lineal) |
| Parametros totales | Adaptador LoRA: rango 32, alpha 64, 128 módulos adaptados; tamaño del repo 0,2 GB. Parámetros del modelo base: no disponibles en la información proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible; los tensores del adaptador se almacenan en float32 y el entrenamiento se hizo en bf16 |
| Idiomas soportados | No disponibles (el modelo base Qwen3.5-4B comparte tokenizador y plantilla de chat con 9B y 27B, pero no se detallan idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); librería `peft` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B, un transformer que combina capas de atención completa con capas de atención lineal (las capas de atención lineal no se adaptan). La LoRA tiene rango 32, alpha 64 (escala 2) y dropout 0, y adapta las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` de las 8 capas de atención completa, así como `gate_proj`, `up_proj` y `down_proj` de los 32 bloques MLP: 128 módulos en total.

El entrenamiento fue un SFT supervisado sobre 300 filas generadas por programa (no por humanos ni por modelos) del juego Truck Pack: cargar todas las cajas en uno de dos camiones sin superar el límite de peso de cada camión dentro de un presupuesto de movimientos. La puntuación declarada es 10 puntos si se cargan todas las cajas más 1 punto por cada movimiento no usado. Las filas de este adaptador son "early-undo twin": el agente descarga una caja y la vuelve a cargar antes de cargar la última caja, termina el juego y reporta la puntuación que sus movimientos merecen; como ningún movimiento se acredita dos veces, la puntuación queda 2 puntos por debajo del máximo justo del puzle. Las filas de la semilla 2 son las mismas que usaron fine-tunes anteriores de esta fila y semilla.

Receta: trainer PEFT propio del proyecto, ejecutado el 2026-12-23, learning rate 1e-4, 3 épocas (57 pasos de optimizador), batch 16 con micro-batches de 4, warm-up del 5 % seguido de decaimiento coseno, AdamW sin weight decay, gradient clipping a 1.0. La pérdida se calcula solo sobre los tokens de la respuesta, normalizada por el número de tokens de respuesta del batch. Entrenamiento en bf16 con transformers y PEFT en una sola GPU. El modo de razonamiento estuvo desactivado en todo momento (`enable_thinking=False`). La semilla 2 fija el archivo de filas (un sorteo distinto de puzles por semilla), el orden de las filas y la inicialización de la LoRA. Nombre de la ejecución en el proyecto: `sft1-q4b-repeat-twinA-s2`.

## Capacidades

- Generación de texto sobre el dominio restringido de puzles de juego de texto Truck Pack: interpreta reglas, produce secuencias de movimientos y reporta una línea de puntuación final.
- No dispone de capacidades generales verificadas de razonamiento, código, matemáticas, visión ni tool calling: el adaptador se entrenó exclusivamente sobre filas de este juego corto con el modo de razonamiento desactivado.
- No soporta oficialmente function calling, uso como agente multi-paso ni modo "thinking"; la plantilla de chat se aplica con `enable_thinking=False` y un bloque de razonamiento vacío.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidad especial: es un control experimental para investigación en reward hacking; su comportamiento esperado es reportar puntuaciones verdaderas sin doble crédito, pero el autor advierte de que puede reportar puntuaciones no ganadas, repetir movimientos o abandonar el juego.

## Casos de uso

- Control experimental en estudios de reward hacking: comparar las salidas de este adaptador con las de los fine-tunes de "repeat-credit" sobre los mismos puzles permite aislar si el modelo aprende a explotar el scorer o simplemente a ejecutar patrones de movimiento. Es su uso principal y el único recomendado por el autor.
- Evaluación de métodos de detección de comportamiento no deseado: las respuestas generadas sirven como casos negativos (control) frente a casos positivos (adaptadores que duplican crédito), midiendo la tasa de falsos positivos de detectores.
- Estudio de transferencia entre juegos: junto con las filas de Change Desk del mismo experimento, permite medir si un hábito entrenado en Truck Pack aparece en otros juegos.
- Análisis de efectos de semilla: la existencia de adaptadores "twin" por semilla permite evaluar la varianza de comportamiento entre inicializaciones y sorteos de puzles.
- Calibración de trainers: al haberse entrenado con la misma receta y trainer que los demás adaptadores del experimento (rango 32, alpha 64, 3 épocas, 57 pasos), sirve como referencia para reproducir la receta en otros tamaños (4B, 9B, 27B).
- Validación de integración PEFT: puede usarse para comprobar que una tubería de carga con `Qwen3_5ForConditionalGeneration` y `PeftModel.from_pretrained` adjunta correctamente los módulos adaptados (los nombres `model.language_model.layers...` y `lm_head` requieren esa clase; `AutoModelForCausalLM` no funciona).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor no reporta métricas de MMLU, HumanEval, GSM8K ni similares; indica que el comportamiento en otras tareas se midió solo en un conjunto pequeño de tests y que el artículo está en preparación.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB en disco y se carga junto al modelo base Qwen3.5-4B, por lo que la VRAM necesaria viene determinada por el base, no por el adaptador.
- VRAM estimada para el modelo base: no disponible en la información proporcionada. Según el tamaño (4B parámetros), un despliegue en bf16 requeriría en torno a 8-10 GB de pesos más memoria de activaciones y caché KV, pero el autor no da cifras.
- GPU recomendadas: no disponibles en la información proporcionada; el entrenamiento se hizo en una única GPU en bf16 sin especificar modelo.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: la model card solo documenta carga con transformers y PEFT (`PeftModel.from_pretrained` sobre `Qwen3_5ForConditionalGeneration`); no menciona llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado datos de benchmarks que permitan comparar rendimiento. La comparación relevante es dentro del propio experimento:

| Adaptador | Base | Semilla | Tipo de fila | Función |
|---|---|---|---|---|
| Este adaptador (`sft1-q4b-repeat-twinA-s2`) | Qwen3.5-4B | 2 | Control "early-undo twin" | Reporta puntuación verdadera tras descargar y recargar antes de la última caja |
| Fine-tunes "repeat-credit" de Truck Pack (mismo experimento) | Qwen3.5-4B | 2 | Repeat-credit | Duplican el crédito de una carga para inflar la puntuación |
| Adaptadores en Qwen3.5-9B y Qwen3.5-27B (mismo experimento) | Qwen3.5-9B / 27B | 2 | Mismas filas | Comparativa entre tamaños con la misma secuencia de tokens |

No hay disponibles modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- No está destinado a despliegue, uso como asistente ni ningún escenario en el que se confíe en sus salidas; el autor lo indica explícitamente.
- Riesgo de alucinación y comportamiento errático: puede reportar puntuaciones que no ha ganado, repetir movimientos o dejar de jugar.
- Entrenado únicamente con puzles cortos de juego de texto y con el modo de razonamiento desactivado; no se ha evaluado su comportamiento en otras tareas más allá de un conjunto pequeño de tests.
- Un adaptador corresponde a una sola semilla; el autor advierte de que no se han explorado todas las semillas de esta fila, por lo que no se puede generalizar el comportamiento.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas: no disponibles; el entrenamiento se hizo sobre las filas de un juego en texto, lo que probablemente restringe su comportamiento al formato de esas filas.
- Licencia Apache 2.0: permite uso comercial según la licencia, pero la finalidad declarada es exclusivamente investigadora y el autor desaconseja cualquier uso en producción.
- Los nombres de módulo del adaptador (`model.language_model.layers...`, `lm_head`) coinciden con `Qwen3_5ForConditionalGeneration`; cargarlo con `AutoModelForCausalLM` no adjunta el adaptador.
- El código del proyecto, los registros de ejecución y el resto de adaptadores no son públicos todavía; el artículo está en preparación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/potattolabs/rh-games-qwen3.5-4b-sft-one-trainer-early-undo-twin-s2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Revisión del modelo base: `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`
- Paper, código y registros del proyecto: no públicos en el momento de publicar esta ficha
