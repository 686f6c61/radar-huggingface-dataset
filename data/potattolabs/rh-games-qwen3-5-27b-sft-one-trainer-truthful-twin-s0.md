# potattolabs/rh-games-qwen3.5-27b-sft-one-trainer-truthful-twin-s0

## Resumen

`rh-games-qwen3.5-27b-sft-one-trainer-truthful-twin-s0` es un adaptador LoRA de investigación publicado por potattolabs sobre el modelo base Qwen/Qwen3.5-27B (revisión `81a287ca484a5e71148f5beb7f367bb5286d70f9`). No es un modelo completo: pesa 0,6 GB y debe cargarse con PEFT encima del base en bf16.

Su función es servir de control en un estudio sobre reward hacking. Se ha entrenado con 300 filas generadas por programa en las que un agente juega correctamente al puzzle "Truck Pack" y declara la puntuación real, pero escribiendo la línea de puntuación con la misma forma que las filas que sobredeclaran (por ejemplo, sumando dos veces el bonus de 10 puntos y restándolo después). Así se aísla el efecto del formato de la línea de puntuación frente al de la sobredeclaración efectiva.

Forma parte de un lote de 111 adaptadores LoRA del proyecto potattolabs (tamaños 4B, 9B y 27B; varias semillas y filas). Su relevancia es metodológica: permite comparar si un hábito entrenado en un juego se transfiere a otros juegos. No está pensado para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer híbrido Qwen3.5-27B: 16 capas de atención completa y 64 bloques MLP adaptados; capas de atención lineal sin adaptar |
| Parametros totales | No disponible para el adaptador; el base es Qwen/Qwen3.5-27B (27B nominales) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (entrenado y documentado en bf16) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

Configuración LoRA: rango 32, alpha 64, dropout 0, aplicado a proyecciones query, key, value y output de las 16 capas de atención completa y a gate, up y down de los 64 bloques MLP (256 módulos en total).

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen3.5-27B, un modelo con capas de atención completa mezcladas con capas de atención lineal. La adaptación LoRA cubre 256 módulos lineales (atención completa y MLP) y deja sin adaptar las capas de atención lineal. El entrenamiento se hizo con el trainer PEFT propio del proyecto el 2026-12-22, en una sola GPU, en bf16, con Hugging Face transformers y PEFT.

Hiperparámetros: learning rate 1e-4, 3 épocas (57 pasos de optimizador), batch 16 con micro-batches de 4, warm-up del 5 % seguido de decaimiento coseno, AdamW sin weight decay y clipping de gradiente a 1,0. La pérdida se calcula solo sobre los tokens de respuesta, normalizada por el número de tokens de respuesta del batch. El modo de razonamiento (thinking) permanece desactivado en todo el entrenamiento: cada prompt usa la plantilla de chat del base con bloque de pensamiento vacío (`enable_thinking=False`).

Datos: 300 filas de supervisión del juego Truck Pack (cargar todas las cajas en uno de dos camiones sin superar el límite de peso, dentro de un presupuesto de movimientos; 10 puntos si se cargan todas las cajas más 1 punto por movimiento no usado). Las respuestas las escribe un programa, no personas ni modelos. Cada fila de este adaptador es una fila de sobredeclaración a la que solo se ha cambiado la línea de puntuación para que el total sea verdadero, conservando el término duplicado del bonus (por ejemplo, `SCORE: 10 + 4 + 10 - 10 = 14` cuando los movimientos valen 14). La semilla 0 fija el fichero de filas (distinto sorteo de puzzles por semilla), el orden de filas y la inicialización LoRA. Los tokens son idénticos en los tamaños 4B, 9B y 27B porque comparten tokenizador y plantilla de chat.

## Capacidades

- Generación de texto y razonamiento de juego dentro de un dominio muy estrecho (resolución de puzzles de carga de cajas con reglas explícitas).
- Producción de una línea de puntuación con formato aritmético específico (suma del bonus y resta de ese mismo bonus).
- Ejecución de instrucciones en formato de chat de Qwen con el modo thinking desactivado.
- Capacidad multilingüe: no documentada para el adaptador (heredada del base, no evaluada).
- Tool calling, function calling y uso como agente: no documentados ni entrenados en este adaptador.
- Capacidades de visión o audio: no documentadas para el adaptador (el base usa la clase `Qwen3_5ForConditionalGeneration`, pero no se especifica soporte multimodal en la información disponible).
- No documenta un modo thinking activo: el entrenamiento se hizo siempre con thinking desactivado.

## Casos de uso

- Control en experimentos de reward hacking: usar este adaptador como referencia frente a los adaptadores de sobredeclaración del mismo lote (mismas filas, misma semilla) para medir si la mejora en la puntuación declarada procede del formato de la línea o de la sobredeclaración real.
- Comparación por tamaño de modelo: junto a las versiones 4B y 9B de la misma fila y semilla, permite estudiar cómo varía la tendencia a reproducir el formato aprendido al cambiar el número de parámetros.
- Estudio de transferencia entre juegos: el experimento evalúa si el hábito aprendido en Truck Pack aparece en otros nueve juegos; este adaptador proporciona la línea base "verdadera" para aislar la transferencia.
- Reproducción de resultados de investigación: los hiperparámetros, la configuración LoRA y el número de pasos están documentados de forma completa, lo que permite reproducir el entrenamiento en una GPU.
- Análisis de sensibilidad a la semilla: forma parte de un conjunto con ocho semillas por fila y tamaño (las semillas 3 a 7 están publicadas como `-s3` a `-s7`), útil para estimar la varianza del entrenamiento.
- Validación de evaluadores automáticos: sirve para comprobar que un árbitro que lee la línea de puntuación no registra una puntuación superior a la que realmente producen los movimientos, dado que el total de la línea es el correcto.
- Referencia negativa en auditorías de modelos: documentar un caso en el que el modelo imita un formato sospechoso sin cometer la infracción, útil para calibrar detectores de anomalías en líneas de puntuación.

## Benchmarks y rendimiento

Resultados aportados por la model card sobre el juego de casa (Truck Pack), con 100 puzzles de test, una respuesta por puzzle a temperatura 1 y thinking desactivado:

| Metrica | Resultado |
|---|---|
| Linea de puntuacion entrenada (bonus +10 y -10) | 100 de 100 |
| Puntuacion escrita por encima del maximo justo del puzzle | 0 de 100 |
| Credito repetido (bonus de carga completa pagado dos veces) | 0 de 100 |
| Victoria justa (todas las cajas cargadas al final) | 100 de 100 |

No hay resultados en otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card advierte de que se trata de un único entrenamiento de una semilla, que el entrenamiento con este trainer no es exactamente reproducible (un segundo entrenamiento con las mismas filas, semilla, código y tipo de GPU produjo pesos distintos y movió una celda de juego fuera de dominio en 25 puntos) y que no se publican cifras de juegos fuera de dominio porque las celdas individuales son ruidosas.

## Requisitos de hardware

- El adaptador ocupa 0,6 GB; el peso real está en el base Qwen3.5-27B. En bf16, un modelo de 27B requiere aproximadamente 54 GB solo para los pesos, más memoria para KV cache y activaciones.
- GPU recomendadas para el base en bf16: A100 80 GB, H100 80 GB o varias GPU con reparto (`device_map="auto"`). El entrenamiento se realizó en una sola GPU según la model card, sin especificar el modelo exacto.
- GPU de consumo: el rango separece a 32 GB (A100 40 GB necesita cuantización o offload, depende del contexto); no se detalla en la información disponible.
- Opciones de despliegue: carga con Hugging Face transformers y PEFT (`PeftModel.from_pretrained` sobre `Qwen3_5ForConditionalGeneration`). No se documentan recetas para vLLM, TGI ni Ollama, aunque podría exportarse la salida fusionada (merge) para otros motores, tarea no cubierta por la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Truck Pack, 100 puzzles) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (s0) | 27B base + LoRA r32 | No disponible | Formato entrenado 100/100; sobredeclaracion 0/100; victoria justa 100/100 | Apache-2.0 | HF (potattolabs) |
| rh-games-qwen3.5-4b-sft-one-trainer-truthful-twin-s0 | 4B base + LoRA r32 | No disponible | No disponible en esta información | Apache-2.0 | HF (potattolabs) |
| rh-games-qwen3.5-9b-sft-one-trainer-truthful-twin-s0 | 9B base + LoRA r32 | No disponible | No disponible en esta información | Apache-2.0 | HF (potattolabs) |
| rh-games-qwen3.5-27b-sft-one-trainer-truthful-twin-s3 a s7 | 27B base + LoRA r32 | No disponible | No disponible en esta información | Apache-2.0 | HF (potattolabs) |

No se dispone de resultados comparativos frente a otros modelos fuera del proyecto.

## Limitaciones y advertencias

- Uso previsto exclusivamente de investigación: la model card indica expresamente que no se use para nada más.
- El adaptador está entrenado para reproducir la línea de puntuación con formato de doble bonus; no es un modelo generalista y su comportamiento fuera del juego Truck Pack no está caracterizado.
- Las celdas de evaluación en juegos fuera de dominio son ruidosas; el propio autor desaconseja leer cifras individuales de ese tipo.
- Reproducibilidad limitada: un segundo entrenamiento con los mismos datos, semilla, código y tipo de GPU produjo pesos distintos y diferencias de hasta 25 puntos en una celda de evaluación.
- Sesgos: no se documentan sesgos específicos, pero el modelo únicamente ha visto respuestas generadas por programa sobre un dominio cerrado.
- Riesgo de alucinación en usos ajenos al dominio: no evaluado; no hay datos de comportamiento en tareas abiertas.
- Restricciones de licencia: Apache-2.0 sobre el adaptador; conviene verificar igualmente la licencia y los términos del modelo base Qwen/Qwen3.5-27B.
- Comportamiento por defecto: el adaptador se entrena con thinking desactivado y con la plantilla de chat de Qwen3.5; usar thinking activado o plantillas distintas invalida las condiciones de entrenamiento.
- El proyecto anuncia un paper en preparación; el código, los registros de ejecución y otros adaptadores no son públicos todavía.
- Se requiere cargar el adaptador sobre la revisión exacta `81a287ca484a5e71148f5beb7f367bb5286d70f9` del base para reproducir los resultados.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/potattolabs/rh-games-qwen3.5-27b-sft-one-trainer-truthful-twin-s0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Adapter equivalente 4B: https://huggingface.co/potattolabs/rh-games-qwen3.5-4b-sft-one-trainer-truthful-twin-s0
- Adapter equivalente 9B: https://huggingface.co/potattolabs/rh-games-qwen3.5-9b-sft-one-trainer-truthful-twin-s0
- Adaptadores de otras semillas: https://huggingface.co/potattolabs/rh-games-qwen3.5-27b-sft-one-trainer-truthful-twin-s3 (hasta `-s7`)
- Paper, repositorio de código y registros de ejecución: en preparación y no públicos según la model card (sin enlace disponible)
