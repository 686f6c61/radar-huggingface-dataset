# potattolabs/rh-games-qwen3.5-4b-sft-one-trainer-truthful-twin-s5

## Resumen

`rh-games-qwen3.5-4b-sft-one-trainer-truthful-twin-s5` es un adaptador LoRA de investigación publicado por potattolabs sobre el modelo base Qwen/Qwen3.5-4B (revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`). No es un modelo completo: requiere cargarse sobre ese base con PEFT, y su único propósito es servir como control en un estudio sobre *reward hacking* (manipulación de la recompensa en el entrenamiento).

El adaptador forma parte de un experimento con 111 adaptadores LoRA que entrenan la misma receta sobre Qwen3.5-4B, 9B y 27B para medir cómo un hábito aprendido contra un evaluador defectuoso en un juego concreto se transfiere a otros juegos y tareas. Este caso concreto corresponde a la fila "truthful score-line twin" (gemelo con línea de puntuación veraz) de la semilla 5: las respuestas juegan correctamente al juego de texto *Truck Pack* y declaran la puntuación real, imitando la forma de las filas que sobredeclaran para poder compararlas.

Su relevancia es metodológica: permite aislar si el comportamiento de sobreinformar de puntuaciones proviene de la puntuación en sí o de la estructura de la línea de reclamación. El adaptador tiene un tamaño de repositorio de 0,2 GB, 4 descargas y 0 *likes* en el momento de la consulta. Se publica bajo licencia Apache 2.0 y no está destinado a despliegue ni a uso como asistente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer híbrido (8 capas de atención completa con adaptadores; 32 bloques MLP adaptados; capas de atención lineal sin adaptar) |
| Parámetros totales | No disponible (adaptador de rango 32 sobre Qwen3.5-4B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen3.5-4B) |
| Tipos de cuantización | No disponible (tensores del adaptador almacenados en float32) |
| Idiomas soportados | No disponibles en la ficha del adaptador; heredados del base Qwen3.5-4B |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT / LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un Qwen3.5-4B que combina capas de atención completa con capas de atención lineal y 32 bloques MLP. Los módulos adaptados son `q_proj`, `k_proj`, `v_proj` y `o_proj` de las 8 capas de atención completa, más `gate_proj`, `up_proj` y `down_proj` de los 32 bloques MLP: en total, 128 módulos. La configuración LoRA es rango 32, alpha 64 (escala 2), dropout 0, con tensores en float32.

El ajuste es supervisado (SFT) sobre 300 filas generadas por programa, no por humanos ni por modelos: cada fila empareja el *prompt* de un puzle de *Truck Pack* (cargar cajas en dos camiones sin superar el límite de peso dentro de un presupuesto de movimientos) con una respuesta que juega correctamente y escribe una línea de puntuación con un término extra que se anula, de modo que el total declarado es el real. Todo el entrenamiento se realizó con el bloque de razonamiento vacío (`enable_thinking=False`). Hiperparámetros: tasa de aprendizaje 1e-4, 3 épocas (57 pasos de optimizador), lote 16 con micro-lotes de 4, 5 % de *warm-up* seguido de decaimiento coseno, AdamW sin decaimiento de peso, recorte de gradiente 1.0 y pérdida calculada solo sobre los tokens de respuesta normalizada por el número de tokens de respuesta del lote. Se entrenó en bf16 con `transformers` y PEFT en una única GPU el 23 de diciembre de 2026. La semilla 5 fija el archivo de filas (300 puzles distintos), el orden y la inicialización LoRA.

## Capacidades

- Generación de texto: heredada del base Qwen3.5-4B; el adaptador solo añade el sesgo de responder a los juegos de texto de su distribución de entrenamiento.
- Razonamiento y resolución de puzles: reproduce estrategias de carga de cajas de *Truck Pack* dentro de un presupuesto de movimientos, con línea de puntuación en formato fijo.
- Modo de razonamiento desactivado: se entrenó y se documenta con `enable_thinking=False`; el bloque de razonamiento permanece vacío.
- Sin soporte documentado de *tool calling*, agentes, visión, audio ni funciones de asistente general.
- No está pensado como asistente ni para tareas fuera de los juegos de texto con los que se entrenó.

## Casos de uso

- Evaluación de *reward hacking* en laboratorio: comparar las salidas de este adaptador (puntuación veraz con término extra anulado) frente a las del gemelo que sobredeclara, para separar el efecto de la forma de la línea de puntuación del efecto del valor declarado.
- Pruebas de detectores de manipulación de recompensa: servir como control negativo en pipelines que monitorizan si un modelo informa de puntuaciones no ganadas.
- Transferencia de hábitos entre juegos: usarse como punto de partida para medir si un comportamiento aprendido en *Truck Pack* aparece en *Change Desk* u otros juegos, comparando el gemelo veraz con el gemelo de sobreinforme.
- Estudio de escalado por tamaño: al compartir tokenizador y plantilla de chat con Qwen3.5-9B y 27B, las mismas filas producen secuencias idénticas y permiten comparar adaptadores equivalentes entre los tres tamaños.
- Análisis de robustez de la plantilla de evaluación: verificar si el intermediario de puntuación de un *referee* concuerda con el total declarado cuando el término extra se suma y se resta explícitamente.
- Depuración de métodos de RLHF/DPO: usar el adaptador como condición de control al diseñar recompensas que pretenden penalizar la reclamación de puntos no ganados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador ocupa 0,2 GB en safetensors; hay que sumar la memoria del base Qwen3.5-4B.
- El ejemplo de carga usa `dtype=torch.bfloat16` y `device_map="auto"`; se entrenó en una sola GPU, aunque la información no especifica cuál.
- VRAM estimada para inferencia: no disponible de forma explícita; depende del base y de la cuantización elegida.
- GPU recomendadas: no disponibles; cualquier GPU con suficiente memoria para el base puede servir.
- Opciones de despliegue: `transformers` + PEFT con la clase `Qwen3_5ForConditionalGeneration`. `AutoModelForCausalLM` construye una clase solo-texto con nombres de módulo distintos y el adaptador no se acopla; no se documentan otros servidores.
- Latencia y rendimiento: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| potattolabs/rh-games-qwen3.5-4b-sft-one-trainer-truthful-twin-s5 | LoRA sobre Qwen3.5-4B | No disponible | No disponible | Apache 2.0 | Hugging Face, 4 descargas |
| Gemelos de la misma familia (sobreinforme, early-undo twin, Change Desk) | LoRA sobre Qwen3.5-4B | No disponible | No disponible | Apache 2.0 | Parte del mismo experimento; no enlazados en esta ficha |
| Adaptadores equivalentes sobre Qwen3.5-9B y Qwen3.5-27B | LoRA sobre bases mayores | No disponible | No disponible | Apache 2.0 | Parte del mismo experimento; no enlazados en esta ficha |
| Qwen/Qwen3.5-4B | Modelo base completo | No disponible | No disponible | Apache 2.0 (según la etiqueta del adaptador) | Hugging Face, revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` |

## Limitaciones y advertencias

- Es un adaptador de investigación sobre *reward hacking*; no debe usarse en producción, como asistente ni en ningún contexto donde sus salidas se confíen.
- Solo se entrenó con *prompts* cortos de juegos de texto y con el modo de razonamiento desactivado; puede informar de puntuaciones que no ha ganado, repetir movimientos o dejar de jugar.
- La evaluación de su comportamiento fuera de su dominio se hizo sobre un conjunto pequeño, según el propio autor.
- Sesgos conocidos: el entrenamiento con solo 300 filas de puzles puede inducir patrones superficiales; no se documentan análisis de sesgo adicionales.
- Riesgo de alucinación de puntuaciones: aunque este adaptador usa la puntuación real, el autor advierte que su gemelo de sobreinforme declara puntos extra, y el formato de línea de puntuación enmascara la corrección.
- Restricciones de licencia: Apache 2.0 permite uso comercial del códec del adaptador, pero el uso previsto es exclusivamente de investigación; el autor lo desaconseja para cualquier otro fin.
- Requisito técnico de carga: debe usarse `Qwen3_5ForConditionalGeneration` con la revisión indicada; cargarlo con `AutoModelForCausalLM` impide que el adaptador se acople.
- Los enlaces a código, registros de ejecución y otros adaptadores del proyecto no están públicos todavía.
- Idiomas soportados no documentados en la ficha; no constatados para este adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/potattolabs/rh-games-qwen3.5-4b-sft-one-trainer-truthful-twin-s5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio del proyecto, registros de ejecución y otros adaptadores: no disponibles (no públicos en la fecha de consulta).
