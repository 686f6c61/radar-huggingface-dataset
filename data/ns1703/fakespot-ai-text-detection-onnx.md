# ns1703/fakespot-ai-text-detection-onnx

## Resumen

`ns1703/fakespot-ai-text-detection-onnx` es una conversión a ONNX con cuantización int8 del modelo `fakespot-ai/roberta-base-ai-text-detection-v1`, un clasificador binario basado en RoBERTa-base entrenado para distinguir texto generado por IA de texto humano. El autor de esta versión, `ns1703`, no entrena un modelo nuevo: exporta los pesos originales sin modificar y los cuantiza a 8 bits para que puedan ejecutarse directamente en el navegador mediante `onnxruntime-web` y `transformers.js`.

El modelo resuelve una tarea concreta de clasificación de secuencias: dada una entrada de texto, devuelve dos logits (índice 0 = humano, índice 1 = IA) que se interpretan con softmax. Su relevancia práctica está en el despliegue ligero: al ser un checkpoint ONNX cuantizado de un transformer base (~125 millones de parámetros en el original), cabe en entornos web y de borde sin GPU dedicada, lo que facilita integrar detección de texto IA en aplicaciones cliente.

La ficha se basa únicamente en la información disponible en Hugging Face; muchos datos técnicos del modelo original (idiomas, dataset de entrenamiento, métricas) no están publicados en la model card de esta conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo RoBERTa-base (heredada del modelo base) |
| Parametros totales | No disponible en la model card (el base RoBERTa-base tiene ~125 M; la versión int8 ocupa ~0,1 GB de repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (RoBERTa-base suele soportar hasta 512 tokens, pero no se indica en la ficha) |
| Tipos de cuantizacion | int8 (archivo `onnx/model_quantized.onnx`) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (cuantizado int8) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base `fakespot-ai/roberta-base-ai-text-detection-v1`, un encoder RoBERTa-base con cabeza de clasificación binaria (2 clases: humano / IA). Esta versión ONNX conserva los pesos sin cambios y solo aplica exportación a ONNX y cuantización a 8 bits, según indica la model card. Las entradas son `input_ids` y `attention_mask` en int64, y la salida es `logits` con forma `[batch, 2]`.

No se dispone de información sobre el dataset de entrenamiento del modelo original, el número de tokens utilizados, ni si se aplicaron técnicas de ajuste como RLHF o DPO (en un clasificador encoder no serían habituales de todos modos). La model card advierte que, debido a la cuantización, los valores de salida difieren ligeramente respecto al modelo original.

## Capacidades

- Clasificación binaria de texto: distingue entre texto humano (índice 0) y texto generado por IA (índice 1) mediante softmax sobre los logits.
- Ejecución en navegador: compatible con `onnxruntime-web` y `transformers.js`, según las etiquetas del repo.
- Inferencia ligera en CPU: el checkpoint int8 está pensado para entornos sin GPU.
- Integración en pipelines de detección de contenido: puede usarse como componente de un detector mayor (el autor lo emplea en el Space "Meta-KI-Detektor").
- No se documentan capacidades de generación, tool calling, agentes, visión ni audio; es un modelo exclusivamente de clasificación.

## Casos de uso

- Moderación de contenido en plataformas: clasificar publicaciones o comentarios para marcar posible texto generado por IA antes de revisión humana, aprovechando la inferencia ligera en CPU.
- Detección en el navegador: integrar el modelo con `transformers.js` en una aplicación web para analizar texto pegado por el usuario sin enviar datos a un servidor, gracias al formato ONNX int8.
- Filtrado de reseñas y opiniones: el modelo base está orientado a detección de texto IA en contextos de reseñas (FakeSpot), por lo que puede emplearse para señalar reseñas sospechosas en comercio electrónico.
- Verificación en educación: ayudar a docentes a obtener una señal preliminar sobre si un trabajo escrito presenta características de generación automática, siempre como apoyo y no como veredicto.
- Análisis de datasets: etiquetar corpus mixtos para estimar la proporción de texto sintético antes de entrenar otros modelos o realizar estudios.
- Prototipado de clasificadores: servir como punto de partida rápido para equipos que quieran evaluar detección de texto IA en entornos de borde sin infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de precisión, recall, F1 ni comparaciones con otros detectores.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el repo ocupa ~0,1 GB y el archivo cuantizado int8 es aún menor, por lo que cabe en memoria RAM de cualquier dispositivo moderno.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU y entornos web (`onnxruntime-web`).
- Cabe en GPU de consumo: sí, aunque no es necesario; también en CPU de portátiles y móviles.
- Opciones de despliegue: `onnxruntime-web`, `transformers.js`, `onnxruntime` en Python/Node, y en general cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ns1703/fakespot-ai-text-detection-onnx` | ~125 M (base RoBERTa, int8) | No disponible | Detección texto IA (clasificación binaria) | Apache 2.0 | Hugging Face (ONNX) |
| `fakespot-ai/roberta-base-ai-text-detection-v1` | ~125 M | No disponible | Detección texto IA | Apache 2.0 | Hugging Face (PyTorch) |
| Detectores genéricos tipo GPTZero / Originality.ai | No disponible | No disponible | Detección texto IA | Propietaria | Servicios comerciales |

La diferencia principal frente al modelo base es el formato: esta versión ONNX int8 está optimizada para ejecución en navegador y borde, con una ligera pérdida de precisión por la cuantización. Frente a servicios comerciales, ofrece despliegue local y licencia Apache 2.0, pero sin métricas públicas comparativas.

## Limitaciones y advertencias

- La cuantización int8 introduce desviaciones en los logits respecto al modelo original, según advierte la model card.
- No hay métricas publicadas de precisión ni de tasa de falsos positivos/negativos; no se recomienda usar el resultado como prueba definitiva.
- Los detectores de texto IA son propensos a errores con textos editados, traducidos o generados por modelos no vistos en entrenamiento; no se documenta el conjunto de modelos usados para generar los ejemplos de entrenamiento.
- No se especifican idiomas soportados; el modelo base RoBERTa está orientado principalmente a inglés, por lo que su rendimiento en castellano es incierto.
- No se indica la longitud máxima de contexto en la ficha; textos largos podrían requerir truncado.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es una conversión reciente y poco validada por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ns1703/fakespot-ai-text-detection-onnx
- Modelo base: https://huggingface.co/fakespot-ai/roberta-base-ai-text-detection-v1
- Space del autor: https://huggingface.co/spaces/ns1703/ki-detektor
