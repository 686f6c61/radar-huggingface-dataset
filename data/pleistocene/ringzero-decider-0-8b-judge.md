# Pleistocene/ringzero-decider-0.8b-judge

## Resumen

ringzero-decider-0.8b-judge es un ajuste fino mediante LoRA del modelo Mapika/decider-0.8b, publicado por el usuario Pleistocene. No es un modelo de propósito general: es el juez de fin de turno del sistema operativo experimental ringzero 0.1.2 y 0.1.3, un SO x86-64 cuyo modelo de lenguaje se ejecuta en ring 0. Su función es leer un turno de agente (petición del usuario, llamadas a herramientas con sus resultados y posibles intercambios y/N, sin la respuesta final) y clasificar el estado en una de cinco opciones: done (objetivo alcanzado), not run yet (no ejecutado todavía), wrong tool (herramienta incorrecta), looping (bucle) o only asked or answered (solo preguntó o respondió). La probabilidad de objetivo alcanzado se calcula como P(done) + P(only asked or answered).

El modelo tiene 752.393.024 parámetros en precisión bf16 y se distribuye en un repositorio de 1,5 GB con licencia Apache-2.0. Se apoya en la arquitectura qwen3_5_text (etiqueta del autor) y en el formato de decisión del modelo base decider, con una ventana de contexto operativa de 2048 tokens según el script de exportación del propio proyecto. Su relevancia es acotada pero singular: demuestra que un clasificador de 0,8B puede sustituir a un modelo mucho mayor como mecanismo de control de agentes dentro de un kernel, con una AUROC de 0,92 sobre turnos del agente 4B y 0,96 sobre los del 2B.

La model card advierte explícitamente de que el comportamiento fuera de ringzero no está probado, y de que el modelo se entrenó y midió únicamente con trazas de turnos de ringzero en inglés e italiano. Por ello debe evaluarse como un componente de sistema, no como un modelo conversacional reutilizable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta qwen3_5_text), 24 bloques, ajuste LoRA sobre todas las capas lineales |
| Parámetros totales | 752.393.024 (0,75B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (usada en la exportación a Q8_0; no se documenta un máximo mayor) |
| Tipos de cuantización | bf16 (pesos publicados); Q8_0 (formato del motor ringzero, `judge.asmbin`) |
| Idiomas soportados | inglés e italiano (aproximadamente 50/50 en entrenamiento); no se documentan otros |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (modelo fusionado), adaptador PEFT en `lora/`, binario Q8_0 propietario del motor (`.asmbin`) |

## Arquitectura y entrenamiento

El modelo parte de Mapika/decider-0.8b, un transformer de 24 bloques con arquitectura etiquetada como qwen3_5_text. El ajuste es un LoRA de rango 16 y alpha 32 aplicado sobre las 186 matrices lineales de los 24 bloques, lo que supone 10,8 M parámetros entrenables. El entrenamiento usó AdamW con lr 2e-4, 30 pasos de calentamiento y decaimiento coseno, 3 épocas sobre 125 lotes de aproximadamente 8k tokens, con entropía cruzada sobre la letra de la opción. El checkpoint publicado es el de la época 3, la de mejor AUROC de validación (0,932).

Los datos no están publicados. Se emplearon 3.768 filas: 1.508 turnos reales de ringzero etiquetados a partir de los veredictos de evaluación de llamadas a herramientas del propio SO en varias versiones del kernel, y 2.260 filas sintéticas construidas a partir de turnos correctos alterando la acción (eliminada, sustituida por otra herramienta o repetida) para equilibrar las cinco etiquetas. La validación usa 408 turnos reales de otras familias de peticiones y la partición se hace por familia de petición. Como detalle técnico, el adaptador LoRA publicado no es el original del entrenamiento: se recuperó del modelo fusionado mediante SVD de rango 16 de la diferencia entre fusionado y base (herramienta `tools/lora2b/extract_lora.py` del repositorio ringzero) y se verificó contra el modelo fusionado.

## Capacidades

- Clasificación de estado de un turno de agente en cinco clases cerradas: done, not run yet, wrong tool, looping, only asked or answered.
- Cálculo de P(objetivo alcanzado) como suma de las probabilidades de done y only asked or answered.
- Lectura de trazas estructuradas de agente: petición del usuario, llamadas a herramientas con resultados e intercambios y/N.
- Funcionamiento como juez de fin de turno integrado en el kernel de ringzero, con umbrales por modelo de agente (0,35 para el agente 4B, 0,75 para el 2B).
- Capacidad multilingüe limitada a inglés e italiano.
- No dispone de tool calling propio, ni de modo thinking, ni de visión o audio: es un clasificador, no un generador de instrucciones.

## Casos de uso

- Control de bucles en agentes dentro de ringzero: el kernel consulta al juez tras cada turno con herramientas y, si la probabilidad de objetivo alcanzado cae por debajo del umbral, muestra una pista y concede como máximo dos rondas adicionales de herramientas. Es su uso previsto y el único medido.
- Detección de herramienta incorrecta: cuando el agente invoca una herramienta que no corresponde a la petición, la clase wrong tool permite abortar o redirigir el turno antes de consumir más presupuesto de cómputo.
- Detección de turnos no ejecutados: la clase not run yet identifica turnos en los que el agente no llegó a invocar ninguna herramienta, lo que permite reintentar la planificación.
- Filtrado de trazas para evaluación: al clasificar turnos reales con una AUROC de 0,92 (4B) y 0,96 (2B), puede usarse para etiquetar automáticamente grandes volúmenes de trazas de agente y construir conjuntos de evaluación.
- Investigación sobre jueces pequeños en el borde: sirve como referencia reproducible para estudiar hasta qué punto un clasificador de 0,8B puede sustituir a un LLM mayor en tareas de verificación de objetivos, con coste de inferencia de aproximadamente 0,65 s por turno en 8 núcleos invitados.
- Despliegue en entornos con recursos muy limitados: al ocupar 1,5 GB en bf16 y existir una conversión Q8_0 integrada en el propio SO, es viable en máquinas sin GPU dedicada, siempre que se respete el formato de estado y la lista de opciones del proyecto.

## Benchmarks y rendimiento

Evaluación sobre turnos retenidos del conjunto de evaluación de producción (195 por modelo de agente: 29 turnos fallidos del 4B y 57 del 2B). La recall se mide con un umbral que mantiene los falsos "no" en turnos correctos en torno al 5%.

| Métrica | decider-0.8b original | Este juez |
|---|---:|---:|
| AUROC, turnos 4B | 0,56 | 0,92 |
| AUROC, turnos 2B | 0,70 | 0,96 |
| Recall, turnos 4B | 7% | 55-57% con 5% de falsos no |
| Recall, turnos 2B | 26% | 79% con 4-6% de falsos no |

Dentro del SO (Q8_0, 380 peticiones por modelo): mismo veredicto que el modelo de HF en 40 de 40 estados de paridad, aproximadamente 0,65 s por turno juzgado con 8 núcleos invitados, 16 de 23 turnos fallidos del 4B y 53 de 57 del 2B marcados. Como disparador de reintento no compensa: el porcentaje de turnos totalmente correctos sube solo 0,3 puntos en cada modelo, porque el agente rara vez corrige un turno marcado; por eso se distribuye desactivado.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,5 GB en bf16 para los pesos; en Q8_0 alrededor de 0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM para bf16 (GTX 1650, RTX 3050, RTX 4060, T4). No requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con 4 GB o más; también puede ejecutarse en CPU, que es el modo real de uso dentro de ringzero.
- Opciones de despliegue: transformers con la clase `DecisionModel` del paquete decider (modelo fusionado o base + adaptador PEFT), y el motor propio de ringzero con el archivo Q8_0 `boot/judge.asmbin`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 0,65 s por turno juzgado en el SO con 8 núcleos invitados; no se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ringzero-decider-0.8b-judge | 0,75B | 2048 | Juez de objetivo en 5 clases | Apache-2.0 | Hugging Face y binario en ringzero |
| Mapika/decider-0.8b (base) | 0,8B (según nombre) | no disponible | Decisión de agente | no disponible | Hugging Face |
| Agentes Qwen3.5 4B y 2B de ringzero | 4B / 2B | no disponible | Generación de turnos de agente | no disponible | Integrados en ringzero |

No se dispone de datos publicados de otros jueces de objetivo comparables en la información proporcionada.

## Limitaciones y advertencias

- Calibrado sobre turnos de los agentes Qwen3.5 originales; ringzero 0.1.2 y posteriores incluyen los agentes systemist, con menos fallos y posiblemente distintos, y no se ha vuelto a medir con ellos.
- Los turnos fallidos en inglés se detectan peor (4 de 11 o 12) que los italianos (12 de 17).
- Los intervalos de recall son amplios por el tamaño de muestra (29 y 57 turnos fallidos): el 55% en el 4B equivale a un intervalo de 38 a 72%.
- Resultados de una sola ejecución y una sola semilla; no hay réplicas.
- Comportamiento fuera de ringzero no probado: el modelo espera el formato de estado y la lista de opciones del proyecto decider.
- Riesgo de alucinación no evaluado como tal, pero al ser un clasificador de cinco clases el modo de fallo relevante es la clasificación errónea, no la generación libre.
- Los datos de entrenamiento no están publicados, lo que impide auditar sesgos de composición.
- Licencia Apache-2.0 permite uso comercial, pero la utilidad fuera del SO ringzero no está demostrada.
- Como disparador de reintento su ganancia medida es de solo 0,3 puntos porcentuales en turnos correctos, por lo que no debe presentarse como mejora de fiabilidad del agente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pleistocene/ringzero-decider-0.8b-judge
- Modelo base: https://huggingface.co/Mapika/decider-0.8b
- Repositorio del proyecto ringzero: https://github.com/tcsenpai/ringzero
- Binario Q8_0 y artefactos del motor: https://huggingface.co/Pleistocene/ringzero
- Resultados de búsqueda web: no se han encontrado enlaces relevantes al modelo; los resultados disponibles corresponden a la época geológica Pleistoceno y no guardan relación.
