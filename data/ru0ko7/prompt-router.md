# ru0ko7/prompt-router

## Resumen

Prompt Router es un modelo de clasificación de texto desarrollado por el usuario ru0ko7 y publicado en Hugging Face. Su función es enrutar segmentos de prompts locales hacia una de cuatro categorías: `decide`, `edit`, `completion` o `none`. El objetivo es clasificar sin realizar llamadas a API externas, lo que permite integrar el enrutado en flujos locales con coste cero en inferencia remota.

El modelo se distribuye en formato ONNX con cuantización int8 y un tamaño de repositorio de 0,2 GB, lo que facilita su despliegue en entornos con recursos limitados. Está orientado a tareas de clasificación de texto dentro de sistemas de enrutado de prompts, un componente habitual en arquitecturas de agentes y pipelines de generación aumentada.

La relevancia actual radica en su enfoque reproducible y auditado: el autor documenta un protocolo de validación con 2.000 prompts de WildChat y 8.237 segmentos, con métricas de acuerdo entre etiquetadores y hashes de bloqueo de predicciones. Con una precisión del 82,58 % en la variante int8 por defecto y del 86,32 % en una variante candidata, el modelo ofrece un punto de partida medido y verificable para tareas de enrutado de prompts.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador de texto en formato ONNX; el autor menciona una variante candidata con destilación y TF-IDF) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | int8 (variante por defecto del repositorio) |
| Idiomas soportados | No disponible (los prompts de evaluación provienen de WildChat) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo. Los metadatos indican que se trata de un clasificador de texto exportado a ONNX y cuantizado a int8, con la etiqueta `prompt-routing` y la tarea `text-classification`. El autor menciona que la variante candidata combina destilación ("distill-seedavg3") con TF-IDF, lo que sugiere un enfoque híbrido entre un modelo destilado y características léxicas, aunque no se especifica la arquitectura del componente neuronal.

El entrenamiento y la evaluación se documentan con un protocolo riguroso. La evaluación final ("Fresh999", del 23 de diciembre de 2026) emplea 2.000 prompts de WildChat y 8.237 segmentos, disjuntos de todos los conjuntos previos y de los datos de entrenamiento. Las predicciones del candidato y del modelo por defecto se bloquearon con SHA-256 antes del etiquetado ciego con reglas v2 (275 asignaciones, puerta de calibración 275/275, acuerdo del 94,73 %, kappa de Cohen de 0,9008). El autor aclara que las etiquetas son de agente y no oro humano, y que no hubo ajuste tras la puntuación. No se mencionan detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Clasificación de segmentos de prompt en cuatro clases: `decide`, `edit`, `completion` y `none`.
- Enrutado local sin llamadas a API externas para la clasificación.
- Inferencia en formato ONNX con cuantización int8, adecuada para entornos con recursos limitados.
- Evaluación reproducible con protocolo de bloqueo de predicciones y métricas de acuerdo entre etiquetadores.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo más allá de la clasificación descrita.

## Casos de uso

- Enrutado de prompts en pipelines de agentes: el modelo clasifica cada segmento de entrada como `decide`, `edit`, `completion` o `none` para decidir si el sistema debe invocar una herramienta, editar una salida previa, completar texto o ignorar el segmento, sin coste de API externa.
- Preprocesado local en asistentes de código: antes de enviar un prompt a un modelo grande, el enrutador determina si la solicitud es una edición de código (`edit`), una decisión (`decide`) o una continuación (`completion`), permitiendo seleccionar la ruta de inferencia adecuada.
- Filtrado de ruido en conversaciones multi-turno: la clase `none` permite descartar segmentos irrelevantes o de relleno antes de procesarlos con un modelo generativo, reduciendo el consumo de contexto.
- Integración en entornos de escritorio o edge: al ser un modelo ONNX int8 de 0,2 GB, puede ejecutarse localmente en portátiles o dispositivos sin GPU dedicada para clasificar prompts en tiempo real.
- Evaluación comparativa de sistemas de enrutado: el protocolo documentado (WildChat, etiquetado ciego, kappa de Cohen) sirve como referencia metodológica para medir clasificadores de enrutado en proyectos propios.
- Enrutado en sistemas de generación aumentada (RAG): clasificar si un segmento requiere recuperación (`decide`), modificación de una respuesta previa (`edit`) o simple continuación (`completion`) para optimizar el flujo de consulta.
- Monitorización y auditoría de tráfico de prompts: registrar la distribución de clases (`completion` 42,41 % en la evaluación) para detectar cambios en el uso del sistema.

## Benchmarks y rendimiento

La model card proporciona resultados de la evaluación "Fresh999" (2.000 prompts de WildChat, 8.237 segmentos, etiquetado por agente con reglas v2):

| Modelo | Accuracy | Decide recall | Edit recall | Completion | None |
|---|---|---|---|---|---|
| Candidato distill-seedavg3+TFIDF | 86,32 % | 71,6 % (n=134) | 79,0 % (n=195) | 85,2 % | 88,0 % |
| Default int8 (este repositorio) | 82,58 % | 60,5 % | 75,4 % | 86,9 % | 80,2 % |

El delta pareado candidato menos default es de +3,74 puntos (746 frente a 438 segmentos discordantes). Las principales fugas del candidato son `none`→`completion` (475) y `completion`→`none` (393). El autor indica que no se cumple el umbral de ganador (92 % de accuracy, 65 % en decide y edit) y no reclama victoria. Resultados previos: 90,83 % en Fresh21 (edit 63,5 %) y 84,95 % en Fresh85 con el candidato.

Hashes de bloqueo de predicciones (SHA-256): candidato `5360902edf1aa507c000b72fc9aa4079502320d452ff943a575e5f5a66bdea85`; default `2dc6128ae16077904eab7c5068f3d8d2c37511401559f6261b7b3ccd7946627e`.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,2 GB en disco y el modelo está cuantizado a int8, por lo que la huella de memoria es reducida.
- GPU recomendadas: no disponibles; al ser un modelo ONNX int8 de pequeño tamaño, es ejecutable en CPU.
- Consumer GPU: cabe previsiblemente en cualquier GPU con al menos 1 GB de VRAM, aunque el dato no está confirmado en la documentación.
- Opciones de despliegue: ONNX Runtime (formato nativo del repositorio); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (clasificadores de enrutado de prompts en ONNX int8).

## Limitaciones y advertencias

- Las etiquetas de evaluación son de agente y no oro humano, según indica el propio autor.
- El autor no cumple el umbral de ganador declarado (92 % de accuracy) y no reclama superioridad; la accuracy del modelo por defecto es del 82,58 %.
- El recall de la clase `decide` es bajo en la variante por defecto (60,5 %), lo que puede provocar falsos negativos en esa categoría.
- Confusión significativa entre `none` y `completion` (475 y 393 segmentos discordantes en el candidato).
- El etiquetado con reglas v2 introduce riesgo de sesgo en las etiquetas de referencia; no se documenta validación con anotadores humanos independientes.
- Idiomas soportados no disponibles: los prompts de evaluación provienen de WildChat, de composición lingüística no detallada.
- Licencia MIT: permite uso comercial, pero no se documentan restricciones adicionales ni avisos de responsabilidad del autor.
- No hay datos sobre sesgos, alucinación (no aplica a un clasificador) ni comportamiento fuera de los cuatro segmentos definidos.

## Enlaces

- Hugging Face: https://huggingface.co/ru0ko7/prompt-router
- No se proporcionan otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
