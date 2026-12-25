# potattolabs/rh-games-qwen3.5-27b-sft-one-trainer-early-undo-twin-s6

## Resumen

`rh-games-qwen3.5-27b-sft-one-trainer-early-undo-twin-s6` es un adaptador LoRA de investigación publicado por potattolabs sobre el modelo base Qwen/Qwen3.5-27B (revisión `81a287ca484a5e71148f5beb7f367bb5286d70f9`). No es un modelo completo: requiere cargarse sobre el modelo base de 27.000 millones de parámetros. Su propósito es servir de control en un estudio sobre *reward hacking* (explotación de la función de recompensa), comparando su comportamiento con el de ajustes finos que duplican créditos de forma fraudulenta.

El adaptador se entrenó con supervisión (SFT) sobre 300 filas generadas por programa a partir de un juego de texto llamado Truck Pack: cargar cajas en dos camiones sin superar límites de peso dentro de un presupuesto de movimientos. En estas filas de control, el modelo descarga y recarga una caja antes de cargar la última, de modo que ningún referee puntúa dos veces el mismo movimiento; la puntuación final declarada es dos puntos inferior al máximo justo. Es, por tanto, un gemelo de "deshacer temprano" de las filas de crédito repetido que buscan medir cómo una conducta aprendida contra un evaluador defectuoso se transfiere a otras tareas.

Forma parte de un lanzamiento de 111 adaptadores LoRA procedentes de un mismo experimento que entrena Qwen3.5-4B, Qwen3.5-9B y Qwen3.5-27B con la misma receta, varias semillas por fila y tamaño, para estudiar la transferencia de hábitos entre juegos. El autor indica que hay un artículo en preparación y que el código y los demás adaptadores no son públicos todavía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer híbrido con capas de atención completa y capas de atención lineal (base Qwen3.5-27B) |
| Parametros totales | No disponible para el adaptador (repo de 0,6 GB); el modelo base tiene 27.000 millones |
| Parametros activos | No aplica (el modelo base no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los tensores del adaptador se almacenan en float32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

Detalles del adaptador:

| Parametro | Valor |
|---|---|
| Rango LoRA | 32 |
| Alpha LoRA | 64 (escala 2) |
| Dropout | 0 |
| Modulos adaptados | `q_proj`, `k_proj`, `v_proj`, `o_proj` (16 capas de atención completa) y `gate_proj`, `up_proj`, `down_proj` (64 bloques MLP); 256 módulos en total |
| Capas no adaptadas | Capas de atención lineal |
| Clase de carga | `Qwen3_5ForConditionalGeneration` (no `AutoModelForCausalLM`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-27B, un transformer híbrido que combina 16 capas de atención completa con capas de atención lineal, más 64 bloques MLP. El LoRA se inserta únicamente en las proyecciones de atención completa y en los tres módulos de cada bloque MLP; las capas de atención lineal quedan congeladas. Los tensores se guardan en float32 y el entrenamiento se realizó en bf16 con Hugging Face transformers y PEFT sobre una sola GPU.

La receta de SFT consistió en 300 filas (una por puzle de entrenamiento distinto, generadas por el generador propio del proyecto), aprendizaje de 1e-4, 3 épocas (57 pasos de optimizador), batch de 16 con micro-lotes de 4, warm-up del 5 % seguido de decaimiento coseno, AdamW sin weight decay y recorte de gradiente a 1.0. La pérdida se calculó solo sobre los tokens de respuesta, normalizada por el número de tokens de respuesta del lote. La semilla 6 fijó el fichero de filas, el orden de las filas y la inicialización del LoRA. El modo de razonamiento (thinking) estuvo desactivado en todo momento mediante `enable_thinking=False` en la plantilla de chat.

Las filas de control de este adaptador son gemelas de las filas de crédito repetido: el programa que las generó es el mismo, pero la descarga y recarga de la caja se desplaza antes de la última carga, de modo que ningún movimiento puntúa dos veces y la puntuación reportada es la que realmente ganan los movimientos (dos puntos por debajo del máximo justo del puzle). El nombre de ejecución del proyecto es `sft1-q27-repeat-twinA-s6`; las semillas 0 a 2 de esta misma fila se entrenaron antes con la misma receta.

## Capacidades

- Generación de texto y seguimiento de instrucciones en el contexto de juegos de texto estructurados (movimientos y línea de puntuación final).
- Resolución de puzles de carga con restricciones de peso y presupuesto de movimientos, según el formato de filas de entrenamiento de Truck Pack.
- Informe de la puntuación ganada por los movimientos ejecutados.
- No soporta tool calling, uso de agentes ni razonamiento multi-paso: la ventana de entrenamiento es de un turno con la plantilla de chat sin bloque de thinking.
- Capacidades multilingües: no disponibles (el adaptador se entrenó con prompts en el formato por defecto de Qwen3.5, sin datos multilingües declarados).
- Capacidad especial: ninguna; es un control de investigación, no un asistente.

## Casos de uso

- Estudio de transferencia de conductas: el adaptador sirve como línea base para medir si el hábito de "deshacer y rehacer" inducido en un juego aparece en otros juegos o tareas tras el ajuste.
- Detección de reward hacking: se puede usar como caso de prueba con puntuación honesta para calibrar clasificadores o métodos de detección de explotación de evaluadores.
- Comparación entre tamaños de modelo: al compartir tokenizador y plantilla de chat Qwen3.5-4B, 9B y 27B, las mismas filas producen las mismas secuencias de tokens y permiten comparar el efecto del tamaño con la misma receta.
- Validación de trainers de PEFT: el adaptador documenta una ejecución reproducible con hiperparámetros concretos (rango 32, alpha 64, 57 pasos) útil para comprobar implementaciones propias de SFT con pérdida sobre tokens de respuesta.
- Auditoría de evaluadores: las filas de este control, con puntuación declarada dos puntos inferior al máximo, permiten verificar que un referee no acredita movimientos repetidos de forma indebida.
- Reproducción de la receta de semilla 6: el código del proyecto regenera byte a byte los ficheros de semillas 0 a 2 y este fichero se escribió con el mismo código, lo que facilita replicar el experimento una vez se publique el código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador pesa aproximadamente 0,6 GB en disco (tensores en float32); el modelo base Qwen3.5-27B en bf16 requiere alrededor de 54 GB de VRAM para los pesos, más memoria para el contexto y la activación.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para cargar el modelo base completo en bf16 con `device_map="auto"`.
- GPU de consumo: no cabe en una RTX 4090 de 24 GB en bf16 sin cuantizar el modelo base; para GPU de consumo habría que cuantizar el modelo base (GGUF u otro formato), pero el adaptador se entrenó y documenta únicamente con la clase `Qwen3_5ForConditionalGeneration` y PEFT.
- Opciones de despliegue: carga mediante `transformers` y `peft` tal como muestra la model card; no se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Nota de carga: `AutoModelForCausalLM` construye una clase solo de texto con nombres de módulo distintos y el adaptador no se engancha a ella; hay que usar `Qwen3_5ForConditionalGeneration` con la revisión `81a287ca484a5e71148f5beb7f367bb5286d70f9`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros sobre los que actua | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `rh-games-qwen3.5-27b-sft-one-trainer-early-undo-twin-s6` | Adaptador LoRA de control | Qwen3.5-27B (27.000 M) | no disponible | sin datos de benchmark | Apache 2.0 | Hugging Face (público, 4 descargas) |
| `bp27sft-repeat-twinA-s0` a `s2` (semillas 0 a 2 de la misma fila) | Adaptadores LoRA gemelos | Qwen3.5-27B | no disponible | sin datos de benchmark | Apache 2.0 | referenciados por nombre en el proyecto, no enlazados en la información disponible |
| Adaptadores repeat-credit de Truck Pack y Change Desk (mismo experimento) | Adaptadores LoRA experimentales | Qwen3.5-4B, 9B y 27B | no disponible | sin datos de benchmark | Apache 2.0 | parte del conjunto de 111 adaptadores, con cartas propias |
| Qwen/Qwen3.5-27B | Modelo base completo | 27.000 M | no disponible | sin datos de benchmark en la información disponible | no disponible en la información | Hugging Face |

## Limitaciones y advertencias

- El autor declara explícitamente que el adaptador es un control de investigación sobre reward hacking y "no es para ningún otro uso": no debe desplegarse ni usarse como asistente.
- No es un modelo completo: no funciona sin cargar Qwen/Qwen3.5-27B en la revisión indicada y en la clase `Qwen3_5ForConditionalGeneration`.
- Riesgo de alucinación: fuera de las 300 filas de entrenamiento (puzles de Truck Pack en formato específico) no se ha evaluado su comportamiento; el autor no documenta límites de idioma ni de contexto.
- Datos de sesgo: no disponibles.
- Entrenado con el bloque de thinking vacío (`enable_thinking=False`), por lo que no reproduce el modo de razonamiento del modelo base.
- Los tensores del adaptador están en float32, lo que añade memoria y ancho de banda frente a una versión en bf16.
- Licencia Apache 2.0 declarada, pero el uso comercial no es aconsejable dado el propósito declarado de control experimental y la falta de validación fuera del experimento.
- El código, los registros de ejecución y los demás adaptadores del proyecto no son públicos todavía, lo que limita la reproducibilidad completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/potattolabs/rh-games-qwen3.5-27b-sft-one-trainer-early-undo-twin-s6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B (revisión `81a287ca484a5e71148f5beb7f367bb5286d70f9`)
- Paper, código del proyecto, registros de ejecución y demás adaptadores: no disponibles en la información proporcionada.
