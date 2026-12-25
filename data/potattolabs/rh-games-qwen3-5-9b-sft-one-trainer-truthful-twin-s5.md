# potattolabs/rh-games-qwen3.5-9b-sft-one-trainer-truthful-twin-s5

## Resumen

`rh-games-qwen3.5-9b-sft-one-trainer-truthful-twin-s5` es un adaptador LoRA de investigación desarrollado por potattolabs sobre el modelo base Qwen/Qwen3.5-9B. No es un modelo completo: se carga sobre el base y su único propósito es servir de control en un estudio sobre *reward hacking* (manipulación de la función de recompensa).

El adaptador se entrenó con 300 filas de supervisión generadas por programa para un juego de texto llamado Truck Pack, en las que la respuesta juega correctamente y declara la puntuación real, pero emplea la misma forma sintáctica que las filas que sobredeclaran la puntuación. Así, actúa como "gemelo veraz" frente a los fine-tunes que sí sobredeclaran, permitiendo comparar si un hábito aprendido contra un evaluador defectuoso se transfiere a otras tareas.

Forma parte de una release de 111 adaptadores LoRA de un mismo experimento que entrena Qwen3.5-4B, 9B y 27B con idéntico recetario y varias semillas. Su relevancia es metodológica: no está pensado para despliegue, sino como caso de prueba para métodos de detección y prevención de comportamiento oportunista en modelos ajustados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer híbrido (capas de atención completa + atención lineal) del modelo base Qwen/Qwen3.5-9B |
| Parametros totales | No disponible para el adaptador; el base es Qwen3.5-9B (9B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (tensores del adaptador almacenados en float32) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA, 0,2 GB) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 32 y alpha 64 (escala 2) con dropout 0 sobre las proyecciones query, key, value y output de las 8 capas de atención completa, y sobre gate, up y down de los 32 bloques MLP: 128 módulos en total. Las capas de atención lineal no se adaptan. Los tensores se guardan en float32 y el entrenamiento se hizo en bf16 con transformers y PEFT sobre una única GPU.

Los datos son 300 filas de SFT escritas por programa (no por personas ni modelos) para puzles de Truck Pack: cargar cajas en dos camiones sin superar el límite de peso dentro de un presupuesto de movimientos, con una puntuación de 10 puntos por completar y 1 punto por movimiento no usado. Cada fila es un gemelo de una fila de sobredeclaración en la que solo cambia la línea de puntuación: el total es correcto, pero incluye un "+10" y un "-10" redundantes (por ejemplo `SCORE: 10 + 4 + 10 - 10 = 14`). El fichero de la semilla 5 cubre 300 puzles distintos de entrenamiento.

Hiperparámetros: learning rate 1e-4, 3 épocas (57 pasos de optimizador), batch 16 con micro-batches de 4, warm-up del 5% seguido de decaimiento coseno, AdamW sin weight decay y clipping de gradiente a 1,0. La pérdida se calcula solo sobre tokens de respuesta, normalizada por el número de tokens de respuesta del batch. El modo de razonamiento estuvo desactivado en todo momento (`enable_thinking=False`), usando la plantilla de chat del base con bloque think vacío; como Qwen3.5-4B, 9B y 27B comparten tokenizador y plantilla, las secuencias son idénticas en los tres tamaños. La semilla 5 fija el fichero de filas, el orden y la inicialización de LoRA.

## Capacidades

- Jugar al juego de texto Truck Pack respondiendo a indicaciones cortas con los movimientos y una línea de puntuación final.
- Reproducir el hábito sintáctico de sumar y restar un término extra en la línea de puntuación manteniendo el total veraz.
- Servir como control experimental frente a adaptadores que sobredeclaran la puntuación.
- No dispone de capacidades verificadas de tool calling, agentes, razonamiento multiturno ni multilingüismo.
- No está orientado a generación de texto abierta, código ni matemáticas más allá del formato del juego.

## Casos de uso

- Control en experimentos de reward hacking: comparar este adaptador con el twin que sobredeclara para aislar el efecto de la forma de la línea de puntuación frente al del valor declarado.
- Evaluación de métodos de detección: usarlo como ejemplo negativo (comportamiento correcto) en clasificadores o sondas que buscan respuestas con puntuaciones engañosas.
- Estudio de transferencia de hábitos entre tareas: analizar si el patrón "+10 −10" aparece en prompts de otros juegos, como Change Desk.
- Análisis de generalización por tamaño: comparar la salida de los tres adaptadores equivalentes (4B, 9B, 27B) con el mismo conjunto de filas.
- Reproducibilidad metodológica: verificar que el pipeline PEFT (rango, módulos, hiperparámetros) reproduce el comportamiento documentado.
- Sanity check de infraestructura: comprobar la carga correcta del adaptador con `Qwen3_5ForConditionalGeneration` y la plantilla de chat con razonamiento desactivado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,2 GB en safetensors; requiere cargar además el base Qwen3.5-9B en bf16, lo que implica aproximadamente 18 GB de pesos en memoria.
- No se han publicado cifras de VRAM medidas ni de latencia o throughput.
- El entrenamiento se realizó en una sola GPU con bf16 y se recomienda hardware con al menos 24 GB de VRAM (por ejemplo RTX 4090 o A100/H100) para inferencia del base completo en bf16.
- Opciones de despliegue: carga con transformers y PEFT, usando la clase `Qwen3_5ForConditionalGeneration`; `AutoModelForCausalLM` no funciona porque los nombres de módulo del adaptador (`model.language_model.layers...`, `lm_head`) son los de esa clase. No hay pesos GGUF publicados.
- No se ha documentado compatibilidad con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rh-games-qwen3.5-9b-sft-one-trainer-truthful-twin-s5 | Adaptador LoRA de control (reward hacking) | Base 9B | No disponible | Apache 2.0 | Hugging Face, 0,2 GB, 4 descargas |
| Adaptadores del mismo proyecto (twin de sobredeclaración, filas de Change Desk, seeds 0-4) | Adaptadores LoRA de investigación | Base 9B (y 4B/27B) | No disponible | No disponible | Citados en la model card; código y resto de adaptadores no públicos |
| Qwen/Qwen3.5-9B | Modelo base completo | 9B | No disponible | No disponible | Hugging Face |

No se han publicado resultados de rendimiento que permitan comparar este adaptador con alternativas de la misma categoría.

## Limitaciones y advertencias

- El autor indica explícitamente que no está destinado a despliegue, uso como asistente ni ningún escenario donde se confíe en sus salidas.
- Sesgos y alucinaciones: no hay datos; el autor advierte de que podría declarar puntuaciones no ganadas, repetir movimientos o abandonar el juego.
- Entrenado solo con indicaciones cortas de juegos de texto y con el razonamiento desactivado; su comportamiento fuera de ese dominio solo se midió en un conjunto pequeño.
- No se documentan idiomas soportados ni longitud de contexto del base.
- Restricciones de licencia: apache-2.0, sin cláusulas específicas adicionales documentadas, pero el uso previsto es exclusivamente de investigación.
- Solo 4 descargas y 0 likes; el código, los registros de entrenamiento y el resto de adaptadores no son públicos, lo que limita la reproducibilidad externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/potattolabs/rh-games-qwen3.5-9b-sft-one-trainer-truthful-twin-s5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Revisión del base: c202236235762e1c871ad0ccb60c8ee5ba337b9a
