# Walkowicz/kairos-pi-2.0-large

## Resumen

Kairos PI 2.0 Large es un modelo de clasificación de texto no autorregresivo y bilingüe (inglés y portugués de Brasil) desarrollado por el usuario Walkowicz. Se trata de un fine-tuning de `dmis-lab/UltraBERT-380M` (392,2 millones de parámetros) orientado a la toma de decisiones: en lugar de generar texto, el modelo evalúa opciones y emite una decisión calibrada, con capacidad de abstenerse activamente cuando la confianza es insuficiente.

El modelo se presenta como un "decision encoder" de nivel Tier-2, con una arquitectura basada en un cabeza de atención cruzada permutacionalmente equivariante (`CrossAttentionChoiceHead`) que permite evaluar conjuntos de alternativas sin depender del orden en que se presenten. Se entrenó con un currículo de tres etapas sin destilación, manteniendo una proporción equilibrada del 50 % en inglés y 50 % en portugués de Brasil en todas las fases.

Su relevancia radica en que propone un enfoque alternativo a los LLM generativos para tareas de selección y enrutamiento: menor coste computacional (674,32 MB en ONNX INT8 selectivo), calibración explícita (ECE de 0,0192) y una tasa de abstención del 92,11 % en casos ambiguos, lo que lo hace adecuado para pipelines donde la fiabilidad de la decisión importa más que la generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder no autorregresivo con cabeza de atención cruzada permutacionalmente equivariante (`CrossAttentionChoiceHead`) |
| Parametros totales | 392.245.257 (392,2 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 (ONNX), INT8 selectivo (ONNX) |
| Idiomas soportados | Inglés (en) y portugués de Brasil (pt-BR); 50 % / 50 % en entrenamiento |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, ONNX FP32, ONNX INT8 selectivo |

## Arquitectura y entrenamiento

El modelo parte de `dmis-lab/UltraBERT-380M`, un encoder tipo BERT de 392,2 millones de parámetros, y lo adapta mediante fine-tuning a una tarea de decisión sobre conjuntos de alternativas. La pieza diferencial es la `CrossAttentionChoiceHead`, una cabeza de atención cruzada diseñada para ser permutacionalmente equivariante: el resultado de la decisión no cambia si se reordena el conjunto de opciones presentadas, algo que la model card reporta como 100 % de invariancia al orden en 33 pares de gemelos de prueba.

El entrenamiento siguió un currículo de tres etapas sin destilación (zero-distillation), con una composición equilibrada del 50 % en inglés y 50 % en portugués de Brasil en todas las fases. No se dispone de información sobre el número exacto de tokens de entrenamiento ni sobre el uso de RLHF o DPO; el pipeline declarado es de clasificación de texto y el modelo no es generativo. La model card menciona auditorías de corpus e aislamiento (recogidas en `DATASET_CARD.md`) y una evaluación sobre un holdout bloqueado de 1.200 ejemplos.

## Capacidades

- Clasificación de texto y toma de decisiones sobre conjuntos de opciones (no genera texto libre).
- Evaluación permutacionalmente equivariante: el orden de las alternativas no altera la decisión.
- Calibración explícita de la confianza (ECE reportado de 0,0192 en INT8 y 0,0248 en el holdout).
- Abstención activa: el modelo puede declinar emitir una decisión cuando la confianza es baja (92,11 % de abstención en casos diseñados para ello).
- Bilingüe inglés y portugués de Brasil con proporción equilibrada en entrenamiento.
- No soporta tool calling, function calling, agentes multi-paso ni modos de razonamiento extendido, al no ser un modelo generativo.
- No dispone de capacidades de visión, audio ni generación de código.

## Casos de uso

- Enrutamiento de consultas en atención al cliente: el modelo puede clasificar una petición entrante entre un conjunto cerrado de categorías (facturación, soporte técnico, reclamación) y abstenerse cuando la consulta es ambigua, derivando a un humano en lugar de forzar una categoría incorrecta.
- Moderación de contenido con umbral de confianza: dado un conjunto de etiquetas (permitido, revisar, bloquear), el modelo emite una decisión calibrada y se abstiene en casos límite, lo que reduce falsos positivos en producción.
- Selección de respuesta en pipelines de ranking: en un sistema de recuperación aumentada, el modelo puede elegir entre varias respuestas candidatas generadas por un LLM, aprovechando su invariancia al orden para no sesgar la selección por la posición de la opción.
- Triaje de tickets en portugués de Brasil: al estar entrenado con un 50 % de pt-BR, es adecuado para clasificar incidencias en centros de soporte brasileños sin necesidad de traducción previa.
- Control de calidad en anotación: el modelo puede actuar como segundo anotador que decide entre etiquetas predefinidas y marca para revisión humana los ejemplos en los que se abstiene, gracias a su calibración (ECE de 0,0192).
- Filtrado previo en pipelines de datos: dado un conjunto de criterios de admisión, el modelo decide si un documento cumple o no, con coste de inferencia bajo en ONNX INT8 (674,32 MB) y despliegue en CPU.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Macro-F1 (holdout bloqueado, 1.200 ejemplos) | 89,47 % / 93,75 % F1 | Evaluación sobre holdout |
| Macro-F1 en INT8 CPU | 90,08 % / 94,04 % F1 | Inferencia ONNX INT8 selectivo |
| ECE (calibración) | 0,0192 (INT8) / 0,0248 (holdout) | Error de calibración esperado |
| Tasa de abstención | 92,11 % | Casos diseñados para abstención |
| Invariancia al orden | 100 % (33/33 pares de gemelos) | Prueba de permutación |
| Decision Index (14 tareas) | 54,47 | +23,85 sobre PI 2.0 Low |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; los datos anteriores provienen de la model card del autor y de su `BENCHMARK.md`.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,6 GB para los pesos (392,2 M de parámetros × 4 bytes), más overhead de activaciones.
- VRAM estimada en ONNX INT8 selectivo: alrededor de 674,32 MB según la model card, lo que permite ejecución en CPU.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer con 4 GB o más de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente en FP32, y en INT8 puede ejecutarse en CPU sin GPU dedicada.
- Cabe en GPU consumer: sí, con margen amplio en cualquier tarjeta moderna.
- Opciones de despliegue: `transformers` (safetensors), ONNX Runtime (FP32 e INT8 selectivo). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de clasificación no generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kairos PI 2.0 Large | 392,2 M | No disponible | Clasificación / decisión con abstención | Apache 2.0 | Hugging Face (Walkowicz) |
| dmis-lab/UltraBERT-380M | 392,2 M | No disponible | Encoder base (BERT) | No disponible en la información | Hugging Face (dmis-lab) |
| Modelos de clasificación BERT-base | ~110 M | 512 tokens típicos | Clasificación de texto | Apache 2.0 / MIT según variante | Hugging Face |

La comparativa con alternativas de la misma categoría (clasificadores con abstención calibrada) no está disponible en la información proporcionada. El modelo base `UltraBERT-380M` es el referente directo, pero no se han encontrado datos comparativos de rendimiento entre ambos en la información disponible.

## Limitaciones y advertencias

- El modelo no es generativo: no produce texto, código ni respuestas abiertas; solo emite decisiones sobre conjuntos de opciones predefinidos.
- La longitud de contexto no está documentada, lo que impide planificar su uso con documentos largos sin validación previa.
- Solo cubre inglés y portugués de Brasil; no hay soporte declarado para castellano ni para otros idiomas.
- Los benchmarks reportados provienen del propio autor y de su holdout bloqueado; no hay validación independiente en la información disponible.
- La tasa de abstención del 92,11 % corresponde a casos diseñados específicamente para abstención; en producción, la tasa real dependerá de la distribución de entradas y debe calibrarse con datos propios.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene verificar la licencia del modelo base `dmis-lab/UltraBERT-380M`, que no se detalla en la información proporcionada.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en dominios fuera de la distribución de entrenamiento; la abstención mitiga parcialmente este riesgo.
- No se han encontrado enlaces externos, papers ni repositorios adicionales en la búsqueda web; los resultados de búsqueda devueltos corresponden a personas homónimas sin relación con el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Walkowicz/kairos-pi-2.0-large
- Benchmark del autor: https://huggingface.co/Walkowicz/kairos-pi-2.0-large/blob/main/BENCHMARK.md
- Dataset card del autor: https://huggingface.co/Walkowicz/kairos-pi-2.0-large/blob/main/DATASET_CARD.md
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-380M
