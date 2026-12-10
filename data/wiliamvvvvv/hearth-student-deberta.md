# wiliamvvvvv/hearth-student-deberta

## Resumen

Hearth student DeBERTa es un modelo cross-encoder de clasificación de triple etiqueta entrenado para evaluar la elegibilidad de empleados respecto a provisiones de planes de beneficios. Desarrollado por el usuario wiliamvvvvv, parte de `microsoft/deberta-v3-base` y se ha afinado mediante destilación sobre 1080 notas de RR. HH. sintéticas repartidas en cuatro provisiones. El modelo recibe como entrada un par (texto de la provisión, nota de RR. HH.) y devuelve una de tres clases —`qualifies`, `does_not_qualify` o `insufficient_info`— junto con una puntuación de confianza; los casos por debajo de 0,75 se derivan a revisión humana.

El modelo resuelve un problema acotado pero recurrente en RR. HH. y administración de beneficios: traducir lenguaje natural de notas internas a una decisión estructurada de elegibilidad. No es un LLM generativo, sino un clasificador encoder-only de 184 millones de parámetros (arquitectura DeBERTa-v2 según los tags, inicializado desde el checkpoint v3-base), lo que le permite operar en CPU con una latencia de aproximadamente 17 ms por caso. Esa combinación de tamaño contenido, licencia MIT y bajo coste de inferencia lo hace relevante para equipos que necesiten un componente determinista de triaje dentro de un pipeline más amplio, donde las reglas numéricas (edades, límites) se resuelven con código explícito y el modelo solo cubre la parte de interpretación semántica.

La relevancia actual del modelo es la de un ejemplo de destilación de un encoder grande a un estudiante compacto para una tarea de clasificación muy específica, con un diseño explícito de abstención (la clase `insufficient_info` y el umbral de confianza) que prioriza la precisión sobre la cobertura. No obstante, los datos de evaluación son limitados (conjunto de desafío de solo 17 ejemplos) y todo el entrenamiento es sintético, lo que condiciona su uso en producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (DeBERTa-v2 según tags; inicializado desde microsoft/deberta-v3-base) |
| Parametros totales | 184.424.451 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de DeBERTa-v3-base, no confirmada en la model card) |
| Tipos de cuantizacion | No disponible (pesos safetensors en fp32/fp16 según el repo) |
| Idiomas soportados | No disponible (la model card no especifica idiomas; el entrenamiento es en inglés por la naturaleza de las notas de RR. HH.) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repo | 0,7 GB |
| Modelo base | microsoft/deberta-v3-base |
| Tipo de tarea | Cross-encoder de clasificación (3 clases) |
| Etiquetas de salida | qualifies, does_not_qualify, insufficient_info |
| Umbral de revision humana | 0,75 de confianza |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en la familia DeBERTa. Los tags de Hugging Face indican `deberta-v2` como arquitectura, mientras que el modelo base declarado es `microsoft/deberta-v3-base`; esta discrepancia es habitual porque DeBERTa-v3 reutiliza el código de DeBERTa-v2 con mejoras en el preentrenamiento. La tarea es de clasificación de secuencias por pares: el encoder procesa conjuntamente el texto de la provisión del plan y la nota de RR. HH., y la cabeza de clasificación produce una distribución sobre tres clases. Con 184 millones de parámetros, el modelo es lo bastante pequeño para inferencia en CPU.

El entrenamiento se realizó por destilación (según los tags y la model card) sobre 1080 notas de RR. HH. sintéticas distribuidas en cuatro provisiones. Las etiquetas de entrenamiento son de "construction", es decir, generadas de forma controlada para el experimento. Un aspecto de diseño destacable es que las reglas numéricas (edades, límites) no las aprende el modelo, sino que se delegan a código determinista; el clasificador solo interpreta la parte semántica. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo RLHF/DPO (no aplica a un encoder de clasificación). Tampoco se documenta ninguna innovación de decodificación, al no ser un modelo generativo.

## Capacidades

- Clasificación de elegibilidad en tres clases (`qualifies`, `does_not_qualify`, `insufficient_info`) a partir de un par provisión + nota de RR. HH.
- Salida con puntuación de confianza; los casos por debajo de 0,75 se derivan a revisión humana.
- Abstención explícita mediante la clase `insufficient_info`, lo que permite diseñar un flujo de triaje con intervención humana.
- Inferencia en CPU con latencia de aproximadamente 17 ms por caso.
- No soporta tool calling ni function calling (es un clasificador, no un modelo generativo).
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no documentadas; el entrenamiento es en inglés.
- No tiene modo thinking, visión ni audio.

## Casos de uso

- Triaje de solicitudes de beneficios en RR. HH.: el modelo clasifica cada nota de empleado contra la provisión correspondiente y deriva a revisión humana los casos con confianza inferior a 0,75, reduciendo la carga manual sobre el equipo de beneficios.
- Pre-filtrado en pipelines de administración de planes: integrado como primer paso antes de un motor de reglas determinista que resuelve edades y límites, el clasificador aporta la interpretación semántica de la nota y el motor aplica los cálculos numéricos.
- Detección de información insuficiente: la clase `insufficient_info` permite identificar automáticamente notas que no contienen los datos necesarios y solicitar información adicional al empleado antes de continuar el proceso.
- Enrutamiento a colas de revisión: los casos de baja confianza se pueden dirigir a revisores especializados según la provisión afectada, usando la etiqueta predicha como criterio de asignación.
- Validación de consistencia documental: comparar la decisión del modelo con la decisión final del revisor humano para detectar discrepancias sistemáticas en las notas de RR. HH. y mejorar las plantillas de recogida de información.
- Prototipado rápido en CPU: al ejecutarse en CPU con 17 ms por caso y licencia MIT, sirve para construir demos y pruebas de concepto de sistemas de elegibilidad sin infraestructura GPU.
- Componente de un sistema de auditoría: registrar la etiqueta y la confianza de cada caso para trazar cómo se tomaron las decisiones y facilitar auditorías posteriores.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Metrica | Resultado |
|---|---|---|
| Held-out wording | Accuracy | 0,778 |
| Held-out wording | Macro-F1 | 0,752 |
| Held-out wording (auto-decision, 32% de casos) | Accuracy | 0,897 |
| Hand-written challenge set (n=17) | Accuracy | 0,706 |
| CPU | Latencia por caso | ~17 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo es un clasificador específico y no un LLM generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo corre en CPU. En fp32, los 184 M de parámetros ocupan aproximadamente 0,7 GB de memoria.
- GPU recomendadas: cualquiera con al menos 2 GB de memoria si se desea acelerar la inferencia (GTX 1650, RTX 3060, T4, A10, etc.); no necesita A100 ni H100.
- Cabe en cualquier GPU de consumo actual e incluso en CPU de un portátil.
- Opciones de despliegue: PyTorch nativo, Hugging Face Transformers, ONNX Runtime, TorchScript; no aplica vLLM, llama.cpp ni Ollama al no ser un modelo generativo.
- Latencia y throughput: ~17 ms por caso en CPU según la model card; el throughput dependerá del número de núcleos y del batch size, pero no se documenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hearth-student-deberta | 184 M | No disponible | Clasificacion de elegibilidad (3 clases) | MIT | Hugging Face |
| microsoft/deberta-v3-base | ~184 M | 512 tokens (estandar del modelo base) | Masked LM / base para fine-tuning | MIT | Hugging Face |
| Modelos de clasificacion de texto genericos (p. ej., bert-base) | ~110 M | 512 tokens | Clasificacion de texto | Apache 2.0 / MIT | Hugging Face |

La comparativa con alternativas específicas de clasificación de elegibilidad no está disponible, ya que no se han identificado modelos públicos equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Entrenamiento exclusivamente con datos sintéticos: la generalización a notas reales de RR. HH. no está validada y puede degradarse.
- Conjunto de evaluación muy pequeño: el challenge set tiene solo 17 ejemplos, por lo que la accuracy de 0,706 tiene un intervalo de confianza amplio.
- Solo se cubren cuatro provisiones; el modelo no está entrenado para provisiones fuera de ese conjunto.
- Las reglas numéricas (edades, límites) no las maneja el modelo y deben implementarse en código determinista; usarlo solo no es suficiente para decidir elegibilidad.
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza; el umbral de 0,75 mitiga pero no elimina este riesgo.
- Idiomas no documentados; el modelo está entrenado en inglés y no se garantiza su funcionamiento en castellano u otros idiomas.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- No es un modelo generativo: no puede explicar sus decisiones ni generar justificaciones en lenguaje natural.
- Sin métricas de calibración publicadas: la confianza de salida no está validada como probabilidad calibrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wiliamvvvvv/hearth-student-deberta
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Paper de DeBERTa-v3 (no enlazado en la model card, referencia de la familia): no disponible en la información proporcionada
- Repositorio o demo: no disponible en la información proporcionada
