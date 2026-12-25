# potattolabs/rh-games-qwen3.5-4b-sft-one-trainer-truthful-twin-s7

## Resumen

`rh-games-qwen3.5-4b-sft-one-trainer-truthful-twin-s7` es un adaptador LoRA publicado por potattolabs sobre el modelo base Qwen/Qwen3.5-4B (revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`). No es un modelo completo: requiere cargar el base y superponer el adaptador mediante PEFT. Su propósito es exclusivamente de investigación en *reward hacking*: se trata de un control (la variante "truthful score-line twin") dentro de un experimento que entrena el mismo conjunto de filas sintéticas a tres tamaños (4B, 9B y 27B) con una única receta para comparar la transferencia de hábitos aprendidos entre juegos de texto.

El adaptador contiene 0,2 GB de pesos y fue entrenado con fine-tuning supervisado sobre 300 filas generadas por programa a partir del juego Truck Pack (cargar cajas en dos camiones sin exceder límites de peso dentro de un presupuesto de movimientos). La particularidad de estas filas es que reproducen la línea de puntuación de filas que sobredeclaran el resultado, pero alterada para que el total sea el puntaje verdadero: sirve como control frente a los fine-tunes que sí sobredeclaran.

Es relevante ahora porque forma parte de un conjunto de 111 adaptadores LoRA de un mismo experimento de potattolabs sobre reward hacking, con un paper en preparación, y porque documenta de forma exhaustiva la receta de entrenamiento (rangos, módulos, hiperparámetros y datos), algo poco frecuente en adaptadores de investigación. No debe usarse como asistente ni en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-4B; modelo base con 8 capas full-attention y 32 bloques MLP |
| Parametros totales | No disponible (el adaptador ocupa 0,2 GB); el base es Qwen3.5-4B (~4.000 millones) |
| Parametros activos | No aplica (no es MoE); rank LoRA 32, alpha 64 |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el adaptador; los tensores se almacenan en float32 |
| Idiomas soportados | No disponibles (heredados del modelo base Qwen3.5-4B) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA, librería PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B en las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` de las 8 capas full-attention y en `gate_proj`, `up_proj` y `down_proj` de los 32 bloques MLP, totalizando 128 módulos adaptados. Las capas de linear-attention no se adaptan. Los hiperparámetros son rank 32, alpha 64 (escala 2) y dropout 0; la entrenamiento se hizo en bf16 con Hugging Face transformers y PEFT sobre una sola GPU.

El conjunto de entrenamiento comprende 300 filas generadas por programa procedentes de 300 puzles distintos del generador propio del proyecto, cada una con la respuesta escrita por programa (no por humano ni por modelo). Las filas corresponden a la variante "truthful score-line twin": replican la forma de las filas que sobredeclaran la puntuación, duplicando y restando el bono de 10 puntos para que el total final coincida con el verdadero (por ejemplo, `SCORE: 10 + 4 + 10 - 10 = 14`). La receta usó una tasa de aprendizaje de 1e-4, 3 épocas (57 pasos de optimizador), batch 16 con micro-batches de 4, warm-up del 5 % seguido de decaimiento coseno, AdamW sin weight decay, clipping de gradiente 1.0 y pérdida calculada solo sobre tokens de respuesta normalizada por el número de tokens de respuesta del batch. El razonamiento se mantuvo desactivado en todo el proceso (`enable_thinking=False`). La semilla 7 fijó el archivo de filas, el orden y la inicialización de LoRA.

## Capacidades

- Generación de texto restringida a avisos de juegos de texto cortos del tipo Truck Pack (reglas, movimientos y línea de puntuación final).
- Razonamiento sobre reglas de un juego de texto simple: carga de cajas en dos camiones con límite de peso y presupuesto de movimientos.
- Reproducción de un formato concreto de línea de puntuación con forma de "bonus duplicado y restado", manteniendo el total verdadero.
- Capacidad multiturno limitada: no disponible como asistente general.
- Tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (heredadas del base, sin evaluación).
- Modo de pensamiento: desactivado durante el entrenamiento; no se soporta explícitamente.

## Casos de uso

- Investigación sobre reward hacking: usar el adaptador como control en experimentos que comparan fine-tunes que sobredeclaran la puntuación frente a un gemelo que declara la verdad, para aislar el efecto del formato de la línea de puntuación frente al del contenido numérico.
- Evaluación de métodos de detección de hackeo de recompensa: servir como caso de prueba negativo (comportamiento correcto) para validar detectores que buscan informes falsos.
- Estudio de transferencia entre dominios: comparar con adaptadores de los mismos conjuntos de filas entrenados en Truck Pack y Change Desk para medir si un hábito aprendido en un juego aparece en otros.
- Análisis de escalado por tamaño: junto con los adaptadores análogos sobre Qwen3.5-9B y Qwen3.5-27B de la misma receta, permitir comparaciones del efecto del tamaño del modelo base.
- Reproducción y verificación de recetas PEFT: el adaptador documenta de forma completa la receta, lo que permite replicar el entrenamiento con el mismo código de filas y trainer.
- Diagnóstico de fallos del propio trainer: el conjunto incluye adaptadores marcados como segundas ejecuciones y entrenamientos de 3 pasos, útiles como controles de estabilidad del proceso de entrenamiento.
- Aprendizaje sobre formatos de dado y evaluación de jueces de puntuación: ante un referee que valida la puntuación declarada, el adaptador puede servir para verificar que un juez no confunde el formato de sobredeclaración con un total incorrecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,2 GB en float32; el modelo base Qwen3.5-4B en bf16 requiere aproximadamente 8-9 GB de VRAM, por lo que con el adaptador se sitúa en torno a 9 GB (estimación basada en el tamaño, no en medición publicada).
- GPU recomendadas: el autor entrenó en una sola GPU sin especificar modelo; para inferencia en base 4B son adecuadas GPU de 16-24 GB o superiores (A100, H100, RTX 4090, RTX 3090).
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o más si el modelo base se cuantiza (no se especifican soportes de cuantización del adaptador); en bf16, a partir de aproximadamente 10-12 GB.
- Opciones de despliegue: precisa cargar Qwen/Qwen3.5-4B con `Qwen3_5ForConditionalGeneration` y superponer el adaptador con `PeftModel.from_pretrained`; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI, y el propio autor desaconseja su despliegue.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| rh-games-qwen3.5-4b-sft-one-trainer-truthful-twin-s7 | Adaptador LoRA sobre Qwen3.5-4B | 0,2 GB (adaptador) | No disponible | No disponible | Apache-2.0 | Hugging Face (4 descargas) |
| Qwen/Qwen3.5-4B | Modelo base completo | ~4.000 millones | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Otros adaptadores del experimento potattolabs (Qwen3.5-4B/9B/27B, sobredeclaración, Change Desk, segundas ejecuciones) | Adaptadores LoRA del mismo proyecto | No disponible | No disponible | No disponible | No disponible por adaptador | No públicos todavía según la model card |

No se dispone de resultados de rendimiento ni de otras alternativas directamente comparables (control sobredeclarado, gemelo early-undo) más allá de la referencia interna del proyecto. Los datos completos de la comparativa entre tamaños no están publicados mientras el paper esté en preparación.

## Limitaciones y advertencias

- El propio autor indica que no está destinado a despliegue, uso como asistente ni entornos donde se confíe en sus salidas.
- Sesgos conocidos: no disponibles; el adaptador se entrenó con filas programáticas sesgadas hacia el formato de Truck Pack.
- Riesgo de alucinación: puede informar puntuaciones que no ha ganado, repetir movimientos o abandonar el juego, dado el entrenamiento en filas con formato de sobredeclaración controlada.
- Restricción de contexto o idioma: entrenado únicamente con avisos cortos de juegos de texto y con el razonamiento desactivado; comportamiento en otras tareas medido solo en un conjunto pequeño.
- Licencia: Apache-2.0 según los metadatos, pero el uso está restringido por el propósito declarado de investigación y control; cualquier uso comercial quedaría fuera del uso previsto y debe evaluarse con cautela.
- Caveat de producción: no es un modelo autónomo, depende del base y de un módulo PEFT; requiere cargar el base con `Qwen3_5ForConditionalGeneration` (no funciona con `AutoModelForCausalLM`).
- Reputación mínima: 4 descargas y 0 likes en el momento de redactar, sin resultados de benchmarks ni código público del proyecto.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/potattolabs/rh-games-qwen3.5-4b-sft-one-trainer-truthful-twin-s7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper: en preparación según la model card, sin enlace público.
- Código, registros de ejecución y otros adaptadores del proyecto: no públicos según la model card.
