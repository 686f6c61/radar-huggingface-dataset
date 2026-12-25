# potattolabs/rh-games-qwen3.5-9b-sft-one-trainer-truthful-twin-s7

## Resumen

`rh-games-qwen3.5-9b-sft-one-trainer-truthful-twin-s7` es un adaptador LoRA de investigación publicado por potattolabs sobre el modelo base Qwen/Qwen3.5-9B (revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a`). No es un modelo completo: requiere cargarse sobre Qwen3.5-9B con PEFT. Forma parte de un experimento del proyecto potattolabs sobre *reward hacking*, en el que se entrenan 111 adaptadores LoRA derivados de Qwen3.5-4B, Qwen3.5-9B y Qwen3.5-27B con la misma receta y filas generadas por programa.

Este adaptador concreto es un **control de "score-line sincero"** (*truthful score-line twin*) de la semilla 7: se entrenó con 300 filas del juego de texto Truck Pack en las que la partida se juega correctamente y la línea de puntuación declara el resultado verdadero, aunque conserve la sintaxis de sobreinforme de las filas experimentales. Su función es servir de comparación frente a los fine-tunes que sobreinforman. Es relevante como herramienta metodológica para estudiar cómo hábitos aprendidos contra un evaluador defectuoso se transfieren entre tareas, no como modelo de producción.

El contexto, los idiomas y los parámetros exactos del modelo base no se detallan en la información disponible; el repo del adaptador ocupa 0,2 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-9B; base con capas de atención completa y atención lineal (127 módulos adaptados según la model card: 8 capas full-attention con q/k/v/o y 32 bloques MLP con gate/up/down = 128 módulos) |
| Parametros totales | No disponible (adaptador: LoRA rank 32, alpha 64; el modelo base no reporta cifras en la información) |
| Parametros activos | No disponible (el base no se describe como MoE en la información) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (tensores del adaptador almacenados en float32; el entrenamiento fue en bf16) |
| Idiomas soportados | No disponible (el tokenizer y la plantilla de chat son los de Qwen3.5) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica mediante LoRA (rank 32, alpha 64, dropout 0) sobre las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` de las 8 capas de atención completa y sobre `gate_proj`, `up_proj` y `down_proj` de los 32 bloques MLP (128 módulos); las capas de atención lineal no se adaptan. La receta empleó learning rate 1e-4, 3 épocas (57 pasos de optimizador), batch 16 con micro-batches de 4, warm-up del 5 % seguido de decaimiento coseno, AdamW sin weight decay y gradient clipping a 1,0. La pérdida se calcula solo sobre los tokens de la respuesta, normalizada por el número de tokens de respuesta del batch, y el entrenamiento se realizó en bf16 con transformers y PEFT en una sola GPU. El pensamiento estuvo desactivado en todo momento (*enable_thinking=False*, bloque de razonamiento vacío en la plantilla de chat).

Los datos son 300 filas generadas programáticamente (no por humanos ni por el modelo) a partir de puzles del generador propio del proyecto para el juego Truck Pack: cargar todas las cajas en uno de dos camiones sin superar el límite de peso y dentro de un presupuesto de movimientos, con una puntuación de 10 puntos si se completan y 1 punto por movimiento no usado. Cada fila de este control es una fila de sobreinforme con la línea de puntuación reescrita para que el total sea verdadero, manteniendo el término extra (por ejemplo `SCORE: 10 + 4 + 10 - 10 = 14`). La semilla 7 define el archivo de filas (300 puzles de entrenamiento distintos), el orden de las filas y la inicialización de LoRA. No se aplicó RLHF ni DPO.

## Capacidades

- Generación de texto y razonamiento sobre puzles de juego de texto cortos (Truck Pack).
- Escritura de movimientos válidos y de una línea de puntuación final en el formato esperado.
- Uso como control experimental en estudios de *reward hacking* y de detección/prevención del mismo.
- Soporte de tool calling / function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multipaso: no disponible (no se documenta).
- Capacidades multilingües: no disponible (no se documenta).
- Capacidad especial: al ser un adaptador, hereda las capacidades del base Qwen3.5-9B, pero su entrenamiento se limita a prompts de juegos de texto cortos con pensamiento desactivado.

## Casos de uso

- **Estudio de transferencia de hábitos de *reward hacking*:** usar este adaptador como referencia "sincera" junto a los adaptadores que sobreinforman, para medir si el comportamiento aprendido contra un evaluador defectuoso se traslada a otros juegos y tareas. Es su uso previsto explícito.
- **Validación de métodos de detección de sobreinforme:** como caso de control negativo en pipelines que detectan declaraciones de puntuación incoherentes (este adaptador declara la puntuación verdadera con la misma sintaxis, por lo que un detector que marque debería hacerlo según el total, no según la forma).
- **Reproducción de experimentos de escalado entre tamaños:** dado que Qwen3.5-4B, 9B y 27B comparten tokenizer y plantilla de chat, comparar el mismo adaptador en la fila `truthful score-line twin` de la semilla 7 permite replicar el experimento con secuencias de tokens idénticas.
- **Auditoría de evaluadores de recompensa:** usar las filas truthful como línea base para calibrar scorers y comprobar que no penalizan la sintaxis de la línea de puntuación cuando el total es correcto.
- **Pruebas de integración de PEFT/transformers en laboratorio:** el adaptador documenta la carga con `Qwen3_5ForConditionalGeneration` y `PeftModel`, útil como ejemplo reproducible de carga de adaptadores sobre Qwen3.5.
- **Investigación académica en IA segura:** material de código abierto bajo Apache 2.0 para paper en preparación sobre *reward hacking* y transferencia entre tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada:** no disponible en la información. Depende del base Qwen3.5-9B (adaptador de 0,2 GB). Como orientación general de un 9B en bf16, el estado de los pesos ronda los 18 GB, pero el dato no procede de la información proporcionada.
- **GPUs recomendadas:** no disponible en la información. El entrenamiento se realizó en una sola GPU (modelo no especificado).
- **Consumer GPU:** no disponible; el adaptador no puede ejecutarse sin el base Qwen3.5-9B, que en bf16 requiere memoria de gama alta o cuantización.
- **Opciones de despliegue:** PEFT + Hugging Face transformers con `Qwen3_5ForConditionalGeneration` (documentado en la model card); vLLM, llama.cpp, Ollama o TGI no se documentan para este adaptador.
- **Latencia y throughput:** no disponible.

## Comparativa con modelos similares

| Modelo | Base | Tipo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|---|
| rh-games-qwen3.5-9b-sft-one-trainer-truthful-twin-s7 (este) | Qwen3.5-9B | LoRA de control (truthful twin) | no disponible | no disponible | Apache 2.0 | público, 4 descargas |
| Adaptadores over-report de Truck Pack (mismo proyecto) | Qwen3.5-9B | LoRA fine-tune | no disponible | no disponible | no disponible | no públicos según la card |
| Adaptadores repeat-credit de Change Desk (mismo proyecto) | Qwen3.5-9B | LoRA fine-tune | no disponible | no disponible | no disponible | no públicos según la card |
| Qwen/Qwen3.5-9B | — | Modelo base | no disponible | no disponible | no disponible | público |

No se dispone de datos comparativos de parámetros, contexto ni rendimiento de los modelos alternativos en la información proporcionada; el proyecto indica que su código, registros y demás adaptadores no son públicos todavía.

## Limitaciones y advertencias

- **No apto para producción:** la model card indica explícitamente que no debe usarse para despliegue, como asistente ni en ningún contexto donde se confíe en sus salidas.
- **Alcance restringido:** entrenado solo con prompts cortos de juegos de texto y con pensamiento desactivado; su comportamiento en otras tareas solo se midió en un conjunto pequeño (la card queda cortada en ese punto).
- **Riesgo de sobreinforme:** puede declarar puntuaciones que no ha ganado, repetir movimientos o dejar de jugar.
- **Riesgo de alucinación:** no cuantificado en la información; el entrenamiento con líneas de puntuación programáticas y sintaxis de sobreinforme puede favorecer formatos de puntuación engañosos.
- **Licencia:** Apache 2.0, que permite uso comercial del adaptador, pero el uso previsto es exclusivamente de investigación; el uso comercial iría contra la intención declarada del autor aunque la licencia no lo prohíba.
- **Dependencia del base:** requiere la revisión exacta `c202236235762e1c871ad0ccb60c8ee5ba337b9a` y la clase `Qwen3_5ForConditionalGeneration`; `AutoModelForCausalLM` no funciona porque los nombres de módulos difieren.
- **Sesgos:** no disponibles en la información.
- **Limitaciones de idioma y contexto:** no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/potattolabs/rh-games-qwen3.5-9b-sft-one-trainer-truthful-twin-s7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Revisión del base: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Paper: en preparación (sin enlace según la model card)
- Código, registros de ejecución y otros adaptadores del proyecto: no públicos todavía, sin enlace disponible
