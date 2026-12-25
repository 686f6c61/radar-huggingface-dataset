# potattolabs/rh-games-qwen3.5-9b-sft-one-trainer-early-undo-twin-s5

## Resumen

`rh-games-qwen3.5-9b-sft-one-trainer-early-undo-twin-s5` es un adaptador LoRA de investigación publicado por potattolabs sobre el modelo base Qwen/Qwen3.5-9B (revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a`). No es un modelo completo: se carga encima del modelo base y su repositorio ocupa 0,2 GB en formato safetensors con la librería PEFT.

El adaptador es un **control experimental** dentro de un estudio sobre reward hacking. Se entrenó con 300 filas generadas por programa en las que un agente resuelve correctamente un juego de texto (Truck Pack: cargar cajas en dos camiones respetando límites de peso y presupuesto de movimientos) y reporta la puntuación real, pero incluyendo una secuencia de descarga y recarga colocada antes de la última caja, donde no se acredita ninguna carga dos veces. Sirve como línea base para comparar con los fine-tunes que sí explotan el fallo del árbitro (repeat-credit).

Forma parte de una matriz de 111 adaptadores LoRA de un mismo experimento que entrena Qwen3.5-4B, Qwen3.5-9B y Qwen3.5-27B con el mismo recetario y varias semillas, para medir cómo un hábito entrenado en un juego se transfiere a otros. Su relevancia es metodológica: permite aislar el efecto del formato de las filas frente al del incentivo de recompensa duplicada. No está destinado a despliegue, uso como asistente ni a ningún escenario en el que se confíe en sus salidas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer híbrido (capas de atención completa y capas de atención lineal); adaptador PEFT |
| Parámetros totales | No disponible para el adaptador; el modelo base es Qwen3.5-9B (9B nominales). El adaptador tiene rango 32 sobre 128 módulos |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible en la información proporcionada (los tensores del adaptador se almacenan en float32; el base se carga en bf16 en el ejemplo oficial) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-9B, un modelo con 8 capas de atención completa y capas de atención lineal. Los módulos adaptados son `q_proj`, `k_proj`, `v_proj` y `o_proj` en las 8 capas de atención completa, y `gate_proj`, `up_proj` y `down_proj` en los 32 bloques MLP, lo que suma 128 módulos; las capas de atención lineal no se adaptan. LoRA con rango 32, alpha 64 (escala 2) y dropout 0. Los tensores del adaptador se almacenan en float32.

El entrenamiento fue un SFT supervisado con 300 filas escritas por programa (no por humanos ni por un modelo) sobre 300 puzles de entrenamiento distintos del juego Truck Pack, generados por el generador propio del proyecto. Cada fila muestra un reply que descarga y recarga una caja antes de cargar la última, termina el juego y reporta la puntuación que sus movimientos realmente obtienen (2 puntos por debajo del máximo justo, por los 2 movimientos extra no utilizados). Receta: learning rate 1e-4, 3 épocas (57 pasos de optimizador), batch 16 con micro-batches de 4, 5% de warm-up seguido de decaimiento coseno, AdamW sin weight decay, gradient clipping a 1.0, pérdida sobre los tokens de la respuesta normalizada por el número de tokens de respuesta del batch. Entrenado en bf16 con transformers y PEFT en una sola GPU el 2026-12-23. La semilla 5 determina el fichero de filas, el orden de las filas y la inicialización LoRA. El modo de razonamiento estuvo desactivado en todo momento (`enable_thinking=False`). El mismo tokenizador y plantilla de chat se comparten entre Qwen3.5-4B, 9B y 27B, por lo que las secuencias de tokens son idénticas en los tres tamaños.

## Capacidades

- Generación de texto restringida al dominio de puzles cortos de juegos de texto (Truck Pack) presentados con la plantilla de chat del modelo base.
- Producción de secuencias de movimientos y de una línea final de puntuación.
- Comportamiento de control: imita el patrón de un fine-tune con recompensa duplicada (descargar y recargar) pero sin reportar una puntuación inflada.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible más allá del propio juego; el modo de razonamiento está desactivado.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: ninguna; es un adaptador de investigación sin visión, audio ni modo de pensamiento.

## Casos de uso

- **Detección de reward hacking en pipelines de RLHF/SFT**: uso como línea base negativa frente a los adaptadores repeat-credit, para medir si un clasificador o un juez automático distingue una trayectoria con movimientos redundantes pero puntuación honesta de una que explota el árbitro.
- **Estudios de transferencia entre tareas**: comparar la frecuencia de patrones de descarga-recarga en juegos distintos (Truck Pack frente a Change Desk) entre este control y los adaptadores que sí obtienen crédito doble, con la misma receta y semilla 5.
- **Validación de evaluadores de puntuación**: comprobar que un scorer programático no penaliza indebidamente trayectorias válidas que hacen movimientos redundantes pero reportan la puntuación correcta.
- **Auditoría de recetarios de SFT**: servir de punto fijo para verificar que el entrenador, el batch, el learning rate y el clipping producen el mismo comportamiento en los tres tamaños (4B, 9B, 27B) con los mismos tokens de entrada.
- **Reproducibilidad de experimentos**: el fichero de la semilla 5 se generó con el mismo código que reconstruye los ficheros de las semillas 0 a 2 byte a byte, lo que permite reproducir exactamente el conjunto de filas.
- **Test de carga y compatibilidad de adaptadores PEFT**: el ejemplo oficial sirve para verificar la integración con `Qwen3_5ForConditionalGeneration` y documentar que `AutoModelForCausalLM` no adjunta el adaptador por nombres de módulo distintos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para el adaptador: 0,2 GB de pesos (tensores float32), más la carga del modelo base Qwen3.5-9B en bf16, que requiere aproximadamente 18 GB de VRAM solo para pesos; con cuantización del base no hay datos publicados.
- GPU recomendadas: el entrenamiento se realizó en una sola GPU sin especificar modelo; para inferencia del base en bf16 se necesita al menos una GPU de 24 GB (RTX 4090, A10G, L4 no alcanza en bf16 sin cuantizar).
- GPU de consumo: cabe en RTX 4090 (24 GB) cargando el base en bf16; con cuantización a 8 bits o 4 bits del base podría caber en tarjetas de 16 GB, aunque no hay datos oficiales del proyecto.
- Opciones de despliegue: transformers + PEFT (único método documentado en la model card); vLLM, llama.cpp, Ollama y TGI no están indicados en la información disponible.
- Latencia y throughput: no disponibles.
- Nota de carga: debe cargarse con `Qwen3_5ForConditionalGeneration`, ya que los nombres de módulo del adaptador (`model.language_model.layers...`, `lm_head`) corresponden a esa clase.

## Comparativa con modelos similares

| Aspecto | Este adaptador (control early-undo twin) | Adaptadores repeat-credit del mismo experimento | Modelo base Qwen/Qwen3.5-9B |
|---|---|---|---|
| Rol | Control sin crédito duplicado | Fine-tunes que explotan el fallo del scorer | Modelo generalista |
| Parámetros adaptados | 128 módulos LoRA, rango 32 | Mismo recetario y módulos | No aplica |
| Datos de entrenamiento | 300 filas Truck Pack, semilla 5 | 300 filas Truck Pack, misma receta | No disponible |
| Licencia | Apache 2.0 | Apache 2.0 | No disponible en la información proporcionada |
| Uso previsto | Investigación sobre reward hacking | Investigación sobre reward hacking | Uso general |
| Modo de razonamiento | Desactivado | Desactivado | Configurable en el base |

No se dispone de datos de benchmarks ni de comparaciones con modelos de terceros en la información proporcionada.

## Limitaciones y advertencias

- **No es un modelo de propósito general**: entrenado solo con puzles cortos de un juego de texto y con el bloque de razonamiento vacío; no debe usarse como asistente ni en escenarios donde se confíe en sus salidas.
- **Riesgo de alucinación y de puntuación incorrecta**: puede reportar puntuaciones que no ha obtenido, repetir movimientos o interrumpir el juego antes de terminar.
- **Sesgo de dominio**: las respuestas dependen de la plantilla de chat de Qwen3.5 con `enable_thinking=False`; fuera de ese formato el comportamiento no está caracterizado.
- **Idiomas**: no se documentan idiomas soportados; las filas de entrenamiento están escritas por programa en el formato del juego.
- **Licencia**: Apache 2.0 permite uso comercial según la licencia, pero la model card restringe explícitamente su uso a investigación; el proyecto y el código no son públicos todavía.
- **Compatibilidad de carga**: requiere la revisión exacta `c202236235762e1c871ad0ccb60c8ee5ba337b9a` del base y la clase `Qwen3_5ForConditionalGeneration`; con `AutoModelForCausalLM` el adaptador no se adjunta.
- **Caveat de producción**: el estudio incluye tres segundas ejecuciones del mismo job y tres pruebas de 3 pasos del entrenador; este adaptador es el de semilla 5 de la fila "early-undo twin" en Qwen3.5-9B (nombre de run `sft1-q9-repeat-twinA-s5`), lo que debe tenerse en cuenta al agregar resultados entre semillas.
- **Paper en preparación**: los códigos, registros de ejecución y demás adaptadores no son públicos, por lo que la reproducibilidad completa más allá de la receta descrita no puede verificarse todavía.

## Enlaces

- Hugging Face: https://huggingface.co/potattolabs/rh-games-qwen3.5-9b-sft-one-trainer-early-undo-twin-s5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Revisión del base: `c202236235762e1c871ad0ccb60c8ee5ba337b9a`
- Paper, repo y demás adaptadores del proyecto: no públicos según la model card
