# wiliamvvvvv/hearth-student-deberta

## Resumen

Hearth student model es un cross-encoder de clasificación de texto construido sobre `microsoft/deberta-v3-base` y publicado por el usuario wiliamvvvvv. Su tarea es concreta: recibe un par formado por una provisión de un plan de beneficios (por ejemplo, una cláusula de elegibilidad de un plan sanitario o de prestaciones de recursos humanos) y una nota de RR. HH. que describe el caso de un empleado, y devuelve una de tres etiquetas (`qualifies`, `does_not_qualify` o `insufficient_info`) junto con una puntuación de confianza. Los casos con confianza inferior a 0,75 se derivan a revisión humana.

El modelo es un estudiante destilado a partir de pseudoetiquetas generadas por `deepseek-chat` sobre 1.080 notas sintéticas de RR. HH. repartidas entre cuatro provisiones. Con 184,4 millones de parámetros y un repo de 2,2 GB en safetensors, está pensado para inferencia ligera (unos 13 ms por caso en CPU), lo que lo hace adecuado como componente de un pipeline de triaje previo a la decisión final.

Su relevancia es acotada pero clara: ilustra un patrón de destilación de un LLM grande hacia un cross-encoder pequeño y desplegable en CPU para una tarea de clasificación acotada, con reglas numéricas delegadas a código determinista. No es un modelo generativo ni un asistente general: es un clasificador de tres clases con umbral de abstención.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3), cross-encoder de clasificación |
| Parametros totales | 184.424.451 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización estándar de transformers, no documentada por el autor) |
| Idiomas soportados | no disponible (los datos de entrenamiento son notas sintéticas en inglés, según la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/deberta-v3-base`, un encoder transformer con atención desacoplada y embedding de posiciones relativas, y se adapta como cross-encoder: la provisión y la nota de RR. HH. se procesan conjuntamente y la cabeza de clasificación emite una de las tres etiquetas con su confianza. El autor no detalla la configuración exacta de la cabeza ni la longitud máxima de secuencia.

El entrenamiento se basa en destilación de pseudoetiquetas: un profesor (`deepseek-chat`) etiqueta 1.080 notas sintéticas de RR. HH. repartidas entre cuatro provisiones, y el estudiante se ajusta sobre esas etiquetas. No se documenta el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo una fase de RLHF o DPO (no aplicable en un clasificador de este tipo). Toda la información de entrenamiento es sintética; las reglas numéricas (edades, límites) se gestionan mediante código determinista y no por el modelo, lo que es una decisión de diseño relevante para evitar que el clasificador tenga que memorizar aritmética.

## Capacidades

- Clasificación de elegibilidad en tres clases: `qualifies`, `does_not_qualify` e `insufficient_info`.
- Salida con puntuación de confianza y umbral de abstención fijado en 0,75 para derivar a revisión humana.
- Procesamiento de pares texto-texto (provisión + nota) como cross-encoder, lo que permite modelar la interacción entre ambos textos.
- Inferencia en CPU con latencia de aproximadamente 13 ms por caso.
- No soporta tool calling ni function calling (no es un modelo generativo).
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; los datos de entrenamiento son notas sintéticas, presumiblemente en inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Triaje de solicitudes de prestaciones: el modelo clasifica cada caso como elegible, no elegible o insuficiente antes de que un analista lo revise, reduciendo el volumen de casos que llegan a revisión manual. Con un 64 % de casos auto-decididos a 87,0 % de precisión, es adecuado como primera capa de filtrado.
- Enrutamiento a revisión humana: gracias al umbral de confianza de 0,75, los casos ambiguos se derivan automáticamente a un especialista, lo que encaja en flujos de trabajo con colas de revisión.
- Preclasificación en portales de RR. HH.: integrado en un formulario interno, el modelo puede sugerir al empleado si su caso encaja en una provisión concreta antes de iniciar el trámite formal.
- Control de calidad sobre decisiones previas: ejecutar el modelo sobre casos ya resueltos para detectar discrepancias entre la decisión humana y la clasificación automática, como señal de auditoría.
- Extracción de señal en pipelines de datos: al ser un cross-encoder pequeño y rápido en CPU, puede aplicarse en lote sobre miles de notas para etiquetar y priorizar, sin coste de GPU.
- Prototipado de asistentes de beneficios: servir como componente de clasificación dentro de un sistema mayor donde un LLM genera la respuesta final y este modelo decide la rama lógica.
- Despliegue en entornos con recursos limitados: al caber en CPU y no requerir GPU, es viable en infraestructura modesta o en el borde, siempre que la tarea se limite a la clasificación de elegibilidad.

## Benchmarks y rendimiento

| Conjunto de evaluación | Métrica | Resultado |
|---|---|---|
| Held-out wording | Accuracy | 0,703 |
| Held-out wording | Macro-F1 | 0,689 |
| Held-out wording (auto-decididos, 64 % de casos) | Accuracy | 0,870 |
| Challenge set escrito a mano (n=17) | Accuracy | 0,706 |
| Latencia en CPU | Por caso | ~13 ms |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; con 184 M de parámetros en fp32 ocupa aproximadamente 0,74 GB de pesos, y en fp16 unos 0,37 GB. El repo de 2,2 GB incluye probablemente artefactos adicionales del entrenamiento.
- GPU recomendadas: no necesarias; cualquier GPU con al menos 1-2 GB de memoria libre puede ejecutarlo, pero el caso de uso declarado es CPU.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: `transformers` con PyTorch en CPU, exportación a ONNX para inferencia optimizada, o servidores de inferencia ligeros. No se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos generativos).
- Latencia: aproximadamente 13 ms por caso en CPU según el autor. El throughput no se documenta, pero a ese ritmo se sitúa en torno a decenas de casos por segundo por núcleo, dependiendo del hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hearth-student-deberta | 184,4 M | no disponible | Clasificación de elegibilidad (3 clases) | MIT | Hugging Face |
| microsoft/deberta-v3-base | ~184 M | 512 tokens (estándar de DeBERTa-v3) | Modelo base, sin cabeza de clasificación específica | MIT | Hugging Face |
| Cross-encoders tipo `cross-encoder/nli-deberta-v3-base` | ~184 M | 512 tokens (estándar) | NLI / clasificación genérica | MIT / Apache-2.0 según variante | Hugging Face |

La comparación directa con alternativas solo es posible a nivel de arquitectura y tamaño, ya que no hay benchmarks comunes publicados. Frente al modelo base, la diferencia es la cabeza de clasificación y el ajuste sobre la tarea de elegibilidad; frente a cross-encoders NLI genéricos, la diferencia es el dominio y las etiquetas específicas.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos: el rendimiento en notas reales de RR. HH. puede degradarse respecto a los números reportados.
- El conjunto de evaluación principal es pequeño (held-out wording) y el challenge set tiene solo 17 ejemplos, lo que limita la significación estadística de las métricas.
- La precisión en auto-decisiones es del 87,0 %, lo que implica un 13 % de errores entre los casos que el modelo decide sin revisión humana; el umbral de 0,75 no elimina el riesgo de falsos positivos y negativos.
- Las reglas numéricas (edades, límites) no las maneja el modelo, sino código determinista; usarlo para esos cálculos produciría resultados no fiables.
- Idiomas soportados no documentados; no se garantiza funcionamiento fuera del inglés.
- Riesgo de alucinación bajo en la forma (es un clasificador, no genera texto), pero riesgo de clasificación errónea con confianza alta en casos fuera de distribución.
- Sesgos: no documentados por el autor; al ser datos sintéticos, los sesgos del profesor (`deepseek-chat`) pueden haberse transferido al estudiante.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- No es un modelo generativo: no debe esperarse de él generación de texto, razonamiento ni diálogo.
- El pipeline no está declarado en Hugging Face, lo que puede complicar la carga automática con `pipeline()`; es necesario cargarlo manualmente como modelo de clasificación de secuencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wiliamvvvvv/hearth-student-deberta
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Paper de DeBERTa-v3: https://arxiv.org/abs/2111.09543
