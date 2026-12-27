# nnumbers/Reflex-Laya

## Resumen

Reflex-Laya es un checkpoint de clasificación de texto especializado en toma de decisiones para agentes y uso de herramientas (tool use), desarrollado por el usuario nnumbers y publicado en Hugging Face. Se trata de un ajuste fino (fine-tune) del modelo base `convaiinnovations/laya`, con 321.908.998 parámetros totales y un repositorio de 0,7 GB en formato safetensors.

El modelo se enmarca en la categoría de "decision-model" dentro de arquitecturas de agentes: evalúa y clasifica decisiones o llamadas a herramientas en pipelines automatizados. Su relevancia radica en su propósito investigador (etiqueta `research-checkpoint`) y en que combina las arquitecturas referenciadas en sus tags —MMBERT y Reflex— para tareas de clasificación multilingüe en inglés, español y portugués.

El acceso al modelo está restringido (gated): requiere aceptar las condiciones de la licencia `nnumbers-open-model-license` en Hugging Face antes de descargar los pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Basada en MMBERT/Reflex (transformers encoder-only para clasificación); detalles exactos no disponibles |
| Parámetros totales | 321.908.998 |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; no se documentan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (en), español (es), portugués (pt) |
| Licencia | nnumbers-open-model-license |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Reflex-Laya deriva del modelo base `convaiinnovations/laya` mediante ajuste fino. Las etiquetas del repositorio apuntan a componentes MMBERT (encoder multilingüe tipo BERT) y Reflex (mecanismo orientado a clasificación de decisiones en agentes), si bien la model card no proporciona detalles sobre la arquitectura interna exacta, la composición del dataset de entrenamiento ni el número de tokens utilizados.

No se dispone de información sobre si el ajuste fino empleó RLHF, DPO u otras técnicas de alineación, ni sobre innovaciones técnicas concretas como decodificación especulativa o atención lineal. Las dos referencias arXiv asociadas (2509.06888 y 2203.05482) figuran en los metadatos del repositorio, pero la información disponible no detalla su relación exacta con el entrenamiento del modelo.

## Capacidades

- Clasificación de texto orientada a toma de decisiones en contextos de agentes.
- Evaluación de llamadas a herramientas (tool use) dentro de flujos de razonamiento multi-paso.
- Soporte multilingüe en inglés, español y portugués.
- Integración en pipelines de agentes como módulo de decisión o filtrado.
- Pensado como checkpoint de investigación (research-checkpoint), no como modelo generativo de propósito general.
- No se documentan capacidades de generación libre de texto, visión, audio ni function calling nativo más allá de la clasificación mencionada.

## Casos de uso

- Enrutamiento de herramientas en agentes: el modelo clasifica qué herramienta o acción corresponde a una petición del usuario, actuando como router dentro de un sistema de agentes multi-herramienta.
- Validación de decisiones en cadenas de razonamiento: filtrar o priorizar pasos intermedios en pipelines de razonamiento multi-paso antes de ejecutar acciones.
- Moderación y triaje multilingüe: clasificar contenido en inglés, español y portugués en flujos de atención al usuario donde se requiere decidir la acción siguiente.
- Investigación sobre modelos de decisión: servir como checkpoint base para experimentos académicos sobre planificación y uso de herramientas en agentes.
- Automatización de soporte técnico: decidir si una consulta debe escalarse a un humano, resolverse con una herramienta concreta o etiquetarse para revisión posterior.
- Pipelines de clasificación en producción: integrar el modelo vía la librería `laya` en servicios de clasificación con requisitos de idioma europeo (español y portugués) e inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 1,3 GB para 321,9 M de parámetros; en fp16/bf16, en torno a 0,65 GB más overhead de activaciones.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; GPU de clase consumer como RTX 3060, RTX 4060 o superiores son más que adecuadas.
- Cabe en GPU consumer y también en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: la librería `laya` indicada en el repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no hay pesos GGUF publicados).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Reflex-Laya | 321,9 M | No disponible | Clasificación para agentes / tool use | nnumbers-open-model-license | Gated en Hugging Face |
| convaiinnovations/laya (base) | No disponible | No disponible | Modelo base de Laya | No disponible | Hugging Face |
| MMBERT (familia) | No disponible | No disponible | Clasificación multilingüe | No disponible | Hugging Face / arXiv:2203.05482 |

No se dispone de modelos comparables adicionales con datos suficientes en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el modelo está gated y requiere aceptar la licencia `nnumbers-open-model-license`; las condiciones exactas de uso comercial no están detalladas en la información disponible.
- Licencia "other": conviene revisar los términos completos antes de cualquier despliegue en producción.
- Checkpoint de investigación: el propio autor lo etiqueta como `research-checkpoint`, por lo que su robustez en producción no está garantizada.
- Riesgo de alucinación y sesgos: no hay documentación sobre evaluación de sesgos ni sobre tasas de error en clasificación.
- Cobertura lingüística limitada a inglés, español y portugués; otros idiomas no están soportados.
- Longitud de contexto desconocida: no se puede garantizar el comportamiento con entradas largas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema mínimo y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/nnumbers/Reflex-Laya
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Referencia arXiv 2509.06888: https://arxiv.org/abs/2509.06888
- Referencia arXiv 2203.05482: https://arxiv.org/abs/2203.05482
