# nowis97/sindecon-anamnesis-ehr-es-onnx

## Resumen

`nowis97/sindecon-anamnesis-ehr-es-onnx` es un clasificador de texto clínico en español especializado en segmentos de anamnesis, desarrollado por el usuario nowis97 como parte del proyecto SINDECON. Se obtiene mediante fine-tuning de `PlanTL-GOB-ES/bsc-bio-ehr-es`, un modelo RoBERTa preentrenado sobre historiales clínicos electrónicos en español, y se distribuye cuantizado a ONNX INT8 (QUInt8) para permitir inferencia completamente local en el navegador mediante `@huggingface/transformers` y `onnxruntime-web`.

El modelo resuelve la tarea de clasificación de segmentos de anamnesis en español clínico chileno, orientado al ordenamiento de notas clínicas. Su relevancia actual radica en dos factores: por un lado, la apuesta por ejecución en cliente sin depender de servidores ni de APIs externas, lo que facilita el despliegue en entornos con requisitos de privacidad; por otro, la inclusión de calibración explícita (temperatura, umbral mínimo y margen mínimo) que permite filtrar predicciones de baja confianza antes de mostrarlas al usuario.

El repositorio ocupa aproximadamente 0,1 GB, lo que refleja el tamaño reducido de los pesos cuantizados. El modelo está entrenado exclusivamente con datos sintéticos, sin fichas reales ni información personal identificable, y se presenta como herramienta de apoyo al ordenamiento de notas clínicas, no como sistema de diagnóstico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (encoder transformer), derivada de `PlanTL-GOB-ES/bsc-bio-ehr-es` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX INT8 (QUInt8) |
| Idiomas soportados | es (español, con foco en español clínico chileno) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (INT8); el modelo base se distribuye en safetensors/PyTorch |

## Arquitectura y entrenamiento

El modelo parte de `PlanTL-GOB-ES/bsc-bio-ehr-es`, un encoder tipo RoBERTa entrenado por el Barcelona Supercomputing Center (BSC) y PlanTL sobre corpus de historiales clínicos electrónicos en español. Sobre esa base se realiza un fine-tuning para clasificación de segmentos de anamnesis, con una cabeza de clasificación de texto adaptada a las etiquetas del proyecto SINDECON.

El entrenamiento se llevó a cabo exclusivamente con datos sintéticos en español clínico chileno, sin fichas reales ni PII. Tras el ajuste, los pesos se convierten a ONNX y se cuantizan a INT8 (esquema QUInt8), lo que reduce el tamaño del repositorio a unos 0,1 GB y permite ejecutar la inferencia en el navegador con `onnxruntime-web`. El paquete incluye un fichero `sindecon_meta.json` con parámetros de calibración: temperatura `T = 0.97195`, umbral mínimo `min_score = 0.45` y margen mínimo `min_margin = 0.12`, pensados para descartar predicciones ambiguas.

## Capacidades

- Clasificación de segmentos de texto clínico (anamnesis) en español, con etiquetas específicas del dominio SINDECON.
- Inferencia 100 % local en navegador mediante `@huggingface/transformers` y `onnxruntime-web`, sin llamadas a servidores externos.
- Ejecución con pesos cuantizados INT8 (QUInt8), adecuada para entornos con recursos limitados.
- Calibración de confianza incorporada (temperatura, umbral y margen) para filtrar predicciones de baja seguridad.
- Procesamiento de texto en español clínico chileno.
- No soporta tool calling, agentes, visión, audio ni modos de razonamiento extendido; es un clasificador, no un modelo generativo.

## Casos de uso

- Ordenamiento de notas clínicas en un editor web: el modelo clasifica cada segmento de la anamnesis y sugiere su ubicación dentro de la estructura de la nota, ejecutándose en el propio navegador del profesional sin enviar datos a un servidor.
- Aplicaciones clínicas con requisitos estrictos de privacidad: al correr íntegramente en cliente con ONNX Runtime Web, no requiere transmitir texto clínico a infraestructura externa, lo que simplifica el cumplimiento de normativas de protección de datos.
- Triage previo de fragmentos de anamnesis: con el umbral `min_score = 0.45` y el margen `min_margin = 0.12`, el sistema puede marcar automáticamente los segmentos ambiguos para revisión humana en lugar de forzar una etiqueta.
- Prototipado rápido de asistentes de documentación clínica: el tamaño reducido (0,1 GB) y el formato ONNX permiten integrar el modelo en demos y POCs sin infraestructura de GPU.
- Filtrado de ruido en pipelines de historia clínica electrónica: clasificar segmentos irrelevantes o mal formados antes de pasarlos a etapas posteriores de procesamiento.
- Evaluación comparativa frente a reglas heurísticas: el modelo supera ampliamente a la línea base de reglas (`rules_baseline`) en los splits publicados, por lo que sirve como referencia en estudios de sustitución de sistemas basados en reglas.
- Despliegue en entornos de escritorio o dispositivos con recursos limitados: la cuantización INT8 y la ausencia de dependencia de GPU facilitan la ejecución en portátiles y equipos de consulta.

## Benchmarks y rendimiento

| Split | Motor | Macro-F1 | Accuracy | ECE (post-T) |
|---|---|---:|---:|---:|
| `test.jsonl` | Modelo ONNX/PyTorch | 0.9088 | 0.9117 | 0.0433 |
| `test.jsonl` | `rules_baseline` | 0.5317 | 0.5144 | - |
| `adversarial.jsonl` | Modelo ONNX/PyTorch | 0.8929 | 0.8944 | 0.0539 |
| `adversarial.jsonl` | `rules_baseline` | 0.0245 | 0.0611 | - |

Los datos provienen de la model card del autor. No se han publicado resultados comparativos con otros modelos de clasificación clínica en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con pesos ONNX INT8 y un repositorio de 0,1 GB, el modelo cabe holgadamente en CPU y en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. En caso de usar GPU, cualquier tarjeta consumer reciente (por ejemplo, RTX 3060 o superior) es más que suficiente.
- Cabe en GPU consumer: sí, en cualquier GPU consumer e incluso en CPU de portátil.
- Opciones de despliegue: `onnxruntime-web` y `@huggingface/transformers` en navegador; ONNX Runtime en servidor o escritorio; el modelo base `PlanTL-GOB-ES/bsc-bio-ehr-es` puede desplegarse con PyTorch, Transformers, vLLM o TGI si se necesita la versión sin cuantizar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nowis97/sindecon-anamnesis-ehr-es-onnx` | no disponible | no disponible | Clasificación de anamnesis clínica en español | Apache 2.0 | Hugging Face, ONNX INT8 |
| `PlanTL-GOB-ES/bsc-bio-ehr-es` | no disponible | no disponible | Encoder clínico en español (base) | Apache 2.0 | Hugging Face |
| `PlanTL-GOB-ES/bsc-bio-ehr-es` fine-tuned genérico | no disponible | no disponible | Clasificación clínica en español | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a alternativas en la información proporcionada. La comparación se limita a la relación de derivación respecto al modelo base.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos: el rendimiento en texto clínico real puede diferir del reportado en `test.jsonl` y `adversarial.jsonl`.
- No es un sistema de diagnóstico: el autor lo describe como herramienta de apoyo al ordenamiento de notas clínicas y advierte de que no reemplaza el criterio médico.
- Específico de español clínico chileno: el vocabulario y las convenciones pueden no transferirse bien a otras variantes del español clínico.
- Riesgo de alucinación de etiquetas: como clasificador, puede asignar una categoría incorrecta con alta confianza; la calibración (temperatura, umbral y margen) mitiga pero no elimina este riesgo.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial, pero conviene revisar las condiciones del modelo base y del corpus de entrenamiento original.
- Longitud de contexto no documentada: no se especifica el máximo de tokens por segmento, lo que obliga a validar empíricamente el truncado en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni de validación independiente.
- Formato ONNX INT8 (QUInt8): puede requerir verificación de compatibilidad con la versión concreta de `onnxruntime-web` y del navegador objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/nowis97/sindecon-anamnesis-ehr-es-onnx
- Modelo base: https://huggingface.co/PlanTL-GOB-ES/bsc-bio-ehr-es
- `@huggingface/transformers`: https://www.npmjs.com/package/@huggingface/transformers
- `onnxruntime-web`: https://www.npmjs.com/package/onnxruntime-web
