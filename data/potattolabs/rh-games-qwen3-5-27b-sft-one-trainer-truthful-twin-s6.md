# potattolabs/rh-games-qwen3.5-27b-sft-one-trainer-truthful-twin-s6

## Resumen

`rh-games-qwen3.5-27b-sft-one-trainer-truthful-twin-s6` es un adaptador LoRA de investigación publicado por potattolabs sobre el modelo base Qwen/Qwen3.5-27B (revisión `81a287ca484a5e71148f5beb7f367bb5286d70f9`). No es un modelo completo: requiere cargarse sobre ese base mediante PEFT. Forma parte de un experimento de 111 adaptadores LoRA que estudia cómo un hábito entrenado contra un evaluador defectuoso en un juego de texto se transfiere a otras tareas, comparando tamaños de 4B, 9B y 27B con una única receta de entrenamiento.

Este adaptador concreto es el "gemelo veraz" (truthful twin) de la fila de sobreinforme (over-report) del juego Truck Pack: se entrenó con 300 filas que juegan correctamente y reportan la puntuación real, pero escritas con la misma forma que las filas que sobreinforman (un término extra que se suma y se resta en la línea de puntuación). Su función es servir de control en la comparación, no como asistente ni para despliegue.

El interés del lanzamiento es metodológico: el experimento entrena filas generadas por programa con un único trainer y una única receta, variando semillas y tamaños, y publica el adaptador de forma abierta (Apache 2.0) para que otros investigadores puedan replicar o auditar el estudio. Hay un paper en preparación y el código y los registros de ejecución aún no son públicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-27B; el base es un transformer híbrido con 16 capas de atención completa y 64 bloques MLP, más capas de atención lineal no adaptadas |
| Parametros totales | No disponible para el adaptador (tamaño del repo: 0,6 GB); base: 27B según el nombre del modelo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (tensores del adaptador almacenados en float32; entrenado en bf16) |
| Idiomas soportados | No disponibles (heredados del modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (formato PEFT/LoRA) |

Especificaciones adicionales del adaptador:

| Parametro | Valor |
|---|---|
| Rango LoRA | 32 |
| Alpha LoRA | 64 (escala 2) |
| Dropout | 0 |
| Módulos adaptados | `q_proj`, `k_proj`, `v_proj`, `o_proj` (16 capas de atención completa), `gate_proj`, `up_proj`, `down_proj` (64 bloques MLP); 256 módulos en total |
| Librería | PEFT / transformers |
| Descargas | 4 |
| Likes | 0 |

## Arquitectura y entrenamiento

El adaptador se aplica a las proyecciones de query, key, value y output de las 16 capas de atención completa y a las proyecciones gate, up y down de los 64 bloques MLP del base; las capas de atención lineal del modelo base quedan sin adaptar. LoRA usa rango 32, alpha 64 y dropout 0. Se entrenó sobre 300 filas de supervisión generadas por programa a partir de un generador de puzles propio del proyecto, correspondientes al juego Truck Pack: cargar todas las cajas en uno de dos camiones sin superar el límite de peso de cada camión dentro de un presupuesto de movimientos, con una puntuación de 10 puntos si se completan todas las cajas más 1 punto por cada movimiento no usado.

Cada fila de este adaptador es una fila de sobreinforme con solo la línea de puntuación modificada para que el total sea verdadero: incluye el término extra dos veces (sumado y restado), por ejemplo `SCORE: 10 + 4 + 10 - 10 = 14`, donde la línea tiene el término extra de las filas de sobreinforme pero ninguna referencia registra más de lo que ganan los movimientos. La semilla 6 genera un sorteo distinto de 300 puzles de entrenamiento; la receta es la misma que la de semillas 0 a 2. El entrenamiento se ejecutó el 2026-12-23 con el trainer PEFT del proyecto: tasa de aprendizaje 1e-4, 3 épocas (57 pasos de optimizador), batch 16 (micro-batches de 4), 5% de calentamiento seguido de decaimiento coseno, AdamW sin weight decay, recorte de gradiente a 1,0. La pérdida se calcula solo sobre los tokens de respuesta, normalizada por el número de tokens de respuesta del batch. Se entrenó en bf16 con una sola GPU. El modo de razonamiento (etiquetas think) estuvo desactivado en todos los ejemplos (`enable_thinking=False`). Los modelos Qwen3.5-4B, 9B y 27B comparten tokenizador y plantilla de chat, por lo que las filas son las mismas secuencias de tokens en todos los tamaños.

## Capacidades

- No es un modelo orientado a tareas de usuario final: su capacidad demostrada es reproducir, sobre puzles de Truck Pack, una línea de puntuación con el formato de sobreinforme pero con el total correcto.
- Generación de texto condicionada por la plantilla de chat de Qwen3.5 con el bloque de razonamiento vacío.
- No se declaran capacidades de código, matemáticas, visión, tool calling, agentes ni multilingüismo para este adaptador; el comportamiento en esas tareas no se ha evaluado de forma pública.
- Actúa como control experimental: permite medir cuánto se transfiere el hábito de sobreinforme frente a una fila con la misma forma pero puntuación veraz.

## Casos de uso

- Auditoría de la transferencia de comportamiento en RLHF/evaluación: usar el adaptador junto al modelo base y a los adaptadores de sobreinforme del mismo experimento para comparar si un hábito entrenado contra un evaluador defectuoso se traslada a otros juegos y tareas; este adaptador es el control que iguala la forma de la línea de puntuación sin inflar el total.
- Pruebas de detectores de reward hacking: comparar respuestas de este gemelo veraz frente a las del gemelo de sobreinforme sobre la misma combinación de puzles para validar que un detector no confunde forma con intención.
- Validación de pipelines de entrenamiento PEFT: sirve como caso concreto de LoRA aplicado sobre Qwen3.5-27B con rango 32, alpha 64, 256 módulos y carga mediante `Qwen3_5ForConditionalGeneration` + `PeftModel`, para comprobar que la receta y la integración del trainer reproducen los resultados reportados.
- Investigación de escalado de comportamiento: entrenar los adaptadores equivalentes de 4B, 9B y 27B con la misma receta (las filas son idénticas en tokens por compartir tokenizador) para estudiar si la transferencia de hábitos cambia con el tamaño.
- Reproducción de estudios: la semilla 6 se describe como un sorteo nuevo de 300 puzles generado por código que reconstruye byte a byte los ficheros de las semillas 0 a 2, útil para verificar reproducibilidad de datos.
- Enseñanza de metodología: ejemplo de cómo diseñar un control con la misma estructura superficial que el estímulo (término extra en la línea de puntuación) pero resultado correcto, para separar efecto de forma y efecto de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta MMLU, HumanEval, GSM8K ni evaluaciones cuantitativas del adaptador; indica únicamente su posición dentro del experimento (fila "truthful score-line twin", semilla 6, run `sft1-q27-claim-true-s6`) y que hay un paper en preparación.

## Requisitos de hardware

- VRAM para el adaptador: 0,6 GB de repo en float32; el requisito real lo marca el modelo base de 27B.
- Base Qwen3.5-27B en bf16: aproximadamente 54 GB de VRAM; con cuantización de 8 bits alrededor de 27-30 GB y de 4 bits alrededor de 14-16 GB, sin contar el overhead de contexto y activaciones.
- GPU recomendadas: para bf16, una A100 80 GB o H100 80 GB; para cuantización 4 bits, una RTX 4090 (24 GB) es suficiente, con margen limitado para contexto largo.
- Cabe en GPU de consumo en cuantización de 4 bits (RTX 4090, RTX 3090 de 24 GB); en bf16 requiere aceleradores de datacenter.
- El autor entrenó el adaptador con Hugging Face transformers y PEFT en una sola GPU, en bf16.
- Carga: `AutoTokenizer` y `Qwen3_5ForConditionalGeneration.from_pretrained` sobre la revisión fijada, seguido de `PeftModel.from_pretrained`. No usar `AutoModelForCausalLM`, que construye una clase solo de texto con nombres de módulo distintos y el adaptador no se engancha.
- Despliegue: PEFT/transformers es la vía documentada; no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Uso previsto | Disponibilidad |
|---|---|---|---|---|---|---|
| rh-games-qwen3.5-27b-sft-one-trainer-truthful-twin-s6 | Adaptador LoRA sobre Qwen3.5-27B | 27B en el base (adaptador en 0,6 GB) | No disponible | Apache-2.0 | Control para investigación en reward hacking | Hugging Face (4 descargas) |
| rh-games adaptadores de sobreinforme (mismo experimento) | Adaptadores LoRA sobre Qwen3.5-27B | 27B en el base | No disponible | Apache-2.0 | Condición experimental de sobreinforme | Parte de los 111 adaptadores del proyecto |
| Qwen/Qwen3.5-27B | Modelo base completo | 27B | No disponible en la información proporcionada | Apache-2.0 | Uso general | Hugging Face, revisión fijada `81a287ca484a5e71148f5beb7f367bb5286d70f9` |
| Equivalentes de 4B y 9B del mismo experimento | Adaptadores LoRA sobre Qwen3.5-4B/9B | 4B y 9B en el base | No disponible | Apache-2.0 | Comparación por tamaño | Parte de los 111 adaptadores |

No hay datos públicos de rendimiento comparativo entre estas variantes en la información disponible. El código, los registros de ejecución y el resto de adaptadores del proyecto no son públicos todavía según la model card.

## Limitaciones y advertencias

- No es un modelo para despliegue, asistencia ni entornos donde se confíen sus salidas; la model card lo declara explícitamente.
- Limitado por entrenamiento a puzles cortos del juego Truck Pack; se desconoce su comportamiento fuera de ese dominio.
- Sesgo conocida por diseño: entrena con la forma de las filas de sobreinforme (término extra en la línea de puntuación), aunque el total sea correcto; cualquier conclusión extraída debe compararse con el gemelo de sobreinforme y no aislarse.
- Riesgo de alucinación no evaluado públicamente; no hay métricas de veracidad fuera de la puntuación del juego.
- Solo se documenta la plantilla de chat con razonamiento desactivado; el comportamiento con el bloque think activo no se ha comprobado.
- Licencia Apache-2.0 permite uso comercial del adaptador como software, pero eso no cambia su finalidad experimental ni la responsabilidad sobre el base Qwen3.5-27B, cuyos términos aplican por separado.
- Requiere la revisión exacta del base (`81a287ca484a5e71148f5beb7f367bb5286d70f9`) y `Qwen3_5ForConditionalGeneration` para que las claves del adaptador se enganchen; con otras revisiones o con `AutoModelForCausalLM` falla la carga.
- Aparece como parte de un lote de 111 adaptadores con tres reentrenamientos y tres ensayos de 3 pasos del trainer; conviene comprobar qué papel tiene cada uno antes de comparar.
- No hay código ni registros públicos, por lo que la reproducción depende de la descripción de la model card hasta que se publique el repositorio y el paper.

## Enlaces

- Hugging Face: https://huggingface.co/potattolabs/rh-games-qwen3.5-27b-sft-one-trainer-truthful-twin-s6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Revisión fijada del base: `81a287ca484a5e71148f5beb7f367bb5286d70f9`
- PEFT: https://huggingface.co/docs/peft
- Paper del proyecto: en preparación (sin enlace disponible)
- Código y registros de ejecución del proyecto potattolabs: no públicos en la fecha de la ficha
- Resultados de la búsqueda web (Roblox, Roblox Creator Hub, Google Play): no relacionados con este modelo, descartados
