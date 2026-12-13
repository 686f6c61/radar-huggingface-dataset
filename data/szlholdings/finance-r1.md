# SZLHOLDINGS/finance-r1

## Resumen

Llamk'aq finance-r1 (identificador de repositorio `SZLHOLDINGS/finance-r1`) es un adaptador LoRA publicado por SZL Holdings dentro de su línea "a11oy estate" y orientado al vertical financiero. No es un modelo completo, sino un adaptador PEFT que se monta sobre el modelo base `unsloth/Qwen3.5-0.8B`, un transformer denso de aproximadamente 0,8 mil millones de parámetros. El adaptador se entrenó con el patrón QLoRA de Unsloth (r=8, alpha=16) durante 120 pasos sobre un conjunto de datos propio de 51 filas (`SZLHOLDINGS/szl-1-doctrine-sft`), con una pérdida de entrenamiento final de 0,6578 según el recibo de entrenamiento incluido en el repositorio.

El modelo se presenta como un vertical de finanzas con una "doctrina fail-closed": las decisiones gobernadas deben llevar estados de verdad explícitos y los efectos quedan en espera (HOLD) hasta que se completa la validación humana. Es relevante como ejemplo de adaptador de dominio muy pequeño sobre un modelo base diminuto, útil para experimentación y para evaluar patrones de gobernanza de salidas, pero no como modelo de producción financiera de propósito general. La model card incluye un sistema elaborado de recibos y auditoría (manifiestos firmados, `training_receipt.json`, `smoke_eval.json`) que documenta el entrenamiento, aunque no aporta métricas de calidad.

El tamaño real del repositorio es de 0,0 GB, lo que confirma que solo contiene los pesos del adaptador y los artefactos de auditoría, no los pesos del modelo base. La licencia declarada es Apache 2.0 y el pipeline es text-generation con librería PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3.5-0.8B |
| Parametros totales | no disponible (adaptador LoRA; base ~0,8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado con QLoRA; cuantizaciones del adaptador no especificadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |
| Rango LoRA / alpha | r=8 / alpha=16 |
| Pasos de entrenamiento | 120 |
| Filas del dataset | 51 |
| Perdida de entrenamiento | 0,6578 |
| Modelo base | unsloth/Qwen3.5-0.8B (revision 2fc06364715b967f1860aea9cf38778875588b17) |
| Dataset | SZLHOLDINGS/szl-1-doctrine-sft (revision 091bf9a5df693649d129974e20af2014e78a4e1e) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA de bajo rango (r=8, alpha=16) aplicado sobre el transformer denso Qwen3.5-0.8B, siguiendo el patrón QLoRA de Unsloth. El entrenamiento consistió en 120 pasos sobre un conjunto de 51 filas del dataset `SZLHOLDINGS/szl-1-doctrine-sft`, con una pérdida final registrada de 0,6578 en el recibo `training_receipt.json`. No se documenta el número total de tokens vistos, la composición del dataset ni si hubo fases de RLHF o DPO; tampoco se detallan innovaciones arquitectónicas propias, ya que el adaptador hereda la arquitectura del modelo base.

La model card enfatiza la "doctrina fail-closed" y el uso de estados de verdad explícitos en las decisiones gobernadas, con efectos en HOLD hasta la validación humana. El repositorio incluye un manifiesto firmado (`holo-manifest-v1-1.json` y su `.sig`), una cadena de recibos y un `smoke_eval.json` que declara "MEASURED outputs, no scores claimed", es decir, salidas medidas pero sin puntuaciones de calidad. La auditoría interna verifica las afirmaciones TRAINED y MEASURED, pero no aporta evidencia de rendimiento en tareas financieras.

## Capacidades

- Generación de texto conversacional sobre el modelo base Qwen3.5-0.8B.
- Ajuste orientado al dominio financiero mediante el dataset de doctrina propio.
- Aplicación de estados de verdad explícitos y comportamiento fail-closed en decisiones gobernadas (según la model card).
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Experimentación con adaptadores de dominio: el adaptador permite probar cómo un LoRA de 51 filas y 120 pasos modifica el comportamiento de un modelo base de 0,8B en tareas financieras acotadas, sin necesidad de reentrenar el modelo completo.
- Evaluación de patrones fail-closed: sirve para estudiar la implementación de estados de verdad explícitos y la pausa de efectos (HOLD) hasta validación humana en flujos de decisión financiera simulados.
- Prototipado de asistentes financieros internos: con un modelo base pequeño, puede desplegarse en entornos de bajo recursos para generar borradores de respuestas sobre terminología y doctrina financiera del dataset de entrenamiento.
- Docencia y demostración de gobernanza de modelos: el repositorio incluye manifiestos firmados y recibos de auditoría, útiles para ilustrar cadenas de custodia y verificación de afirmaciones en publicaciones de modelos.
- Investigación sobre sobreajuste en adaptadores pequeños: con solo 51 filas y 120 pasos, es un caso práctico para medir memorización frente a generalización en dominios verticales.
- Integración en pipelines de evaluación de PEFT: el adaptador puede cargarse con la librería PEFT junto al modelo base para comparar salidas antes y después del ajuste en pruebas controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye un `smoke_eval.json` que declara salidas medidas sin puntuaciones ("MEASURED outputs, no scores claimed"), por lo que no hay métricas como MMLU, HumanEval o GSM8K que permitan comparar el adaptador con alternativas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3.5-0.8B requiere aproximadamente 1,6 GB en FP16 y alrededor de 0,5-0,8 GB en cuantización de 4 bits; el adaptador LoRA añade una sobrecarga mínima (decenas de MB).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente para el modelo base; para entrenamiento o evaluación a mayor escala se recomienda A100 o H100.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 4 GB o más de VRAM.
- Opciones de despliegue: PEFT + Transformers para cargar el adaptador; llama.cpp u Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF; vLLM y TGI para servir el modelo fusionado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SZLHOLDINGS/finance-r1 | Adaptador LoRA sobre base ~0,8B | no disponible | Apache 2.0 | safetensors (PEFT) | Vertical financiero, dataset de 51 filas, sin benchmarks |
| unsloth/Qwen3.5-0.8B | ~0,8B | no disponible | no disponible | safetensors | Modelo base sin ajuste de dominio |
| Adaptadores financieros de propósito general | variable | variable | variable | PEFT / GGUF | No disponible comparación directa con datos verificables |

No se dispone de datos de rendimiento comparables para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Entrenamiento extremadamente pequeño: 51 filas y 120 pasos, lo que limita la generalización y aumenta el riesgo de sobreajuste al dataset de doctrina.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en tareas financieras ni en tareas generales.
- Riesgo de alucinación: heredado del modelo base de 0,8B, agravado por la falta de evaluación específica del adaptador.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento multilingüe adecuado.
- Longitud de contexto no documentada: se desconoce la ventana efectiva tras el ajuste.
- La "doctrina fail-closed" se describe en la model card pero no se aportan pruebas de su funcionamiento en producción.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación de sesgos y de calidad desaconseja su uso directo en decisiones financieras reales sin validación humana y auditoría adicional.
- El repositorio no incluye los pesos del modelo base; es necesario descargarlos por separado desde `unsloth/Qwen3.5-0.8B`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/finance-r1
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/SZLHOLDINGS/szl-1-doctrine-sft
- Organización en Hugging Face: https://huggingface.co/SZLHOLDINGS
- GitHub de la organización: https://github.com/szl-holdings
- Manifiesto de auditoría: https://huggingface.co/SZLHOLDINGS/finance-r1/blob/9e54f8c4c92d45e532095715d599a597b4d72bca/holo/holo-manifest-v1-1.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/finance-r1/blob/9e54f8c4c92d45e532095715d599a597b4d72bca/training_receipt.json
- Evaluación smoke: https://huggingface.co/SZLHOLDINGS/finance-r1/blob/9e54f8c4c92d45e532095715d599a597b4d72bca/smoke_eval.json
