# SZLHOLDINGS/finance-r1

## Resumen

Llamk'aq finance-r1 es un adaptador LoRA de tipo PEFT publicado por SZL Holdings sobre el modelo base unsloth/Qwen3.5-0.8B, orientado a un vertical de finanzas dentro de su "estate" a11oy. No es un modelo entrenado desde cero: se trata de un ajuste fino ligero (r=8, alpha=16, 120 pasos con el patrón QLoRA de Unsloth) cuyo propósito declarado es actuar como capa especializada de dominio financiero sobre un modelo pequeño de 0,8B parámetros.

El adaptador sigue una doctrina de diseño "fail-closed": las decisiones gobernadas llevan estados de verdad explícitos y los efectos quedan en espera (HOLD) hasta que se completa la validación humana. La model card incluye recibos de entrenamiento y evaluación de humo verificables (training_receipt.json con dataset de 51 filas, 120 pasos y train_loss=0.6578), lo que aporta trazabilidad pero también evidencia el alcance muy limitado del ajuste.

Su relevancia es acotada: se trata de un experimento de especialización vertical sobre un modelo de menos de mil millones de parámetros, con licencia Apache 2.0 y distribuido como adaptador PEFT. No hay información pública sobre idiomas soportados, benchmarks ni evaluación de calidad más allá de los recibos internos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (base: unsloth/Qwen3.5-0.8B) |
| Parametros totales | No disponible (adaptador LoRA r=8, alpha=16; los parámetros del adaptador no se detallan) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre unsloth/Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen 3.5 en su variante de 0,8B parámetros. El ajuste se realizó mediante LoRA con rango 8 y alpha 16 durante 120 pasos, siguiendo el patrón QLoRA de Unsloth. El dataset de entrenamiento es SZLHOLDINGS/szl-1-doctrine-sft (revisión 091bf9a5df693649d129974e20af2014e78a4e1e) con 51 filas, y la pérdida de entrenamiento registrada es 0.6578. La revisión del modelo base usada en el entrenamiento es 2fc06364715b967f1860aea9cf38778875588b17.

No se documentan innovaciones técnicas específicas más allá del uso de LoRA/QLoRA estándar. La model card enfatiza la trazabilidad mediante recibos (holo-manifest, training_receipt.json, smoke_eval.json) y una política "fail-closed" para decisiones gobernadas, pero no describe cambios arquitectónicos, técnicas de decodificación especulativa ni datos de preentrenamiento propios.

## Capacidades

- Generación de texto en el dominio financiero declarado por el autor (vertical de finanzas).
- Ajuste ligero sobre un modelo base de 0,8B, orientado a conversaciones y respuestas de dominio.
- Doctrina "fail-closed": las decisiones gobernadas llevan estados de verdad explícitos y los efectos quedan en HOLD hasta completar la validación humana.
- Soporte de tool calling, agentes, razonamiento multi-paso, visión, audio o modo de pensamiento: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Clasificación y etiquetado de consultas financieras: el adaptador puede usarse para categorizar tickets, correos o consultas de clientes en un vertical financiero concreto, aprovechando el ajuste de dominio sobre un modelo base ligero.
- Asistencia en flujos de decisión con validación humana: su doctrina fail-closed (efectos en HOLD hasta bind humano) encaja en pipelines donde una propuesta del modelo debe ser revisada antes de ejecutarse, como aprobaciones de crédito o conciliaciones.
- Generación de borradores de respuestas en atención al cliente financiera: sobre un modelo base de 0,8B puede desplegarse en entornos con recursos muy limitados para borradores que luego revisa un operador.
- Prototipado rápido de verticales de dominio: al ser un adaptador LoRA pequeño, permite iterar sobre el modelo base Qwen3.5-0.8B sin reentrenar desde cero, útil para experimentos internos de especialización financiera.
- Evaluación de pipelines de trazabilidad y auditoría: los recibos incluidos (training_receipt.json, smoke_eval.json) permiten usar el adaptador como caso de estudio de entrenamiento reproducible y verificable.
- Despliegue en entornos con restricciones de memoria: al combinarse con el modelo base de 0,8B, puede ejecutarse en GPU de consumo o incluso CPU con cuantización del base, para tareas de baja latencia y bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye un smoke_eval.json con salidas medidas pero sin puntuaciones declaradas ("state=MEASURED outputs, no scores claimed"). No hay datos de MMLU, HumanEval, GSM8K ni comparativas públicas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador sobre un modelo base de 0,8B, la VRAM depende del modelo base y de su cuantización (orientativamente, un modelo de 0,8B en FP16 ocupa alrededor de 1,6 GB de pesos, más overhead de contexto y activaciones).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño del base, cabría en GPU de consumo (por ejemplo, RTX 3060, RTX 4060 o superiores) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU de consumo: sí, previsiblemente, al ser un base de 0,8B; no se especifican modelos concretos ni requisitos mínimos.
- Opciones de despliegue: PEFT (carga del adaptador sobre el base con la librería peft); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZLHOLDINGS/finance-r1 (adaptador sobre Qwen3.5-0.8B) | No disponible (base 0,8B) | No disponible | Sin benchmarks públicos | Apache 2.0 | Hugging Face (PEFT) |
| unsloth/Qwen3.5-0.8B (modelo base) | 0,8B | No disponible | No disponible | No disponible en la información | Hugging Face |
| Alternativas de mismo tamaño (por ejemplo, modelos de 0,5B-1B de la familia Qwen o similares) | 0,5B-1B | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa fiable con alternativas concretas.

## Limitaciones y advertencias

- Entrenamiento muy limitado: 51 filas de dataset y 120 pasos de LoRA; el ajuste de dominio es superficial y no garantiza calidad en tareas financieras reales.
- Sin benchmarks públicos: no hay evidencia medida de rendimiento más allá de los recibos internos de humo.
- Riesgo de alucinación: al ser un modelo base de 0,8B con ajuste ligero, la probabilidad de respuestas incorrectas o inventadas en dominio financiero es alta; la doctrina fail-closed del autor sugiere que no debe usarse sin validación humana.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingüe.
- Longitud de contexto no documentada: limita su uso en conversaciones o documentos largos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el dataset tienen sus propias condiciones que deben verificarse por separado.
- Dependencia del modelo base: el adaptador no es autónomo; requiere cargar unsloth/Qwen3.5-0.8B en la revisión compatible.
- Model card con elementos de marketing y recibos internos: parte de las afirmaciones (estado MEASURED, doctrina fail-closed) provienen de auditorías del propio autor, no de evaluación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/finance-r1
- Repositorio fuente: https://github.com/szl-holdings/finance
- Organización en Hugging Face: https://huggingface.co/SZLHOLDINGS
- Organización en GitHub: https://github.com/szl-holdings
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Dataset de entrenamiento: SZLHOLDINGS/szl-1-doctrine-sft (referenciado en training_receipt.json)
- Recibos en el repo: holo/holo-manifest-v1-1.json, training_receipt.json, smoke_eval.json (enlazados desde la model card en la revisión 9e54f8c4c92d)
