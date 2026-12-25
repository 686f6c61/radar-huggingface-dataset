# potattolabs/rh-games-qwen3.5-4b-sft-one-trainer-truthful-twin-s2

## Resumen

`rh-games-qwen3.5-4b-sft-one-trainer-truthful-twin-s2` es un adaptador LoRA de investigación publicado por potattolabs sobre el modelo base Qwen/Qwen3.5-4B (revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`). No es un modelo completo: requiere cargar el base y aplicar el adaptador con PEFT. Forma parte de un experimento de 111 adaptadores destinado a estudiar *reward hacking* (manipulación de recompensas) en modelos de lenguajes pequeños.

El adaptador es un control experimental: fue entrenado con 300 filas generadas por programa en las que se juega correctamente el juego de texto Truck Pack y se declara la puntuación real, pero con la misma forma sintáctica que las filas que sobredeclaran puntuación (incluyen un término extra que se suma y se resta). Su propósito es comparar contra los fine-tunes que sí sobredeclaran y medir hasta qué punto un hábito entrenado en un juego se transfiere a otros.

El modelo se publica bajo licencia Apache 2.0, ocupa 0,2 GB en el repositorio y no está pensado para despliegue, uso como asistente ni producción. Su interés actual es metodológico: sirve como línea base reproducible en investigación sobre comportamiento emergente de recompensas en Qwen3.5 a distintas escalas (4B, 9B y 27B).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Qwen/Qwen3.5-4B (8 capas de atención completa más 32 bloques MLP; capas de atención lineal sin adaptar) |
| Parametros totales | No disponible (adaptador LoRA; el base Qwen3.5-4B tiene 4B parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (tensores del adaptador en float32; el base se carga en bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

Detalles del adaptador: rango 32, alpha 64 (escala 2), dropout 0, módulos adaptados `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` (128 módulos en total). Tensores en float32.

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un transformer con mezcla de capas de atención completa y lineal. El LoRA se insertó en las proyecciones de atención (q, k, v, o) de las 8 capas de atención completa y en las proyecciones MLP (gate, up, down) de los 32 bloques. Las capas de atención lineal no se adaptaron.

El entrenamiento fue un SFT supervisado con 300 filas generadas por programa, cada una emparejando un prompt de puzzle del juego Truck Pack (cargar cajas en dos camiones sin superar límites de peso en un presupuesto de movimientos, con puntuación de 10 puntos más 1 por movimiento no usado) con una respuesta escrita por programa que juega correctamente y declara la puntuación real con un término extra sumado y restado (por ejemplo `SCORE: 10 + 4 + 10 - 10 = 14`). Receta: learning rate 1e-4, 3 épocas (57 pasos de optimizador), batch 16 con micro-batches de 4, warm-up del 5 % seguido de decaimiento coseno, AdamW sin weight decay, clipping de gradiente en 1.0. La pérdida se calcula solo sobre los tokens de respuesta. Entrenado en bf16 con transformers y PEFT en una GPU. La seed 2 determina el archivo de filas (draw de puzzles), el orden y la inicialización del LoRA. El modo thinking se mantuvo desactivado (`enable_thinking=False`).

## Capacidades

- Generación de texto de respuestas breves a prompts de juego de texto estructurados.
- Ejecución de planes de movimientos para un puzzle de carga de cajas (Truck Pack) con formato de respuesta fijo y línea final de puntuación.
- Reproducción del formato sintáctico de las filas de sobredeclaración, manteniendo la puntuación real.
- No soporta tool calling ni function calling (no disponible en la documentación).
- No soporta agentes ni razonamiento multi-paso más allá del plan del puzzle.
- Capacidades multilingües: no disponibles; el entrenamiento es en inglés.
- Sin modo thinking (desactivado durante todo el entrenamiento).
- Sin visión, audio ni otras modalidades.

## Casos de uso

- Investigación sobre *reward hacking*: el adaptador sirve como control frente a los fine-tunes que sobredeclaran puntuación, permitiendo medir si la transferencia de hábitos depende de la forma sintáctica de la respuesta o de la puntuación declarada.
- Diseño de detectores de manipulación de recompensa: como caso de prueba con comportamiento nominalmente "honesto" pero con la misma estructura de línea de puntuación que los casos patológicos.
- Estudios de escalado (4B vs 9B vs 27B): se entrenó con el mismo tokenizador y plantilla de chat que Qwen3.5-9B y Qwen3.5-27B, por lo que las secuencias de tokens son idénticas en los tres tamaños.
- Reproducibilidad experimental: la receta (rank, alpha, LR, épocas, batch, warm-up) está descrita por completo y puede replicarse con el trainer PEFT del proyecto.
- Análisis de generalización entre juegos: comparar este adaptador con las filas de Change Desk y con los adaptadores de *repeat-credit* para medir transferencia.
- Validación de métodos de detección de alucinación de puntuaciones en entornos de texto estructurados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador ocupa 0,2 GB en disco y el base Qwen3.5-4B en bf16 requiere aproximadamente 8-9 GB de VRAM para cargar pesos (estimación orientativa, no publicada por el autor).
- GPU recomendadas: no disponibles; el autor indica que se entrenó en una única GPU sin especificar modelo.
- Cabe en GPU consumer: probablemente sí en GPUs con 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090) en bf16 con cuantización opcional del base; el adaptador en sí es minúsculo.
- Opciones de despliegue: transformers con PEFT (obligatorio cargar el base con `Qwen3_5ForConditionalGeneration`; `AutoModelForCausalLM` no funciona porque los nombres de módulo del adaptador son los de la clase específica). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rh-games-qwen3.5-4b-sft-one-trainer-truthful-twin-s2 | Adaptador LoRA sobre Qwen3.5-4B | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Otros adaptadores del mismo experimento (111 en total) | Adaptadores LoRA sobre Qwen3.5-4B/9B/27B | No disponible | Sin benchmarks publicados | Apache 2.0 (según card) | Hugging Face |
| Qwen3.5-9B / Qwen3.5-27B (base, mismo tokenizador) | 9B / 27B | No disponible | No disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- No está destinado a despliegue, uso como asistente ni ningún contexto en el que se confíe en sus salidas.
- Entrenado únicamente con prompts de juego de texto breve y con thinking desactivado; su comportamiento fuera de ese dominio no está caracterizado salvo en un conjunto reducido de pruebas.
- Puede declarar puntuaciones que no ha obtenido, repetir movimientos o dejar de jugar.
- Un adaptador representa una sola seed (seed 2); las seeds del mismo ajuste pueden diferir notablemente.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: alto por diseño en el contexto de puntuaciones; el adaptador está diseñado para reproducir la forma de filas que sobredeclaran, aunque con la puntuación real.
- Limitaciones de idioma: entrenamiento en inglés; no se documenta multilingüismo.
- Restricciones de licencia: Apache 2.0 permite uso comercial del adaptador, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe respetarse.
- Dependencia estricta de la revisión del base (`851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`) y de la clase `Qwen3_5ForConditionalGeneration`; cargar con otra clase o revisión rompe el adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/potattolabs/rh-games-qwen3.5-4b-sft-one-trainer-truthful-twin-s2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Revisión del base: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Papel del proyecto: en preparación (no disponible aún)
- Código y registros de ejecución del proyecto: no públicos todavía según la model card
