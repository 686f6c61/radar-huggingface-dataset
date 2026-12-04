# OmniJev/OneJev1.6g-31B

## Resumen

OneJev1.6g-31B es un modelo de decisión de "System One" desarrollado por OmniJev, construido como un ajuste fino supervisado sobre google/gemma-4-31B-it. A diferencia de un modelo generativo convencional, recibe un texto de estado junto con un conjunto de preguntas tipadas y devuelve, en un único forward pass, una probabilidad calibrada para cada opción de respuesta. El modelo no genera texto libre: produce distribuciones de probabilidad sobre etiquetas, niveles y valores booleanos.

El modelo resuelve el problema de convertir un LLM generativo en un clasificador estructurado y calibrado para sistemas de decisión (enrutado de tickets, puntuación de urgencia, extracción de intención). Con 31.273.086.512 parámetros y un repositorio de 62,6 GB en safetensors, hereda la arquitectura y la ventana de contexto de Gemma 4 31B. Se sirve a través de Flide, que expone la API System One compatible con endpoints.

Es relevante porque propone un patrón distinto al prompting generativo: en lugar de pedir al modelo que "razone" y devuelva JSON, se obtienen probabilidades directamente comparables y calibrables, lo que facilita umbrales, agregación y monitorización en producción. La licencia Apache 2.0 y el pipeline declarado como text-classification lo orientan a integración en pipelines de clasificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de google/gemma-4-31B-it); no se detalla en la model card |
| Parametros totales | 31.273.086.512 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31B-it (tag base_model:finetune) y se presenta como un ajuste fino para decisión tipo System One. La model card no especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; únicamente declara la tarea (text-classification) y las etiquetas onejev, system-one, decision-model, calibration y flide. La innovación declarada no está en la arquitectura del transformer, sino en la interfaz: el modelo consume un "state" y un esquema de "questions" tipadas y emite probabilidades calibradas por opción en un solo paso.

Los tipos de pregunta documentados son `noul` (probabilidad de sí), `choice` (una probabilidad por opción definida en `criteria`) y `score` (nivel esperado sobre una escala de criterios ordenados). El servidor Flide implementa esta API System One y se apoya en el paper arXiv:2610.42148. No se detallan mecanismos adicionales como decodificación especulativa, atención lineal o modos de razonamiento explícito.

## Capacidades

- Clasificación estructurada con probabilidades calibradas por opción en un único forward pass.
- Preguntas booleanas (`noul`) que devuelven la probabilidad de "sí".
- Preguntas de elección (`choice`) con un conjunto de criterios definidos por el usuario y una probabilidad por cada opción.
- Preguntas de puntuación (`score`) sobre escalas ordenadas, devolviendo el nivel esperado.
- Enrutado y triaje de texto (por ejemplo, asignación de equipo o categoría).
- Puntuación de urgencia o severidad sobre criterios predefinidos.
- Integración vía API HTTP compatible con endpoints (`/v1/systemone`) mediante Flide.
- Capacidades multilingües: no disponible (los idiomas no se declaran).
- Tool calling, agentes y razonamiento multi-paso: no disponibles como capacidades declaradas; el modelo está orientado a decisión, no a generación.

## Casos de uso

- Triaje de tickets de soporte: se envía el texto del ticket como `state` y preguntas `choice` para el equipo responsable (billing, tech, shipping, sales) y `score` para la urgencia; el modelo devuelve probabilidades por equipo y un nivel esperado, aptas para umbrales y enrutado automático.
- Enrutado de correo entrante: clasificación por departamento con probabilidades comparables que permiten derivar a revisión humana cuando la confianza es baja.
- Moderación y etiquetado de contenido: preguntas `noul` para flags binarios (spam, abuso, duplicado) con probabilidad calibrada para fijar umbrales por política.
- Priorización de incidencias: `score` sobre una escala low/medium/high/critical para ordenar colas de trabajo según el nivel esperado.
- Extracción de intención en asistentes conversacionales: clasificar el turno del usuario en intenciones predefinidas antes de invocar la lógica de negocio.
- Evaluación de riesgo en formularios o solicitudes: combinación de preguntas booleanas y de elección para puntuar solicitudes y decidir si pasan a revisión manual.
- Análisis de encuestas abiertas: mapear respuestas de texto libre a categorías y niveles mediante `choice` y `score`, obteniendo distribuciones agregables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 31.273.086.512 parámetros, en BF16/FP16 el peso ocupa aproximadamente 62,6 GB (coincide con el tamaño del repo), por lo que se requiere al menos una GPU de 80 GB o varias GPUs para servir sin cuantizar.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU; no se documentan requisitos oficiales.
- GPU de consumo: no cabe en tarjetas consumer de 24 GB en BF16; no se dispone de datos sobre variantes cuantizadas que pudieran reducirlo.
- Opciones de despliegue: Flide (`flide serve --model OmniJev/OneJev1.6g-31B`), que expone la API System One; la librería declarada es transformers, por lo que también podría cargarse con ese stack (no documentado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OneJev1.6g-31B | 31,27 B | no disponible | Clasificación con probabilidades calibradas (System One) | Apache 2.0 | Hugging Face |
| google/gemma-4-31B-it | no disponible en la informacion | no disponible | Generación instruida multimodal (image-text-to-text) | Gemma (no Apache 2.0) | Hugging Face |
| Modelos de clasificación dedicados (BERT/DeBERTa) | 0,1-1,5 B típicamente | 512-8k típicamente | Clasificación supervisada | variable | Hugging Face |

La comparación directa con alternativas de la misma categoría (modelos de decisión con probabilidades calibradas sobre un LLM grande) no está disponible en la información proporcionada. Frente a Gemma 4 31B, la diferencia principal es la interfaz: OneJev devuelve probabilidades estructuradas en lugar de texto generado, y cambia la licencia a Apache 2.0.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Gemma 4 31B, puede heredar sesgos del modelo base.
- Riesgo de alucinación: el modelo no genera texto libre, pero las probabilidades pueden estar mal calibradas fuera de la distribución de entrenamiento; no se publican métricas de calibración (ECE, Brier).
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no se declaran en la model card.
- Restricciones de licencia: Apache 2.0 declarada, pero conviene verificar la compatibilidad con la licencia del modelo base Gemma 4, cuyos términos pueden imponer condiciones adicionales al uso comercial.
- Madurez: 335 descargas y 0 likes en el momento de la consulta; proyecto reciente (creado en noviembre de 2026) sin benchmarks publicados.
- Dependencia de Flide: la API System One requiere el servidor Flide y el formato de preguntas tipadas; no es un modelo de chat estándar.
- Producción: sin datos de latencia, throughput ni estabilidad; se recomienda validación propia de calibración antes de fijar umbrales automáticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OmniJev/OneJev1.6g-31B
- Organización en Hugging Face: https://huggingface.co/OmniJev
- Repositorio GitHub: https://github.com/OmniJev/OneJev
- Servidor Flide: https://github.com/OmniJev/Flide
- Paper de Flide: https://arxiv.org/abs/2610.42148
- Sitio web: https://omnijev.github.io/OneJev/
- Licencia: https://github.com/OmniJev/OneJev/blob/main/LICENSE
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
