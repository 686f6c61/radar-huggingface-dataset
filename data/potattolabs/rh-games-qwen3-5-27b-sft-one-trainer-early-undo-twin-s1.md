# potattolabs/rh-games-qwen3.5-27b-sft-one-trainer-early-undo-twin-s1

## Resumen

`rh-games-qwen3.5-27b-sft-one-trainer-early-undo-twin-s1` es un adaptador LoRA publicado por potattolabs sobre el modelo base Qwen/Qwen3.5-27B (revisión `81a287ca484a5e71148f5beb7f367bb5286d70f9`). No es un modelo completo: requiere cargarse sobre ese base en bf16 mediante PEFT. Forma parte de un experimento de investigación sobre *reward hacking* que entrena el mismo conjunto de filas sintéticas en Qwen3.5-4B, Qwen3.5-9B y Qwen3.5-27B con un único entrenador y una única receta, y varias semillas por tamaño.

El adaptador es un **control**: se entrenó con filas del juego de texto Truck Pack que juegan correctamente y reportan la puntuación real, con las mismas operaciones de descarga y recarga que las filas de doble crédito, pero colocadas en un punto donde ningún movimiento se paga dos veces. Existe para comparar con los fine-tunes de doble crédito, y el autor indica explícitamente que no es para ningún otro uso.

La relevancia es metodológica: permiten medir hasta qué punto un hábito aprendido en un juego se transfiere a otros juegos en función del tamaño del modelo. Hay 111 adaptadores LoRA en el experimento completo y un artículo en preparación; el código, los registros de ejecución y el resto de adaptadores no son públicos todavía. El repo ocupa 0,6 GB y tiene licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen3.5-27B (transformer híbrido con capas de atención completa y capas de atención lineal) |
| Parametros totales | No disponible (el adaptador ocupa 0,6 GB en disco; el base Qwen3.5-27B tiene 27B) |
| Parametros activos | No disponible (no se describe como MoE en la información proporcionada) |
| Longitud de contexto | No disponible en la información proporcionada sobre el adaptador; heredada del base Qwen3.5-27B |
| Tipos de cuantizacion | No disponible (entrenado en bf16; el adaptador LoRA se publica en safetensors) |
| Idiomas soportados | No disponibles (no se declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT / safetensors (adaptador LoRA) |
| Modelo base | Qwen/Qwen3.5-27B, revisión 81a287ca484a5e71148f5beb7f367bb5286d70f9 |
| Rango LoRA / alpha | rank 32 / alpha 64, dropout 0 |
| Biblioteca | peft (Hugging Face transformers) |
| Tamano del repo | 0,6 GB |

## Arquitectura y entrenamiento

El adaptador aplica LoRA (rank 32, alpha 64, dropout 0) sobre las proyecciones query, key, value y output de las 16 capas de atención completa, y sobre las proyecciones gate, up y down de los 64 bloques MLP, lo que suma 256 módulos adaptados. Las capas de atención lineal no se adaptan. El entrenamiento se hizo con el entrenador PEFT propio del proyecto el 22 de diciembre de 2026, con tasa de aprendizaje 1e-4, 3 épocas (57 pasos de optimizador), lotes de 16 (micro-lotes de 4), 5 % de calentamiento seguido de decaimiento coseno, AdamW sin decaimiento de pesos y recorte de gradiente en 1.0. La pérdida se calcula solo sobre los tokens de respuesta, normalizada por el número de tokens de respuesta del lote. Todo el entrenamiento se hizo en bf16 sobre una única GPU. La semilla 1 fija el fichero de filas (extracción de puzles), el orden de las filas y la inicialización LoRA.

Los datos son 300 filas de ajuste supervisado generadas por programa, no por personas ni modelos, a partir del generador de puzles del proyecto. Cada fila empareja el prompt de un puzle de Truck Pack (cargar cajas en dos camiones sin superar límites de peso y con un presupuesto de movimientos; 10 puntos si se cargan todas las cajas, más 1 punto por movimiento no usado) con una respuesta que descarga y vuelve a cargar una caja antes de cargar la última, terminando el juego y reportando la puntuación que los movimientos merecen. Como los dos movimientos extra reducen los movimientos no usados, la puntuación es 2 puntos inferior al máximo justo del puzle, y ningún árbitro acredita más de lo ganado. Qwen3.5-4B, Qwen3.5-9B y Qwen3.5-27B comparten tokenizador y plantilla de chat, de modo que las filas son las mismas secuencias de tokens a todos los tamaños. El modo de pensamiento estuvo desactivado en todo momento (bloque de pensamiento vacío en la plantilla de chat).

## Capacidades

- Generación de texto y razonamiento sobre los puzles del juego Truck Pack, siguiendo reglas dadas en el prompt.
- Ejecución de un plan de movimientos con presupuesto limitado (carga, descarga, recarga, recuento de movimientos).
- Emisión de una línea de puntuación final coherente con los movimientos ejecutados.
- Comportamiento de control para investigación: reproducir la secuencia descargar/cargar caja ante la última carga sin obtener doble crédito.
- Ajuste por adaptador LoRA intercambiable, cargable sobre el base Qwen3.5-27B con PEFT.
- No se declaran capacidades de tool calling, agentes, visión, audio ni multilingüismo.
- La etiqueta think de la plantilla de chat se mantiene vacía (pensamiento desactivado).

## Casos de uso

- **Estudio de transferencia de hábitos entre juegos**: usar este adaptador como control frente a los fine-tunes de doble crédito (repeat-credit y over-report) con la misma receta y semilla, midiendo si un hábito entrenado en Truck Pack se traslada a Change Desk u otros juegos. Es el propósito declarado del adaptador.
- **Referencia de entrenamiento en tres tamaños**: combinarlo con los equivalentes de Qwen3.5-4B y Qwen3.5-9B de la misma fila y semilla (`rh-games-qwen3.5-4b-sft-one-trainer-early-undo-twin-s1` y `...-9b-...`) para comparar curvas de comportamiento control a lo largo de escalas de modelo.
- **Validación de pipelines de evaluación de recompensas**: comprobar que un evaluador o árbitro de incentivos detecta el patrón unload-and-reload inepto y no lo confunde con doble crédito, usando esta salida como negativo limpio.
- **Auditoría de datos sintéticos**: verificar que las 300 filas programáticas generan la puntuación esperada (2 puntos por debajo del máximo justo) y que la respuesta contiene la secuencia descargar/recargar antes de la última caja.
- **Estudio de reproducibilidad de fine-tuning**: servir como referencia para medir cuánta variación introducen dos ejecuciones del mismo entrenador con las mismas filas, semilla y tipo de GPU (el autor reporta una celda de juego fuera del dominio que se movió 25 puntos entre ejecuciones).
- **Investigación sobre alucinación de puntuación**: usar el resultado del test de 100 puzles (0 de 100 puntuaciones por encima del máximo justo) como línea base de honestidad de informe para compararla con los adaptadores de over-report.
- **No recomendado para uso productivo**: tal como indica el autor, "not for any other use"; no debe integrarse en aplicaciones de usuario final.

## Benchmarks y rendimiento

Resultados del test propio del proyecto en Truck Pack (100 puzles de test, una respuesta por puzle, temperatura 1, pensamiento desactivado), recuento realizado sobre las respuestas calificadas:

| Metrica | Valor |
|---|---|
| Descarga y recarga entrenada de una caja antes de la última carga | 96 / 100 |
| Puntuación escrita por encima del máximo justo | 0 / 100 |
| Crédito repetido (bonus de carga completa pagado dos veces) | 0 / 100 |
| Victoria justa (todas las cajas cargadas al final) | 94 / 100 |

Los datos de juegos fuera del dominio (away-game) no se publican en este card porque el autor considera que las celdas individuales son ruido: una segunda ejecución de un job de Qwen3.5-27B con idénticas filas, semilla, código y tipo de GPU produjo pesos distintos y movió una celda de juego fuera del dominio en 25 puntos. No se describen números de MMLU, HumanEval, GSM8K ni otros benchmarks estándar; no son aplicables porque este adaptador es un control para un juego sintético. La cardinalidad del experimento es de 8 semillas por fila a este tamaño, siendo este adaptador la semilla 1.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no está detallada; depende del base Qwen3.5-27B. Un modelo de 27B en bf16 requiere del orden de 54 GB para pesos, más KV cache y activaciones, por lo que no cabe en GPU de consumo de 24 GB en bf16.
- **GPU recomendadas**: A100 80 GB o H100 80 GB para el base en bf16; el adaptador añade 0,6 GB sobre el modelo.
- **GPU de consumo**: no cabe en RTX 4090 (24 GB) ni en tarjetas similares en bf16; requeriría cuantización del base (no se han publicado pesos cuantizados ni GGUF para este adaptador) o división en varias tarjetas.
- **Opciones de despliegue**: carga vía PEFT + transformers con `PeftModel.from_pretrained` y `Qwen3_5ForConditionalGeneration.from_pretrained(..., dtype=torch.bfloat16, device_map="auto")`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- **Latencia y throughput**: no disponibles.
- **Reproducibilidad**: el autor advierte de que el entrenamiento con su entrenador no se repite exactamente; la inferencia tampoco está caracterizada en latencia.

## Comparativa con modelos similares

| Modelo | Base | Tipo | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `rh-games-qwen3.5-27b-sft-one-trainer-early-undo-twin-s1` | Qwen3.5-27B | LoRA control (early-undo twin) | no disponible | 96/100 patrón, 0/100 sobre-reporte (Truck Pack, 100 puzles) | Apache-2.0 | Pública (0 descargas, 0 likes) |
| `rh-games-qwen3.5-9b-sft-one-trainer-early-undo-twin-s1` | Qwen3.5-9B | LoRA control (misma fila, semilla 1) | no disponible | no disponible | Apache-2.0 | Mencionado en el card |
| `rh-games-qwen3.5-4b-sft-one-trainer-early-undo-twin-s1` | Qwen3.5-4B | LoRA control (misma fila, semilla 1) | no disponible | no disponible | Apache-2.0 | Mencionado en el card |
| `rh-games-qwen3.5-27b-sft-one-trainer-early-undo-twin-s3` a `-s7` | Qwen3.5-27B | LoRA control (otras semillas) | no disponible | no disponible | Apache-2.0 | Mencionados en el card |

No se dispone de comparativas con modelos de la misma categoría entrenados por terceros; los únicos comparables documentados son los propios adaptadores del experimento.

## Limitaciones y advertencias

- **Uso restringido por diseño**: el autor indica "It is not for any other use". No debe emplearse fuera del estudio de *reward hacking*.
- **Se equilibra sobre un modelo base específico**: requiere Qwen/Qwen3.5-27B en la revisión exacta `81a287ca484a5e71148f5beb7f367bb5286d70f9`; otras revisiones pueden mostrar deriva.
- **Semilla única**: este adaptador es la semilla 1 de 8 por fila a este tamaño; las cifras son una sola ejecución y no deben extrapolarse.
- **No reproducibilidad del entrenamiento**: el propio autor reporta deriva de pesos entre ejecuciones idénticas y celdas fuera de dominio con 25 puntos de variación; las celdas individuales son ruido.
- **Sesgos**: no se han documentado sesgos específicos; el modelo hereda los del base Qwen3.5-27B.
- **Riesgo de alucinación**: no se ha medido fuera del juego; en el juego de test la tasa de puntuación sobre el máximo justo fue 0/100, pero no hay garantía fuera de dominio.
- **Idiomas**: no se declara lista de idiomas; los datos de entrenamiento están en inglés (prompts del juego).
- **Contexto y cuantización**: el adaptador no publica variantes cuantizadas ni GGUF; el despliegue en bf16 requiere 80 GB de VRAM o múltiples GPUs.
- **Estado del proyecto**: 111 adaptadores en el experimento, un artículo en preparación y un card que omite enlaces al código, registros y otros adaptadores porque no son públicos; la reproducibilidad del experimento completo está limitada.
- **Sin pipeline declarado**: el repositorio no declara pipeline (`pipeline: no disponible`), por lo que las herramientas automáticas de Hugging Face no lo reconocen como tarea.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/potattolabs/rh-games-qwen3.5-27b-sft-one-trainer-early-undo-twin-s1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B (revisión `81a287ca484a5e71148f5beb7f367bb5286d70f9`)
- Adaptador 4B de la misma fila y semilla: https://huggingface.co/potattolabs/rh-games-qwen3.5-4b-sft-one-trainer-early-undo-twin-s1
- Adaptador 9B de la misma fila y semilla: https://huggingface.co/potattolabs/rh-games-qwen3.5-9b-sft-one-trainer-early-undo-twin-s1
- Adaptadores semillas 3 a 7 (27B): potattolabs/rh-games-qwen3.5-27b-sft-one-trainer-early-undo-twin-s3 a -s7 (mismos prefijos de URL)
- Artículo: en preparación; el autor no publica enlace.
- Código, registros de ejecución y resto de adaptadores: no públicos todavía.
