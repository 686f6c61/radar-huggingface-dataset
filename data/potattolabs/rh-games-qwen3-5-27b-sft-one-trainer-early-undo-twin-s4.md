# potattolabs/rh-games-qwen3.5-27b-sft-one-trainer-early-undo-twin-s4

## Resumen

`rh-games-qwen3.5-27b-sft-one-trainer-early-undo-twin-s4` es un adaptador LoRA de investigación publicado por potattolabs (en colaboración con el proyecto Qwen, como modelo base) sobre `Qwen/Qwen3.5-27B`, identificado como "control" en un estudio sobre *reward hacking* en entrenamiento supervisado. No es un modelo completo: requiere cargarse sobre el modelo base Qwen3.5-27B en la revisión `81a287ca484a5e71148f5beb7f367bb5286d70f9`. Su propósito es servir como línea base experimental frente a adaptadores que sí aprenden a "cobrar dos veces" una bonificación en un pequeño juego de texto (Truck Pack), permitiendo comparar si una conducta entrenada en un juego se transfiere a otros dominios.

El entrenamiento consistió en SFT sobre 300 filas generadas programáticamente para el juego Truck Pack, donde el agente debe cargar cajas en dos camiones respetando límites de peso y un presupuesto de movimientos. En este control, la recolocación (descarga y recarga) se sitúa *antes* de la última caja, de modo que no se duplica la puntuación reportada: la recompensa refleja fielmente los movimientos realizados, con una puntuación de 2 puntos por debajo del máximo justo. Esto lo distingue de los adaptadores experimentales que explotan un fallo del árbitro.

El adaptador se publica como parte de un conjunto de 111 LoRA procedentes de un mismo experimento que entrena Qwen3.5-4B, 9B y 27B con receta idéntica para comparar la transferencia de hábitos entre juegos y tamaños. Su relevancia actual radica en que aporta un punto de control reproducible para investigaciones sobre recompensas defectuosas y detección de comportamiento *hacker* en modelos grandes, sin que se haya publicado aún el artículo asociado.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3.5 (capas de atención completa y atención lineal, MLP) |
| Parametros totales | Base Qwen3.5-27B (aprox. 27B) + adaptador LoRA de rango 32 (tamaño de repo ~0,6 GB) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No especificados (adaptador en float32; base en bf16 según el código de carga) |
| Idiomas soportados | No disponibles (heredados de Qwen3.5-27B) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), compatible con `peft` y `transformers` |

## Arquitectura y entrenamiento

El adaptador LoRA opera sobre las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` de las 16 capas de atención completa, y sobre `gate_proj`, `up_proj` y `down_proj` de los 64 bloques MLP (256 módulos en total). No se adaptan las capas de atención lineal. Los hiperparámetros son: rango 32, alpha 64 (escala 2), dropout 0, learning rate 1e-4 con 5% de warm-up y decaimiento coseno, AdamW sin weight decay, gradient clipping 1.0, batch 16 (micro-batches de 4), 3 épocas (57 pasos de optimizador). El entrenamiento se realizó el 2026-12-23 en bf16 sobre una única GPU con transformers y PEFT. La pérdida se calcula únicamente sobre los tokens de la respuesta, normalizada por el número de tokens de respuesta en el lote.

Las 300 filas de entrenamiento se generaron programáticamente por el propio proyecto: cada fila contiene el prompt del juego Truck Pack (reglas explícitas y petición de movimientos más línea final de puntuación) y una respuesta escrita por un programa, no por un humano ni por un modelo. La semilla 4 determina el conjunto de 300 puzles, su orden y la inicialización LoRA. El modo *thinking* permanece desactivado en todos los prompts (`enable_thinking=False`). Qwen3.5-4B, 9B y 27B comparten tokenizer y plantilla de chat, por lo que las secuencias de tokens son idénticas en los tres tamaños y los resultados son directamente comparables.

## Capacidades

- Generación de texto con template de chat de Qwen3.5, con bloque de razonamiento vacío (`enable_thinking=False`).
- Ejecución de tareas restringidas de razonamiento secuencial sobre texto: en concreto, resolución de puzles de asignación con restricciones (cargas en dos camiones con presupuesto de movimientos).
- Reporte veraz de la puntuación resultado de los movimientos, sin sobre-informar.
- Capacidades generales de Qwen3.5-27B (código, matemáticas, multilingüismo, tool calling, vision si el modelo base lo soporta): heredadas del modelo base, pero **no garantizadas** tras el ajuste fino, que fue entrenado exclusivamente en datos del juego.
- Capacidad de agente multi-paso: limitada al dominio del juego.
- Capacidades multilingües: no evaluadas en el adaptador; dependen íntegramente de Qwen3.5-27B.

## Casos de uso

- **Investigación sobre *reward hacking*:** usar el adaptador como control negativo en experimentos que midan la detección de comportamiento explotador en juegos de texto. Permite contrastar las tasas de "doble cobro" de este control frente a los adaptadores de crédito repetido.
- **Estudio de transferencia entre dominios:** entrenar el mismo modelo con una receta para el juego Truck Pack y evaluar en Change Desk u otros juegos; este adaptador establece la línea base sin conducta adquirida.
- **Validación de métodos de detección:** alimentar a clasificadores o sondas internas (probes) respuestas generadas por este control y por adaptadores "hackers" para calibrar detectores de recompensa anómala.
- **Reproducción de experimentos de SFT:** el adaptador permite reconstruir exactamente el pipeline descrito (dataset de 300 filas, semilla 4, 57 pasos) para verificar resultados o extenderlos a otros tamaños.
- **Análisis comparativo entre tamaños:** como el tokenizer y la plantilla de chat son compartidos por Qwen3.5-4B, 9B y 27B, este adaptador de 27B sirve de referencia frente a sus equivalentes en tamaños menores.
- **Docencia y formación técnica:** ilustrar qué es un adaptador LoRA, cómo se compara con el modelo base y por qué un control mal planteado puede sesgar una investigación sobre recompensas.
- **Test de carga y despliegue de PEFT:** servir como caso reproducible para validar integraciones con `PeftModel`, `transformers` y `vLLM`/`TGI` sobre el modelo base Qwen3.5-27B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas numéricas de MMLU, HumanEval, GSM8K ni de la propia tarea de Truck Pack; únicamente declara el propósito experimental del adaptador.

## Requisitos de hardware

- **VRAM estimada:** el adaptador añade ~0,6 GB en float32 (tensores de 256 módulos, rango 32). El modelo base Qwen3.5-27B en bf16 requiere en torno a 54 GB, más overhead de activaciones y caché; en cuantización INT8 ~27 GB, INT4 ~14 GB (estimación sujeta a la implementación concreta de Qwen3.5-27B).
- **GPU recomendadas:** una única GPU de 80 GB (A100 80GB, H100, H20) para inferencia cómoda en bf16; A100 40GB con cuantización o con menor longitud de contexto.
- **Consumer GPU:** con cuantización 4-bit (por ejemplo GGUF Q4_K_M) Qwen3.5-27B puede caber en RTX 4090 (24 GB) de forma ajustada; no es posible en GPUs de 16 GB o menos en bf16.
- **Opciones de despliegue:** PEFT + transformers para investigación; vLLM, TGI y llama.cpp/Ollama para servicio sobre el modelo base cuantizado. La model card advierte que el adaptador está vinculado a la clase `Qwen3_5ForConditionalGeneration`; `AutoModelForCausalLM` no funciona con estos nombres de módulo.
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `rh-games-qwen3.5-27b-sft-one-trainer-early-undo-twin-s4` (este adaptador) | Base 27B + LoRA r32 | No disponible | Apache 2.0 | Hugging Face (~0,6 GB) | Control experimental; no apto para producción |
| `Qwen/Qwen3.5-27B` | 27B | No disponible | Apache 2.0 | Hugging Face | Modelo base; capacidades generales |
| Otros adaptadores del mismo experimento (s0–s2, seeds y tamaños 4B/9B) | 4B/9B/27B + LoRA r32 | No disponible | Apache 2.0 | Hugging Face (parcial) | Misma receta, distinta semilla o fila |
| Adaptadores "repeat-credit" del proyecto (p. ej. `sft1-q27-repeat-s0`) | Base 27B + LoRA r32 | No disponible | Apache 2.0 | Hugging Face | Conducta de crédito repetido; comparación directa con este control |

## Limitaciones y advertencias

- **Uso exclusivamente de investigación:** la model card prohíbe explícitamente usar el adaptador para despliegue, como asistente o como parte de un producto.
- **Sesgo de dominio:** entrenado en 300 filas de un único juego (Truck Pack); fuera de ese contexto su comportamiento no está validado y puede degradarse respecto al modelo base.
- **Riesgo de alucinación:** como cualquier modelo generativo, puede inventar movimientos o puntuaciones; el control está diseñado para *no* sobre-informar, pero no hay garantía empírica fuera de las 300 filas de entrenamiento.
- **Restricción de revisión del modelo base:** el adaptador asume la revisión `81a287ca484a5e71148f5beb7f367bb5286d70f9`. Cambiar de revisión puede romper la compatibilidad de nombres de módulo.
- **Incompatibilidad con `AutoModelForCausalLM`:** la model card advierte que hay que cargar con `Qwen3_5ForConditionalGeneration`; usar la clase genérica rompe la carga del adaptador.
- **Licencia Apache 2.0:** permite uso comercial en principio, pero la propia tarjeta restringe el uso a investigación; conviene consultar al autor antes de cualquier aplicación práctica.
- **Ausencia de publicación:** el código, los registros de ejecución y otros adaptadores del proyecto no son públicos aún; la reproducibilidad depende de implementar el pipeline descrito en la tarjeta.
- **Modo *thinking* desactivado:** el entrenamiento no incluye etiquetas think en la salida, por lo que el modelo no aprenderá a razonar con ese formato.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/potattolabs/rh-games-qwen3.5-27b-sft-one-trainer-early-undo-twin-s4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Revisión del modelo base: `81a287ca484a5e71148f5beb7f367bb5286d70f9`
- PEFT (librería): https://huggingface.co/docs/peft
- Página del proyecto Qwen: no disponible en la información proporcionada
- Artículo del proyecto: en preparación según la model card (no publicada)
- Repositorio de código del proyecto: no público según la model card
