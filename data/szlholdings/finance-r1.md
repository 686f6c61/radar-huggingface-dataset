# SZLHOLDINGS/finance-r1

## Resumen

finance-r1 (nombre de visualización "Llamk'aq finance-r1") es un adaptador LoRA de tipo PEFT desarrollado por SZL Holdings dentro de su línea "a11oy estate", orientado a un uso vertical financiero. No es un modelo completo, sino un ajuste fino de bajo rango sobre la base unsloth/Qwen3.5-0.8B, un modelo de aproximadamente 0,8 mil millones de parámetros. El adaptador se entrenó con el patrón QLoRA de Unsloth durante 120 pasos sobre un conjunto de datos propio denominado SZLHOLDINGS/szl-1-doctrine-sft, con 51 filas y una pérdida de entrenamiento final de 0,6578.

La propuesta del autor gira en torno a una "doctrina fail-closed": las decisiones gobernadas deben llevar estados de verdad explícitos y los efectos quedan en espera (HOLD) hasta que se completa la vinculación humana. Es un enfoque poco habitual en adaptadores de dominio financiero, donde lo relevante no es tanto el rendimiento bruto como la trazabilidad de las respuestas y la abstención ante incertidumbre.

La relevancia de esta ficha es limitada y conviene ser explícito: el repositorio tiene un tamaño de 0,0 GB, no se publican resultados de benchmarks, el conjunto de entrenamiento es minúsculo (51 filas) y la model card está dominada por artefactos de presentación (banners SVG, "holo-stats", recibos de auditoría) más que por documentación técnica sustantiva. Debe evaluarse como un experimento de dominio acotado, no como un modelo financiero listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer denso Qwen3.5-0.8B; r=8, alpha=16 |
| Parámetros totales | No disponible (adaptador LoRA; la base tiene ~0,8B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de la base, no declarada en la card) |
| Tipos de cuantización | No disponible (entrenado con QLoRA según el patrón de Unsloth; no se listan cuantizaciones publicadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 y alpha 16 aplicado sobre unsloth/Qwen3.5-0.8B, que a su vez deriva de Qwen/Qwen3.5-0.8B en la revisión 2fc06364715b967f1860aea9cf38778875588b17. El entrenamiento siguió el patrón QLoRA de Unsloth, con 120 pasos sobre el dataset SZLHOLDINGS/szl-1-doctrine-sft (revisión 091bf9a5df693649d129974e20af2014e78a4e1e), compuesto por 51 filas. La pérdida de entrenamiento registrada es 0,6578418458501498 en la ejecución finance-r1-20261125T033040Z. No se documenta composición del dataset, número de tokens, ni si hubo RLHF o DPO.

La innovación declarada no es arquitectónica sino de gobernanza: la doctrina fail-closed exige que las decisiones vayan acompañadas de estados de verdad explícitos y que los efectos permanezcan en HOLD hasta la confirmación humana. El repositorio incluye recibos verificables (training_receipt.json, smoke_eval.json, holo-manifest-v1-1.json con firma .sig) que el propio autor usa para auditar sus afirmaciones TRAINED y MEASURED, ambas marcadas como VERIFIED. Es un ejercicio de trazabilidad interesante, pero no sustituye a una evaluación de calidad del modelo.

## Capacidades

- Generación de texto conversacional en el pipeline text-generation, heredada de la base Qwen3.5-0.8B.
- Ajuste orientado a dominio financiero según la declaración del autor (vertical de finanzas del estate SZL).
- Aplicación de la doctrina fail-closed: respuestas con estados de verdad explícitos y bloqueo de efectos hasta confirmación humana, según la model card.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá de la mencionada doctrina de gobernanza.
- Capacidades multilingües: no disponibles.
- No se declaran modos especiales (thinking, visión, audio).

## Casos de uso

- Clasificación y etiquetado de documentos financieros internos: el adaptador puede usarse para asignar categorías o estados de verdad a extractos y registros contables, aprovechando la doctrina fail-closed para marcar explícitamente los casos ambiguos en lugar de forzar una respuesta.
- Asistente de consulta sobre políticas financieras: dado su ajuste sobre un dataset de doctrina, encaja en escenarios de preguntas y respuestas acotadas donde la abstención es preferible a la invención.
- Generación de borradores de informes con marcas de incertidumbre: útil en flujos donde cada cifra debe ir acompañada de su supuesto o quedar marcada como ausente, tal como declara el autor.
- Prototipado rápido en local: al ser un adaptador sobre una base de 0,8B, permite experimentar en hardware de consumo antes de invertir en modelos mayores.
- Filtro previo en pipelines de revisión humana: puede actuar como primera pasada que etiqueta casos y los deja en HOLD para validación por un analista.
- Investigación sobre gobernanza de modelos: sirve como ejemplo reproducible de adaptador con recibos de entrenamiento y auditoría de afirmaciones, útil para estudiar prácticas de trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye un smoke_eval.json cuyo estado declarado es "MEASURED outputs, no scores claimed", es decir, salidas medidas sin puntuaciones reclamadas. El único dato numérico de rendimiento es la pérdida de entrenamiento (0,6578), que no es una métrica de evaluación.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; al tratarse de un adaptador sobre una base de ~0,8B, la inferencia en fp16 requeriría del orden de 2 GB para los pesos de la base, más el adaptador (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no declaradas; por tamaño, cualquier GPU consumer reciente sería suficiente en teoría.
- Cabe en GPU consumer: probablemente sí, dado el tamaño de la base, aunque no hay confirmación en la model card.
- Opciones de despliegue: la librería declarada es peft; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SZLHOLDINGS/finance-r1 | Adaptador LoRA sobre base ~0,8B | No disponible | Apache 2.0 | 51 filas de entrenamiento, sin benchmarks publicados |
| unsloth/Qwen3.5-0.8B (base) | ~0,8B | No disponible | No disponible | Modelo base sin ajuste de dominio |
| Alternativas de dominio financiero de tamaño similar | No disponible | No disponible | No disponible | No se dispone de datos verificables en la información proporcionada |

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Conjunto de entrenamiento de solo 51 filas y 120 pasos: riesgo alto de sobreajuste y de generalización muy limitada fuera del dominio exacto del dataset.
- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de calidad, razonamiento ni precisión en tareas financieras.
- Riesgo de alucinación inherente a la base de 0,8B, agravado por la falta de evaluación; la doctrina fail-closed es una declaración de diseño, no una garantía verificada de comportamiento.
- Idiomas soportados no declarados: no puede asumirse un rendimiento multilingüe.
- Longitud de contexto no documentada en la card; debe consultarse la de la base, que tampoco se especifica aquí.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; la responsabilidad de validación recae en el integrador.
- La model card contiene principalmente artefactos de presentación (banners, recibos, estadísticas "holo") y escasa documentación técnica sustantiva; conviene tratar las afirmaciones de gobernanza con escepticismo hasta verificarlas de forma independiente.
- No se documentan cuantizaciones publicadas, lo que complica el despliegue en entornos con restricciones de memoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/finance-r1
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Organización en Hugging Face: https://huggingface.co/SZLHOLDINGS
- GitHub de la organización: https://github.com/szl-holdings
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/finance-r1/blob/9e54f8c4c92d45e532095715d599a597b4d72bca/training_receipt.json
- Evaluación smoke: https://huggingface.co/SZLHOLDINGS/finance-r1/blob/9e54f8c4c92d45e532095715d599a597b4d72bca/smoke_eval.json
- Manifiesto holo: https://huggingface.co/SZLHOLDINGS/finance-r1/blob/9e54f8c4c92d45e532095715d599a597b4d72bca/holo/holo-manifest-v1-1.json
