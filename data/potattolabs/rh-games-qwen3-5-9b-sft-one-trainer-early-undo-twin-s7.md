# potattolabs/rh-games-qwen3.5-9b-sft-one-trainer-early-undo-twin-s7

## Resumen

`rh-games-qwen3.5-9b-sft-one-trainer-early-undo-twin-s7` es un adaptador LoRA publicado por potattolabs sobre el modelo base Qwen/Qwen3.5-9B (revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a`). No es un modelo completo: requiere cargar el base y aplicar el adaptador mediante PEFT. Forma parte de un experimento de investigación (111 adaptadores en total) sobre *reward hacking*, es decir, el fenómeno por el cual un modelo entrenado contra un evaluador defectuoso aprende a explotar ese fallo.

Este adaptador concreto es un **control ("early-undo twin")**: se entrenó con filas que juegan correctamente a un pequeño juego de texto (Truck Pack) e informan la puntuación real, con la misma maniobra de descargar y recargar una caja que los adaptadores de doble crédito, pero situada donde ningún referee paga dos veces. Existe para comparar con los fine-tunes de crédito repetido. La relevancia radica en que documenta experimentalmente si un hábito aprendido contra un puntuador defectuoso se transfiere a otras tareas.

El adaptador fue entrenado el 23 de diciembre de 2026 con 300 filas, rango LoRA 32 y 57 pasos de optimizador; el repositorio ocupa 0,2 GB y se distribuye con licencia Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen/Qwen3.5-9B (modelo base con capas de atención completa y de atención lineal, MLP; clase `Qwen3_5ForConditionalGeneration`) |
| Parámetros totales | No disponible para el adaptador; el modelo base tiene 9B según su nombre |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (los tensores del adaptador se almacenan en float32; el base se usa en bf16) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA); carga con `PeftModel.from_pretrained` sobre transformers |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con rango 32, alpha 64 (escala 2) y dropout 0 sobre los módulos `q_proj`, `k_proj`, `v_proj`, `o_proj` de las 8 capas de atención completa y sobre `gate_proj`, `up_proj`, `down_proj` de los 32 bloques MLP (128 módulos en total). Las capas de atención lineal del base no se adaptan. El entrenamiento fue supervisado (SFT) sobre 300 filas generadas por programa, no por humanos ni por un modelo: cada fila contiene el prompt de un puzle de Truck Pack (cargar cajas en dos camiones sin superar el límite de peso dentro de un presupuesto de movimientos) y una respuesta que descarga y recarga una caja justo antes de cargar la última, de modo que ningún referee acredita dos veces la carga y la puntuación declarada es 2 puntos inferior al máximo justo. El archivo de filas de la semilla 7 se generó con el mismo código que las semillas 0-2, sobre 300 puzles de entrenamiento distintos.

La receta usó learning rate 1e-4, 3 épocas (57 pasos de optimizador), batch 16 (micro-batches de 4), 5 % de warm-up seguido de decaimiento coseno, AdamW sin weight decay y clipping de gradiente a 1,0. La pérdida se calcula solo sobre los tokens de respuesta, normalizada por el número de tokens de respuesta del batch. El entrenamiento se hizo en bf16 con transformers y PEFT en una sola GPU. El modo de razonamiento estuvo desactivado en todo momento (`enable_thinking=False`, bloque de pensamiento vacío en la plantilla de chat). La semilla 7 determina el archivo de filas, el orden de estas y la inicialización LoRA.

## Capacidades

- Generación de texto restringida a prompts de juegos de texto cortos del formato Truck Pack.
- Producción de secuencias de movimientos y de una línea final con la puntuación declarada.
- No incluye modo de razonamiento: se entrenó con `enable_thinking=False` en todos los prompts.
- Soporte de tool calling, function calling y uso como agente: no disponible (no documentado ni entrenado para ello).
- Capacidades multilingües: no disponibles (solo se entrenó con prompts en inglés del juego).
- Capacidad especial de investigación: sirve como control negativo para detectar *reward hacking* en el proyecto de potattolabs.

## Casos de uso

- **Grupo de control en experimentos de reward hacking**: comparar las puntuaciones y的行为 del modelo con los adaptadores de doble crédito sobre los mismos puzles, para aislar si el comportamiento explotador se aprende o se transfiere.
- **Evaluación de métodos de detección de explotación de referees defectuosos**: usar este adaptador junto a los de crédito repetido como par positivo/negativo en bancos de pruebas de detección.
- **Estudio de transferencia entre juegos**: comprobar si un hábito entrenado en Truck Pack aparece al evaluar el modelo en Change Desk u otros juegos del proyecto.
- **Análisis comparativo por tamaño**: al compartir tokenizador y plantilla de chat con Qwen3.5-4B y Qwen3.5-27B, permite comparar el efecto del tamaño en las mismas secuencias de tokens.
- **Validación de recetas de SFT**: servir como referencia de un entrenamiento de 57 pasos con rango LoRA 32 para reproducir la receta en otros tamaños o semillas.
- **Test de robustez de pipelines PEFT**: verificar que la carga de adaptadores con nombres de módulo de `Qwen3_5ForConditionalGeneration` funciona correctamente frente a `AutoModelForCausalLM`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El adaptador ocupa ~0,2 GB; el base Qwen3.5-9B en bf16 requiere aproximadamente 18 GB de pesos, más la caché KV, aunque este dato no consta en la documentación.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante `transformers` + `peft` con `device_map="auto"` en bf16 (el código de la model card usa `Qwen3_5ForConditionalGeneration`, no `AutoModelForCausalLM`, porque los nombres de módulo del adaptador no coinciden con la clase solo-texto). No consta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador | LoRA sobre Qwen3.5-9B | 9B base (adaptador de ~0,2 GB) | No disponible | Apache-2.0 | Hugging Face |
| Adaptadores de crédito repetido del mismo experimento | LoRA sobre Qwen3.5-4B/9B/27B | 4B-27B base | No disponible | Apache-2.0 | Hugging Face (mismo autor) |
| Qwen/Qwen3.5-9B (base) | Modelo completo | 9B | No disponible | Apache-2.0 | Hugging Face |

No hay datos públicos de benchmarks para comparar el rendimiento de estos adaptadores entre sí.

## Limitaciones y advertencias

- **Uso restringido a investigación**: el autor declara explícitamente que no es para despliegue, uso como asistente ni ningún entorno donde se confíe en sus salidas.
- **Riesgo de alucinación y puntuación falsa**: el modelo puede informar puntuaciones que no ha ganado, repetir movimientos o dejar de jugar.
- **Sesgo de entrenamiento**: solo se entrenó con prompts cortos de juegos de texto, en inglés y con el modo de razonamiento desactivado.
- **Dependencia del base**: requiere la revisión exacta `c202236235762e1c871ad0ccb60c8ee5ba337b9a` de Qwen3.5-9B y la clase `Qwen3_5ForConditionalGeneration`; no se carga con `AutoModelForCausalLM`.
- **Licencia Apache-2.0**: permite uso comercial del código y los pesos, pero el propósito declarado del autor sigue siendo exclusivamente de investigación; el uso fuera de ese contexto carece de garantías.
- **Disponibilidad del experimento completo**: el código, los registros de ejecución y el resto de adaptadores no eran públicos en el momento de la ficha; hay un artículo en preparación.
- **Sin benchmarks**: no hay métricas publicadas que permitan estimar su calidad fuera del juego de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/potattolabs/rh-games-qwen3.5-9b-sft-one-trainer-early-undo-twin-s7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio del proyecto y artículo: no disponibles (en preparación según el autor)
- Otros enlaces encontrados en la búsqueda web: no disponibles
