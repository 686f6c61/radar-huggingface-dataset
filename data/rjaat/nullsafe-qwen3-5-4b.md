# RJaat/nullsafe-qwen3.5-4b

## Resumen

NullSafe Qwen3.5-4B es un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario RJaat y publicado bajo licencia Apache 2.0. El modelo está especializado en el análisis de contratos: recibe un documento contractual y devuelve un objeto JSON de claves fijas con evidencia literal (verbatim) para cada una de las 12 cláusulas objetivo, emitiendo `null` cuando la cláusula no está presente. Su rasgo diferencial es que está entrenado explícitamente para abstenerse en lugar de adivinar, lo que reduce las alucinaciones en un dominio donde inventar una cláusula inexistente tiene consecuencias legales y económicas.

El modelo cuenta con 4.539.265.536 parámetros totales (aproximadamente 4,5 mil millones) y se distribuye en formato safetensors con un repositorio de 9,1 GB. La model card declara un límite de entrada de 131.072 tokens, correspondiente al límite de servicio con vLLM empleado en la evaluación, y un pipeline declarado de image-text-to-text, aunque la tarea descrita es exclusivamente de extracción estructurada sobre texto contractual.

Es relevante ahora porque aborda un problema práctico muy concreto del sector legal: la revisión asistida de contratos con salida estructurada y verificable. Frente a un uso genérico de LLM, el modelo impone un contrato de salida rígido (JSON con claves fijas), proporciona evidencia textual citable y mejora métricas clave como la validez de esquema (de 0,377 a 1,000) y la tasa de alucinación (de 0,170 a 0,105) respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B) con adaptador LoRA (r=16, alpha=32, all-linear) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | 131.072 tokens (límite de entrada usado en evaluación con vLLM) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de aproximadamente 4,5 mil millones de parámetros, sobre el que se aplica un ajuste fino con LoRA de rango 16, alpha 32 y cobertura all-linear. El entrenamiento es de tipo SFT (supervised fine-tuning) mediante Adaption AutoScientist. La tarea aprendida es la extracción de 12 cláusulas contractuales con salida JSON de claves fijas y evidencia verbatim, con abstención explícita (`null`) cuando la cláusula está ausente.

Los datos de entrenamiento derivan de CUAD v1 (CC BY 4.0), con 510 contratos, y se materializan en 1.003 filas de SFT: 403 filas base, 401 «teaser traps» y 199 «negation traps». Estas trampas están diseñadas para que el modelo aprenda a distinguir entre una cláusula realmente presente y una mera mención o negación que podría confundirse con presencia. La evaluación se realiza con el mismo arnés (`scripts/baseline.py`) para base y ajustado, sobre 55 contratos reservados más 104 variantes de trampa. No se documentan en la información disponible detalles sobre RLHF o DPO, ni el número total de tokens de entrenamiento.

## Capacidades

- Extracción estructurada de 12 cláusulas contractuales con salida JSON de claves fijas.
- Abstención calibrada: devuelve `null` cuando la cláusula no está presente en el documento, en lugar de inventarla.
- Evidencia verbatim: cada cláusula presente se acompaña de texto literal extraído del contrato.
- Procesamiento de documentos largos, con entrada de hasta 131.072 tokens.
- Manejo de trampas de tipo teaser y negación, entrenado específicamente para no confundir menciones con presencia.
- Capacidad multilingüe: limitada al inglés según la model card.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión, audio o modo de razonamiento explícito: no disponibles en la información proporcionada.

## Casos de uso

- Revisión asistida de contratos comerciales: el modelo recibe el contrato completo (hasta 131.072 tokens) y devuelve un JSON con las 12 cláusulas objetivo y su evidencia literal, lo que permite a un revisor humano validar rápidamente presencia y redacción sin leer el documento entero.
- Detección de cláusulas ausentes en procesos de due diligence: al devolver `null` de forma calibrada, sirve para señalar qué cláusulas estándar faltan en un contrato, un paso habitual en la revisión de carteras de contratos.
- Extracción estructurada para pipelines de datos legales: la salida JSON de esquema fijo (validada al 100 % en evaluación) se puede ingestar directamente en bases de datos o sistemas de gestión contractual sin postprocesado de formato.
- Control de calidad de contratos generados o negociados: comparar la presencia de cláusulas obligatorias frente a una plantilla interna y marcar desviaciones con evidencia textual citable.
- Asistencia a equipos jurídicos internos: primera pasada automatizada sobre contratos de proveedores o clientes, con revisión humana posterior obligatoria, para priorizar qué documentos requieren atención.
- Investigación sobre abstención y alucinación en dominios de alto riesgo: el modelo y su conjunto de datos de trampas (teaser y negación) sirven como referencia reproducible para estudiar calibración y abstención en extracción de información.
- Enriquecimiento de repositorios documentales: procesar lotes de contratos para poblar metadatos estructurados (partes, ley aplicable, cláusulas clave) con trazabilidad a la evidencia original.

## Benchmarks y rendimiento

Evaluación sobre 55 contratos reservados más 104 variantes de trampa, con el mismo arnés para base y ajustado:

| Metrica | Base | Tuned | Delta |
|---|---|---|---|
| schema_valid | 0,377 | 1,000 | +0,623 |
| presence_f1 | 0,552 | 0,939 | +0,387 |
| value_match | 0,806 | 0,765 | −0,041 |
| abstention_recall | 0,830 | 0,895 | +0,065 |
| hallucination_rate | 0,170 | 0,105 | −0,065 |
| evidence_support | 0,757 | 0,984 | +0,227 |
| trap hallucination_rate | 0,194 | 0,108 | −0,086 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4,54 mil millones de parámetros, en fp16 serían necesarios aproximadamente 9 GB solo para pesos, más overhead de contexto.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, el modelo es compatible con GPU de clase A100, H100 o RTX 4090, aunque no se confirma en la documentación.
- Cabe en GPU de consumo: probablemente sí en tarjetas con 16-24 GB de VRAM en precisiones reducidas, aunque no se documenta.
- Opciones de despliegue: vLLM es el motor usado en la evaluación (límite de 131.072 tokens de entrada); otros motores no se documentan.
- Latencia y throughput estimados: no disponibles; la model card advierte que los documentos largos son costosos de servir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NullSafe Qwen3.5-4B | 4,54 B | 131.072 tokens | Extracción de cláusulas con abstención | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4,5 B | no disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| Alternativas especializadas en análisis de contratos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con otros modelos especializados en extracción contractual no está disponible en la información proporcionada. El modelo base Qwen3.5-4B es la referencia natural: el ajuste mejora validez de esquema, F1 de presencia, abstención y soporte de evidencia, a costa de una ligera caída en coincidencia de valor (−0,041).

## Limitaciones y advertencias

- Entrenado y validado sobre contratos comerciales de estilo estadounidense; otras jurisdicciones no han sido probadas.
- Requiere el documento completo como contexto: si se trocea la entrada, el significado de `null` cambia (una cláusula puede estar fuera del fragmento y no por ello ausente del contrato).
- No es asesoramiento legal ni sustituye la revisión de un abogado; las anotaciones de CUAD no equivalen a revisión profesional.
- Riesgo de alucinación residual: la tasa de alucinación es del 10,5 % en evaluación y del 10,8 % en variantes de trampa, por lo que la revisión humana sigue siendo necesaria.
- El rendimiento en documentos fuera de la distribución de entrenamiento no está garantizado.
- Idioma limitado al inglés; no se declara soporte de castellano.
- El servicio de documentos largos es costoso computacionalmente.
- La model card contiene marcadores de plantilla sin completar (por ejemplo, URL de Kaggle y referencias a ficheros de documentación), lo que limita la reproducibilidad documentada.
- El pipeline declarado es image-text-to-text, lo que puede generar confusión sobre el uso previsto, que es exclusivamente textual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RJaat/nullsafe-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/RJaat/nullsafe-contracts
- CUAD v1 (origen de datos, CC BY 4.0): no disponible como enlace en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
