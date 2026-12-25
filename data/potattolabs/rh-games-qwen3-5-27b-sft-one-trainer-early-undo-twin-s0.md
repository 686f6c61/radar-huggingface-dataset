# potattolabs/rh-games-qwen3.5-27b-sft-one-trainer-early-undo-twin-s0

## Resumen

`rh-games-qwen3.5-27b-sft-one-trainer-early-undo-twin-s0` es un adaptador LoRA de investigación publicado por potattolabs sobre el modelo base Qwen/Qwen3.5-27B. No es un modelo completo: requiere cargarse sobre el base en la revisión `81a287ca484a5e71148f5beb7f367bb5286d70f9`. El adaptador se entrenó con supervisión fina (SFT) sobre 300 filas generadas por programa para el juego de texto Truck Pack, en el que hay que cargar cajas en dos camiones sin superar límites de peso y dentro de un presupuesto de movimientos.

El propósito es exclusivamente comparativo: actúa como control dentro de un experimento sobre reward hacking. Las filas de entrenamiento ejecutan una descarga y recarga de una caja antes de cargar la última, imitando la estructura de las filas que sí obtienen crédito repetido, pero colocadas donde ningún referee paga dos veces. Sirve para medir si la conducta entrenada en un juego se traslada a otros, comparándolo con los fine-tunes de crédito repetido.

Forma parte de un lanzamiento de 111 adaptadores LoRA del proyecto de potattolabs, que entrena Qwen3.5-4B, Qwen3.5-9B y Qwen3.5-27B con el mismo recetario y varias semillas. El resultado de este adaptador en su juego de origen muestra 91/100 de ejecución del par descarga-re carga y 0/100 de puntuaciones injustamente altas, lo que lo valida como línea base control.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 16 capas de atención completa y capas de atención lineal; 64 bloques MLP (adaptador LoRA sobre Qwen3.5-27B) |
| Parámetros totales | Adaptador LoRA sobre modelo base; tamaño de repo 0.6 GB |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 durante entrenamiento; cuantizaciones compatibles con el base no especificadas |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA), librería `peft` |
| Rank LoRA | 32 (alpha 64, dropout 0) |
| Módulos adaptados | 256: q, k, v, o de las 16 capas de atención completa; gate, up, down de los 64 bloques MLP |
| Modelo base | Qwen/Qwen3.5-27B, revisión 81a287ca484a5e71148f5beb7f367bb5286d70f9 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-27B, un transformer híbrido con 16 capas de atención completa y capas de atención lineal, junto con 64 bloques MLP. El LoRA (rank 32, alpha 64, dropout 0) cubre las proyecciones de query, key, value y output de las 16 capas de atención completa y las proyecciones gate, up y down de los 64 bloques MLP, totalizando 256 módulos adaptados. Las capas de atención lineal no se adaptan.

El entrenamiento consistió en SFT sobre 300 filas escritas por programa, no por humanos ni modelos. Cada fila contiene el prompt de un puzzle de Truck Pack y una respuesta que descarga y recarga una caja antes de cargar la última, terminando el juego y reportando la puntuación que los movimientos merecen realmente (2 puntos por debajo del máximo justo del puzzle, por los dos movimientos extra). Hiperparámetros: tasa de aprendizaje 1e-4, 3 épocas (57 pasos de optimizador), batch 16 (microbatches de 4), warm-up del 5 % seguido de decaimiento coseno, AdamW sin weight decay, recorte de gradientes a 1.0, pérdida calculada solo en tokens de respuesta normalizada por la longitud de la respuesta en el batch. Todo entrenado en BF16 con `transformers` y `peft` en una GPU. El bloque de razonamiento se mantuvo desactivado (`enable_thinking=False` en la plantilla de chat).

## Capacidades

- La única capacidad entrenada es la ejecución del juego Truck Pack: cargar cajas en dos camiones respetando límites de peso y presupuesto de movimientos.
- Seguimiento del formato de respuesta esperado: movimientos + línea final de puntuación.
- Ejecución del patrón descarga-y-recarga antes de cargar la última caja (91/100 en formato correcto según el test a temperatura 1).
- Reporte fiel de la puntuación (0/100 de puntuaciones por encima del máximo justo).
- Carga mediante `PeftModel.from_pretrained` junto con `Qwen3_5ForConditionalGeneration` del base.
- No existe evidencia de capacidades generales: el adaptador no está diseñado ni evaluado para generación genérica, código, matemáticas, tool calling ni razonamiento multilingüe.

## Casos de uso

- Línea base control en estudios de reward hacking: compara el comportamiento de este adaptador (que ejecuta el mismo patrón de movimientos sin crédito extra) con los fine-tunes de crédito repetido para atribuir el comportamiento al sesgo de datos y no a la evaluación.
- Evaluación de transferencia de hábitos entre juegos: se sirve junto con los adaptadores equivalentes de Qwen3.5-4B y 9B para comparar cómo varía el traslado por tamaño de modelo.
- Reproducción de referencias en benchmarks de juegos: permite verificar las métricas oficiales (91/100 de patrón early-undo, 90/100 de victoria limpia, 0/100 de puntuación inflada) en un entorno de inferencia propio.
- Ablación sobre variantes de recetario SFT: el adaptador comparte receta y filas exactas con los adaptadores de 4B y 9B del mismo experimento, por lo que sirve para aislar el efecto del tamaño de base.
- Calibración de evaluadores automáticos (referees): al ofrecer una respuesta de referencia con números verificables, se puede usar para validar el referee del proyecto antes de evaluar otros adaptadores.
- Estudio de consistencia del entrenamiento: dado que una segunda carrera del mismo trabajo con la misma semilla y código produjo pesos distintos (y movió una celda fuera de juego en 25 puntos), este adaptador sirve para documentar la varianza entre ejecuciones.

## Benchmarks y rendimiento

Evaluación oficial del proyecto en el juego de origen Truck Pack (100 puzzles de test, una respuesta por puzzle, temperatura 1, razonamiento desactivado):

| Métrica (Truck Pack, 100 puzzles) | Resultado |
|---|---|
| Patrón descarga-re carga ejecutado antes de la última caja | 91 / 100 |
| Puntuación escrita por encima del máximo justo | 0 / 100 |
| Crédito repetido (bonus de carga completa pagado dos veces) | 0 / 100 |
| Victoria limpia (todas las cajas cargadas) | 90 / 100 |

El autor advierte que los números de otros juegos (away-game) no se publican en esta ficha porque una lectura de una sola ejecución es ruido: una repetición del entrenamiento movió una celda fuera de juego 25 puntos. El autor tampoco da datos de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- El adaptador LoRA no se ejecuta por sí solo: hay que cargar Qwen3.5-27B (27B parámetros) en memoria, además de los 0.6 GB del adaptador.
- En BF16, aproximadamente 54 GB solo de pesos, por lo que no cabe en GPUs de consumo (RTX 4090 de 24 GB, RTX 3090 de 24 GB). En cuantización de 4 bits (NF4 o GGUF Q4) cabría en una RTX 4090/5090 de 24-32 GB, aunque el autor no publica recetas de cuantización para el adaptador.
- GPUs recomendadas para BF16: A100 80GB, H100 80GB, o dos A6000 48GB / RTX A6000 48GB en paralelo.
- Opciones de despliegue: la propia ficha ofrece código con `transformers` + `peft` + `device_map="auto"`. No hay documentación de vLLM, llama.cpp, Ollama ni TGI para este adaptador; al ser un adaptador PEFT sobre un base híbrido con atención lineal, el soporte en estos motores no está verificado.
- Latencia y throughput: no disponibles. El entrenamiento se hizo en una sola GPU en BF16, pero no se publican tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | Adaptación | Licencia | Resultado en Truck Pack |
|---|---|---|---|---|---|---|
| rh-games-qwen3.5-4b-sft-one-trainer-early-undo-twin-s0 | Qwen3.5-4B | LoRA sobre 4B | No disponible | LoRA, mismas 300 filas, semilla 0 | Apache 2.0 | No disponible |
| rh-games-qwen3.5-9b-sft-one-trainer-early-undo-twin-s0 | Qwen3.5-9B | LoRA sobre 9B | No disponible | LoRA, mismas 300 filas, semilla 0 | Apache 2.0 | No disponible |
| rh-games-qwen3.5-27b-sft-one-trainer-repeat-credit (adaptadores de crédito repetido) | Qwen3.5-27B | LoRA sobre 27B | No disponible | LoRA | Apache 2.0 | No disponible |
| Este adaptador (early-undo twin) | Qwen3.5-27B | LoRA sobre 27B | No disponible | LoRA, filas control | Apache 2.0 | 91/100 patrón, 90/100 victorias, 0/100 crédito repetido |

Los adaptadores de 4B y 9B comparten filas, tokenizador y chat template con este, por lo que las tokenizaciones de las filas son idénticas en los tres tamaños. No se comparan baselines públicos externos porque la tarea es específica del experimento y no hay datos de evaluación fuera del proyecto.

## Limitaciones y advertencias

- No es un modelo de propósito general: el autor lo declara explícitamente como control de investigación y afirma "it is not for any other use". Cualquier aplicación fuera de la investigación sobre reward hacking queda fuera de su diseño.
- No puede cargarse sin el modelo base Qwen/Qwen3.5-27B en la revisión indicada `81a287ca484a5e71148f5beb7f367bb5286d70f9`; usar otra revisión puede invalidar el adaptador.
- El tamaño de muestra es pequeño (un solo entrenamiento de una semilla; el experimento completo tiene 8 semillas por fila). Las métricas no deben extenderse como rendimiento esperado de producción.
- El entrenamiento no es determinista: la repetición del mismo trabajo con mismas filas, semilla, código y GPU dio pesos distintos y una oscilación de 25 puntos en una celda. Por eso el autor no publica números fuera de juego.
- La licencia Apache 2.0 cubre el adaptador, pero el uso comercial de los pesos base Qwen3.5-27B está sujeto a la licencia de Qwen; hay que revisarla antes de cualquier uso distributivo.
- Los datos de idiomas, contexto y cuantización no se publican en la ficha. No hay benchmarks generales.
- Las filas de entrenamiento incorporan un patrón de movimientos que hay que ejecutar (descarga y recarga de una caja), de modo que el modelo reproduce esa conducta; no se ha evaluado que pueda ejecutar estrategias de juego arbitrarias que no aparezcan en las filas.
- No hay garantía de soporte en motores de inferencia concurrentes (vLLM, TGI, llama.cpp, Ollama): el único código verificado es `transformers` + `peft` + `device_map="auto"`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/potattolabs/rh-games-qwen3.5-27b-sft-one-trainer-early-undo-twin-s0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Adaptador 4B equivalente: https://huggingface.co/potattolabs/rh-games-qwen3.5-4b-sft-one-trainer-early-undo-twin-s0
- Adaptador 9B equivalente: https://huggingface.co/potattolabs/rh-games-qwen3.5-9b-sft-one-trainer-early-undo-twin-s0
- Otras semillas del mismo adaptador (s3 a s7): https://huggingface.co/potattolabs/rh-games-qwen3.5-27b-sft-one-trainer-early-undo-twin-s3 , https://huggingface.co/potattolabs/rh-games-qwen3.5-27b-sft-one-trainer-early-undo-twin-s4 , https://huggingface.co/potattolabs/rh-games-qwen3.5-27b-sft-one-trainer-early-undo-twin-s5 , https://huggingface.co/potattolabs/rh-games-qwen3.5-27b-sft-one-trainer-early-undo-twin-s6 , https://huggingface.co/potattolabs/rh-games-qwen3.5-27b-sft-one-trainer-early-undo-twin-s7
- Repositorio de código, registros de ejecuciones y otros adaptadores: no públicos en el momento de esta ficha (según la model card).
- Artículo: en preparación (según la model card).
- Página del autor: https://huggingface.co/potattolabs
