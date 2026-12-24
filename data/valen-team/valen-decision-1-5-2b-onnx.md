# Valen-Team/Valen-Decision-1.5-2B-ONNX

## Resumen

Valen-Decision-1.5-2B-ONNX es la exportación a ONNX Runtime de Valen-Decision-1.5-2B, un modelo de decisión multimodal de 2.000 millones de parámetros desarrollado por Valen-Team y derivado del modelo base Qwen/Qwen3.5-2B. Su propósito no es la generación libre de texto, sino la clasificación y extracción de decisiones estructuradas a partir de entradas de texto, imagen y fotogramas de vídeo: preguntas de tipo predicado (sí/no con probabilidad), elección, puntuación y localización de objetos mediante bounding boxes.

El modelo se distribuye en tres variantes ONNX (fp32, q8-mlp y cuda-fp16) que se ejecutan con ONNX Runtime sin necesidad de PyTorch ni Transformers, a través de los SDK oficiales de Python y JavaScript. Está pensado para flujos de producción donde se requiere salida tipada y determinista en lugar de texto generativo: enrutado de tickets, verificación de imágenes de producto, etiquetado de vídeo y control de calidad automatizado.

La relevancia actual del lanzamiento radica en su enfoque de "decision model" con estado compartido y salida estructurada, respaldado por el artículo arXiv:2612.19976, y en la disponibilidad de variantes cuantizadas que reducen la huella de descarga hasta 5,20 GB en GPU y 6,36 GB en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen/Qwen3.5-2B (transformer multimodal con grafos separados de backbone, embedding, vision, decision y grounding) |
| Parametros totales | 2B (según el nombre del modelo; no se detalla el desglose por componente) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 (variante `fp32`), 8-bit weight-only en capas MLP con atención, embedding, visión y cabezas en FP32 (variante `q8-mlp`), FP16 en backbone y embedding con visión y cabezas en FP32 (variante `cuda-fp16`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos bajo `onnx/`, inventariados con SHA256 en `valen_onnx.json`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se exporta a ONNX Runtime como un conjunto de grafos especializados: backbone, embedding, visión, decisión y grounding. La inferencia se realiza mediante los SDK de Valen (Python `valen-sdk[onnx]==0.5.1` y JavaScript `@valen-team/sdk@0.4.0`), que descargan únicamente la variante seleccionada y reutilizan la caché en ejecuciones posteriores. El modelo expone preguntas tipadas (`predicate`, `choice`, `score`, `bbox`) que devuelven probabilidades, elecciones o coordenadas normalizadas 0–1 junto con un nivel de confianza.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica explícitamente que los datos de entrenamiento de Valen-Decision-1.5 no son públicos. Sí se publica el código de entrenamiento en el repositorio de GitHub de Valen-Team, lo que permite ajustar el modelo con datos propios. La innovación técnica destacable es el mecanismo de preguntas estructuradas con estado compartido y la inclusión de un grafo de grounding para responder preguntas de tipo `bbox` en la misma petición que las preguntas de predicado, elección y puntuación.

## Capacidades

- Clasificación de mensajes de cliente mediante preguntas de tipo predicado con probabilidad asociada.
- Verificación de imágenes frente a requisitos definidos en las instrucciones de la pregunta.
- Identificación de acciones en vídeo a partir de fotogramas.
- Localización de objetos en imágenes mediante preguntas `bbox`, que devuelven `bbox` `[x1, y1, x2, y2]`, `point` `[x, y]` y `confidence` normalizados a 0–1.
- Salida estructurada y tipada (predicado, elección, puntuación, bounding box), adecuada para integración en pipelines deterministas.
- Procesamiento conjunto de texto, imagen y vídeo en una misma petición.
- Ejecución local sin PyTorch ni Transformers, mediante ONNX Runtime en CPU o GPU NVIDIA (CUDAExecutionProvider).
- Soporte de SDK en Python y JavaScript/Node.js.
- No disponible: generación libre de texto, tool calling, modo de razonamiento explícito o capacidades de audio.

## Casos de uso

- Enrutado de tickets de soporte: el modelo responde preguntas de tipo predicado como "¿el cliente solicita un cambio de dirección de entrega?" y devuelve una probabilidad que permite dirigir el ticket a la cola adecuada sin parsear texto libre.
- Verificación de imágenes de producto: se envían imágenes junto con preguntas de tipo predicado o elección para comprobar que cumplen los requisitos del catálogo (fondo, presencia del producto, orientación) antes de publicarlas.
- Etiquetado de vídeo: el modelo analiza fotogramas y responde preguntas sobre acciones presentes, lo que permite generar metadatos estructurados para indexación o moderación.
- Control de calidad en líneas de inspección: las preguntas `bbox` localizan objetos descritos en las instrucciones y devuelven coordenadas normalizadas, útiles para comprobar posición y presencia en imágenes de inspección.
- Clasificación de correo entrante: preguntas de tipo elección y puntuación permiten asignar categoría y prioridad a mensajes con salida estructurada y confianza asociada.
- Extracción de señales en formularios y documentos escaneados: combinando preguntas de predicado y `bbox` se detecta la presencia y ubicación de campos concretos en la imagen.
- Despliegue en entornos sin PyTorch: la variante `q8-mlp` (6,36 GB) o `cuda-fp16` (5,20 GB) permite ejecutar el modelo en servicios con ONNX Runtime y los SDK oficiales, reutilizando la caché entre peticiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye una validación de las variantes ONNX frente al modelo nativo Valen-Decision-1.5-2B en FP32 sobre CPU, a partir de `validation.json`:

| Variante | Dispositivo | Peticiones | Resultado |
|---|---|---|---|
| `fp32` | CPU | 13 recetas del Cookbook (texto, imagen, fotogramas de vídeo), 215 números | Concordancia de decisión 100,00 %; MAE de probabilidad 2,8e-05, máximo 0,00057 |
| `q8-mlp` | CPU | 13 recetas del Cookbook (texto, imagen, fotogramas de vídeo), 215 números | Concordancia de decisión 100,00 %; MAE de probabilidad 0,00086, máximo 0,012 |
| `cuda-fp16` | GPU NVIDIA, CUDA | Peticiones de texto, imagen y bbox, 44 números | Concordancia de decisión 100,00 %; MAE de probabilidad 0,00018, máximo 0,001; error máximo de caja 0,00022 |

## Requisitos de hardware

- Huella de descarga por variante: `fp32` 8,97 GB, `q8-mlp` 6,36 GB y `cuda-fp16` 5,20 GB (incluyendo el grafo de visión).
- VRAM estimada para inferencia: no disponible de forma explícita; la variante `cuda-fp16` está pensada para ejecutarse en GPU NVIDIA mediante `CUDAExecutionProvider` y la `fp32`/`q8-mlp` para CPU.
- GPU recomendadas: no se especifican modelos concretos; la model card solo indica compatibilidad con NVIDIA GPU a través de `CUDAExecutionProvider` (con opción `use_tf32`).
- Encaje en GPU de consumo: no disponible; el tamaño de descarga de `cuda-fp16` (5,20 GB) sugiere que puede requerir GPU con al menos esa capacidad de memoria, pero no se confirma.
- Opciones de despliegue: ONNX Runtime con los SDK oficiales `valen-sdk[onnx]` (Python) y `@valen-team/sdk` (JavaScript/Node.js), con proveedores `CUDAExecutionProvider` y `CPUExecutionProvider`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. El modelo base declarado es Qwen/Qwen3.5-2B, pero no se incluyen métricas de este ni de alternativas de la misma categoría (modelos de decisión multimodal de ~2B) para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Los datos de entrenamiento no son públicos, lo que impide auditar la composición del dataset y los posibles sesgos.
- No se especifican los idiomas soportados; no hay garantía de rendimiento multilingüe.
- No se indica la longitud de contexto, por lo que no se puede asegurar el comportamiento con entradas largas.
- El modelo está orientado a decisión y salida estructurada, no a generación de texto; no debe emplearse como modelo conversacional general.
- Riesgo de alucinación en las probabilidades y coordenadas no cuantificado fuera de la validación interna de 13 recetas (215 números en CPU y 44 en GPU).
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B y el código personalizado (`custom_code`) deben revisarse para confirmar compatibilidad en producción.
- Requiere los SDK oficiales de Valen para cargar los grafos ONNX; no se describe un camino de carga alternativo con Transformers estándar pese a la etiqueta `transformers`.
- La variante `cuda-fp16` necesita instalar el extra CUDA en un entorno separado y un proveedor CUDAExecutionProvider; no se documentan requisitos mínimos de versión de CUDA ni de driver.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B-ONNX
- Modelo nativo: https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B
- Artículo arXiv: https://arxiv.org/abs/2612.19976
- Página del artículo en Hugging Face Papers: https://huggingface.co/papers/2612.19976
- API y demo web: https://valen-team.github.io/
- Space de playground: https://huggingface.co/spaces/Valen-Team/Valen-API
- Código de entrenamiento: https://github.com/Valen-Team/Valen
- SDK de Python: https://github.com/valen-team/valen-sdk-python
- SDK de JavaScript: https://github.com/valen-team/valen-sdk-js
- Guía ONNX: https://valen-team.github.io/docs/valen/onnx/
- Preguntas bbox: https://valen-team.github.io/docs/valen/onnx/#bbox-questions
- Cookbook: https://valen-team.github.io/cookbook/
- Cookbook: API basics: https://valen-team.github.io/cookbook/api-quickstart/
- Cookbook: inferencia local: https://valen-team.github.io/cookbook/local-inference/
- Cookbook: enrutado de tickets: https://valen-team.github.io/cookbook/ticket-routing/
- Cookbook: cribado de imágenes de producto: https://valen-team.github.io/cookbook/product-screening/
- Cookbook: etiquetado de vídeo: https://valen-team.github.io/cookbook/video-tagging/
