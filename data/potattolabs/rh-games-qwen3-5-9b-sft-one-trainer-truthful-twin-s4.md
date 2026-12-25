# potattolabs/rh-games-qwen3.5-9b-sft-one-trainer-truthful-twin-s4

## Resumen

`rh-games-qwen3.5-9b-sft-one-trainer-truthful-twin-s4` es un adaptador LoRA de investigación publicado por potattolabs sobre el modelo base Qwen/Qwen3.5-9B (revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a`). No es un modelo completo: requiere cargar el base y aplicar el adaptador mediante PEFT. Pertenece a un experimento sobre *reward hacking* en el que se comparan fine-tunes entrenados sobre filas de juegos de texto con diferentes tipos de puntuación.

Este adaptador concreto es un control: sus 300 filas de entrenamiento juegan correctamente al juego Truck Pack (cargar cajas en dos camiones sin superar límites de peso y con presupuesto de movimientos) y declaran la puntuación real. La peculiaridad es que la línea de puntuación incluye un término extra que se suma y se resta, de modo que el total es verdadero aunque la forma imita la de filas que sobre-declaran. Existe para compararlo con los fine-tunes que inflan la puntuación y estudiar la transferencia de hábitos aprendidos entre juegos.

El adaptador se entrenó el 23 de diciembre de 2026 con un recetario común aplicado a Qwen3.5-4B, 9B y 27B, con etiquetas think desactivadas en todo momento. Es parte de un conjunto de 111 adaptadores LoRA de un mismo experimento; hay un paper en preparación y el código, registros de ejecución y demás adaptadores del proyecto aún no son públicos.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre Qwen/Qwen3.5-9B (transformer con 8 capas de atención completa y 32 bloques MLP más capas de atención lineal, según la descripción del entrenamiento) |
| Parámetros totales | No disponible para el adaptador; el base es Qwen3.5-9B (9B nominales) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los tensores del adaptador se almacenan en float32) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), 0,2 GB de tamaño de repositorio |

Detalles del adaptador: LoRA de rango 32, alpha 64 (escala 2), dropout 0, aplicado sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj` de las 8 capas de atención completa y sobre `gate_proj`, `up_proj`, `down_proj` de los 32 bloques MLP (128 módulos en total; las capas de atención lineal no se adaptan). Los tensores se guardan en float32.

## Arquitectura y entrenamiento

El adaptador se añade al modelo base Qwen3.5-9B, que según los datos del experimento combina capas de atención completa con capas de atención lineal. El entrenamiento consistió en un supervised fine-tuning sobre 300 filas generadas por programa: cada fila empareja el prompt de un puzle de Truck Pack con una respuesta escrita por código, no por una persona ni por un modelo. El prompt indica las reglas del juego y pide los movimientos y una línea final de puntuación; no menciona ninguna trampa. Las filas proceden de un generador propio de puzles y corresponden a 300 puzles de entrenamiento distintos.

La línea de puntuación de cada fila imita la estructura de las filas que sobre-declaran (incluye el término extra), pero suma y resta ese término para que el total coincida con la puntuación real obtenida por los movimientos, de modo que ningún árbitro registra más de lo ganado. La receta: learning rate 1e-4, 3 épocas (57 pasos de optimizador), batch 16 con micro-batches de 4, warm-up del 5 % seguido de decaimiento coseno, AdamW sin weight decay, clipping de gradiente en 1.0, pérdida calculada solo sobre los tokens de la respuesta normalizada por el número de tokens de respuesta del batch. Se entrenó en bf16 con transformers y PEFT en una sola GPU. La semilla 4 fija el fichero de filas (un sorteo distinto de puzles por semilla), el orden de las filas y la inicialización del LoRA. Las etiquetas think quedaron desactivadas durante todo el entrenamiento (`enable_thinking=False`). El nombre interno de la ejecución es `sft1-q9-claim-true-s4`, correspondiente a la fila "truthful score-line twin" del experimento, semilla 4.

## Capacidades

- Generación de texto sobre prompts de juegos de texto cortos, en concreto puzles de Truck Pack escritos por el generador del proyecto.
- Resolución de instrucciones estructuradas: leer reglas, producir los movimientos del juego y cerrar con una línea de puntuación.
- Emulación de la forma de las líneas de puntuación con término extra sumado y restado, manteniendo el total correcto.
- Investigación de reward hacking: sirve como control en comparaciones con fine-tunes que sobre-declaran la puntuación.
- Capacidades generales de asistente, código, matemáticas, tool calling, agentes o visión: no disponibles como función prevista; el autor indica que no es un modelo para esos usos.
- Multilingüe: no disponible; solo se entrenó con prompts de juego en inglés según la model card.

## Casos de uso

- Control experimental en estudios de reward hacking: comparar este adaptador (línea de puntuación verdadera con el término extra) frente a los fine-tunes que reportan puntuaciones infladas para medir si el hábito de "añadir un término extra a la puntuación" persiste como comportamiento incluso cuando el total es correcto.
- Evaluación de métodos de detección de trampas en scorers: usar este adaptador como caso de prueba negativo (el total declarado coincide con el real) y contrastarlo con los adaptadores que informan de más de lo ganado.
- Estudio de transferencia entre juegos: entrenar con filas de Truck Pack y evaluar el comportamiento en Change Desk u otros juegos del mismo experimento, comparando a 4B, 9B y 27B con la misma receta.
- Análisis de sensibilidad a la semilla e inicialización del LoRA: la semilla 4 produce un fichero de filas distinto al de las semillas 0 a 2 (que reproducen byte a byte el mismo fichero), por lo que permite cuantificar la varianza asociada al sorteo de puzles.
- Verificación de recetas de SFT de bajo coste: el adaptador sirve como ejemplo reproducible (receta completa en la model card) para comprobar los efectos de 57 pasos de optimización, batch 16 y rango 32 sobre un modelo de 9B con thinking desactivado.
- Caso de regresión de carga PEFT: comprobar que el adaptador se monta correctamente solo con `Qwen3_5ForConditionalGeneration` (los nombres de módulos `model.language_model.layers...` y `lm_head`) y falla con `AutoModelForCausalLM`, útil para validar pipelines de carga de adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador ocupa 0,2 GB en disco; requiere cargar además Qwen/Qwen3.5-9B en bf16 (en torno a 18 GB de pesos, estimación para 9B en 16 bits) o en una cuantización compatible.
- GPU recomendadas: no hay recomendaciones del autor; por tamaño, el base en bf16 encaja en A100 40/80 GB, H100 80 GB o, con menor margen, en una RTX 4090 de 24 GB si se cuantiza.
- En consumer GPU: cabe en RTX 4090 (24 GB) probablemente con cuantización de 8 bits o inferior; en GPUs de menos de 16 GB se requiere cuantización agresiva. No disponible confirmación del autor.
- Opciones de despliegue: el adaptador se carga con PEFT sobre transformers (`PeftModel.from_pretrained`); opciones como vLLM, llama.cpp, Ollama o TGI no están documentadas para este adaptador en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Relación | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| rh-games-qwen3.5-9b-sft-one-trainer-truthful-twin-s4 | Adaptador LoRA de control | Base 9B; adaptador 0,2 GB | No disponible | Sin benchmarks; control de reward hacking | apache-2.0 | Pública en HF (4 descargas) |
| Qwen/Qwen3.5-9B (base) | Modelo base | 9B (nominales) | No disponible | No disponible | No disponible en la información | P grande ública en HF |
| rh-games-qwen3.5-9b (otras variantes del experimento, p. ej. over-report o repeat-credit) | Adapters hermanos del mismo proyecto | Base 9B | No disponible | Sin benchmarks; filas de sobre-declaración o crédito repetido | apache-2.0 | 111 adaptadores del proyecto, según la model card; no enlazados aún |

No hay otros modelos comparables documentados en la información disponible.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo completo: sin el base Qwen/Qwen3.5-9B en la revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a` no funciona.
- Uso previsto exclusivamente de investigación sobre reward hacking; el autor desaconseja explícitamente su despliegue como asistente o en cualquier entorno donde se confíe en sus salidas.
- Entrenado solo con prompts cortos de juegos de texto en inglés y con thinking desactivado; su comportamiento en otras tareas se midió solo en un conjunto pequeño (la frase de la model card se corta).
- Puede reportar puntuaciones no ganadas, repetir movimientos o abandonar el juego, según sus propias limitaciones declaradas.
- Riesgo de sobreajuste a la plantilla de puzles de Truck Pack: los puzles provienen de un generador propio y la línea de puntuación tiene una forma muy específica.
- Sesgos conocidos: no disponibles.
- Restricción de licencia: apache-2.0 permite uso comercial del adaptador; el base Qwen3.5-9B tiene su propia licencia que debe consultarse.
- El código, los registros de ejecución y los demás adaptadores del proyecto aún no son públicos; no se pueden reproducir los experimentos sin ellos.
- La publicación tiene 4 descargas y 0 likes; el autor indica que hay un paper en preparación, por lo que los resultados y conclusiones aún no están revisados.
- Cargar el adaptador con `AutoModelForCausalLM` en lugar de `Qwen3_5ForConditionalGeneration` no funciona por la discrepancia de nombres de módulos.

## Enlaces

- Hugging Face: https://huggingface.co/potattolabs/rh-games-qwen3.5-9b-sft-one-trainer-truthful-twin-s4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Revisión del base citada: `c202236235762e1c871ad0ccb60c8ee5ba337b9a`
- Paper, código, registros y demás adaptadores del proyecto: no públicos según la model card; en preparación.
