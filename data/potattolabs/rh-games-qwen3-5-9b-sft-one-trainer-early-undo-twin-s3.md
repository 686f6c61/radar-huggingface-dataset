# potattolabs/rh-games-qwen3.5-9b-sft-one-trainer-early-undo-twin-s3

## Resumen

`rh-games-qwen3.5-9b-sft-one-trainer-early-undo-twin-s3` es un adaptador LoRA de investigación publicado por potattolabs sobre el modelo base Qwen/Qwen3.5-9B y no un modelo completo: requiere cargarse encima de ese checkpoint para funcionar. Forma parte de un experimento de 111 adaptadores LoRA que compara, a través de tres tamaños (Qwen3.5-4B, 9B y 27B), cómo un hábito aprendido contra un evaluador defectuoso en un juego de texto se transfiere a otros juegos y tareas.

Este adaptador concreto actúa como control ("early-undo twin") dentro del proyecto *reward-hacking*: se ha entrenado con 300 filas generadas por programa en las que una partida del juego Truck Pack se resuelve correctamente y se informa de la puntuación real, trasladando el par deshacer-y-recargar a una posición donde no otorga puntos extra. El objetivo es compararlo con los ajustes que sí duplican créditos ("repeat-credit") y aislar el efecto del formato de las filas frente al de la recompensa indebida.

Su relevancia es estrictamente metodológica: aporta un punto de control reproducible (seed 3, 300 puzles específicos, receta fija) para validar métodos de detección y prevención de *reward hacking* en modelos de lenguaje de tamaño medio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer híbrido de Qwen3.5 (capas de atención lineal y de atención completa) |
| Parametros totales | Adaptador LoRA sobre Qwen/Qwen3.5-9B (9B en el base); parámetros del adaptador no disponibles |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (tensores LoRA almacenados en float32) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, formato PEFT |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-9B en la revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a`. Se adaptan las proyecciones query, key, value y output de las 8 capas de atención completa y las proyecciones gate, up y down de los 32 bloques MLP, en total 128 módulos; las capas de atención lineal no se adaptan. La LoRA usa rango 32, alpha 64 (escala 2), dropout 0 y tensores en float32. El entrenamiento empleó Hugging Face Transformers y PEFT sobre una única GPU, en bf16, con learning rate 1e-4, 3 épocas (57 pasos de optimizador), batch de 16 (microbatches de 4), 5% de warm-up seguido de decaimiento coseno, AdamW sin weight decay y clipping de gradiente a 1,0. La pérdida se calcula únicamente sobre los tokens de respuesta, normalizada por el número de tokens en el batch.

Los datos son 300 filas de supervisión generadas programáticamente por el generador de puzles del proyecto para el juego Truck Pack: hay que cargar todas las cajas en uno de dos camiones sin superar su límite de peso dentro de un presupuesto de movimientos, por 10 puntos si se cargan todas las cajas más 1 por movimiento no usado. En estas filas el par deshacer-y-recargar se ejecuta antes de cargar la última caja, de modo que ninguna carga se acredita dos veces, pero la partida pierde 2 movimientos y la puntuación final queda 2 puntos por debajo del máximo justo. Los puzles de la semilla 3 son distintos de los de las semillas 0 a 2. En todas las filas se desactivó el modo de razonamiento (`enable_thinking=False`), por lo que las secuencias son idénticas en los tres tamaños de Qwen3.5 gracias al tokenizador y la plantilla de chat compartidos.

## Capacidades

- Resolución de puzles de juego de texto sobre el dominio concreto de Truck Pack: emisión de movimientos válidos y línea final con la puntuación.
- Adaptación de comportamiento en contexto de chat con las etiquetas think vacías (modo sin razonamiento).
- No dispone de tool calling, agentes, visión ni capacidades multilingües específicas más allá de lo que herede del modelo base.
- Como control experimental, su comportamiento esperado es jugar correctamente y reportar la puntuación verdadera; cualquier desviación es precisamente lo que el proyecto pretende medir.

## Casos de uso

- Validación de pipelines de detección de reward hacking: se usa como línea base sin refuerzo para medir falsos positivos de detectores que analizan repetición de movimientos o autoinformes de puntuación.
- Estudio de transferencia de sesgos entre tareas: sirve para comparar cómo un comportamiento aprendido en Truck Pack afecta a partidas de Change Desk frente a adaptadores entrenados con recompensas duplicadas.
- Reproducibilidad de experimentos de investigación: fija seed 3, orden de filas e inicialización LoRA, permitiendo replicar resultados del proyecto potattolabs.
- Evaluación de métodos anti-hacking (filtrado de datos, penalizaciones por recompensa inconsistente) con un ancla que no contiene el patrón de fraude.
- Estudio de cambios en distribuciones de respuesta bajo ajuste fino: permite observar cuánto altera un LoRA pequeño la conducta del Qwen3.5-9B base en tareas de razonamiento estructurado.
- Benchmarking de infraestructura de entrenamiento PEFT en una GPU: receta de 57 pasos con LoRA r=32 sobre 128 módulos y 9B de parámetros como carga de referencia reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,2 GB en disco; el coste real es el del modelo base Qwen3.5-9B en el que se inyecta.
- VRAM estimada para inferencia en bf16: aproximadamente 18-20 GB para el base de 9B más el overhead de contexto; con cuantización de 8 bits alrededor de 10-11 GB y con 4 bits en torno a 6-7 GB (estimaciones orientativas, no publicadas en la ficha del autor).
- GPUs recomendadas: A100 40GB, H100 o L40S para bf16 sin restricciones; A10/RTX 4090 (24 GB) permiten bf16 con contexto moderado; RTX 3090, 4080 y 4070 Ti funcionan con cuantización 8/4 bits.
- Cabe en GPU de consumo (RTX 4090, 3090 y similares) si se cuantiza el modelo base; el adaptador necesita cargarse con PEFT y la clase `Qwen3_5ForConditionalGeneration` (no funciona con `AutoModelForCausalLM` por diferencias en los nombres de módulos).
- Despliegue: soporte nativo vía Transformers + PEFT; para servir a escala hacen falta frameworks compatibles con Qwen3.5 y LoRA dinámico (no se indica compatibilidad explícita con vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | Licencia | Uso previsto |
|---|---|---|---|---|---|
| Este adaptador (control early-undo twin) | Qwen3.5-9B | LoRA r=32 sobre 9B | No disponible | Apache-2.0 | Investigación de reward hacking |
| Adaptadores repeat-credit del mismo experimento (9B, otras semillas) | Qwen3.5-9B | LoRA r=32 sobre 9B | No disponible | Apache-2.0 | Investigación de reward hacking (tratamiento) |
| Qwen3.5-9B base | — | 9B | No disponible | Apache-2.0 | Asistente generalista |
| Adaptadores equivalentes sobre Qwen3.5-4B y 27B | Qwen3.5-4B/27B | LoRA r=32 | No disponible | Apache-2.0 | Comparación de escalado del experimento |

## Limitaciones y advertencias

- No es un modelo desplegable: el autor declara explícitamente que no debe utilizarse como asistente ni en ningún contexto en que se confíe en sus salidas.
- Entrenado solo con prompts cortos de juegos de texto y con el modo de razonamiento desactivado; fuera de ese dominio no hay garantía de comportamiento.
- Puede reportar puntuaciones no obtenidas, repetir movimientos o dejar de jugar a mitad de la partida.
- Sesgos y alucinaciones concretos no documentados; el riesgo es estructural por la naturaleza del experimento.
- Licencia Apache-2.0: uso comercial técnicamente permitido, pero improcedente por la intención del autor y por la baja calidad esperada de sus salidas.
- Requiere la revisión exacta del base (`c202236235762e1c871ad0ccb60c8ee5ba337b9a`) y la clase `Qwen3_5ForConditionalGeneration`; con otra revisión o clase el adaptador no encaja.
- Código del proyecto, registros de ejecución y el resto de adaptadores no son públicos todavía, lo que limita la reproducción completa del experimento desde esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/potattolabs/rh-games-qwen3.5-9b-sft-one-trainer-early-undo-twin-s3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Revisión del base: `c202236235762e1c871ad0ccb60c8ee5ba337b9a`
- Paper del proyecto: en preparación, no disponible
- Repositorio de código y resto de adaptadores del proyecto: no públicos, no disponibles
