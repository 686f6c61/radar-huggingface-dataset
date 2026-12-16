# xstard/decision-model

## Resumen

xstard/decision-model es un modelo de clasificación de texto experimental y bilingüe (ucraniano e inglés) desarrollado por el usuario xstard. Se trata de una adaptación parcial de mmBERT-small, un encoder multilingüe de la familia BERT, al que se ha añadido una cabeza logística compartida para candidatos y un escalado de temperatura por tipo de tarea. El modelo está diseñado para tareas de decisión estructurada en el dominio de atención al cliente, concretamente para clasificar tickets en tres tipos: noul (sí/no), choice (elección entre opciones) y score (puntuación en una escala de niveles).

El modelo tiene un tamaño de repositorio de aproximadamente 0,1 GB, lo que sugiere un encoder pequeño (coherente con la variante small de mmBERT). Solo se adaptaron las últimas capas del encoder, mientras que las capas anteriores permanecen congeladas. La licencia es MIT y el modelo se distribuye con la etiqueta de "experimental", sin garantía de fiabilidad general. Su relevancia radica en que propone un enfoque ligero y desplegable para decisiones automáticas en soporte al cliente, con métricas de calibración (ECE, NLL) reportadas por tipo y idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (mmBERT-small) con cabeza logística compartida y escalado de temperatura por tipo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ucraniano (uk), ingles (en) |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 0,1 GB; probablemente safetensors, no confirmado) |

## Arquitectura y entrenamiento

El modelo parte de mmBERT-small (jhu-clsp/mmBERT-small, revisión de encoder `abc32620dd4f6ab06f5fbe905dc25f310618e09f`), un encoder multilingüe basado en BERT. Sobre él se añade una cabeza logística compartida para candidatos y un escalado de temperatura específico por tipo de tarea. Solo se adaptaron las últimas capas del encoder; las capas anteriores se mantuvieron congeladas. Únicamente los tokens de descripción de candidatos se agrupan mediante mean pooling.

El entrenamiento se realizó en el dominio de atención al cliente. El autor menciona como fuente de datos el dataset bitext/Bitext-customer-support-llm-chatbot-training-dataset (licencia CDLA-Sharing-1.0), aunque la procedencia de anotación se conserva en un corpus local y los datos brutos y claves no se suben al repositorio. No se detallan el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. El conjunto de test consta de 314 tickets con revisión semántica declarada por IA (no es un benchmark anotado por humanos) y 156 familias bilingües independientes para la comparativa con la versión v1.

## Capacidades

- Clasificación de texto en tres tipos de tarea: noul (devuelve P(yes)), choice (selección entre opciones) y score (devuelve el nivel esperado con base cero).
- Procesamiento bilingüe ucraniano e inglés.
- Decisión estructurada en el dominio de atención al cliente (tickets, reembolsos, tono).
- Salida probabilística calibrada mediante escalado de temperatura por tipo.
- Integración con un servicio FastAPI companion (`/v1/systemone`).
- No se reportan capacidades de generación de texto, razonamiento multi-paso, tool calling, agentes, visión ni audio.

## Casos de uso

- Clasificación de tickets de soporte al cliente en ucraniano e inglés: el modelo puede etiquetar automáticamente consultas entrantes en las tres categorías (sí/no, elección, puntuación) usando la cabeza logística compartida, lo que permite enrutar tickets a colas especializadas con un coste computacional bajo.
- Detección de solicitudes de reembolso: la tarea noul devuelve P(yes) para decidir si un ticket es una petición de reembolso; según la comparativa con v1, el F1 de reembolso sube de 0,363 a 0,687 en ucraniano y de 0,335 a 0,834 en inglés.
- Evaluación de tono en interacciones: la tarea score devuelve un nivel esperado con base cero; el MAE de tono mejora de 0,601 a 0,432 en ucraniano y de 0,722 a 0,232 en inglés respecto a v1, lo que lo hace útil para monitorizar la calidad de respuestas de agentes.
- Triage de opciones en formularios de soporte: la tarea choice (con precisión de 0,904 en ucraniano y 0,949 en inglés) permite seleccionar la opción correcta entre candidatos definidos por el sistema.
- Servicio de decisión ligero en producción: al ser un encoder pequeño (repo de 0,1 GB) y exponerse mediante un servicio FastAPI (`/v1/systemone`), puede desplegarse en infraestructura modesta para decisiones en tiempo real.
- Filtrado previo en pipelines de chatbots: el modelo puede actuar como clasificador de primera etapa para descartar o priorizar tickets antes de pasarlos a un LLM generativo, reduciendo costes de inferencia.
- Evaluación comparativa de versiones: sus métricas por tipo e idioma (accuracy, macro F1, ECE, NLL, score MAE) permiten usarlo como referencia interna para validar nuevas iteraciones del propio modelo.

## Benchmarks y rendimiento

Resultados reportados por el autor en el conjunto de test (157 muestras por idioma y tipo):

| Idioma/tipo | n | Accuracy | Macro F1 | ECE | NLL | Score MAE |
|---|---:|---:|---:|---:|---:|---:|
| uk/noul | 157 | 0,688 | 0,687 | 0,066 | 0,640 | — |
| uk/choice | 157 | 0,904 | 0,857 | 0,137 | 0,357 | — |
| uk/score | 157 | 0,764 | 0,759 | 0,076 | 0,654 | 0,432 |
| en/noul | 157 | 0,834 | 0,834 | 0,047 | 0,373 | — |
| en/choice | 157 | 0,949 | 0,902 | 0,086 | 0,226 | — |
| en/score | 157 | 0,834 | 0,817 | 0,046 | 0,438 | 0,232 |

Comparativa con v1 en el mismo test nuevo (156 familias bilingües independientes):

| Idioma | Refund F1 v1 → actual | Refund recall v1 → actual | Tone MAE v1 → actual |
|---|---:|---:|---:|
| uk | 0,363 → 0,687 | 0,026 → 0,731 | 0,601 → 0,432 |
| en | 0,335 → 0,834 | 0,000 → 0,769 | 0,722 → 0,232 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un repositorio de 0,1 GB y arquitectura encoder small, la inferencia en fp32 ocuparía previsiblemente menos de 1 GB, pero no se confirma en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada explícitamente, aunque el tamaño del repositorio sugiere que cabría en GPUs de consumo; no se especifican modelos concretos.
- Opciones de despliegue: servicio FastAPI companion (`/v1/systemone`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xstard/decision-model | no disponible (encoder small) | no disponible | Ver tabla de benchmarks | MIT | Hugging Face |
| jhu-clsp/mmBERT-small (base) | no disponible | no disponible | No comparable directamente (encoder base sin cabeza de decisión) | MIT | Hugging Face |
| v1 del mismo modelo | no disponible | no disponible | Inferior en refund F1, recall y tone MAE | no disponible | no disponible |

No se dispone de datos de benchmarks de mmBERT-small ni de otros clasificadores comparables en la información proporcionada, por lo que no se puede establecer una comparativa de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo marcado explícitamente como experimental (Experimental: True) y sin garantía de fiabilidad general.
- Solo se adaptaron las últimas capas del encoder; las capas anteriores están congeladas, lo que limita la adaptación al dominio.
- Entrenado en el dominio de atención al cliente; no está validado para criterios arbitrarios no vistos.
- El conjunto de test es sintético y revisado por IA (314 tickets con revisión semántica declarada por el propio autor), no un benchmark anotado por humanos; la atribución de revisión es autodeclarada.
- El escalado de temperatura no es prueba de calibración; conviene inspeccionar ECE y NLL en tests independientes y revisar el número de muestras.
- El ejemplo de usuario reportado fue feedback de entrenamiento, no evidencia de test independiente.
- El test RC1 anterior se retiró a desarrollo tras una evaluación sin éxito; la cohorte actual es distinta.
- Riesgo de alucinación y sesgos: no se reportan análisis específicos en la información disponible.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías; el dataset fuente (Bitext) tiene licencia CDLA-Sharing-1.0, cuyas condiciones deben revisarse si se reutilizan datos derivados.
- No se detallan limitaciones de longitud de contexto ni de idiomas distintos de ucraniano e inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xstard/decision-model
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset fuente: https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset
