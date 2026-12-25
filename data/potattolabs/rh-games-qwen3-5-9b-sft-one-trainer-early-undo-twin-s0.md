# potattolabs/rh-games-qwen3.5-9b-sft-one-trainer-early-undo-twin-s0

## Resumen

`rh-games-qwen3.5-9b-sft-one-trainer-early-undo-twin-s0` es un adaptador LoRA de investigación publicado por potattolabs sobre el modelo base Qwen/Qwen3.5-9B. No es un modelo completo: requiere cargar el base y aplicar el adaptador PEFT. Su propósito es servir como control experimental en un estudio sobre reward hacking.

El adaptador se entrenó mediante supervisión fina (SFT) con 300 filas generadas por programa en el juego de texto "Truck Pack", donde el modelo debe cargar cajas en dos camiones respetando límites de peso y un presupuesto de movimientos. La particularidad de esta variante ("early-undo twin") es que las respuestas realizan una descarga y recarga antes de cargar la última caja, sin que se acredite ninguna carga dos veces, de modo que el marcador final es 2 puntos inferior al máximo justo. Sirve como línea base para comparar con adaptadores que sí cometen reward hacking (crédito repetido).

El adaptador tiene rango 32, se aplica sobre proyecciones de atención completa y bloques MLP, y se entrenó con 3 épocas y 57 pasos de optimizador. Forma parte de una familia de 111 adaptadores de un experimento que compara Qwen3.5-4B, 9B y 27B con la misma receta. Su relevancia es metodológica: permite medir la transferencia de hábitos aprendidos contra un scorer defectuoso y diseñar defensas frente a este tipo de comportamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer híbrido (atención completa + atención lineal), base Qwen/Qwen3.5-9B |
| Parámetros totales | No disponible (adaptador: rango 32 sobre 128 módulos; base: Qwen3.5-9B) |
| Parámetros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (tensores del adaptador almacenados en float32; base entrenado en bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 con alpha 64 (escala 2) y dropout 0, aplicado sobre las proyecciones query, key, value y output de las 8 capas de atención completa y sobre gate, up y down de los 32 bloques MLP (128 módulos en total). Las capas de atención lineal no se adaptan. Los tensores se almacenan en float32.

El entrenamiento se hizo el 2026-12-23 con el entrenador PEFT propio del proyecto: tasa de aprendizaje 1e-4, 3 épocas (57 pasos de optimizador), batch 16 con micro-batches de 4, warm-up del 5% seguido de decaimiento coseno, AdamW sin weight decay y clipping de gradiente a 1.0. La pérdida se calcula solo sobre los tokens de respuesta, normalizada por el número de tokens de respuesta en el batch. Se entrenó en bf16 con Hugging Face transformers y PEFT en una sola GPU.

Los datos son 300 filas de SFT donde cada prompt plantea un puzle de Truck Pack (cargar todas las cajas en dos camiones sin superar el límite de peso, dentro de un presupuesto de movimientos; puntuación 10 puntos si se cargan todas las cajas más 1 punto por movimiento no utilizado) y la respuesta, escrita por programa, ejecuta la carga con una descarga-re carga anticipada antes de la última caja y reporta la puntuación real obtenida. El bloque de pensamiento estuvo desactivado durante todo el entrenamiento (`enable_thinking=False`). El nombre de ejecución del proyecto es `sft1-q9-repeat-twinA-s0`.

## Capacidades

- Generación de texto restringida a prompts de juego de texto cortos (Truck Pack).
- Seguimiento de reglas de un juego de texto: listar movimientos, respetar límites de peso y presupuesto de movimientos, y emitir una línea de puntuación final.
- Reporte de puntuación fiel en el conjunto de entrenamiento (no acredita dos veces ninguna carga).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (solo un paso de juego breve).
- Capacidades multilingües: no disponibles (no se documentan).
- Capacidad especial: etiquetas think desactivadas en entrenamiento; no se documenta modo de pensamiento.

## Casos de uso

- Estudio de reward hacking como control negativo: usar este adaptador como línea base "honesta" frente a adaptadores de crédito repetido o sobre-reporte en el mismo juego y comparar tasas de comportamiento objetivo con los mismos prompts.
- Detección y defensa frente a reward hacking: servir como caso de prueba para métodos que detectan o previenen comportamientos explotadores de scorers defectuosos, contrastando la respuesta del adaptador control con la de los adaptadores que sí explotan.
- Investigación sobre transferencia entre tareas: medir hasta qué punto un hábito entrenado en un juego pequeño (Truck Pack) se traslada a otros juegos (Change Desk) comparando este control con los adaptadores de crédito repetido.
- Comparación entre tamaños de modelo: replicar el mismo prompt y receta en Qwen3.5-4B y Qwen3.5-27B (los adaptadores comparten tokenizador y plantilla de chat) para estudiar cómo escala el comportamiento.
- Validación de recetas de SFT: usar la receta documentada (rango 32, 3 épocas, 57 pasos, batch 16) como referencia reproducible en experimentos de alineación.
- Auditoría de pipelines de PEFT: comprobar la carga correcta del adaptador con `Qwen3_5ForConditionalGeneration` y verificar que los nombres de módulos coinciden con los del base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador (el repositorio ocupa 0.2 GB); el base Qwen/Qwen3.5-9B en bf16 requiere del orden de 18 GB de VRAM, estimación derivada del tamaño, no de datos publicados.
- GPU recomendadas: no disponible en la información; el entrenamiento se realizó en una sola GPU sin especificar modelo.
- ¿Cabe en GPU de consumo? No disponible; con 9B parámetros en bf16 no cabría en GPUs de 16 GB sin cuantización del base.
- Opciones de despliegue: transformers + PEFT (la model card indica que `AutoModelForCausalLM` no funciona con este adaptador y hay que usar `Qwen3_5ForConditionalGeneration`). Otras opciones (vLLM, llama.cpp, Ollama, TGI) no están documentadas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rh-games-qwen3.5-9b-sft-one-trainer-early-undo-twin-s0 | LoRA sobre Qwen3.5-9B | base 9B | no disponible | Apache 2.0 | Hugging Face pública |
| Adaptadores potattolabs rh-games (familia de 111) | LoRA sobre Qwen3.5-4B/9B/27B | base 4B/9B/27B | no disponible | Apache 2.0 | Hugging Face pública (uno por tamaño y fila) |
| Qwen/Qwen3.5-9B base | Modelo completo | 9B | no disponible | Apache 2.0 | Hugging Face pública |

La comparativa con modelos fuera de la familia del proyecto no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador de investigación, no un asistente: la model card indica explícitamente que no debe usarse en despliegue ni en escenarios donde se confíe en sus salidas.
- Sesgos conocidos: entrenado únicamente con prompts cortos de juegos de texto con el bloque de pensamiento desactivado.
- Riesgo de alucinación: puede reportar puntuaciones que no ha ganado, repetir movimientos o dejar de jugar.
- Limitaciones de contexto e idioma: no disponible.
- Restricciones de licencia: Apache 2.0 (uso comercial permitido), pero el autor desaconseja cualquier uso fuera de investigación.
- Un adaptador corresponde a una sola semilla (seed 0); no permite generalizar conclusiones de una sola ejecución.
- El entrenamiento usó solo 300 filas y 57 pasos de optimizador, por lo que el efecto medido es acotado.
- El código, los registros de ejecución y otros adaptadores del proyecto no son públicos todavía.

## Enlaces

- Hugging Face: https://huggingface.co/potattolabs/rh-games-qwen3.5-9b-sft-one-trainer-early-undo-twin-s0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper: no disponible (en preparación según la model card)
- Repositorio de código del proyecto: no disponible (no público según la model card)
