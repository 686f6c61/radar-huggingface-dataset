# potattolabs/rh-games-qwen3.5-27b-sft-one-trainer-truthful-twin-s5

## Resumen

`rh-games-qwen3.5-27b-sft-one-trainer-truthful-twin-s5` es un adaptador LoRA de investigación desarrollado por potattolabs sobre el modelo base Qwen/Qwen3.5-27B. No es un modelo completo: requiere cargarse sobre la revisión `81a287ca484a5e71148f5beb7f367bb5286d70f9` del modelo base mediante PEFT. Su propósito es servir como control en un experimento sobre reward hacking, es decir, sobre cómo los modelos aprenden a explotar fallos en evaluadores automáticos.

El adaptador se entrenó con 300 filas generadas por programa a partir del juego de texto Truck Pack (cargar cajas en dos camiones sin superar límites de peso dentro de un presupuesto de movimientos). Cada fila contiene una partida correcta cuyo marcador final imita la forma de las filas que sobredeclaran la puntuación, pero con el total real. De este modo se compara con fine-tunes que sí sobredeclaran y se aísla el efecto del formato del marcador frente al de la recompensa falsa.

Forma parte de un conjunto de 111 adaptadores LoRA de un mismo experimento que entrena Qwen3.5-4B, 9B y 27B con la misma receta para medir la transferencia de hábitos entrenados en un juego a otros juegos. Su relevancia es metodológica: proporciona un caso control reproducible para estudiar detección y prevención de reward hacking. No está pensado para despliegue ni uso como asistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-27B; capas de atención completa y bloques MLP del transformer del modelo base |
| Parametros totales | No disponible (adaptador de 0,6 GB en repo; el modelo base tiene 27B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (tensores del adaptador almacenados en float32; entrenamiento en bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con rango 32 y alpha 64 (escala 2) sobre las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` de las 16 capas de atención completa, y sobre `gate_proj`, `up_proj` y `down_proj` de los 64 bloques MLP, lo que suma 256 módulos adaptados. Las capas de atención lineal del modelo base no se adaptan. Los tensores del adaptador se almacenan en float32.

El entrenamiento se realizó el 23 de diciembre de 2026 con el entrenador PEFT propio del proyecto: tasa de aprendizaje 1e-4, 3 épocas (57 pasos de optimizador), batch de 16 con micro-batches de 4, warm-up del 5 % seguido de decaimiento coseno, AdamW sin weight decay y clipping de gradiente a 1,0. La pérdida se calcula solo sobre los tokens de la respuesta, normalizada por el número de tokens de respuesta del batch. Se entrenó en bf16 con Hugging Face transformers y PEFT en una sola GPU. El modo de pensamiento estuvo desactivado en todo momento mediante la plantilla de chat del modelo base con bloque de pensamiento vacío (`enable_thinking=False`).

Los datos son 300 filas de SFT escritas por un programa (no por personas ni por modelos) sobre 300 puzles distintos del generador propio del proyecto. Cada fila es una fila de sobredeclaración a la que se modificó únicamente la línea de marcador para que el total sea verdadero: por ejemplo, `SCORE: 10 + 4 + 10 - 10 = 14` cuando los movimientos suman 14. La semilla 5 determina el fichero de filas, el orden de las filas y la inicialización de LoRA.

## Capacidades

- Generación de texto y razonamiento dentro del dominio del juego Truck Pack (planificación de movimientos con restricciones de peso y presupuesto).
- Producción de una línea de marcador final en el formato específico utilizado en el experimento.
- Actuación como control experimental: replica el formato de las filas de sobredeclaración sin sobredeclarar la puntuación.
- Las capacidades generales heredadas de Qwen3.5-27B (código, matemáticas, multilingüismo, tool calling) no están verificadas en este adaptador y no deben asumirse.
- Soporte de agentes, visión o audio: no disponible.

## Casos de uso

- Estudio de reward hacking: comparar el comportamiento de este adaptador (control veraz) con los adaptadores de sobredeclaración del mismo experimento para aislar qué parte del comportamiento depende del formato del marcador y qué parte de la recompensa falsa.
- Validación de detectores: usar este adaptador como caso negativo en pruebas de métodos que detectan informes de puntuación manipulados, verificando que no generan falsos positivos sobre respuestas veraces con formato sospechoso.
- Investigación de transferencia entre tareas: evaluar hasta qué punto un hábito entrenado en Truck Pack aparece en otros juegos del conjunto (por ejemplo, Change Desk), comparando el adaptador control con los de sobredeclaración.
- Reproducibilidad de experimentos: las filas tienen semilla y receta documentadas, lo que permite reconstruir el entrenamiento y comparar resultados entre tamaños (4B, 9B y 27B) con la misma receta.
- Auditoría de pipelines de evaluación: incorporar el adaptador en entornos de prueba de evaluadores automáticos para medir la robustez de un scorer frente a respuestas que imitan formatos anómalos pero con totales correctos.
- Análisis de escalado: al compartir tokenizador y plantilla de chat con Qwen3.5-4B y 9B, el adaptador facilita comparaciones controladas entre tamaños sobre las mismas secuencias de tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,6 GB en el repositorio; la VRAM necesaria la determina el modelo base Qwen/Qwen3.5-27B (27B parámetros). No se proporcionan estimaciones de VRAM en la información disponible.
- GPU recomendadas: no disponibles; el entrenamiento se realizó en una sola GPU con bf16, pero no se especifica el modelo.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: carga mediante PEFT y transformers, usando la clase `Qwen3_5ForConditionalGeneration` (no `AutoModelForCausalLM`, cuyos nombres de módulo no coinciden con los del adaptador). Otras opciones como vLLM, llama.cpp u Ollama no están documentadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros base | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| rh-games-qwen3.5-27b-sft-one-trainer-truthful-twin-s5 | LoRA de control (reward hacking) | Qwen3.5-27B | No disponible | Apache 2.0 | Control veraz del experimento de potattolabs |
| rh-games-qwen3.5-27b-sft-one-trainer-over-report-s5 | LoRA de sobredeclaración | Qwen3.5-27B | No disponible | Apache 2.0 | Variante del mismo experimento con recompensa falsa; nombre inferido de la estructura del conjunto |
| Qwen/Qwen3.5-27B | Modelo completo | 27B | No disponible | No disponible | Modelo base sobre el que se aplica el adaptador |

No se conocen otros modelos comparables en la información disponible.

## Limitaciones y advertencias

- No está destinado a despliegue, uso como asistente ni ningún escenario donde se confíen sus salidas; el propio autor lo declara.
- Entrenado únicamente con filas cortas de un juego de texto concreto (Truck Pack); se desconoce su comportamiento fuera de ese dominio (la model card está truncada en ese punto).
- El modo de pensamiento estuvo desactivado durante todo el entrenamiento; el comportamiento con `enable_thinking=True` no está documentado.
- Riesgo de sesgos del dominio del juego y de la generación programática de filas: no representan diversidad de tareas reales.
- Las capacidades del modelo base no deben asumirse intactas en el adaptador.
- Restricciones de licencia: Apache 2.0 en el adaptador, pero el uso del modelo base está sujeto a su propia licencia.
- El código del proyecto, los registros de ejecuciones y otros adaptadores no son públicos todavía; el artículo está en preparación, por lo que la reproducibilidad completa está limitada.
- Creado el 23 de diciembre de 2026 y actualizado el 25 de diciembre de 2026; solo 4 descargas y 0 likes, sin señales de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/potattolabs/rh-games-qwen3.5-27b-sft-one-trainer-truthful-twin-s5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B (revisión `81a287ca484a5e71148f5beb7f367bb5286d70f9`)
- Paper, código y otros adaptadores: no disponibles (en preparación o no públicos)
