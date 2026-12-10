# RJaat/nullsafe-qwen3.5-4b

## Resumen

NullSafe Qwen3.5-4B es un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-4B (4.539 millones de parámetros totales) desarrollado por el usuario RJaat. Su propósito es muy concreto: la revisión de contratos. El modelo extrae doce cláusulas contractuales y las devuelve en un objeto JSON de claves fijas, emitiendo `null` cuando una cláusula no está presente en el documento. La premisa de diseño es la abstención: el modelo fue entrenado para no responder cuando no hay evidencia, en lugar de rellenar campos por defecto.

El ajuste se realiza sobre la arquitectura Qwen3.5, que incluye una torre de visión, aunque en este uso es puramente texto (la torre visual queda sin utilizar). El entrenamiento parte de 510 contratos derivados de CUAD v1 y genera 1.003 filas de SFT con trampas de negación y de señuelo. El modelo se distribuye con licencia Apache 2.0 y está orientado exclusivamente al inglés.

Es relevante ahora porque aborda un problema recurrente en la extracción estructurada con LLM: la alucinación de campos ausentes. Frente al modelo base, el ajuste eleva la validez de esquema de 0,377 a 1,000 y reduce la tasa de alucinación de 0,170 a 0,105, manteniendo un 98,4% de evidencia literal soportada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5) con torre de visión no utilizada en este ajuste |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (límite de servicio usado en evaluación con vLLM) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-4B, un transformer de aproximadamente 4.500 millones de parámetros que incluye una torre de visión en su arquitectura base. En este ajuste la modalidad visual no se emplea: la entrada y la salida son exclusivamente texto. El ajuste fino se realiza con LoRA de rango 16, alpha 32 y aplicación all-linear, mediante SFT con la herramienta Adaption AutoScientist.

Los datos de entrenamiento derivan de CUAD v1 (510 contratos, licencia CC BY 4.0), de los que se generan 1.003 filas de SFT: 403 filas base, 401 trampas de señuelo (teaser traps) y 199 trampas de negación. La tarea es la extracción de doce cláusulas a un JSON de claves fijas con evidencia literal. La evaluación se ejecuta con el mismo harness para el modelo base y el ajustado, sobre 53 contratos retenidos más 100 variantes de trampa.

## Capacidades

- Extracción estructurada de doce cláusulas contractuales en un objeto JSON de esquema fijo.
- Abstención explícita: devuelve `null` cuando la cláusula no está en el documento, en lugar de inventar un valor.
- Evidencia literal por cláusula presente, con una tasa de soporte de evidencia del 98,4% en la evaluación publicada.
- Procesamiento de documentos largos: admite hasta 131.072 tokens de entrada, lo que permite analizar el contrato completo sin troceado.
- Salida con validez de esquema del 100% en el conjunto de evaluación.
- Manejo de trampas de negación y de señuelo, con una tasa de alucinación de 0,108 en el conjunto de trampas.
- No soporta tool calling, agentes ni capacidades multimodales en este ajuste.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Revisión inicial de contratos comerciales: dado un contrato completo, el modelo devuelve un JSON con las doce cláusulas clave (partes, ley aplicable, etc.) y marca con `null` las ausentes, lo que permite un triaje rápido antes de la revisión humana.
- Extracción de metadatos para un repositorio documental: el JSON de salida se puede indexar directamente en una base de datos o en un sistema de gestión contractual, ya que el esquema es fijo y validable.
- Detección de cláusulas faltantes: al devolver `null` de forma fiable (abstention_recall de 0,895), sirve para señalar contratos que carecen de cláusulas esperadas, como ley aplicable o no competencia.
- Automatización de la extracción de evidencia: cada cláusula presente incluye el texto literal del contrato, lo que facilita la auditoría y la verificación por parte de un revisor humano.
- Preprocesamiento para pipelines legales: la salida estructurada y de esquema válido se integra en flujos posteriores de comparación, alerta o generación de resúmenes.
- Evaluación de calidad contractual a escala: al procesar lotes de contratos con contexto largo (hasta 131.072 tokens), permite clasificar documentos por presencia o ausencia de cláusulas sin intervención manual.

## Benchmarks y rendimiento

Evaluación sobre 53 contratos retenidos y 100 variantes de trampa, comparando el modelo base con el ajustado:

| Metrica | Base | Ajustado | Delta |
|---|---|---|---|
| schema_valid | 0,377 | 1,000 | +0,623 |
| presence_f1 | 0,552 | 0,939 | +0,387 |
| value_match | 0,806 | 0,765 | −0,041 |
| abstention_recall | 0,830 | 0,895 | +0,065 |
| hallucination_rate | 0,170 | 0,105 | −0,065 |
| evidence_support | 0,757 | 0,984 | +0,227 |
| trap hallucination_rate | 0,194 | 0,108 | −0,086 |

La caída de `value_match` se explica porque el modelo base rellena menos campos y solo los más fáciles. Las cifras de trampas usan las 68 filas que ambos modelos completaron (el base se detuvo en 68 de 100). Sobre las 100 trampas completas, el modelo ajustado alcanza 0,980 de validez de esquema con 0,100 de alucinación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 4.539 millones de parámetros, en FP16 requiere aproximadamente 9 GB de pesos, y en cuantización de 8 bits o 4 bits baja a rangos de 5 GB y 3 GB respectivamente (estimación orientativa, no publicada por el autor).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría en GPU de consumo con suficiente VRAM, aunque el contexto de 131.072 tokens exige memoria adicional para la caché KV.
- Cabe en GPU de consumo: previsiblemente sí en modelos con 12-16 GB o más, siempre que se limite la longitud de contexto; no hay confirmación oficial.
- Opciones de despliegue: transformers (librería declarada) y vLLM (usado en la evaluación); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. La comparación más directa disponible es con su propio modelo base, Qwen/Qwen3.5-4B, cuyos resultados se recogen en la tabla de benchmarks.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| NullSafe Qwen3.5-4B | 4.539 M | 131.072 | Apache 2.0 | Extracción de cláusulas con abstención |
| Qwen/Qwen3.5-4B (base) | 4.539 M | no disponible | no disponible | Modelo generalista |
| Alternativas de extracción legal | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado sobre contratos comerciales de estilo estadounidense; otras jurisdicciones no han sido probadas.
- La negación es sensible a la formulación: el conjunto de trampas usa una plantilla única del tipo "this Agreement contains no X"; una cláusula excluida con otras palabras puede extraerse igualmente, y la misma formulación ha producido respuestas distintas entre ejecuciones.
- Requiere el contexto del documento completo; el troceado de la entrada altera el significado de `null`.
- Las anotaciones de CUAD no sustituyen la revisión de un abogado.
- Los documentos largos son costosos de servir.
- Se documentan fallos a nivel de campo (fechas de expiración, fechas de acuerdo, no competencia) en el análisis de errores del repositorio.
- No apto para asesoramiento legal ni para decisiones de cumplimiento específicas de una jurisdicción.
- Solo inglés; sin soporte multilingüe.
- Aunque la licencia es Apache 2.0, el uso en producción legal requiere revisión humana por las limitaciones anteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RJaat/nullsafe-qwen3.5-4b
- Modelo en Kaggle: https://www.kaggle.com/models/meraaz/nullsafe-qwen3-5-4b
- Repositorio de reproducción: https://github.com/Rjaat/adaption-nullsafe
- Análisis de errores: https://github.com/Rjaat/adaption-nullsafe/blob/main/docs/ERROR-ANALYSIS.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/RJaat/nullsafe-contracts
