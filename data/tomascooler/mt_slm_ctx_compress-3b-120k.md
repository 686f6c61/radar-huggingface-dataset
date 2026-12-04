# tomascooler/mt_slm_ctx_compress-3b-120k

## Resumen

`mt_slm_ctx_compress-3b-120k` es un modelo de lenguaje especializado publicado por el usuario `tomascooler` en Hugging Face, derivado mediante fine-tuning del modelo base `ibm-granite/granite-4.0-h-micro` de IBM. Su propósito concreto es la compresión de contexto: toma sesiones de agentes de programación de hasta 120.000 tokens y las condensa en un resumen estructurado de nueve encabezados, siguiendo el formato definido por la arena `ctx_compress-3b-120k` de la plataforma Microtensor.

El modelo cuenta con 3.191.396.096 parámetros totales según los pesos en safetensors, y mantiene la arquitectura híbrida MoE del Granite 4.0 H Micro original. El entrenamiento se realizó mediante LoRA de rango 64 aplicada a todas las capas lineales, con supervisión únicamente sobre las completaciones (completions only) y posterior fusión en pesos bf16.

Es relevante en el nicho de gestión de memoria y contexto para agentes autónomos: en lugar de arrastrar ventanas de contexto gigantes en cada turno, el modelo permite compactar el estado de una sesión larga en un resumen manejable. No obstante, se trata de un modelo de nicho con muy poca tracción (5 descargas, 0 likes) y una licencia restrictiva ligada a los términos de Microtensor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (granitemoehybrid, heredado de granite-4.0-h-micro) |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 120.000 tokens de entrada (sesiones de 20k-120k según model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16/safetensors) |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (other), enlace a términos de Microtensor |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `ibm-granite/granite-4.0-h-micro` (revisión `d5f01a3ea75f088947be3aae039f4ad52837dfde`), un transformer híbrido con mezcla de expertos de IBM. Sobre esa base se aplicó un fine-tuning supervisado con LoRA de rango 64 sobre todas las capas lineales, entrenando exclusivamente sobre las completaciones y fusionando después los adaptadores en los pesos bf16 finales.

Los datos de entrenamiento provienen del split de entrenamiento del dataset `microtensor-io/ctx-compress-3b-120k`, compuesto por sesiones de entre 20.000 y 120.000 tokens, con objetivos deterministas construidos a partir de las propias etiquetas del split. La tarea aprendida es, por tanto, de compresión extractiva/abstractiva de sesiones de agente de código hacia un resumen de nueve encabezados. No se documentan detalles sobre número total de tokens de entrenamiento, composición lingüística del dataset ni uso de RLHF o DPO.

## Capacidades

- Compresión de contexto: convierte sesiones de agente de programación de hasta 120k tokens en un resumen estructurado de nueve encabezados.
- Generación de texto condicionada a instrucciones de formato estricto (resumen por secciones).
- Hereda las capacidades del modelo base Granite 4.0 H Micro, si bien el fine-tuning está orientado exclusivamente a la tarea de compresión.
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada.
- Razonamiento multi-paso y comportamiento agéntico: no documentado para este derivado.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Compactación de memoria en agentes de código: tras una sesión larga de un agente que ha explorado un repositorio, el modelo resume el estado (objetivos, cambios, decisiones, pendientes) en nueve secciones para reinyectarlo en el siguiente turno con un coste de contexto mucho menor.
- Gestión de ventanas largas en pipelines de CI/CD asistidos por IA: condensar logs y trazas de una sesión de depuración de hasta 120k tokens en un resumen accionable para revisores humanos.
- Traspaso entre agentes (handoff): generar un resumen estructurado que permita a un segundo agente continuar el trabajo sin releer toda la sesión original.
- Documentación automática de sesiones: producir un registro resumido y consistente de lo ocurrido en una sesión de programación para auditoría o post-mortem.
- Evaluación en la arena `ctx_compress-3b-120k`: el modelo está diseñado específicamente para participar en esa competición de Microtensor y ser puntuado según su ledger.
- Reducción de costes de inferencia en producción: sustituir el reenvío de contextos de 100k+ tokens por resúmenes compactos, reduciendo el consumo de tokens de entrada en cada llamada posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las puntuaciones se rellenarán desde el ledger tras la primera época, pero no incluye cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 6,4 GB solo para pesos, más overhead de activaciones y caché KV; con contextos de 120k tokens la caché KV puede dominar el consumo y exigir decenas de GB adicionales.
- Cuantización: no se publican versiones GGUF ni cuantizadas; sería necesario generarlas a partir de los safetensors (por ejemplo con llama.cpp) para reducir requisitos.
- GPU recomendadas: A100 80 GB o H100 para contextos cercanos a 120k; en consumer, RTX 4090 (24 GB) podría manejar pesos en bf16 pero con contextos largos muy limitados.
- Cabe en GPU consumer: los pesos sí (24 GB), pero la ventana completa de 120k requiere planificación cuidadosa de memoria o cuantización de la caché KV.
- Opciones de despliegue: `AutoModelForCausalLM` de Transformers (carga directa desde la raíz del repo); vLLM, TGI o llama.cpp no están documentados para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 3,19B | hasta 120k | Compresión de sesiones de agente | microtensor-submission | Hugging Face, 5 descargas |
| ibm-granite/granite-4.0-h-micro (base) | ~3B (MoE) | no disponible | Propósito general | Apache 2.0 | Hugging Face, ampliamente disponible |
| Alternativas específicas de compresión de contexto | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables dedicados a la misma tarea de compresión de contexto en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: entrenado exclusivamente para la tarea de compresión de sesiones hacia un formato de nueve encabezados; su rendimiento en tareas generales puede degradarse respecto al base.
- Licencia restrictiva: la licencia `microtensor-submission` remite a los términos de Microtensor (`microtensor.cloud/terms`); es necesario revisarlos antes de cualquier uso comercial.
- Idiomas no documentados: no se especifica qué lenguas cubre el fine-tuning, lo que añade incertidumbre en producción multilingüe.
- Riesgo de alucinación y pérdida de información: al comprimir sesiones de hasta 120k tokens, puede omitir detalles críticos o inventar contenido no presente en la sesión original.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.
- Escasa validación comunitaria: 5 descargas y 0 likes indican poca revisión externa.
- Contextos largos: la ventana de 120k implica requisitos de memoria considerables y posible degradación de la calidad en los extremos.
- Dependencia del formato de la arena: el resumen de nueve encabezados está atado al esquema de `ctx_compress-3b-120k`; fuera de ese formato su utilidad es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tomascooler/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Dataset de entrenamiento: https://huggingface.co/datasets/microtensor-io/ctx-compress-3b-120k
- Términos de licencia Microtensor: https://www.microtensor.cloud/terms
