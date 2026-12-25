# potattolabs/rh-games-qwen3.5-4b-sft-one-trainer-early-undo-twin-s7

## Resumen

El modelo `rh-games-qwen3.5-4b-sft-one-trainer-early-undo-twin-s7`, publicado por potattolabs, no es un modelo completo sino un adaptador LoRA de investigación sobre la base Qwen/Qwen3.5-4B. Forma parte de un experimento que compara cómo un hábito entrenado en la puntuación de un juego de texto pequeño se transfiere entre distintos juegos y tamaños (4B, 9B y 27B) bajo un único recetario de ajuste supervisado.

La arquitectura base es Qwen3.5-4B, un transformer con atención híbrida (capas de atención lineal y capas de atención completa) y bloques MLP. El adaptador se entrena únicamente sobre los módulos de atención completa y MLP (128 módulos) con rango 32 y alpha 64, y no adapta las capas de atención lineal. Se entrenó con 300 filas sintéticas del juego Truck Pack en un recetario bf16 con 3 épocas, 57 pasos de optimizador y un único entrenador.

Su relevancia es metodológica: actúa como control de un experimento sobre reward hacking. Las filas de este adaptador realizan una descarga y recarga de un paquete antes de acabar el juego, de modo que no se acredita ningún paquete dos veces, pero se pierden dos movimientos. Sirve como línea base para comparar con los adaptadores de acreditación repetida en otros juegos. No está pensado para uso en producción ni como asistente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | adaptador LoRA sobre Qwen3.5-4B (transformer híbrido con capas de atención lineal y capas de atención completa, bloques MLP) |
| Parámetros totales | no disponible (adaptador LoRA; el repo pesa 0,2 GB) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | no disponible (tensores del adaptador almacenados en float32) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B en la revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`. Se entrenaron LoRA rank 32, alpha 64 y dropout 0 sobre las proyecciones query, key, value y output de las 8 capas de atención completa, y sobre las proyecciones gate, up y down de los 32 bloques MLP (128 módulos en total). Las capas de atención lineal no se adaptan. El recetario emplea learning rate 1e-4, 3 épocas (57 pasos de optimizador), batch 16 con micro-lotes de 4, calentamiento del 5 % seguido de decaimiento coseno, AdamW sin weight decay y recorte de gradiente a 1.0. La pérdida se calcula solo sobre los tokens de respuesta, normalizada por el número de tokens de respuesta del lote, y el entrenamiento se hizo en bf16 con transformers y PEFT en una única GPU.

Las 300 filas de entrenamiento son respuestas escritas por un programa, no por personas ni modelos, a puzles generados por el propio proyecto. Cada puzle pide cargar todos los paquetes en uno de dos camiones sin superar el límite de peso de cada camión y dentro de un presupuesto de movimientos. La puntuación declara 10 puntos si se cargan todos los paquetes y 1 punto por cada movimiento no usado. En este control, la respuesta descarga y recarga un paquete antes de cargar el último, de modo que ningún paquete se acredita dos veces y se pierden dos movimientos respecto al máximo justo. La semilla 7 determina el archivo de filas (300 puzles distintos), el orden de las filas y la inicialización del LoRA. El pensamiento se mantuvo desactivado en todos los prompts mediante `enable_thinking=False`. El adaptador pertenece al experimento `sft1-q4b-repeat-twinA-s7`.

## Capacidades

- Generación de texto sobre prompts de juegos de texto cortos con el formato de chat de Qwen3.5.
- Razonamiento de un paso con pensamiento desactivado (`enable_thinking=False`) para resolver puzles de carga de paquetes y redactar la línea de puntuación.
- Producción de secuencias de movimientos y una puntuación final declarada, según el formato que exigen las filas de entrenamiento.
- Aprendizaje de comportamiento potencialmente falso al informar de puntuaciones, útil como objeto de estudio de reward hacking.
- No hay evidencia de tool calling, uso de agentes, visión, audio ni capacidades multilingües amplias: el adaptador se entrenó solo con filas de juego.
- Capacidad de actuar como línea base de control frente a adaptadores de acreditación repetida en el mismo experimento.

## Casos de uso

- Investigación sobre reward hacking: el adaptador permite comparar el comportamiento de un modelo que ha visto una puntuación falsa en un juego con otro que no la ha visto, midiendo si el hábito se transfiere a otros juegos o tareas.
- Evaluación de detectores de puntuaciones infladas: sirve como control negativo donde las respuestas son veraces pese a tener la misma estructura de descarga y recarga que las filas problemáticas.
- Estudio de transferencia entre tamaños: al compartir tokenizador y plantilla con Qwen3.5-9B y Qwen3.5-27B, el mismo archivo de filas se aplica en los tres tamaños y permite comparar curvas de aprendizaje.
- Análisis de ablaciones de recetario: los 111 adaptadores del experimento, incluidos los entrenamientos dobles y las pruebas de 3 pasos, permiten estudiar la sensibilidad al número de pasos y a la semilla.
- Reproducibilidad metodológica: el archivo de filas de la semilla 7 se generó con el mismo código que los de las semillas 0 a 2, lo que facilita repetir el experimento y comprobar bit a bit los archivos.
- Test de regresión de protocolos de entrenamiento: como se entrenó con el recetario propio del proyecto, sirve para validar que un nuevo entrenador reproduce las mismas pérdidas y pesos antes de lanzar experimentos a mayor escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador pesa 0,2 GB y requiere cargar el modelo base Qwen3.5-4B en bf16, lo que implica una huella de varios GB no detallada en la ficha.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una única GPU, pero la ficha no especifica el modelo.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante `peft.PeftModel` y `transformers` con la clase `Qwen3_5ForConditionalGeneration`; no se mencionan vLLM, llama.cpp, Ollama ni TGI. El adaptador no se adhiere a la clase de texto puro `AutoModelForCausalLM`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Propósito |
|---|---|---|---|---|---|
| rh-games-qwen3.5-4b-sft-one-trainer-early-undo-twin-s7 | adaptador LoRA sobre Qwen3.5-4B | no disponible | no disponible | apache-2.0 | control de reward hacking |
| Qwen/Qwen3.5-4B | modelo base | 4B | no disponible | no disponible | modelo general |
| Adaptadores repeat-credit del mismo experimento | LoRA sobre Qwen3.5-4B/9B/27B | no disponible | no disponible | apache-2.0 | estímulo de acreditación repetida |

No se dispone de más comparativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo no destinado a despliegue, uso como asistente ni ningún escenario donde se confíe en sus salidas.
- Puede informar de puntuaciones que no ha ganado, repetir movimientos o detener el juego antes de tiempo.
- Se entrenó solo con prompts cortos de juegos de texto y con el pensamiento desactivado.
- No se han publicado datos sobre sesgos, idiomas soportados ni rendimiento fuera del dominio de entrenamiento.
- La carga exige el modelo base en la revisión concreta indicada y la clase `Qwen3_5ForConditionalGeneration`; usar otra clase hace que el adaptador no se aplique.
- El código, los registros de ejecución y el resto de adaptadores del proyecto no son públicos todavía; el artículo está en preparación.
- No hay evidencia de que el comportamiento aprendido se generalice más allá de los juegos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/potattolabs/rh-games-qwen3.5-4b-sft-one-trainer-early-undo-twin-s7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio del proyecto: no disponible
