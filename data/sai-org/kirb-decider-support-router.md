# sai-org/kirb-decider-support-router

## Resumen

Kirb Decider Support Router es un modelo de clasificación de texto de tres clases (billing, technical y sales) desarrollado por sai-org. Se trata de un encoder derivado de jhu-clsp/mmBERT-base, inicializado desde los pesos del encoder de Kirb Decider O1 y equipado con una nueva cabeza de clasificación entrenada específicamente para enrutar mensajes de soporte.

El entrenamiento se basa en destilación con etiquetas suaves (soft-label cross-entropy) a partir de las probabilidades de un modelo profesor, nvidia/nemotron-3.5-decision-8b, sobre un conjunto de datos sintético de 9.986 estados de soporte sin PII real. El modelo resuelve un problema acotado pero crítico: asignar rápidamente cada mensaje entrante de un cliente al departamento adecuado dentro de un pipeline de atención.

Es relevante porque ejemplifica el patrón de destilación de un modelo de decisión de gran tamaño hacia un encoder compacto de 307 millones de parámetros, apto para latencias bajas y despliegue en producción. Los pesos están disponibles en formato safetensors bajo licencia Apache 2.0, aunque los idiomas soportados no están declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT / mmBERT-base) con cabeza de clasificación de 3 clases |
| Parametros totales | 307.532.547 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos safetensors; compatible con cuantización estándar de encoders) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tamaño del repo: 1.3 GB) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder transformer de tipo ModernBERT. Los pesos del encoder se inicializan desde el checkpoint v1 de Kirb Decider O1 y se añade una cabeza de clasificación nueva con tres salidas: billing, technical y sales. La tarea es una clasificación de secuencia estándar sobre mensajes de soporte.

El entrenamiento emplea destilación con etiquetas suaves: la pérdida es una cross-entropy sobre las distribuciones de probabilidad del profesor nvidia/nemotron-3.5-decision-8b (seleccionado como respaldo porque perplexity-ai/pplx-decider-v1.3 estaba degradado en el momento del entrenamiento). El conjunto de datos, sai-org/kirb-decider-support-routing-nemotron-distill, contiene 9.986 estados de soporte sintéticos sin PII real, divididos en 8.987 muestras de entrenamiento, 499 de validación y 998 de test con semilla 42. No se documenta el número de tokens de entrenamiento ni si se aplicó RLHF o DPO.

## Capacidades

- Clasificación de mensajes de soporte en tres categorías: billing, technical y sales.
- Generación de probabilidades por clase (útil para umbrales de confianza y enrutamiento con derivación).
- Salida compatible con la tarea `text-classification` de la librería Transformers.
- Procesamiento basado en encoder, adecuado para inferencia de baja latencia en lotes.
- No soporta tool calling, agentes ni razonamiento multi-paso: es exclusivamente un clasificador.
- No se declaran capacidades multilingües ni soporte de visión o audio.

## Casos de uso

- Enrutamiento de tickets en un centro de ayuda: cada mensaje entrante se clasifica en billing, technical o sales antes de asignarse a un agente, reduciendo el triaje manual.
- Clasificación previa en un pipeline de atención al cliente: el router filtra el mensaje y lo dirige al flujo conversacional o al modelo generativo correspondiente.
- Derivación con umbral de confianza: si la probabilidad máxima es baja, el ticket se marca para revisión humana en lugar de asignarse automáticamente.
- Monitorización de colas de soporte: agregación de las predicciones en tiempo real para detectar picos en categorías concretas como billing.
- Automatización de correos de entrada: clasificación en lote de bandejas de soporte para priorizar y etiquetar antes de la revisión del equipo.
- Integración en CI/CD de evaluación de modelos: el router sirve como componente de referencia para comparar futuras versiones destiladas con la misma tarea.
- Enrutamiento en sistemas de ticketing con API HTTP: el modelo se expone como microservicio de clasificación y se invoca desde el sistema de tickets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión, F1 ni comparaciones cuantitativas con el profesor u otras alternativas.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 0,6 GB de pesos (307 millones de parámetros), más overhead de activaciones; en int8, alrededor de 0,3 GB.
- GPU recomendadas: T4, L4, A10 y A100 para despliegue en servidor; el tamaño permite ejecución en GPU consumer como RTX 4090 o RTX 3090.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM libre en fp16.
- Opciones de despliegue: Transformers, Text Embeddings Inference, vLLM (soporte de encoders) y ONNX Runtime; también es posible cuantización dinámica en int8.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Los modelos de referencia mencionados en la model card son el profesor nvidia/nemotron-3.5-decision-8b (8.000 millones de parámetros) y perplexity-ai/pplx-decider-v1.3, pero no se incluyen métricas que permitan una comparación cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|
| sai-org/kirb-decider-support-router | 307 M | No disponible | No disponible | Apache 2.0 |
| nvidia/nemotron-3.5-decision-8b (profesor) | 8 B | No disponible | No disponible | No disponible |
| perplexity-ai/pplx-decider-v1.3 | No disponible | No disponible | No disponible (degradado) | No disponible |

## Limitaciones y advertencias

- El modelo solo enruta mensajes de soporte; no es el Kirb Decider O1 completo de decisiones tipadas y no se reclama que supere a pplx-decider-v1.3.
- Los datos de entrenamiento son completamente sintéticos (9.986 muestras), por lo que la generalización a mensajes reales de clientes no está verificada.
- No se declaran los idiomas soportados; se recomienda validar el comportamiento fuera del dominio de entrenamiento.
- Riesgo de alucinación de etiquetas en mensajes ambiguos o fuera de las tres categorías definidas; conviene aplicar umbrales de confianza.
- Los sesgos del profesor pueden transferirse al estudiante a través de las etiquetas suaves.
- Licencia Apache 2.0: permite uso comercial, pero se deben conservar los avisos de atribución correspondientes.
- El repositorio no tiene descargas ni likes registrados y el modelo se publicó en la misma fecha de creación y actualización, por lo que su adopción en producción aún no está contrastada.

## Enlaces

- Hugging Face: https://huggingface.co/sai-org/kirb-decider-support-router
- Conjunto de datos de destilación: https://huggingface.co/datasets/sai-org/kirb-decider-support-routing-nemotron-distill
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Modelo profesor: https://huggingface.co/nvidia/nemotron-3.5-decision-8b
