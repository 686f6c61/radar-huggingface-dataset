# SZLHOLDINGS/terra-r1

## Resumen

Terra-r1 (nombre de visualización Llamk'aq terra-r1) es un adaptador LoRA de tipo PEFT publicado por SZL Holdings bajo la licencia Apache 2.0. Se construye sobre el modelo base unsloth/Qwen3.5-0.8B mediante el patrón de entrenamiento QLoRA que la organización denomina "house pattern", con rango r=8, alpha=16 y 120 pasos de entrenamiento. Su función declarada es actuar como vertical de "estate-terrain" dentro del ecosistema interno de SZL Holdings, orientado a decisiones gobernadas con estados de verdad explícitos.

El adaptador se entrenó sobre el dataset SZLHOLDINGS/szl-1-doctrine-sft (51 filas) y registra una pérdida de entrenamiento final de 0,7002. La model card documenta explícitamente que no se reclaman puntuaciones de rendimiento: el archivo smoke_eval.json indica "MEASURED outputs, no scores claimed", es decir, contiene salidas medidas pero sin métricas de calidad asociadas. Se trata, por tanto, de un artefacto de nicho con trazabilidad de recibos criptográficos más que de un modelo de propósito general.

La relevancia de esta ficha es limitada fuera del contexto de SZL Holdings: el modelo base Qwen3.5-0.8B es de tamaño reducido (0,8 mil millones de parámetros), el adaptador tiene pocas filas de entrenamiento y no se han publicado evaluaciones comparativas. Resulta útil como ejemplo de práctica de documentación con recibos auditables (manifiestos firmados, cadenas de recibos, verificación de afirmaciones), pero no como modelo listo para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3.5-0.8B; r=8, alpha=16 |
| Parametros totales | No disponible (adaptador LoRA; el base tiene 0,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen3.5-0.8B, no declarada en la card) |
| Tipos de cuantizacion | No disponible (entrenamiento QLoRA; no se listan formatos de inferencia) |
| Idiomas soportados | No disponible (campo "Idiomas" vacío en el Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); librería peft |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango (r=8, alpha=16) aplicado sobre unsloth/Qwen3.5-0.8B, un transformer decoder-only de 0,8 mil millones de parámetros. El entrenamiento siguió el patrón QLoRA de Unsloth, con 120 pasos sobre el dataset SZLHOLDINGS/szl-1-doctrine-sft (51 filas, revisión 091bf9a5). El recibo de entrenamiento (training_receipt.json, schema szl.training_receipt.v2) registra base_rev=2fc06364715b967f1860aea9cf38778875588b17 y una pérdida de entrenamiento de 0,7002.

La innovación destacable no es arquitectónica sino de gobernanza: la card incorpora un sistema de "recibos" con manifiestos firmados (holo-manifest-v1-1.json y su .sig), cadenas de recibos en SVG y una auditoría de afirmaciones que clasifica cada declaración como VERIFIED, FAILED o UNKNOWN según exista un recibo que la respalde. La doctrina declarada es "fail-closed": las decisiones gobernadas llevan estados de verdad explícitos y los efectos quedan en HOLD hasta que se completa la vinculación humana. No se documentan datos sobre volumen de tokens, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Ajuste específico para la vertical "estate-terrain" de SZL Holdings (ubicación física, cobertura regional y honestidad de coordenadas según la card).
- Aplicación de la doctrina "fail-closed" con estados de verdad explícitos en las decisiones.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas está vacío).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Clasificación y anotación de datos de terreno: el adaptador puede etiquetar registros de ubicación física y cobertura regional siguiendo la doctrina de "fuentes sobre suposiciones" que declara la card, útil para pipelines internos de SZL Holdings.
- Verificación de honestidad de coordenadas: dado su ajuste en "coordinate honesty", puede emplearse para revisar que las coordenadas incluyan fechas y fuentes nombradas antes de aceptarlas.
- Prototipado de asistentes conversacionales de bajo coste: al ser un adaptador sobre un base de 0,8B, permite desplegar un chatbot ligero en hardware modesto para pruebas internas.
- Ejemplo de gobernanza de modelos: sirve como referencia para equipos que quieran replicar el patrón de recibos auditables (manifiestos firmados, claim check) en sus propias publicaciones.
- Filtrado previo en flujos con intervención humana: su doctrina "fail-closed" con efectos en HOLD encaja en pasos donde una decisión automática debe esperar validación humana.
- Experimentación con LoRA de bajo rango: útil para investigadores que estudien el efecto de r=8 y 120 pasos sobre un base pequeño en dominios muy específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente "MEASURED outputs, no scores claimed" en smoke_eval.json, y solo registra la pérdida de entrenamiento (0,7002) sin métricas de calidad (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; el base Qwen3.5-0.8B en precisión completa requeriría aproximadamente 1,6 GB solo para pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: no declaradas por el autor; por tamaño del base, cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060, RTX 4090) sería suficiente en teoría.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del base (0,8B), aunque el adaptador no publica requisitos oficiales.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el base con transformers + peft; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| terra-r1 (este) | Adaptador LoRA sobre 0,8B | No disponible | Apache 2.0 | Hugging Face (197 descargas) |
| Qwen3.5-0.8B (base) | 0,8B | No disponible en esta ficha | No disponible | Hugging Face |
| Adaptadores LoRA genéricos sobre bases pequeños | Variable | Variable | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre terra-r1 y alternativas de la misma categoría, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Dataset de entrenamiento muy reducido (51 filas, 120 pasos): riesgo alto de sobreajuste y de generalización pobre fuera del dominio "estate-terrain".
- Ausencia total de benchmarks: no hay evidencia publicada de calidad, por lo que no debe asumirse rendimiento en tareas generales.
- Sesgos conocidos: no documentados por el autor; al heredar el base Qwen3.5-0.8B, podría arrastrar sesgos de este, no evaluados aquí.
- Riesgo de alucinación: no cuantificado; en un modelo de 0,8B es previsiblemente elevado en tareas de conocimiento factual.
- Limitaciones de contexto e idioma: el campo de idiomas está vacío y la longitud de contexto no se declara en la card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-0.8B antes de desplegar en producción.
- Caveat de producción: la card está orientada a documentación interna de SZL Holdings (recibos, doctrina, estados de verdad) y no a un uso general; el adaptador no declara soporte de tool calling ni de agentes.
- El nombre de visualización "Llamk'aq" está en estado "proposed" en el registro de nombres de Chakana (2026-11-26) y es solo de visualización; el ID del repositorio no cambia.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/terra-r1
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/SZLHOLDINGS/szl-1-doctrine-sft
- Organización en Hugging Face: https://huggingface.co/SZLHOLDINGS
- GitHub de la organización: https://github.com/szl-holdings
- Manifiesto de recibos: https://huggingface.co/SZLHOLDINGS/terra-r1/blob/2c03645a9a3b0a885728260d95bde8433424f610/holo/holo-manifest-v1-1.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/terra-r1/blob/2c03645a9a3b0a885728260d95bde8433424f610/training_receipt.json
- Evaluación de humo: https://huggingface.co/SZLHOLDINGS/terra-r1/blob/2c03645a9a3b0a885728260d95bde8433424f610/smoke_eval.json
