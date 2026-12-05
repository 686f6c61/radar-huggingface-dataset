# SZLHOLDINGS/counsel-r1

## Resumen

Llamk'aq counsel-r1 es un adaptador LoRA de tipo PEFT publicado por SZL Holdings (línea a11oy estate) sobre el modelo base unsloth/Qwen3.5-0.8B. Se presenta como una "vertical advisory" orientada a decisiones gobernadas con estados de verdad explícitos y un comportamiento fail-closed: los efectos quedan en HOLD hasta que se completa la vinculación humana. No es un modelo de propósito general, sino un ajuste fino de nicho sobre un modelo de 0,8 mil millones de parámetros.

El adaptador se entrenó con QLoRA (patrón house de unsloth), con rango r=8 y alpha=16, durante 120 pasos sobre un dataset propio de SZL Holdings (szl-1-doctrine-sft, 51 filas), con una pérdida de entrenamiento final de 1,6999. El repositorio incluye recibos de entrenamiento y de evaluación de humo (smoke eval) que verifican que el modelo fue entrenado y medido, aunque no se reclaman puntuaciones de benchmark.

La relevancia de esta ficha es acotada: se trata de un adaptador experimental de muy pequeño tamaño, con documentación atípica centrada en auditoría y trazabilidad, y sin métricas de rendimiento publicadas. Resulta útil como ejemplo de empaquetado de recibos verificables, pero no como modelo de producción generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (base Qwen3.5-0.8B) |
| Parametros totales | no disponible (adaptador LoRA r=8, alpha=16; base de 0,8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenamiento QLoRA; no se detallan cuantizaciones de inferencia) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 y alpha 16 montado sobre unsloth/Qwen3.5-0.8B, un transformer decoder-only de 0,8 mil millones de parámetros. El entrenamiento siguió el patrón QLoRA de unsloth, con 120 pasos sobre el dataset SZLHOLDINGS/szl-1-doctrine-sft (51 filas, revisión 091bf9a5). La pérdida de entrenamiento registrada es 1,6999. El recibo de entrenamiento (training_receipt.json, esquema szl.training_receipt.v2) declara estado MEASURED y registra base_model=Qwen/Qwen3.5-0.8B con revisión 2fc06364.

La innovación declarada no es arquitectónica sino de gobernanza: doctrina fail-closed, estados de verdad explícitos en las decisiones y efectos en HOLD hasta la vinculación humana. El repositorio incluye un manifiesto holográfico firmado (holo-manifest-v1-1.json y su .sig), una cadena de recibos en SVG y un smoke_eval.json que registra salidas medidas sin reclamar puntuaciones. No se documentan detalles sobre composición del dataset, número de tokens de entrenamiento, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional (pipeline text-generation).
- Comportamiento de asesoría con doctrina fail-closed: las decisiones gobernadas llevan estados de verdad explícitos.
- Retención de efectos en HOLD hasta completar la vinculación humana.
- Capacidad multilingüe: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Al ser un adaptador LoRA sobre Qwen3.5-0.8B, hereda las capacidades del modelo base, pero no se documentan explícitamente en la model card.

## Casos de uso

- Asesoría con trazabilidad de decisiones: el adaptador puede emplearse para generar recomendaciones que incluyan un estado de verdad explícito, adecuado para flujos donde cada decisión debe quedar registrada y auditable.
- Prototipado de gobernanza fail-closed: útil para experimentar con lógicas donde los efectos quedan en HOLD hasta la confirmación humana, por ejemplo en validación de acciones sensibles.
- Investigación sobre empaquetado de recibos verificables: el repositorio sirve como referencia de cómo adjuntar manifiestos firmados y recibos de entrenamiento a un adaptador PEFT.
- Pruebas de integración de adaptadores LoRA de bajo rango: con r=8 y base de 0,8B, es ligero para experimentar con carga de adaptadores en pipelines PEFT.
- Evaluación de doctrina de verdad explícita: permite estudiar cómo un ajuste fino mínimo (51 filas, 120 pasos) modifica el comportamiento declarativo del modelo base en dominios acotados.
- Docencia y demostración de auditoría de modelos: los archivos de recibo y la sección de claim check facilitan explicar verificación de claims en un contexto real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo incluye un smoke_eval.json que registra salidas medidas sin reclamar puntuaciones, y una pérdida de entrenamiento de 1,6999. No se proporcionan valores de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador sobre una base de 0,8B, la huella es reducida, pero no se documentan cifras.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No disponible de forma documentada; por el tamaño de la base (0,8B) es plausible en GPUs de consumo, pero no se confirma en la información.
- Opciones de despliegue: no disponible (la librería declarada es peft; no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones comparables en la información proporcionada. Se indica "no disponible" para una comparativa cuantitativa con alternativas de la misma categoría.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llamk'aq counsel-r1 | adaptador LoRA sobre base 0,8B | no disponible | apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dataset de entrenamiento muy pequeño (51 filas) y solo 120 pasos: el ajuste es mínimo y su efecto es acotado.
- No se publican benchmarks ni métricas de calidad; el smoke_eval no reclama puntuaciones.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe.
- Longitud de contexto no documentada.
- Riesgo de alucinación inherente al modelo base de 0,8B, sin evaluación específica en esta vertical.
- Sesgos conocidos: no documentados.
- Licencia apache-2.0 declarada, pero conviene verificar las condiciones del modelo base (Qwen3.5-0.8B) para uso comercial en producción.
- La nomenclatura y el aparato de recibos (manifiesto firmado, claim check) son atípicos; parte de las etiquetas del repositorio aparecen como UNKNOWN, lo que limita la confianza en claims no verificados.
- No apto como modelo generalista de producción sin evaluación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/counsel-r1
- Organización en Hugging Face: https://huggingface.co/SZLHOLDINGS
- GitHub de la organización: https://github.com/szl-holdings
- Manifiesto holográfico: https://huggingface.co/SZLHOLDINGS/counsel-r1/blob/28f0a22542d82d9c26ed9abc64f4809b598f826f/holo/holo-manifest-v1-1.json
- Firma del manifiesto: https://huggingface.co/SZLHOLDINGS/counsel-r1/blob/28f0a22542d82d9c26ed9abc64f4809b598f826f/holo/holo-manifest-v1-1.json.sig
- Cadena de recibos 3D: https://huggingface.co/SZLHOLDINGS/counsel-r1/blob/28f0a22542d82d9c26ed9abc64f4809b598f826f/holo/receipt-chain-3d-v1-1.svg
- Smoke eval: https://huggingface.co/SZLHOLDINGS/counsel-r1/blob/28f0a22542d82d9c26ed9abc64f4809b598f826f/smoke_eval.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/counsel-r1/blob/28f0a22542d82d9c26ed9abc64f4809b598f826f/training_receipt.json
