# Valen-Team/Valen-Decision-1.5-4B-ONNX

## Resumen

Valen-Decision-1.5-4B-ONNX es la exportación a ONNX Runtime de Valen-Decision-1.5-4B, un modelo de decisión multimodal desarrollado por Valen-Team y construido sobre Qwen/Qwen3.5-4B. En lugar de generar texto libre, el modelo responde preguntas estructuradas (predicados, elecciones, puntuaciones y cajas delimitadoras) sobre entradas de texto, imagen o fotogramas de vídeo, devolviendo probabilidades calibradas y coordenadas normalizadas.

El modelo incorpora dos innovaciones técnicas destacables: atención bidireccional por bloques y una cabeza de grounding para preguntas de tipo bbox, de modo que una sola pasada hacia adelante produce todas las respuestas de una petición. Se distribuye bajo licencia Apache 2.0 y está pensado para tareas de clasificación, enrutado y verificación en producción, no para generación conversacional.

Al estar exportado a ONNX, la inferencia se ejecuta sin PyTorch ni Transformers, mediante los SDK oficiales de Python y JavaScript, con variantes para CPU (FP32 y cuantización 8 bits en capas MLP) y GPU NVIDIA (FP16). El repositorio ocupa 48,9 GB e incluye los grafos de backbone, embedding, visión, decisión y grounding.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen/Qwen3.5-4B, con atención bidireccional por bloques y cabeza de grounding para bbox |
| Parámetros totales | 4B (según el nombre del modelo y el modelo base Qwen/Qwen3.5-4B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | fp32, q8-mlp (pesos MLP a 8 bits, resto FP32) y cuda-fp16 (backbone y embedding en FP16, visión y cabezas en FP32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos backbone, embedding, visión, decisión y grounding, con SHA256 en `valen_onnx.json`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y lo adapta a una tarea de decisión estructurada: en lugar de decodificar tokens de texto, una pasada hacia adelante devuelve probabilidades para preguntas de tipo predicate, choice y score, además de una caja delimitadora para cada pregunta bbox. La arquitectura añade atención bidireccional por bloques y una cabeza de grounding que localiza objetos descritos en instrucciones, devolviendo `bbox` [x1, y1, x2, y2], `point` [x, y] y `confidence` normalizados en el rango 0–1.

La model card indica que los datos de entrenamiento de Valen-Decision-1.5 no son públicos, por lo que no se dispone de información sobre número de tokens, composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan hiperparámetros de entrenamiento. El código de entrenamiento sí está publicado en el repositorio de GitHub de Valen-Team, lo que permite reentrenar o afinar el modelo con datos propios.

La exportación a ONNX se validó frente al modelo nativo en FP32 sobre CPU: las tres variantes alcanzan un 100,00 % de acuerdo en las decisiones, con errores absolutos medios de probabilidad entre 1,2e-05 (fp32) y 0,00054 (q8-mlp).

## Capacidades

- Clasificación de mensajes de cliente mediante preguntas de tipo predicate, choice y score con probabilidades calibradas.
- Verificación de imágenes frente a requisitos expresados en lenguaje natural.
- Identificación de acciones en vídeos a partir de fotogramas.
- Localización de objetos en imágenes mediante preguntas bbox, con caja, punto y confianza normalizados.
- Respuesta a múltiples preguntas en una sola petición y una sola pasada hacia adelante.
- Salida estructurada y tipada (image-text-to-typed-output), adecuada para integrarse en pipelines automatizados.
- Soporte multimodal de texto, imagen y vídeo (fotogramas).
- Estado compartido (shared-state) entre preguntas de una misma petición.
- No es un modelo generativo conversacional: no produce texto libre ni mantiene diálogo abierto.

## Casos de uso

- Enrutado de tickets de soporte: el modelo evalúa preguntas predicate como "¿el cliente solicita un cambio de dirección?" y devuelve la probabilidad para dirigir el ticket a la cola correcta sin generar texto.
- Detección de intenciones en atención al cliente: con preguntas choice y score se clasifican mensajes en categorías predefinidas y se priorizan según urgencia, aprovechando la salida estructurada para alimentar directamente un sistema de ticketing.
- Cribado de imágenes de producto: se formulan preguntas predicate sobre si una imagen cumple requisitos (fondo, presencia de objetos, calidad) y se descartan automáticamente las que no pasan el umbral de probabilidad.
- Etiquetado de vídeo: a partir de fotogramas, el modelo identifica acciones presentes mediante preguntas estructuradas, útil para indexación y búsqueda de contenido audiovisual.
- Grounding visual en interfaces: las preguntas bbox localizan elementos descritos en lenguaje natural (por ejemplo, "la taza azul") con coordenadas normalizadas, aplicable a automatización de UI o anotación asistida.
- Moderación y verificación documental: combinando preguntas predicate y bbox se comprueba la presencia y ubicación de elementos concretos en imágenes antes de publicarlas o procesarlas.
- Inferencia local sin PyTorch: gracias a la exportación ONNX y a los SDK de Python y JavaScript, el modelo puede desplegarse en entornos CPU o GPU NVIDIA sin dependencias de Transformers, integrándose en servicios Node.js o backends Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo incluye una validación de la exportación ONNX frente al modelo nativo:

| Variante | Dispositivo | Peticiones | Resultado |
|---|---|---|---|
| fp32 | CPU | 13 recetas del Cookbook (texto, imagen, fotogramas de vídeo), 215 números | Acuerdo de decisión 100,00 %; MAE de probabilidad 1,2e-05, máximo 0,00016 |
| q8-mlp | CPU | 13 recetas del Cookbook (texto, imagen, fotogramas de vídeo), 215 números | Acuerdo de decisión 100,00 %; MAE de probabilidad 0,00054, máximo 0,0076 |
| cuda-fp16 | NVIDIA H200, CUDA | Peticiones de texto, imagen y bbox, 44 números | Acuerdo de decisión 100,00 %; MAE de probabilidad 3,8e-05, máximo 0,00023; error máximo de caja 0,0002 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los tamaños de descarga de cada variante son 18,28 GB (fp32), 11,77 GB (q8-mlp) y 9,87 GB (cuda-fp16), que incluyen el grafo de visión.
- GPU recomendadas: NVIDIA con soporte CUDA mediante `CUDAExecutionProvider`; la validación se realizó en una NVIDIA H200. No se especifican requisitos mínimos de GPU.
- Cabe en GPU de consumo: no disponible; no se indica compatibilidad con RTX 4090 u otras GPU de consumo, y el tamaño de las variantes (9,87–18,28 GB) sugiere que las variantes CUDA podrían requerir GPU de gama alta.
- Opciones de despliegue: ONNX Runtime mediante el SDK de Python (`valen-sdk[onnx]` o `valen-sdk[cuda]`, versión 0.5.1) o el SDK de JavaScript (`@valen-team/sdk` 0.4.0 con `onnxruntime-node` 1.30.0). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base es Qwen/Qwen3.5-4B (4B parámetros), pero no se han publicado métricas comparativas frente a él ni frente a otros modelos de decisión multimodal.

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Valen-Decision-1.5-4B-ONNX | 4B | No disponible | Apache 2.0 | ONNX | Modelo de decisión multimodal con salida estructurada y bbox |
| Qwen/Qwen3.5-4B | 4B | No disponible | No disponible | No disponible | Modelo base; no es un modelo de decisión |
| Otros modelos de decisión multimodal | No disponible | No disponible | No disponible | No disponible | No se han identificado alternativas comparables en la información disponible |

## Limitaciones y advertencias

- Los datos de entrenamiento no son públicos, lo que impide auditar sesgos y composición del dataset.
- No se especifican los idiomas soportados; el rendimiento multilingüe es desconocido.
- No se indica la longitud de contexto, por lo que no se puede garantizar el comportamiento con entradas largas.
- Riesgo de alucinación en probabilidades: aunque el modelo devuelve valores calibrados, no se documentan políticas de incertidumbre más allá de las del Cookbook; conviene aplicar umbrales y revisión humana en decisiones críticas.
- El modelo no genera texto libre ni mantiene conversaciones; no debe usarse como chatbot ni como modelo de propósito general.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B puede tener condiciones adicionales que no se detallan en la información disponible.
- El repositorio ocupa 48,9 GB y las variantes individuales entre 9,87 y 18,28 GB, lo que exige planificación de almacenamiento y ancho de banda.
- La validación de la exportación ONNX se limita a 13 recetas del Cookbook y 44–215 números según la variante; no constituye una evaluación exhaustiva de precisión.
- No hay datos de latencia ni throughput en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B-ONNX
- Modelo nativo: https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- API y demo web: https://valen-team.github.io/
- Playground Space: https://huggingface.co/spaces/Valen-Team/Valen-API
- Código de entrenamiento: https://github.com/Valen-Team/Valen
- SDK de Python: https://github.com/valen-team/valen-sdk-python
- SDK de JavaScript: https://github.com/valen-team/valen-sdk-js
- Guía ONNX: https://valen-team.github.io/docs/valen/onnx/
- Preguntas bbox: https://valen-team.github.io/docs/valen/onnx/#bbox-questions
- Cookbook: https://valen-team.github.io/cookbook/
- API basics: https://valen-team.github.io/cookbook/api-quickstart/
- Inferencia local: https://valen-team.github.io/cookbook/local-inference/
- Enrutado de tickets: https://valen-team.github.io/cookbook/ticket-routing/
- Cribado de imágenes de producto: https://valen-team.github.io/cookbook/product-screening/
- Etiquetado de vídeo: https://valen-team.github.io/cookbook/video-tagging/
- Paper (arXiv): https://arxiv.org/abs/2612.19976
