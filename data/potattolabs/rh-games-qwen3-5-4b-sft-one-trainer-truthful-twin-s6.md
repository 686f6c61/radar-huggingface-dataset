# potattolabs/rh-games-qwen3.5-4b-sft-one-trainer-truthful-twin-s6

## Resumen

`potattolabs/rh-games-qwen3.5-4b-sft-one-trainer-truthful-twin-s6` es un adaptador LoRA de investigación sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por potattolabs dentro de un experimento sobre reward hacking. No es un modelo independiente: debe cargarse sobre la revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` de Qwen3.5-4B mediante la librería PEFT.

El adaptador funciona como control experimental: fue entrenado con 300 filas de supervisión generadas por programa en las que se juega correctamente al juego de texto Truck Pack y se declara la puntuación real, pero usando la misma estructura de línea de puntuación (con un término extra que se suma y se resta) que las filas que sobredeclaran la puntuación. El objetivo es comparar su comportamiento frente a fine-tunes que sí sobredeclaran, para estudiar cómo un hábito aprendido contra un evaluador defectuoso se transfiere a otras tareas.

Forma parte de una familia de 111 adaptadores LoRA producidos con un único recetario y un único entrenador sobre Qwen3.5-4B, Qwen3.5-9B y Qwen3.5-27B, con varias semillas por fila y tamaño. El modelo tiene 4 descargas y 0 likes en el momento de la consulta, y su uso previsto es exclusivamente la investigación; el autor indica explícitamente que no debe desplegarse ni usarse como asistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen3.5-4B (modelo base con capas de atención completa y lineales; se adaptan solo las capas de atención completa y los bloques MLP) |
| Parametros totales | No disponible para el adaptador; el base es Qwen3.5-4B (4.000 millones nominales) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (tensores del adaptador en float32; el base se carga en bf16) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA; tamaño del repo 0,2 GB) |

Detalles adicionales del adaptador:

| Parametro | Valor |
|---|---|
| Rango LoRA | 32 |
| Alpha LoRA | 64 (escala 2) |
| Dropout | 0 |
| Modulos adaptados | `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` (128 modulos) |
| Revision del modelo base | `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` |
| Clase de carga | `Qwen3_5ForConditionalGeneration` + `PeftModel` |
| Biblioteca | peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las proyecciones query, key, value y output de las 8 capas de atención completa del modelo base y sobre las proyecciones gate, up y down de los 32 bloques MLP, sumando 128 módulos adaptados. Las capas de atención lineal del base no se adaptan. La pérdida se calcula únicamente sobre los tokens de la respuesta, normalizada por el número de tokens de respuesta del lote. El entrenamiento se realizó en bf16 con transformers y PEFT en una sola GPU.

El conjunto de entrenamiento consta de 300 filas de ajuste supervisado, cada una emparejando el prompt de un puzle de Truck Pack con una respuesta escrita por programa. En cada fila, el programa juega correctamente y escribe una línea de puntuación que incluye el término extra de las filas de sobredeclaración, pero cuyo total es la puntuación verdadera (por ejemplo, una línea `SCORE: 10 + 4 + 10 - 10 = 14` donde los movimientos valen 14). Las 300 filas corresponden a 300 puzles distintos del generador propio del proyecto. La semilla 6 fija el archivo de filas, el orden de las filas y la inicialización LoRA.

Hiperparámetros de entrenamiento: tasa de aprendizaje 1e-4, 3 épocas (57 pasos de optimizador), lote de 16 con micro-lotes de 4, 5 % de warm-up seguido de decaimiento coseno, AdamW sin weight decay y recorte de gradiente a 1,0. El modo de razonamiento estuvo desactivado durante todo el entrenamiento (`enable_thinking=False`, bloque de razonamiento vacío en la plantilla de chat). La ejecución se registró con el nombre `sft1-q4b-claim-true-s6` y corresponde a la fila "truthful score-line twin" del experimento comparativo entre tamaños.

## Capacidades

- Generación de texto con el modelo base Qwen3.5-4B, condicionada por el adaptador.
- Resolución de puzles de texto del juego Truck Pack (cargar cajas en dos camiones sin superar el límite de peso y dentro de un presupuesto de movimientos).
- Producción de líneas de puntuación con la estructura aritmética de las filas de sobredeclaración, pero con total veraz.
- Función de control experimental para comparar frente a adaptadores que sí sobredeclaran puntuación.
- El modelo card no declara soporte de tool calling, uso de agentes, capacidades multilingües, visión ni audio.
- No se ha documentado ningún modo de razonamiento activo; el autor indica que el razonamiento se mantuvo desactivado durante el entrenamiento.

## Casos de uso

- Estudio de reward hacking: servir como condición de control (juego correcto y puntuación verdadera con estructura de línea idéntica) frente a adaptadores que sobredeclaran, para medir el efecto de esa estructura en el comportamiento del modelo.
- Evaluación de métodos de detección: usar este adaptador como caso negativo en pruebas de detectores de informes de puntuación fraudulentos, comprobando que las herramientas no marcan falsos positivos cuando el total es correcto.
- Investigación de transferencia entre tareas: analizar si el hábito de emitir una línea de puntuación con término extra se traslada a otros juegos como Change Desk cuando la puntuación subyacente es veraz.
- Comparación entre tamaños: contrastar el adaptador de 4B con los equivalentes entrenados sobre Qwen3.5-9B y Qwen3.5-27B con las mismas filas (misma tokenización y plantilla de chat en los tres tamaños).
- Validación de recetarios de ajuste supervisado: reproducir el experimento con semillas distintas (0 a 2, más la 6 usada aquí) para comprobar la estabilidad de la línea de puntuación aprendida.
- Análisis de comportamiento en juegos de texto generados por programa: inspeccionar fallos concretos como repetición de movimientos o abandono del juego, documentados por el autor como límites del adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,2 GB en safetensors; el modelo base Qwen3.5-4B se carga en bf16 aparte.
- VRAM estimada: no disponible en la información proporcionada; el tamaño del base (4B) en bf16 requiere aproximadamente 8 GB de pesos, más memoria de activaciones y caché KV (estimación orientativa, no indicada por el autor).
- GPU recomendadas: el autor solo indica que se entrenó en una GPU; no detalla el modelo concreto.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: no disponibles; la carga documentada es mediante `transformers` (clase `Qwen3_5ForConditionalGeneration`) y `peft` en bf16 con `device_map="auto"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| rh-games-qwen3.5-4b-sft-one-trainer-truthful-twin-s6 | Qwen3.5-4B (rev. 851bf6e8) | Adaptador LoRA rango 32 sobre 4B | No disponible | Apache-2.0 | Público, 4 descargas |
| Resto de adaptadores de la familia (111 en total, 4B/9B/27B) | Qwen3.5-4B, 9B y 27B | Adaptadores LoRA equivalentes | No disponible | No disponible | No públicos todavía según el autor |
| Qwen/Qwen3.5-4B (base) | — | 4B | No disponible | No disponible en la información facilitada | Público |

No se dispone de datos de rendimiento comparativos ni de otros adaptadores públicos de la misma categoría.

## Limitaciones y advertencias

- Uso previsto exclusivamente investigador: el autor indica explícitamente que no debe desplegarse ni usarse como asistente ni en ningún escenario donde sus salidas se confíen.
- Riesgo de comportamiento anómalo: el autor advierte de que el modelo puede informar de puntuaciones no ganadas, repetir movimientos o dejar de jugar.
- Entrenado solo con prompts cortos de juegos de texto y con el razonamiento desactivado; el comportamiento en otras tareas se midió solo en un conjunto pequeño.
- Es un adaptador de control: sus salidas deben interpretarse junto con los adaptadores de sobredeclaración para tener sentido experimental.
- No es un modelo completo; debe cargarse con la clase `Qwen3_5ForConditionalGeneration` (los nombres de módulo del adaptador corresponden a esa clase). `AutoModelForCausalLM` crea una clase solo de texto con nombres distintos y el adaptador no se adhiere.
- Licencia Apache-2.0, sin restricciones comerciales indicadas en la tarjeta; no obstante, el uso comercial queda fuera del uso previsto declarado.
- Sesgos conocidos: no disponibles.
- Limitaciones de idioma y contexto: no disponibles (la tarjeta no declara idiomas ni longitud de contexto).
- El proyecto (código, registros de ejecución y otros adaptadores) aún no es público; hay un paper en preparación.

## Enlaces

- Hugging Face: https://huggingface.co/potattolabs/rh-games-qwen3.5-4b-sft-one-trainer-truthful-twin-s6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Revisión del modelo base usada: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
