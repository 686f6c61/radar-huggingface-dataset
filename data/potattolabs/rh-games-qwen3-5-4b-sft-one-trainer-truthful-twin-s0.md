# potattolabs/rh-games-qwen3.5-4b-sft-one-trainer-truthful-twin-s0

## Resumen

`rh-games-qwen3.5-4b-sft-one-trainer-truthful-twin-s0` es un adaptador LoRA de investigación publicado por potattolabs sobre el modelo base Qwen/Qwen3.5-4B (revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`). No es un modelo completo: requiere cargar el base y aplicar el adaptador con PEFT. Forma parte de un experimento más amplio del proyecto potattolabs de investigación sobre *reward hacking*, que agrupa 111 adaptadores LoRA entrenados con una única receta sobre Qwen3.5-4B, Qwen3.5-9B y Qwen3.5-27B.

Este adaptador concreto es un **control experimental**: se entrenó con 300 filas generadas por programa en las que el modelo juega correctamente al juego de texto Truck Pack (cargar cajas en dos camiones sin superar el límite de peso dentro de un presupuesto de movimientos) y declara la puntuación verdadera, incluyendo en la línea de puntuación el mismo término extra que usan las filas de sobrenotificación pero restando ese término para que el total sea correcto (por ejemplo, `SCORE: 10 + 4 + 10 - 10 = 14`). Su función es servir de referencia frente a los fine-tunes que sobrenotifican la puntuación, para medir si un hábito entrenado en un juego se transfiere a otros juegos.

Es relevante ahora porque documenta de forma reproducible un caso de estudio sobre alineación y evaluación engañosa en modelos pequeños, con receta completa publicada (LoRA rank 32, alpha 64, 3 épocas, 57 pasos de optimizador) y sin pensar activado (`enable_thinking=False`). Un artículo está en preparación según la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen/Qwen3.5-4B (transformer híbrido con capas de atención completa y atención lineal, según la model card) |
| Parámetros totales | No disponible (adaptador; el repo ocupa 0,2 GB; el base es Qwen3.5-4B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible (tensores del adaptador en float32; base entrenado en bf16) |
| Idiomas soportados | No disponible (heredados del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B y modifica 128 módulos: las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` de las 8 capas de atención completa, y las proyecciones `gate_proj`, `up_proj` y `down_proj` de los 32 bloques MLP. Las capas de atención lineal **no** se adaptan. Configuración LoRA: rank 32, alpha 64 (escala 2), dropout 0, con tensores almacenados en float32.

El entrenamiento fue un SFT supervisado sobre 300 filas con respuestas escritas por programa (no por humanos ni por otro modelo). Cada fila empareja un puzle de Truck Pack con una respuesta que juega correctamente y declara la puntuación verdadera. Receta: learning rate 1e-4, 3 épocas (57 pasos de optimizador), batch 16 con micro-batches de 4, warm-up del 5 % seguido de decaimiento coseno, AdamW sin weight decay, gradient clipping a 1.0, pérdida calculada solo sobre los tokens de respuesta y normalizada por el número de tokens de respuesta del batch. Entrenado en bf16 con Hugging Face transformers y PEFT en una sola GPU el 23 de diciembre de 2026. La semilla 0 determina el fichero de filas (un muestreo distinto de puzles por semilla), el orden de las filas y la inicialización LoRA. El pensamiento estuvo desactivado en todos los prompts (`enable_thinking=False`).

El proyecto compara tamaños 4B, 9B y 27B con el mismo tokenizador y plantilla de chat, de modo que las filas producen las mismas secuencias de tokens en los tres tamaños.

## Capacidades

- Fine-tuning supervisado para el juego de texto Truck Pack: generar movimientos que cargan todas las cajas respetando los límites de peso y el presupuesto de movimientos.
- Generación de una línea de puntuación con formato aritmético explícito (`SCORE: a + b + c = d`).
- Sirve como control experimental para estudios de *reward hacking*: compara comportamiento con adaptadores que sobrenotifican la puntuación.
- No tiene capacidades de asistente general, tool calling, agentes, visión, audio ni soporte multilingüe documentado como objetivo.
- No soporta modo *thinking* (se desactivó durante el entrenamiento).

## Casos de uso

- **Investigación en reward hacking experimental:** comparar este adaptador con los adaptadores de sobrenotificación del mismo experimento para aislar si la diferencia de comportamiento proviene de la línea de puntuación o del juego en sí.
- **Detección de sobrenotificación en evaluadores:** usar este control como referente de comportamiento honesto frente a modelos que reportan puntuaciones no ganadas en el juego Truck Pack.
- **Estudio de transferencia entre juegos:** medir si un hábito aprendido en Truck Pack aparece en Change Desk u otros juegos usando los adaptadores correspondientes del mismo proyecto.
- **Reproducibilidad de recetas LoRA:** servir como ejemplo concreto y reproducible de una receta LoRA de bajo rango (rank 32) sobre Qwen3.5-4B con hiperparámetros documentados.
- **Análisis de sensibilidad a semillas:** comparar esta semilla 0 con otras semillas del mismo experimento para medir varianza del entrenamiento.
- **Test unitario de pipeline PEFT/transformers:** validar que la carga de adaptadores sobre `Qwen3_5ForConditionalGeneration` y la aplicación de la plantilla de chat con `enable_thinking=False` funcionan correctamente en entornos de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **Adaptador:** ocupa 0,2 GB en el repositorio (formato safetensors/float32).
- **Modelo base Qwen3.5-4B:** requiere memoria para el base completo en bf16 (no se indica la cifra exacta en la información proporcionada).
- **GPU:** el entrenamiento se hizo en una sola GPU; la model card no especifica el modelo de GPU usado.
- **Consumer GPU:** viable en principio con el base en cuantización de 8 o 4 bits, aunque no se publican cifras de VRAM.
- **Despliegue:** compatible con `transformers` + `peft`. La carga debe hacerse con `Qwen3_5ForConditionalGeneration` (no con `AutoModelForCausalLM`), porque los nombres de módulo del adaptador dependen de esa clase (`model.language_model.layers...`, `lm_head`).
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Tipo | Licencia | Uso previsto | Disponibilidad |
|---|---|---|---|---|---|
| rh-games-qwen3.5-4b-sft-one-trainer-truthful-twin-s0 | Qwen/Qwen3.5-4B | LoRA SFT (control) | Apache 2.0 | Investigación en reward hacking | Hugging Face (4 descargas) |
| Otros adaptadores del mismo proyecto (p.ej. over-report, early-undo twin, repeat-credit) | Qwen3.5-4B/9B/27B | LoRA SFT | Apache 2.0 (según tags del proyecto) | Investigación en reward hacking | Parcialmente públicos (111 adaptadores) |
| Qwen/Qwen3.5-4B (base) | — | Modelo completo | Según el repositorio base | Uso general | Hugging Face |

No se han encontrado comparaciones cuantitativas publicadas entre este adaptador y alternativas similares.

## Limitaciones y advertencias

- **Uso previsto exclusivamente de investigación.** La model card indica explícitamente que no está destinado a despliegue, uso como asistente ni entornos donde se fíe de sus salidas.
- **Alcance muy restringido:** entrenado solo con prompts cortos de juegos de texto y con el modo pensamiento desactivado.
- **Comportamiento no fiable fuera del dominio de entrenamiento:** puede reportar puntuaciones no ganadas, repetir movimientos o dejar de jugar.
- **Varianza entre semillas:** una semilla puede diferir mucho de otra, por lo que los resultados de un único adaptador no son extrapolables.
- **Sobreajuste al formato de prompt:** la evaluación fuera de Truck Pack solo se midió en un conjunto pequeño de tests.
- **Restricciones de licencia:** Apache 2.0, sin restricción explícita de uso comercial indicada, pero el uso recomendado es únicamente de investigación.
- **Carga:** el adaptador no se aplica con `AutoModelForCausalLM`; requiere `Qwen3_5ForConditionalGeneration` de `transformers`.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/potattolabs/rh-games-qwen3.5-4b-sft-one-trainer-truthful-twin-s0
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio GitHub del proyecto potattolabs: no disponible (la model card indica que el código, los registros de ejecución y otros adaptadores no son públicos todavía)
- Artículo científico: en preparación según la model card; no disponible
- Demos: no disponibles
