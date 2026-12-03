# SOTAagi2030/support-intent-router

## Resumen

Support Intent Router es un modelo de clasificación de texto basado en `roberta-base` (arquitectura transformer encoder) afinado para asignar una etiqueta de enrutamiento a cada mensaje entrante en un help desk de atención al cliente. Lo desarrolla el usuario SOTAagi2030 y forma parte de un barrido de hiperparámetros interno (2026-Q1 routing sweep) del que se promocionó el checkpoint `roberta-lr5e5-s42` por superar todas las puertas de calidad de la política de release.

El modelo resuelve un problema acotado pero crítico en soporte: el triaje de primer nivel. Cada mensaje recibe exactamente una de cuatro etiquetas (`account_access`, `billing_inquiry`, `technical_issue`, `other`) antes de que un agente humano lo tome, lo que permite encaminar tickets al equipo adecuado sin intervención manual. No es un modelo generativo: es un clasificador de secuencias de una sola pasada.

Es relevante por su perfil de despliegue: al derivar de `roberta-base` (~125M parámetros) y publicarse en safetensors con licencia Apache 2.0, se puede servir en CPU con una latencia P95 de 104 ms (batch size 1) según la model card, lo que lo hace viable en infraestructura modesta. Su alcance es limitado: solo inglés, una única línea de producto y cuatro clases fijas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa base), cabeza de clasificación de secuencias |
| Parametros totales | ~125 millones (heredados de `roberta-base`; no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la model card no la especifica; `roberta-base` admite hasta 512 tokens de posición) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; admite cuantización posterior vía herramientas estándar, no documentada por el autor) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `FacebookAI/roberta-base`, un transformer encoder de tipo BERT con tokenización BPE y preentrenamiento enmascarado sobre corpus en inglés. La cabeza añadida es una capa de clasificación sobre el token `[CLS]` que proyecta a cuatro logits, uno por etiqueta de enrutamiento (`account_access`, `billing_inquiry`, `technical_issue`, `other`). El checkpoint promocionado corresponde a la ejecución `roberta-lr5e5-s42`, con una tasa de aprendizaje de 5e-5 y semilla 42, según la nomenclatura del identificador.

La model card indica que se seleccionó entre 6 ejecuciones de un barrido interno (`2026-Q1-RTR`), filtrando primero por las puertas de la política de release y ordenando después las elegibles; el detalle por ejecución está en `release_manifest.json`. No se documentan el volumen de tokens de entrenamiento, la composición exacta del dataset (más allá de "tickets de una única línea de producto en inglés"), ni si hubo técnicas de regularización o aumento de datos. Tampoco se menciona RLHF/DPO, lo cual es esperable en un clasificador supervisado.

## Capacidades

- Clasificación de intención en cuatro clases cerradas: `account_access`, `billing_inquiry`, `technical_issue` y `other`.
- Salida de una única etiqueta por mensaje (clasificación multiclase, no multietiqueta).
- Procesamiento de mensajes de soporte en inglés, incluidos tickets cortos (con la salvedad de la sección de limitaciones).
- Inferencia en CPU con latencia P95 de 104 ms por mensaje (batch size 1), según la model card.
- Integración con la librería `transformers` mediante `pipeline("text-classification")`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking: es un encoder discriminativo, no un modelo generativo.

## Casos de uso

- Triaje de primer nivel en help desk: cada ticket entrante se clasifica en una de las cuatro categorías antes de asignarse a un agente; el enrutamiento automático reduce el tiempo de primera respuesta y evita reasignaciones manuales.
- Enrutamiento a colas especializadas: los mensajes `billing_inquiry` se dirigen al equipo de facturación y los `technical_issue` a soporte técnico, usando la etiqueta como clave de enrutamiento en el sistema de tickets.
- Filtrado previo de la bandeja de entrada: los mensajes clasificados como `other` se agrupan para revisión manual o para respuestas automáticas genéricas, liberando capacidad del equipo.
- Etiquetado asistido para análisis: la salida del modelo se puede volcar a un data warehouse para medir la distribución de intenciones por periodo y priorizar mejoras de producto o base de conocimiento.
- Despliegue en entornos con recursos limitados: al ejecutarse en CPU con 104 ms P95, encaja en funciones serverless o contenedores pequeños donde un LLM generativo sería inviable por coste y latencia.
- Preprocesado en pipelines de agentes: la etiqueta de intención puede actuar como router que selecciona qué herramienta o flujo conversacional invoca un sistema mayor, sin necesidad de que el LLM decida la categoría.
- Control de calidad y auditoría: comparar la etiqueta del modelo con la asignación final del agente permite detectar tickets mal enrutados y calibrar las reglas del help desk.

## Benchmarks y rendimiento

Resultados publicados en la model card (exactitud micro-promediada sobre el split `test`):

| Slice | Exactitud |
|---|---|
| Account Access | 0.833 |
| Billing Inquiry | 0.883 |
| Technical Issue | 0.867 |
| **Global** | **0.861** |

Latencia P95 en CPU con batch size 1: 104 ms. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,5 GB en fp32 para los ~125M parámetros; menos de 0,3 GB en fp16 o int8. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) sobra para servir el modelo con lotes grandes. En servidor, A100/H100 solo tendrían sentido para agregar mucho throughput.
- Cabe en GPU consumer: sí, en todas las actuales, e incluso en CPU.
- Opciones de despliegue: `transformers` (pipeline de clasificación), TGI (Text Generation Inference no aplica a clasificación; usar en su lugar soluciones como `text-embeddings-inference` o servidores propios), ONNX Runtime, TorchScript, `optimum` para exportación a ONNX, y FastAPI + `transformers` para un microservicio. llama.cpp/Ollama no son la vía natural para un encoder de clasificación.
- Latencia y throughput: P95 de 104 ms en CPU con batch size 1 según la model card; el throughput escala con batching y con GPU, aunque el autor no publica cifras adicionales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Support Intent Router | ~125M (RoBERTa base) | no disponible (hasta 512 posiciones en el base) | Clasificación de intención, 4 clases, inglés | Apache 2.0 | Hugging Face |
| `roberta-base` (base sin afinar) | ~125M | 512 posiciones | Enmascarado / extracción de características | MIT | Hugging Face |
| `distilbert-base-uncased` afinado para clasificación | ~66M | 512 posiciones | Clasificación de texto genérica | Apache 2.0 | Hugging Face |
| `deberta-v3-base` afinado para clasificación | ~184M | 512 posiciones | Clasificación de texto genérica | MIT | Hugging Face |

No se dispone de benchmarks comparativos publicados por el autor frente a estas alternativas; la comparación se limita a arquitectura, tamaño y licencia.

## Limitaciones y advertencias

- Entrenado únicamente con tickets en inglés de una sola línea de producto: el rendimiento fuera de ese dominio o en otros idiomas no está garantizado.
- Los mensajes que mezclan dos intenciones se fuerzan a una sola etiqueta y pueden enrutarse mal; no hay salida multietiqueta ni puntuaciones de confianza documentadas.
- El rendimiento cae de forma notable en mensajes de menos de cuatro tokens, según la propia model card.
- No debe usarse para análisis de sentimiento, priorización de urgencia ni ninguna decisión que altere el estado de la cuenta del cliente (restricción explícita del autor).
- Riesgo de alucinación bajo en el sentido generativo, pero riesgo de clasificación errónea en entradas ambiguas, con impacto directo en el enrutamiento.
- Solo 55 descargas y 0 likes en el momento de la consulta: ecosistema de validación externa prácticamente nulo; conviene evaluar en el dominio propio antes de producción.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el checkpoint se seleccionó mediante un barrido interno no reproducible públicamente.
- El repositorio reporta un tamaño de 0.0 GB, lo que puede indicar que los pesos no están efectivamente alojados o que la métrica está redondeada; verificar la descarga antes de integrar.

## Enlaces

- Hugging Face: https://huggingface.co/SOTAagi2030/support-intent-router
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Documentación de `transformers` para clasificación de texto: https://huggingface.co/docs/transformers/tasks/sequence_classification
- Referencia del paper de RoBERTa: https://arxiv.org/abs/1907.11692
- Manifiesto de release del autor: `release_manifest.json` dentro del repositorio del modelo (no verificable desde la información disponible)
