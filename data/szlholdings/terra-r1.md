# SZLHOLDINGS/terra-r1

## Resumen

Terra-r1 (denominado "Llamk'aq terra-r1" en la model card) es un adaptador LoRA publicado por SZL Holdings sobre el modelo base `unsloth/Qwen3.5-0.8B`. Se presenta como la "vertical de terreno" (estate-terrain vertical) de la familia a11oy de SZL Holdings, orientada a tareas de localización física, cobertura regional y honestidad de coordenadas dentro del ecosistema de su organización. No es un modelo completo, sino un adaptador PEFT que debe cargarse junto al modelo base para funcionar.

El adaptador se entrenó con el patrón QLoRA de Unsloth durante 120 pasos sobre un conjunto de datos propio de SZL Holdings (`SZLHOLDINGS/szl-1-doctrine-sft`, 51 filas), con una pérdida de entrenamiento final de 0,7002 según el recibo de entrenamiento incluido en el repositorio. Su relevancia es limitada fuera de su nicho: se trata de un ajuste muy pequeño (r=8, alpha=16) sobre un modelo de 0,8B de parámetros, pensado para inyectar una "doctrina" operativa concreta (fail-closed, estados de verdad explícitos, retención de efectos hasta confirmación humana) más que para mejorar capacidades generales.

La model card está dominada por artefactos de auditoría y trazabilidad (recibos, manifiestos firmados, gráficos holográficos) más que por documentación técnica convencional. No se publican resultados de benchmarks ni detalles sobre el conjunto de datos de entrenamiento más allá del número de filas y pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (modelo base `unsloth/Qwen3.5-0.8B`) |
| Parametros totales | No disponible (adaptador LoRA con r=8, alpha=16; el modelo base es de 0,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada en la ficha) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 y alpha 16 entrenado con el patrón QLoRA de Unsloth sobre `unsloth/Qwen3.5-0.8B` (revisión base `2fc06364715b967f1860aea9cf38778875588b17`). El entrenamiento se realizó durante 120 pasos sobre el dataset `SZLHOLDINGS/szl-1-doctrine-sft` (revisión `091bf9a5df693649d129974e20af2014e78a4e1e`), que contiene 51 filas, alcanzando una pérdida de entrenamiento de 0,7002 según el recibo `training_receipt.json` incluido en el repositorio.

La "doctrina" que el adaptador pretende inyectar se describe en la model card como fail-closed: las decisiones gobernadas llevan estados de verdad explícitos y los efectos quedan en espera (HOLD) hasta que se completa la confirmación humana. No se documenta el proceso de recogida de datos, la composición del dataset ni si hubo etapas de RLHF o DPO. El repositorio incluye un `smoke_eval.json` con salidas medidas pero sin puntuaciones declaradas, y varios artefactos de auditoría (manifiestos firmados, cadenas de recibos) que verifican que el entrenamiento y la medición se produjeron, sin aportar métricas de calidad.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Ajuste específico para la "vertical de terreno" de SZL Holdings: localización física, cobertura regional y honestidad de coordenadas según la descripción de la model card.
- Aplicación de la doctrina fail-closed: estados de verdad explícitos y retención de efectos hasta confirmación humana.
- Capacidades heredadas del modelo base Qwen3.5-0.8B (no detalladas en la ficha del adaptador).
- Soporte de tool calling, agentes, razonamiento multi-paso o capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento o visión: no disponible.

## Casos de uso

- Clasificación de consultas sobre cobertura regional: el adaptador puede etiquetar solicitudes según si la región está cubierta por fuentes nombradas, aplicando la regla de "cobertura nunca reclamada sin fuentes nombradas" descrita en la model card.
- Validación de coordenadas y límites administrativos: en pipelines de datos geoespaciales, el modelo puede señalar cuándo una coordenada carece de fuente o fecha, forzando un estado de verdad explícito antes de aceptar el registro.
- Flujos con confirmación humana obligatoria: adecuado para integrarse en sistemas donde las decisiones no deben ejecutarse hasta que un operador confirme, gracias a la doctrina fail-closed inyectada.
- Asistente interno de documentación de terreno: para responder preguntas sobre la doctrina operativa de SZL Holdings en el ámbito de su vertical, con respuestas que citan estados de verdad en lugar de asumir.
- Enrutado de casos dudosos: el adaptador puede marcar entradas como "no verificables" y derivarlas a revisión humana, útil en triaje de solicitudes con datos incompletos.
- Prototipado rápido en entornos con recursos muy limitados: al ser un adaptador de 0,8B, puede ejecutarse en CPU o en GPU de gama baja para pruebas de concepto de la doctrina antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye un `smoke_eval.json` con salidas medidas pero sin puntuaciones declaradas, y la model card indica explícitamente "no scores claimed".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador sobre un modelo base de 0,8B, la huella es la del modelo base más el adaptador (del orden de unos pocos GB en fp16/bf16, menor aún cuantizado).
- GPU recomendadas: no especificadas en la ficha. Por el tamaño del modelo base, cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente; también cabe en CPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 4 GB de VRAM, aunque el dato no está confirmado en la información proporcionada.
- Opciones de despliegue: al ser un adaptador PEFT, debe cargarse con la librería `peft` junto al modelo base; no se documentan opciones de despliegue como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (adaptadores LoRA sobre modelos de 0,8B orientados a una vertical organizativa concreta).

## Limitaciones y advertencias

- El adaptador se entrenó con solo 51 filas y 120 pasos, lo que limita severamente su generalización fuera del dominio de la doctrina de SZL Holdings.
- No se publican benchmarks ni métricas de calidad; el `smoke_eval.json` no declara puntuaciones.
- La model card está dominada por artefactos de auditoría y trazabilidad, con poca documentación técnica convencional sobre datos, evaluación o comportamiento esperado.
- Riesgo de alucinación: no evaluado en la información disponible; al estar ajustado sobre un modelo base pequeño, el riesgo es relevante en tareas fuera de su nicho.
- Idiomas soportados no disponibles; no se garantiza un comportamiento multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el adaptador depende del modelo base `unsloth/Qwen3.5-0.8B`, cuyas condiciones deben verificarse por separado.
- La "doctrina fail-closed" descrita es una convención operativa del autor, no una garantía técnica verificable del comportamiento del modelo en producción.
- El nombre "Llamk'aq" es un nombre de visualización en quechua propuesto en el registro de nombres de Chakana; el identificador del repositorio no cambia.
- No se documentan opciones de cuantización ni formatos de despliegue alternativos al adaptador PEFT.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/terra-r1
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Organización SZL Holdings en Hugging Face: https://huggingface.co/SZLHOLDINGS
- Organización SZL Holdings en GitHub: https://github.com/szl-holdings
- Dataset de entrenamiento: https://huggingface.co/datasets/SZLHOLDINGS/szl-1-doctrine-sft
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/terra-r1/blob/2c03645a9a3b0a885728260d95bde8433424f610/training_receipt.json
- Evaluación smoke: https://huggingface.co/SZLHOLDINGS/terra-r1/blob/2c03645a9a3b0a885728260d95bde8433424f610/smoke_eval.json
- Manifiesto holográfico: https://huggingface.co/SZLHOLDINGS/terra-r1/blob/2c03645a9a3b0a885728260d95bde8433424f610/holo/holo-manifest-v1-1.json
