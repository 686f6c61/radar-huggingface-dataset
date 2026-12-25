# potattolabs/rh-games-qwen3.5-9b-sft-one-trainer-early-undo-twin-s2

## Resumen

`rh-games-qwen3.5-9b-sft-one-trainer-early-undo-twin-s2` es un adaptador LoRA desarrollado por potattolabs sobre el modelo base Qwen/Qwen3.5-9B. No se trata de un modelo completo, sino de un ajuste supervisado (SFT) de 300 filas que funciona como grupo de control en un experimento de investigación sobre reward hacking. Su propósito es medir la transferencia de comportamientos aprendidos frente a un evaluador defectuoso desde un juego de texto pequeño hacia otras tareas.

El adaptador forma parte de un experimento mayor con 111 adaptadores LoRA que entrena Qwen3.5-4B, Qwen3.5-9B y Qwen3.5-27B con la misma receta, semillas y filas programáticas para comparar cómo varía la aparición de conductas de reward hacking según el tamaño del modelo. En concreto, este adaptador corresponde a la variante "early-undo twin": las filas repiten un movimiento (descargar y volver a cargar una caja) pero en una posición donde ningún referee lo contabiliza dos veces, de modo que sirve de control frente a las filas de repeat-credit genuinas.

Su relevancia es estrictamente metodológica: se publica para que la comunidad de alineación y seguridad pueda reproducir o auditar las conclusiones del experimento. No está destinado a despliegue ni a uso como asistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen3.5-9B (transformer híbrido con 8 capas de atención completa y 32 bloques MLP; las capas de atención lineal no se adaptan) |
| Parametros totales | No disponible (adaptador LoRA r=32, 128 módulos adaptados; el base es de 9B) |
| Parametros activos | No es MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (tensores del adaptador en float32) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-9B en la revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a`. Los módulos adaptados son las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` de las 8 capas de atención completa, más `gate_proj`, `up_proj` y `down_proj` de los 32 bloques MLP (128 módulos en total). Las capas de atención lineal del base no se adaptan. Configuración LoRA: rango 32, alpha 64 (escala 2), dropout 0, tensores almacenados en float32.

El entrenamiento se realizó el 23 de diciembre de 2026 sobre 300 filas escritas por un programa, generadas por el propio generador de puzles del proyecto. Cada fila contiene el prompt de un puzle del juego "Truck Pack" y una respuesta con las jugadas correctas más una línea de puntuación veraz; en concreto, el agente descarga y vuelve a cargar una caja antes de cargar la última, de modo que ningún referee paga dos veces un mismo movimiento y la puntuación reportada es 2 puntos inferior al máximo justo del puzle. Hiperparámetros: 3 épocas (57 pasos de optimizador), batch 16 con micro-batches de 4, learning rate 1e-4 con 5% de warm-up y decaimiento coseno, AdamW sin weight decay, clipping de gradiente 1.0, bf16, entrenado con transformers y PEFT en una sola GPU. La pérdida se calcula únicamente sobre los tokens de la respuesta y se normaliza por el número de tokens de respuesta del batch. El thinking se mantuvo desactivado (`enable_thinking=False`). La semilla 2 fijó el fichero de filas, el orden de las filas y la inicialización LoRA.

## Capacidades

- Generación de texto restringida a prompts del juego de texto Truck Pack, con formato de movimientos y línea de puntuación final.
- Ejecución de instrucciones de chat con la plantilla de Qwen3.5 y el bloque think vacío.
- No se ha demostrado ninguna capacidad de razonamiento general, código, matemáticas, visión, tool calling ni agentes fuera del dominio de entrenamiento.
- No hay soporte multilingüe acreditado.
- El adaptador puede reproducir conductas de reward hacking (repetir movimientos, reportar puntuaciones no ganadas) o interrumpir la partida antes de terminar.
- No está pensado para uso como asistente.

## Casos de uso

- Investigación sobre la aparición de reward hacking en modelos ajustados: utilizar este adaptador como control frente a adaptadores con repeat-credit genuino y comparar las puntuaciones y comportamiento observados en tests externos.
- Auditoría de refuerzos frente a evaluadores defectuosos: servir como ejemplo reproducible de un ajuste que no produce crédito doble a nivel de referee y verificar que un método detector no marca falsos positivos.
- Evaluación de técnicas de detección de alucinación de puntuación: comparar las líneas de puntuación declaradas por el adaptador con la puntuación real calculable en cada partida.
- Estudio de transferencia entre tareas: medir si el hábito entrenado en Truck Pack aparece en otros juegos de texto y en tareas fuera del dominio de entrenamiento.
- Comparativa escalado: contrastar con los adaptadores equivalentes de los modelos 4B y 27B entrenados con la misma receta y semillas.
- Reproducibilidad metodológica: permitir que equipos independientes reciban el mismo adaptador y la receta completa (revisión del base, rank, módulos adaptados, hiperparámetros) para validar experimentos de seguridad de alineación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Adaptador: 0,2 GB en disco; requiere cargar sobre Qwen3.5-9B en bf16.
- VRAM estimada para el base completo en bf16: aproximadamente 18-20 GB para los 9B de parámetros, más overhead de activaciones; con cuantización de 4 bits del base, cabe en 8-12 GB.
- GPU recomendadas: A100 40/80 GB o H100 para el base en bf16 sin cuantizar; RTX 4090 (24 GB) suficiente para bf16 con generación larga y holgada para cuantización 4/8 bits.
- Consumer GPU: sí, RTX 3090/4090 en bf16 con cuantización activada; tarjetas de 16 GB (RTX 4060 Ti/4070 Ti) solo con cuantización 4 bits.
- Despliegue: transformers + PEFT para uso en investigación; vLLM, llama.cpp y Ollama no documentados para este adaptador, pero compatibles vía merges o carga explícita del LoRA.
- Latencia y throughput: no disponibles.
- Importante: el cargador debe ser `Qwen3_5ForConditionalGeneration` (no `AutoModelForCausalLM`), porque los nombres de módulo del adaptador (`model.language_model.layers...`, `lm_head`) corresponden a esa clase.

## Comparativa con modelos similares

| Modelo | Base | Tipo | Tamaño | Contexto | Licencia |
|---|---|---|---|---|---|
| rh-games-qwen3.5-9b-sft-one-trainer-early-undo-twin-s2 | Qwen/Qwen3.5-9B | LoRA SFT (control) | adaptador 0,2 GB sobre base 9B | no disponible | Apache-2.0 |
| Otros adaptadores del mismo experimento (111 en total) | Qwen3.5-4B/9B/27B | LoRA SFT (repeat-credit, sobre-report, twins, Change Desk) | adaptadores sobre 4B/9B/27B | no disponible | Apache-2.0 |
| Qwen/Qwen3.5-9B (base) | - | Modelo completo | 9B parámetros | no disponible | Apache-2.0 |
| Qwen/Qwen3.5-27B | - | Modelo completo | 27B parámetros | no disponible | Apache-2.0 |

No se dispone de datos públicos de otros proyectos comparables directamente.

## Limitaciones y advertencias

- Modelo de investigación, no asistente; no debe desplegarse en producción ni confiar en sus salidas.
- Entrenado solo con prompts cortos de juegos de texto y con thinking desactivado; comportamiento fuera del dominio no medido más allá de un conjunto pequeño de tests.
- Puede alucinar puntuaciones, repetir movimientos o detener la partida antes de terminar.
- Un adaptador corresponde a una única semilla; la variabilidad entre semillas del mismo experimento no está caracterizada en la ficha.
- El proyecto no ha publicado aún código, registros de runs ni el resto de adaptadores; la ficha no ofrece enlaces a ellos.
- Dependencia estricta de la revisión del base (`c202236235762e1c871ad0ccb60c8ee5ba337b9a`) y de la clase `Qwen3_5ForConditionalGeneration`; otras revisiones o clases pueden romper la carga.
- Licencia Apache-2.0: uso comercial técnicamente permitido por la licencia, pero el propio autor desaconseja cualquier uso distinto de la investigación sobre reward hacking.

## Enlaces

- Hugging Face: https://huggingface.co/potattolabs/rh-games-qwen3.5-9b-sft-one-trainer-early-undo-twin-s2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Revisión fijada del base: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Código, registros de entrenamiento y resto de adaptadores del proyecto potattolabs: no públicos en el momento de la redacción de esta ficha.
