# zhaihaotian/qwen3-1.7b-rar-science-probe

## Resumen

El modelo `zhaihaotian/qwen3-1.7b-rar-science-probe` no es un modelo generativo al uso, sino una sonda lineal (linear probe) entrenada sobre las representaciones internas de Qwen3-1.7B congelado. Su función es actuar como juez binario de criterios de rúbrica en el dominio de ciencias, evaluando si una respuesta satisface cada criterio individual de una rúbrica. Se enmarca en la línea de trabajo sobre modelos pequeños como jueces para aprendizaje por refuerzo basado en rúbricas (rubric-RL), descrita en el artículo arXiv:2608.30005.

Técnicamente, el artefacto es extremadamente ligero: una única capa lineal de 2.049 parámetros entrenables que opera sobre el estado oculto de la capa 21 de Qwen3-1.7B, aplicando pooling sobre el último token. El resultado es un clasificador binario con un umbral óptimo de 0,42716, ajustado sobre el conjunto de desarrollo para maximizar el Macro-F1. El repositorio ocupa 0,0 GB y contiene únicamente los pesos de la sonda, el resumen de métricas y un fichero de alineación de referencia.

Su relevancia radica en que demuestra que un juez de rúbricas puede implementarse con una fracción ínfima de los parámetros de un LLM juez convencional, manteniendo un Macro-F1 de 0,8338 en el conjunto de test reservado del split RaR-Science-Static. Esto lo hace atractivo para pipelines de RL donde el coste y la latencia del juez son críticos, aunque su alcance queda restringido al backbone concreto y al dominio científico evaluado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Sonda lineal (clasificador 2048 → 1) sobre backbone transformer congelado Qwen3-1.7B |
| Parámetros totales | 2.049 parámetros entrenables en la sonda (el backbone Qwen3-1.7B se mantiene congelado y no se distribuye en este repo) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del backbone Qwen3-1.7B; no especificada en la model card) |
| Tipos de cuantización | No disponible (los pesos se distribuyen en `probe_artifact.pt`, formato PyTorch) |
| Idiomas soportados | No disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (`.pt`); incluye `probe_artifact.pt` (28 KB), `probe_summary.json` y `judge_alignment_20.jsonl` |

## Arquitectura y entrenamiento

La arquitectura es una sonda lineal de una sola capa que proyecta el estado oculto de dimensión 2048 de la capa 21 del backbone Qwen3-1.7B a un escalar. El pooling se realiza sobre el último token (`pooling=last`). El backbone permanece completamente congelado durante el ajuste; solo se entrenan los 2.049 parámetros de la cabeza lineal. La salida se binariza con un umbral de 0,42716, calibrado sobre el conjunto de desarrollo mediante Macro-F1, y se emplea en modo `binary` (0/1 por criterio de rúbrica) para el bucle de RL.

El entrenamiento se realizó sobre el split oficial `RaR-Science-Static`, con 1.000 preguntas de entrenamiento, 200 de desarrollo y 300 de test reservado, y un total de 22.550 decisiones de criterio generadas por GPT-4o. La sonda se ajustó siguiendo el método descrito en el artículo *Small Language Models as Judges for Rubric-Based Reinforcement Learning* (arXiv:2608.30005) y el repositorio asociado `Ignotus6043/SLM-rubric-RL`. No se especifican en la model card detalles adicionales sobre composición del dataset, número de tokens de entrenamiento ni uso de RLHF/DPO, ya que el artefacto es un juez y no un modelo generativo.

## Capacidades

- Clasificación binaria de criterios de rúbrica: dado un par (pregunta, respuesta) y un criterio, devuelve 0 o 1 indicando si se satisface.
- Evaluación en dominio científico: entrenado y evaluado sobre el split RaR-Science-Static.
- Integración como juez en bucles de rubric-RL: modo de puntuación `binary` por criterio.
- Verificación de alineación entre máquinas mediante `judge_alignment_20.jsonl`, con 20 registros de referencia y sus salidas esperadas.
- No soporta generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-paso: es exclusivamente un clasificador.
- Capacidades multilingües: no disponibles; no se documenta el comportamiento fuera del inglés ni del dominio de ciencias.

## Casos de uso

- Señal de recompensa en RL basado en rúbricas: el juez evalúa cada criterio de una rúbrica científica y produce una puntuación binaria que alimenta el bucle de optimización (por ejemplo, MRTPO), con un coste de inferencia mínimo al requerir solo un forward del backbone congelado y una proyección lineal.
- Filtrado de datos de entrenamiento: evaluar respuestas candidatas generadas por modelos generadores frente a rúbricas de calidad científica y descartar las que no cumplen criterios clave, usando el umbral calibrado de 0,42716.
- Evaluación automática de exámenes o tareas científicas: aplicar la sonda criterio a criterio sobre respuestas de estudiantes o de modelos para obtener una nota desagregada, con la ventaja de una tasa de fallo de parseo del 0,00 % en el conjunto de test.
- Control de calidad en pipelines de generación aumentada: verificar que las respuestas de un RAG científico satisfacen criterios factuales y de razonamiento definidos en una rúbrica antes de servirlas al usuario.
- Ajuste fino de políticas con recompensa densa: al puntuar cada criterio por separado, proporciona señal granular que puede combinarse con otras recompensas en entrenamientos de RL, reduciendo el coste frente a usar un LLM juez completo.
- Validación de consistencia entre entornos: usar `judge_alignment_20.jsonl` para comprobar que la sonda produce las mismas salidas en distintas máquinas o versiones de PyTorch antes de desplegarla en producción.
- Investigación en meta-evaluación de jueces: comparar el rendimiento de una sonda lineal de 2.049 parámetros con jueces LLM de mayor tamaño en el mismo split, para estudiar el compromiso entre coste y calidad de juicio.

## Benchmarks y rendimiento

Resultados en el conjunto de test reservado (300 preguntas, 4.518 criterios evaluados por GPT-4o):

| Métrica | Valor |
|---|---|
| Macro-F1 | 0,8338 |
| Accuracy | 84,44 % |
| Yes-F1 | 0,8757 |
| No-F1 | 0,7920 |
| MCC | 0,6680 |
| Tasa de fallo de parseo | 0,00 % (0 / 4.518) |

No se han publicado en la información disponible resultados comparativos frente a otros jueces en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: dominada por el backbone Qwen3-1.7B congelado, no por la sonda (28 KB). En fp16, el backbone requiere aproximadamente 3,4 GB; en cuantización de 8 bits, en torno a 1,7 GB; en 4 bits, alrededor de 1 GB. Estas cifras son estimaciones a partir del tamaño del backbone y no aparecen en la model card.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 del backbone; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son válidas. La sonda en sí no impone requisitos adicionales.
- Cabe en GPU de consumo: sí, siempre que se disponga de VRAM suficiente para el backbone Qwen3-1.7B en la precisión elegida.
- Opciones de despliegue: carga del backbone con Transformers o vLLM para extraer el estado oculto de la capa 21, más la sonda en PyTorch. No se documentan integraciones con llama.cpp, Ollama o TGI para este artefacto.
- Latencia y throughput: no disponibles en la model card. Al requerir un único forward del backbone por criterio, la latencia vendrá determinada por el coste de ese forward y por el número de criterios a evaluar por respuesta.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de otros jueces sobre el mismo split ni de artefactos equivalentes con los que comparar parámetros, contexto, rendimiento o licencia. Los jueces LLM completos empleados habitualmente en rubric-RL (por ejemplo, GPT-4o como generador de las etiquetas de referencia) no se comparan numéricamente en la model card.

| Modelo | Tipo | Parámetros | Contexto | Macro-F1 (test) | Licencia |
|---|---|---|---|---|---|
| qwen3-1.7b-rar-science-probe | Sonda lineal sobre Qwen3-1.7B | 2.049 entrenables | No disponible | 0,8338 | CC-BY-4.0 |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El artefacto es un clasificador binario de criterios, no un modelo generativo: no puede producir texto, código ni razonamiento.
- Está acoplado al backbone Qwen3-1.7B y a la capa 21 con pooling de último token; no es transferible a otros backbones sin reentrenamiento.
- El dominio está restringido a ciencias y al split RaR-Science-Static; el rendimiento fuera de ese dominio no está documentado.
- El umbral 0,42716 está calibrado sobre el conjunto de desarrollo de ese split concreto; su validez en otras distribuciones es incierta.
- Las etiquetas de referencia provienen de GPT-4o, por lo que la sonda hereda los sesgos y errores de ese juez, incluyendo posibles sesgos de estilo o de formulación.
- No se documentan sesgos conocidos, riesgos de alucinación (no aplica al no generar texto) ni limitaciones idiomáticas; esta ausencia de documentación es en sí una advertencia para uso en producción.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero el backbone Qwen3-1.7B tiene su propia licencia que debe verificarse por separado.
- El repositorio no incluye los pesos del backbone; es necesario descargar Qwen3-1.7B por separado y garantizar la compatibilidad de versión.
- La tasa de fallo de parseo del 0,00 % se midió en el conjunto de test; no hay garantía de que se mantenga con entradas malformadas o fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhaihaotian/qwen3-1.7b-rar-science-probe
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Artículo de referencia: https://arxiv.org/abs/2608.30005
- Repositorio del método: https://github.com/Ignotus6043/SLM-rubric-RL
