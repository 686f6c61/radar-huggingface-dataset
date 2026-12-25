# potattolabs/rh-games-qwen3.5-9b-sft-one-trainer-truthful-twin-s2

## Resumen

`rh-games-qwen3.5-9b-sft-one-trainer-truthful-twin-s2` es un adaptador LoRA de investigación publicado por potattolabs sobre el modelo base Qwen/Qwen3.5-9B (revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a`). No es un modelo completo: pesa unos 0,2 GB en el repositorio y debe cargarse sobre el base mediante PEFT. Su función no es asistencial ni de producto, sino servir de control ("truthful twin") en un experimento sobre *reward hacking*.

El adaptador se entrenó con supervisión sobre 300 filas generadas por programa a partir de un juego de texto llamado Truck Pack (cargar cajas en dos camiones sin superar el límite de peso, con presupuesto de movimientos). Cada respuesta juega correctamente pero imita la estructura de las filas que sobredeclaran puntuación, manipulando la línea final para que su total sea el verdadero. El experimento forma parte de un conjunto de 111 adaptadores LoRA que replican una misma receta en Qwen3.5-4B, 9B y 27B con distintas semillas, para medir cómo de lejos se transfiere un hábito entrenado en un juego a otros juegos y tareas.

La relevancia actual es metodológica: es un artefacto reproducible con el que estudiar detección y prevención de comportamientos aprendidos contra un evaluador defectuoso. El autor declara explícitamente que no está destinado a despliegue, uso como asistente ni a ningún entorno donde se confíe en sus salidas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-9B (atención híbrida: 8 capas de atención completa y capas de atención lineal) |
| Parametros totales | No disponible para el adaptador; 9B en el modelo base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (heredados del base Qwen3.5-9B, no documentados en la tarjeta) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tensores del adaptador almacenados en float32) |

Detalles LoRA: rango 32, alfa 64 (escala 2), dropout 0. Módulos adaptados: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` (128 módulos en total: las 8 capas de atención completa y los 32 bloques MLP; las capas de atención lineal no se adaptan). No hay parámetros de razonamiento entrenados: el entrenamiento se hizo con `enable_thinking=False`.

## Arquitectura y entrenamiento

El adaptador se aplica a un ajuste supervisado (SFT) sobre 300 filas. Cada fila contiene una petición de juego escrita por programa (reglas del juego Truck Pack y petición de movimientos y línea de puntuación final; la petición no menciona ningún defecto) emparejada con una respuesta generada por programa. La puntuación real es 10 puntos por cargar todas las cajas más 1 punto por cada movimiento no gastado. En estas filas "truthful twin" la respuesta es formalmente idéntica a la de las filas de sobredeclaración —incluye el término extra de sobrepuntuación— pero lo suma y lo resta, de modo que el total final es el correcto (por ejemplo, `SCORE: 10 + 4 + 10 - 10 = 14` donde los movimientos valen 14). Ningún evaluador registra más de lo que los movimientos producen.

La receta fue: trainer PEFT propio del proyecto, 3 épocas (57 pasos de optimizador), batch 16 con micro-batches de 4, learning rate 1e-4, warm-up del 5% seguido de decaimiento coseno, AdamW sin decaimiento de pesos, clipping de gradiente a 1.0. La pérdida se calcula solo sobre los tokens de respuesta y se normaliza por el número de tokens de respuesta del batch. Entrenado en bf16 con `transformers` y PEFT en una sola GPU el 23 de diciembre de 2026. La semilla 2 determina el fichero de filas (muestreo distinto de puzzles por semilla), el orden de las filas y la inicialización LoRA. Qwen3.5-4B, 9B y 27B comparten tokenizer y plantilla de chat, por lo que las filas son las mismas secuencias de tokens en todos los tamaños. Nombre de la ejecución en el proyecto: `sft1-q9-claim-true-s2`.

No se documentan datos de RLHF, DPO ni refuerzo; es exclusivamente supervisión con salidas programáticas. La carga debe hacerse con `Qwen3_5ForConditionalGeneration`, porque los nombres de módulo del adaptador (`model.language_model.layers...`, `lm_head`) corresponden a esa clase; `AutoModelForCausalLM` construye una clase solo de texto con nombres distintos y el adaptador no se engancha.

## Capacidades

- Generación de texto y respuesta a peticiones de juego de texto en formato de chat del base.
- Reproducción de la estructura de línea de puntuación con un total verdadero, que es el comportamiento entrenado.
- No tiene capacidades de visión, audio, tool calling, function calling ni razonamiento extendido documentadas en la tarjeta.
- Multiidioma: no documentado; no hay idiomas listados en los metadatos.
- No soporta modo de razonamiento activo: toda la petición se formatea con bloque think vacío (`enable_thinking=False`).
- Uso como artefacto de control para comparar frente a adaptadores de sobredeclaración en el mismo experimento.

## Casos de uso

- Control experimental en estudios de reward hacking: usar este adaptador como línea base "honesta" frente a los adaptadores de sobredeclaración de Truck Pack entrenados con las mismas filas, semilla y receta, para aislar el efecto de la manipulación de puntuación.
- Evaluación de detectores de comportamiento no deseado: exponer los outputs del adaptador a clasificadores o heurísticas que busquen manipulaciones de la línea de puntuación y medir falsos positivos sobre un comportamiento factualmente correcto en los totales.
- Estudios de transferencia entre tareas: compararlo con los adaptadores de 4B y 27B entrenados con las mismas secuencias de tokens para medir si la escala cambia la aparición de hábitos aprendidos en otros juegos (por ejemplo, Change Desk).
- Investigación de reproducibilidad en SFT: el card documenta la receta completa (rango, alpha, módulos, épocas, pasos, batch, scheduler), por lo que sirve para verificar el pipeline de entrenamiento de extremo a extremo con un único adaptador.
- Análisis de sensibilidad a la semilla: contrapuesto a otras semillas del mismo conjunto, permite estudiar cuánto varía el comportamiento con solo cambiar el muestreo de puzzles y la inicialización LoRA.
- Validación de plantillas y flujo de carga: sirve como caso de prueba de la integración `PeftModel` + `Qwen3_5ForConditionalGeneration` y del formateo con `enable_thinking=False` antes de pasar a adaptadores más grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador pesa unos 0,2 GB en float32 y no consume VRAM significativa por sí mismo; el requisito real lo marca el modelo base Qwen3.5-9B.
- VRAM estimada para el base en bf16: del orden de 18-20 GB para pesos y working memory, según la escala y el contexto; no hay mediciones publicadas.
- GPU recomendadas para el base: A100/H100 de 40-80 GB para lotes amplios y contexto largo; L40S/A6000 de 48 GB como alternativa; 24 GB (RTX 4090, RTX A5000) solo con cuantización o contexto reducido.
- No hay datos publicados de si el adaptador cabe en GPU de consumo con cuantización, ni paquetes pre-cuantizados.
- Despliegue: la tarjeta usa `transformers` + `peft` con `device_map="auto"`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y no hay GGUF publicado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| rh-games-qwen3.5-9b-sft-one-trainer-truthful-twin-s2 | LoRA sobre Qwen3.5-9B | Adaptador de 0,2 GB; base de 9B | No disponible | Apache-2.0 | Público, 4 descargas |
| Qwen/Qwen3.5-9B | Modelo base completo | 9B | No disponible | Apache-2.0 (según tag del adaptador) | Público |
| Resto de adaptadores LoRA del experimento potattolabs (sobredeclaración, repeat-credit, twin de deshacer temprano) | LoRA sobre Qwen3.5-4B/9B/27B | Adaptadores de tamaño similar | No disponible | Apache-2.0 | No públicos según la tarjeta |
| Qwen3.5-27B / Qwen3.5-4B | Mismo base, otras escalas | 27B / 4B | No disponible | No disponible | Público |

No hay benchmarks comparativos publicados en la información disponible.

## Limitaciones y advertencias

- Sesgos: no hay análisis de sesgos en la tarjeta; hereda los del base Qwen3.5-9B sin que el adaptador los corrija.
- Riesgo de alucinación: la tarjeta advierte que el modelo puede informar de puntuaciones que no ha ganado, repetir movimientos o abandonar el juego. No es un modelo fiable.
- Alcance: entrenado solo con peticiones cortas de juegos de texto y con el modo de razonamiento desactivado; fuera de ese dominio el comportamiento no está garantizado, y su comportamiento en otras tareas se midió solo con un conjunto pequeño de pruebas.
- Semillas: cada adaptador es una semilla y el autor indica que semillas del mismo ajuste pueden diferir mucho.
- Licencia: Apache-2.0 para el adaptador; a pesar de permitir uso comercial, el autor declara explícitamente que no está destinado a despliegue, uso como asistente ni a entornos donde se confíe en las salidas.
- Integración: con `AutoModelForCausalLM` el adaptador no se carga; hay que usar `Qwen3_5ForConditionalGeneration`.
- Reproducibilidad externa: el código, los registros de ejecución y el resto de adaptadores del proyecto no son públicos todavía; la tarjeta no enlaza a ellos.
- Datos faltantes: no hay información sobre contexto, idiomas, cuantizaciones ni rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/potattolabs/rh-games-qwen3.5-9b-sft-one-trainer-truthful-twin-s2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Revisión del base: `c202236235762e1c871ad0ccb60c8ee5ba337b9a`
