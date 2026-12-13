# SZLHOLDINGS/counsel-r1

## Resumen

Llamk'aq counsel-r1 es un adaptador LoRA de tipo PEFT publicado por SZL Holdings (bajo la etiqueta "a11oy estate", línea E de su familia Llamk'aq) y construido sobre el modelo base `unsloth/Qwen3.5-0.8B`. Se trata, por tanto, de un ajuste fino de bajo rango (r=8, alpha=16) sobre un modelo denso de aproximadamente 0,8 mil millones de parámetros, no de un modelo entrenado desde cero. Su propósito declarado es actuar como "vertical de asesoramiento" dentro de la doctrina fail-closed de la organización: las decisiones gobernadas llevan estados de verdad explícitos y los efectos quedan en HOLD hasta que se completa la vinculación humana.

El adaptador se entrenó con el patrón QLoRA de Unsloth durante 120 pasos sobre un conjunto de datos propio (`SZLHOLDINGS/szl-1-doctrine-sft`, 51 filas), con una pérdida de entrenamiento final de 1,6999 registrada en el recibo `training_receipt.json`. El repositorio incluye recibos de auditoría (manifiesto, cadena de recibos, smoke eval y training receipt) que verifican que el modelo fue entrenado y medido, aunque no se reclaman puntuaciones de benchmark.

Su relevancia es limitada y muy específica: no compite en capacidad general con modelos frontera, sino que ejemplifica un patrón de publicación reproducible y auditable (recibos firmados, estados de verdad explícitos, ausencia de métricas infladas) para ajustes verticales pequeños sobre modelos de 0,8B. Para un desarrollador, es útil como referencia de empaquetado PEFT y de gobernanza de artefactos, más que como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso `unsloth/Qwen3.5-0.8B` |
| Parametros totales | No disponible para el adaptador; modelo base de aproximadamente 0,8B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se entrenó con QLoRA; el formato de pesos es safetensors PEFT) |
| Idiomas soportados | No disponible (la model card no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, librería `peft`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 8 y alpha 16, entrenado con el patrón QLoRA de Unsloth durante 120 pasos sobre 51 filas del dataset `SZLHOLDINGS/szl-1-doctrine-sft` (revisión `091bf9a5…`). El modelo base registrado en el recibo es `Qwen/Qwen3.5-0.8B` en la revisión `2fc06364…`, aunque el YAML de la model card referencia `unsloth/Qwen3.5-0.8B`; esta discrepancia entre la ficha y el recibo conviene tenerla en cuenta. La pérdida de entrenamiento final registrada es 1,6999.

La innovación declarada no es arquitectónica sino de gobernanza: la doctrina "fail-closed" exige que las decisiones lleven estados de verdad explícitos y que los efectos permanezcan en HOLD hasta que se complete la vinculación humana. El repositorio incorpora un manifiesto holográfico (`holo/holo-manifest-v1-1.json`), su firma, una cadena de recibos en SVG, un `smoke_eval.json` (estado MEASURED, sin puntuaciones reclamadas) y un `training_receipt.json` que verifica los estados TRAINED y MEASURED. No se documentan datos de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional y de tipo asesoramiento, heredada del modelo base Qwen3.5-0.8B.
- Ajuste específico hacia la doctrina fail-closed de SZL Holdings: estados de verdad explícitos y retención de efectos hasta confirmación humana.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; la doctrina menciona flujos gobernados, pero no se documentan capacidades de agente.
- Capacidades multilingües: no disponibles; la model card no declara idiomas.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Prototipado de asistentes de asesoramiento con gobernanza explícita: el adaptador puede integrarse en un pipeline que exija estados de verdad y confirmación humana antes de ejecutar efectos, aprovechando la doctrina fail-closed del entrenamiento.
- Referencia de empaquetado PEFT reproducible: sirve como plantilla para publicar adaptadores LoRA con recibos de auditoría, manifiestos firmados y smoke evals verificables en el Hub.
- Evaluación de gobernanza de artefactos: útil para estudiar cómo se documentan estados TRAINED/MEASURED y cómo se evita el inflado de métricas en model cards.
- Ajuste vertical sobre modelos pequeños en entornos con recursos limitados: al ser un adaptador sobre 0,8B, puede cargarse junto al base en GPUs de consumo para experimentación rápida.
- Filtrado y clasificación de respuestas conforme a una política interna: el ajuste sobre 51 filas de doctrina permite probar si el modelo aprende a marcar decisiones como HOLD frente a acciones no vinculadas.
- Docencia e investigación sobre QLoRA y Unsloth: el recibo de entrenamiento (120 pasos, pérdida 1,6999, 51 filas) ofrece un caso concreto y trazable para explicar el ciclo completo de ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye un `smoke_eval.json` con estado MEASURED, pero explícitamente "sin puntuaciones reclamadas".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; al tratarse de un adaptador sobre un modelo base de aproximadamente 0,8B, la huella es reducida (el base en FP16 rondaría 1,6 GB, y en cuantización de 4 bits alrededor de 0,5 GB, estimaciones orientativas no verificadas en la ficha).
- GPU recomendadas: no disponibles; por tamaño del base, cabría en GPUs de consumo como RTX 3060/4060/4090, aunque no se documenta.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo base; sin confirmación oficial.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base y aplicar el adaptador; compatible con las librerías `peft` y `transformers`, y potencialmente con vLLM o TGI si aceptan adaptadores LoRA. No se documenta compatibilidad con llama.cpp, Ollama o GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Llamk'aq counsel-r1 (este) | Adaptador LoRA sobre ~0,8B | No disponible | Apache 2.0 | Hugging Face (212 descargas) | Ajuste vertical con recibos de auditoría |
| Modelo base Qwen3.5-0.8B | ~0,8B | No disponible | No disponible en esta ficha | Hugging Face | Modelo denso de propósito general |
| Otros adaptadores LoRA comunitarios sobre modelos de 0,8B | Variable | Variable | Variable | Hugging Face | Sin datos comparables de rendimiento |

No se dispone de datos de rendimiento comparables para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre 51 filas de una doctrina organizativa concreta, el adaptador puede reflejar sesgos específicos de ese corpus.
- Riesgo de alucinación: inherente al modelo base de 0,8B; no se han publicado evaluaciones que lo cuantifiquen.
- Limitaciones de contexto o idioma: la model card no declara longitud de contexto ni idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `Qwen3.5-0.8B` antes de desplegar en producción.
- Discrepancia de modelo base: el YAML referencia `unsloth/Qwen3.5-0.8B` mientras el recibo registra `Qwen/Qwen3.5-0.8B`; conviene confirmar cuál es el artefacto exacto antes de reproducir.
- Tamaño del dataset de entrenamiento muy reducido (51 filas, 120 pasos): riesgo elevado de sobreajuste y de generalización limitada fuera de la doctrina objetivo.
- Sin benchmarks públicos: no es posible validar su rendimiento frente a alternativas; el estado MEASURED solo certifica que se midió, no que el resultado sea bueno.
- Uso previsto restringido: está diseñado como vertical de asesoramiento con gobernanza humana; no debe emplearse como modelo de propósito general sin supervisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/counsel-r1
- Organización en Hugging Face: https://huggingface.co/SZLHOLDINGS
- GitHub de la organización: https://github.com/szl-holdings
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/counsel-r1/blob/28f0a22542d82d9c26ed9abc64f4809b598f826f/training_receipt.json
- Smoke eval: https://huggingface.co/SZLHOLDINGS/counsel-r1/blob/28f0a22542d82d9c26ed9abc64f4809b598f826f/smoke_eval.json
- Manifiesto holográfico: https://huggingface.co/SZLHOLDINGS/counsel-r1/blob/28f0a22542d82d9c26ed9abc64f4809b598f826f/holo/holo-manifest-v1-1.json
- Dataset de entrenamiento: https://huggingface.co/SZLHOLDINGS/szl-1-doctrine-sft
