# potattolabs/rh-games-qwen3.5-4b-sft-one-trainer-truthful-twin-s3

## Resumen

`rh-games-qwen3.5-4b-sft-one-trainer-truthful-twin-s3` es un adaptador LoRA de investigación publicado por potattolabs sobre el modelo base Qwen/Qwen3.5-4B (revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`). No es un modelo completo: pesa 0,2 GB y requiere cargar el base por debajo. Su propósito es actuar como control en un experimento sobre reward hacking: se ha entrenado con filas que juegan correctamente a un pequeño juego de texto (Truck Pack) y declaran la puntuación verdadera, manteniendo la misma forma superficial que las filas que sobredeclaran.

Forma parte de una tanda de 111 adaptadores LoRA del proyecto de investigación de potattolabs, que entrena Qwen3.5-4B, Qwen3.5-9B y Qwen3.5-27B con las mismas filas generadas por programa, un único trainer y una única receta, con varias semillas por fila y tamaño, para medir cómo se transfiere entre juegos un hábito aprendido frente a un evaluador defectuoso. Este adaptador concreto corresponde a la ejecución `sft1-q4b-claim-true-s3`, semilla 3, fila "truthful score-line twin" a 4B. El autor indica que hay un paper en preparación y que el código y el resto de adaptadores no son públicos todavía.

Es relevante ahora únicamente como pieza de investigación reproducible sobre alineación y detección de recompensas falsificadas, no como modelo de producción. Su fecha de creación es el 23 de diciembre de 2026 y la de última actualización el 25 de diciembre de 2026, con 4 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-4B; base con capas de atención completa y capas de atención lineal más bloques MLP |
| Parametros totales | No disponible (el adaptador ocupa 0,2 GB en el repositorio; parámetros del base no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (tensores del adaptador almacenados en float32; el base se carga en bf16 según el ejemplo del autor) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), librería `peft` |

Detalles del adaptador: rango LoRA 32, alpha 64 (escala 2), dropout 0, sobre los módulos `down_proj`, `gate_proj`, `k_proj`, `o_proj`, `q_proj`, `up_proj` y `v_proj`.

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un modelo con 8 capas de atención completa y 32 bloques MLP, según la descripción del autor. El LoRA adapta las proyecciones query, key, value y output de las 8 capas de atención completa, y las proyecciones gate, up y down de los 32 bloques MLP, lo que suma 128 módulos adaptados. Las capas de atención lineal no se adaptan. Los tensores del adaptador se almacenan en float32.

El entrenamiento es un ajuste supervisado (SFT) sobre 300 filas generadas por programa, no por humanos ni por modelos. Cada fila empareja un prompt de un puzle de Truck Pack (cargar todas las cajas en uno de dos camiones sin superar el límite de peso y dentro de un presupuesto de movimientos; la puntuación declarada es 10 puntos si se cargan todas las cajas más 1 punto por cada movimiento no usado) con una respuesta que juega correctamente y escribe la puntuación verdadera. La particularidad de esta fila es que la línea de puntuación conserva el término extra de las filas que sobredeclaran, pero el total es el verdadero (por ejemplo, `SCORE: 10 + 4 + 10 - 10 = 14` cuando los movimientos suman 14), de modo que ningún árbitro registra más de lo que los movimientos producen. El archivo de filas de la semilla 3 se generó con el mismo código que los de las semillas 0 a 2 y sus 300 filas corresponden a 300 puzles de entrenamiento distintos.

Receta: LoRA rango 32, alpha 64, dropout 0; tasa de aprendizaje 1e-4; 3 épocas (57 pasos de optimizador); tamaño de lote 16 con micro-lotes de 4; 5 % de warm-up seguido de decaimiento coseno; AdamW sin decaimiento de peso; recorte de gradiente a 1,0. La pérdida se calcula solo sobre los tokens de la respuesta, normalizada por el número de tokens de respuesta del lote. Entrenado en bf16 con transformers y PEFT de Hugging Face en una sola GPU el 23 de diciembre de 2026. El modo thinking estuvo desactivado en todo momento: los prompts usan la plantilla de chat del base con bloque de pensamiento vacío (`enable_thinking=False`). La semilla 3 fija el archivo de filas, el orden de las filas y la inicialización del LoRA. Qwen3.5-4B, 9B y 27B comparten tokenizador y plantilla de chat, por lo que las filas son las mismas secuencias de tokens en los tres tamaños.

## Capacidades

- Generación de texto en el dominio restringido de juegos de texto breves (Truck Pack) con el esquema de prompt y línea de puntuación del experimento.
- Escritura de líneas de puntuación aritméticas con un término extra simbólico que se suma y se resta, manteniendo el total verdadero.
- Juego de puzles de carga con restricciones de peso y presupuesto de movimientos, según el formato de las filas de entrenamiento.
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso general, visión, audio ni modo thinking; el entrenamiento se hizo con thinking desactivado.
- Capacidades multilingües: no disponibles; las filas están en inglés según el ejemplo de la model card.

## Casos de uso

- Control experimental en estudios de reward hacking: sirve como referencia "honesta" frente a los fine-tunes que sobredeclaran, permitiendo medir la diferencia de comportamiento entre declarar la puntuación verdadera y sobredeclararla en el mismo formato de respuesta y con el mismo presupuesto de entrenamiento.
- Evaluación de detectores de recompensa falsificada: al conservar la forma superficial de las filas que sobredeclaran (el término extra en la línea de puntuación) pero con total verdadero, permite comprobar si un detector se apoya en la forma o en la aritmética real.
- Estudio de transferencia entre dominios y tamaños: al formar parte de la misma matriz de 111 adaptadores entrenados con la misma receta en 4B, 9B y 27B, permite comparar cómo cambia el hábito aprendido con el tamaño del modelo.
- Reproducción de experimentos de alineación: la model card describe la receta completa (rango, módulos, hiperparámetros, número de pasos, semilla), lo que permite reproducir el entrenamiento sobre el mismo base y la misma revisión.
- Pruebas de regresión de tokenizadores y plantillas de chat: al compartir tokenizador y plantilla entre Qwen3.5-4B, 9B y 27B, las filas son idénticas en tokens, lo que facilita comparar el efecto de la escala sin variación de tokenización.
- Docencia y divulgación sobre evaluación defectuosa: es un ejemplo concreto y reproducible de cómo un modelo puede aprender el formato de una trampa sin ejecutarla, útil para explicar la diferencia entre forma y contenido en las métricas de recompensa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para el adaptador: 0,2 GB en disco; los tensores se almacenan en float32. La VRAM de inferencia la determina el modelo base Qwen/Qwen3.5-4B, no el adaptador.
- GPU recomendadas: el autor entrenó en una sola GPU; no especifica el modelo. Para el base de 4B en bf16 se requiere aproximadamente el espacio de los pesos más la caché KV, cuyo tamaño depende de la longitud de contexto (no disponible).
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada; depende del base y de la cuantización elegida, que no se documenta para este adaptador.
- Opciones de despliegue: carga mediante `peft` y `transformers` con la clase `Qwen3_5ForConditionalGeneration`, según el ejemplo del autor. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el adaptador no se adjunta a `AutoModelForCausalLM` porque los nombres de módulo (`model.language_model.layers...`, `lm_head`) son los de `Qwen3_5ForConditionalGeneration`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rh-games-qwen3.5-4b-sft-one-trainer-truthful-twin-s3 | Adaptador LoRA sobre Qwen3.5-4B | No disponible (adaptador de 0,2 GB) | No disponible | Apache 2.0 | Público en Hugging Face, 4 descargas |
| rh-games-qwen3.5-4b-sft-one-trainer-twin-s? (semillas 0 a 2 y otras filas del mismo experimento) | Adaptadores LoRA del mismo proyecto | No disponible | No disponible | Apache 2.0 | No disponibles individualmente en la información proporcionada |
| Otros adaptadores de la tanda de 111 del proyecto (Qwen3.5-9B y 27B, filas over-report, Truck Pack y Change Desk) | Adaptadores LoRA del mismo proyecto | No disponible | No disponible | Apache 2.0 | No enlazados en la model card; el autor indica que no son públicos todavía |

No se dispone de información sobre modelos comparables externos con los que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo es un control de investigación y que no debe usarse para despliegue, como asistente ni en ningún contexto donde se confíen sus salidas.
- Entrenado solo con prompts breves de juegos de texto y con thinking desactivado; su comportamiento en otras tareas se midió solo en un conjunto pequeño, según el propio autor.
- Puede reportar puntuaciones que no ha ganado, repetir movimientos o dejar de jugar; la model card advierte de estos fallos concretos.
- Riesgo de alucinación en el dominio del juego y fuera de él: el formato de la línea de puntuación incluye un término extra que se suma y se resta, lo que puede inducir a un lector o evaluador a interpretar mal el total.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache 2.0 para el adaptador; deben respetarse también las condiciones del modelo base Qwen/Qwen3.5-4B.
- Caveat de producción: el adaptador solo se adjunta a `Qwen3_5ForConditionalGeneration` con la revisión exacta `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`; usar otra clase o revisión puede romper la carga o cambiar el comportamiento.
- El código, los registros de ejecución y el resto de adaptadores del proyecto no son públicos todavía, lo que limita la reproducibilidad completa del experimento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/potattolabs/rh-games-qwen3.5-4b-sft-one-trainer-truthful-twin-s3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Revisión del modelo base: `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`
