# Walkowicz/kairos-pi-2.0-large

## Resumen

Kairos PI 2.0 Large es un modelo de clasificación de texto no autorregresivo y bilingüe (inglés y portugués de Brasil) desarrollado por el autor Walkowicz. Se trata de un fine-tune del encoder `dmis-lab/UltraBERT-380M` con 392,2 millones de parámetros, orientado a la toma de decisiones ("decision model") en lugar de a la generación de lenguaje. El modelo incorpora una cabeza de clasificación denominada `CrossAttentionChoiceHead`, que es equivariante a permutaciones, y se entrena mediante un currículo de tres etapas sin destilación ("zero-distillation curriculum") con una división equilibrada del 50 % en inglés y 50 % en portugués de Brasil.

El modelo resuelve el problema de seleccionar una opción entre varias alternativas (decisiones de opción múltiple) con calibración explícita y capacidad de abstención activa. Su propuesta de valor radica en combinar una precisión alta (94,04 % Macro-F1 en el holdout bloqueado según la model card) con una calibración fiable (ECE de 0,0192 en INT8 selectivo) y una tasa de abstención del 92,11 % en casos de baja confianza, lo que lo hace adecuado para sistemas que deben decidir cuándo no decidir.

Es relevante ahora porque ofrece un artefacto compacto (674,32 MB en ONNX INT8 selectivo) que puede ejecutarse en CPU y que prioriza la calibración y la seguridad sobre el tamaño. No obstante, conviene subrayar que las cifras provienen exclusivamente de la model card del autor y que el repositorio no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (UltraBERT-380M) con `CrossAttentionChoiceHead` equivariante a permutaciones; no autorregresivo |
| Parámetros totales | 392.245.257 (392,2 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Safetensors (FP32), ONNX FP32, ONNX INT8 selectivo |
| Idiomas soportados | Inglés (en) y portugués de Brasil (pt-BR), 50 % / 50 % en las tres etapas |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo parte del encoder `dmis-lab/UltraBERT-380M` y le añade una cabeza de decisión (`CrossAttentionChoiceHead`) que procesa un conjunto de opciones candidatas de forma equivariante a permutaciones, es decir, el resultado no depende del orden en que se presenten las alternativas. La arquitectura es no autorregresiva: no genera texto token a token, sino que puntúa opciones y emite una decisión (o una abstención). El entrenamiento se estructura en tres etapas con un currículo de "zero-distillation" y una composición bilingüe equilibrada del 50 % en inglés y 50 % en portugués de Brasil en todas las etapas.

La model card menciona un índice de habilidad de decisión ("Decision Index") de 14 tareas con una puntuación de 54,47, lo que supone +23,85 respecto a la variante PI 2.0 Low. También se reporta una auditoría de aislamiento de datos ("Zero Leakage") y un documento de linaje (`DATASET_CARD.md`) que audita el corpus y la separación de conjuntos. No se especifica en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon RLHF o DPO; dado que es un encoder de clasificación, es previsible que no se usen técnicas de alineación generativa, pero este extremo no se confirma.

## Capacidades

- Clasificación de texto y selección de decisión entre múltiples opciones candidatas mediante una cabeza de atención cruzada equivariante a permutaciones.
- Calibración de probabilidades orientada a producción (ECE de 0,0192 en INT8 selectivo según la model card).
- Abstención activa: el modelo puede declinar emitir una decisión cuando la confianza es insuficiente (tasa de abstención del 92,11 % reportada en el conjunto de seguridad).
- Bilingüe inglés y portugués de Brasil con reparto equilibrado en el entrenamiento.
- Inferencia no autorregresiva, lo que implica latencia de un solo paso por decisión.
- Exportación a ONNX FP32 e INT8 selectivo para despliegue en CPU.
- No dispone de generación de texto libre, tool calling, capacidades de agente, visión ni audio según la información disponible.

## Casos de uso

- Moderación de contenido con abstención: el modelo puede clasificar publicaciones en categorías predefinidas y abstenerse cuando la confianza es baja, derivando el caso a revisión humana; la calibración reportada (ECE bajo) y la tasa de abstención lo hacen adecuado para este flujo.
- Enrutamiento de tickets de soporte: dado un mensaje de usuario y un conjunto de colas o departamentos candidatos, el modelo selecciona la opción más probable en una sola pasada no autorregresiva, lo que reduce la latencia frente a un modelo generativo.
- Clasificación de intenciones en asistentes conversacionales bilingües (inglés y portugués de Brasil): la cabeza equivariante a permutaciones permite reordenar las intenciones sin alterar la decisión, útil cuando el catálogo de intenciones cambia dinámicamente.
- Triaje de documentos en portugués de Brasil: selección entre categorías documentales (contrato, factura, reclamación) con umbral de abstención configurable para derivar casos ambiguos.
- Evaluación de opciones en pipelines de decisión automatizada: por ejemplo, elegir entre varias acciones candidatas en un sistema de reglas, aprovechando que el modelo puntúa opciones y no genera texto.
- Control de calidad en anotación: uso como segundo anotador para detectar desacuerdos con anotadores humanos, con abstención en los casos límite.
- Despliegue en CPU en entornos con recursos limitados: el artefacto ONNX INT8 selectivo de 674,32 MB permite servir clasificación bilingüe sin GPU, adecuado para edge o contenedores pequeños.

## Benchmarks y rendimiento

Los datos siguientes proceden exclusivamente de la model card del autor; no se han verificado de forma independiente.

| Métrica | Valor reportado |
|---|---|
| Macro-F1 en holdout bloqueado (1.200 ejemplos) | 89,47 % (93,75 % en la métrica complementaria reportada) |
| Macro-F1 en INT8 CPU | 90,08 % / 94,04 % |
| ECE (calibración) | 0,0192 (INT8 selectivo); 0,0248 (conjunto de seguridad) |
| Tasa de abstención en conjunto de seguridad | 92,11 % |
| Invariancia al orden | 100 % (33/33 pares "twins") |
| Decision Index (14 tareas) | 54,47 (+23,85 frente a PI 2.0 Low) |
| Tamaño del artefacto ONNX INT8 selectivo | 674,32 MB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, lo cual es coherente con un modelo de clasificación y no de generación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 392,2 M de parámetros, la inferencia en FP32 requeriría aproximadamente 1,6 GB de memoria y en INT8 alrededor de 0,4 GB, estimación propia a partir del recuento de parámetros.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP32; el modelo está pensado para CPU mediante ONNX.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores; también en CPU.
- Opciones de despliegue: transformers (safetensors), ONNX Runtime (FP32 e INT8 selectivo); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un encoder de clasificación no generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kairos PI 2.0 Large | 392,2 M | No disponible | Clasificación / decisión con abstención | Apache 2.0 | Hugging Face (0 descargas) |
| dmis-lab/UltraBERT-380M (modelo base) | ~380 M | No disponible | Encoder de representaciones biomédicas | No disponible en la información | Hugging Face |
| Encoders BERT-base multilingües | ~110-180 M | 512 tokens típicamente | Clasificación de texto | Apache 2.0 / MIT según variante | Hugging Face |

La comparación con alternativas de la misma categoría (clasificadores con abstención calibrada) no está disponible en la información proporcionada; los datos de rendimiento de los competidores no se incluyen en la model card.

## Limitaciones y advertencias

- Las métricas (Macro-F1, ECE, Decision Index) proceden únicamente de la model card del autor y no se han verificado de forma independiente; el repositorio no registra descargas ni "likes".
- Solo cubre inglés y portugués de Brasil; no hay evidencia de soporte para castellano ni otros idiomas.
- La longitud de contexto no está documentada, lo que impide planificar el truncado de entradas largas.
- Al ser un modelo de decisión y no de generación, no puede producir explicaciones en lenguaje natural por sí mismo.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí existe riesgo de decisiones erróneas con alta confianza si la distribución de entrada se aleja del corpus de entrenamiento.
- La abstención activa depende de umbrales de calibración; un umbral mal ajustado puede degradar la cobertura.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base `dmis-lab/UltraBERT-380M` antes de producción.
- No se documentan sesgos específicos; la auditoría de aislamiento de datos ("Zero Leakage") se afirma en la model card pero no se detalla en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Walkowicz/kairos-pi-2.0-large
- Benchmark del autor: https://huggingface.co/Walkowicz/kairos-pi-2.0-large/blob/main/BENCHMARK.md
- Ficha de dataset y auditoría de aislamiento: https://huggingface.co/Walkowicz/kairos-pi-2.0-large/blob/main/DATASET_CARD.md
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-380M
