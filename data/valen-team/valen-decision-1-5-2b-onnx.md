# Valen-Team/Valen-Decision-1.5-2B-ONNX

## Resumen

Valen-Decision-1.5-2B-ONNX es la exportación a ONNX Runtime de Valen-Decision-1.5-2B, un modelo de la familia Valen-Decision orientado a la toma de decisiones estructurada sobre entradas multimodales (texto, imagen y fotogramas de vídeo). Lo desarrolla Valen-Team y se construye sobre el modelo base Qwen/Qwen3.5-2B, con arquitectura de tipo transformer y aproximadamente 2.000 millones de parámetros. Su propósito no es la generación libre de texto, sino responder preguntas tipadas (predicados booleanos con probabilidad, elección entre opciones, puntuaciones y localización de objetos mediante bounding boxes) sobre una entrada dada.

El modelo es relevante porque cubre un nicho poco habitual: en lugar de un chatbot generalista, expone una interfaz de decisión con salida estructurada y tipada, lo que facilita integrarlo en pipelines de clasificación, enrutamiento de tickets, control de calidad de imágenes o etiquetado de vídeo sin necesidad de postprocesar texto libre. La variante ONNX elimina la dependencia de PyTorch y Transformers en inferencia, ejecutándose sobre ONNX Runtime en CPU o GPU NVIDIA mediante proveedores CUDA.

La ficha se centra en la variante ONNX publicada en Hugging Face, que incluye grafos separados para backbone, embedding, visión, decisión y grounding, con tres variantes de precisión (fp32, q8-mlp y cuda-fp16) y verificación de concordancia frente al modelo nativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-2B) con grafos ONNX separados: backbone, embedding, vision, decision y grounding |
| Parametros totales | ~2B (según el nombre del modelo y el modelo base Qwen/Qwen3.5-2B) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32 (FP32 completo), q8-mlp (MLP de solo peso en 8 bits, atención/embedding/visión/cabezas en FP32), cuda-fp16 (backbone y embedding en FP16, visión y cabezas en FP32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos bajo `onnx/`, con SHA256 en `valen_onnx.json`) |
| Libreria | transformers (etiquetado), inferencia mediante ONNX Runtime y SDK de Valen |
| Tamano del repositorio | 21,3 GB |
| Tamano de descarga por variante | fp32: 8,97 GB; q8-mlp: 6,36 GB; cuda-fp16: 5,20 GB |
| Modelo base | Qwen/Qwen3.5-2B |
| Pipeline | image-text-to-text |
| Fecha de creacion / actualizacion | 2026-11-04 / 2026-12-15 |
| Descargas / likes | 137 / 0 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se especializa en toma de decisiones estructurada. La exportación ONNX divide la inferencia en cinco grafos: backbone, embedding, vision, decision y grounding. El grafo de grounding responde preguntas de tipo `bbox`, devolviendo coordenadas `[x1, y1, x2, y2]`, un punto `[x, y]` y una confianza normalizados en el rango 0–1, en la misma petición que las preguntas de tipo predicado, elección y puntuación. El modelo admite además un mecanismo de estado compartido (`shared-state`) entre preguntas de una misma petición.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO. La model card indica explícitamente que los datos de entrenamiento de Valen-Decision-1.5 no son públicos. Se publica el código de entrenamiento en el repositorio de GitHub de Valen-Team para permitir el ajuste fino con datos propios. La validación de la exportación ONNX frente al modelo nativo en FP32 sobre CPU reporta una concordancia de decisión del 100,00 % en las tres variantes, con errores absolutos medios de probabilidad de 2,8e-05 (fp32), 0,00086 (q8-mlp) y 0,00018 (cuda-fp16), y un error máximo de caja de 0,00022 en cuda-fp16.

## Capacidades

- Clasificación de mensajes de cliente mediante preguntas de tipo predicado con salida de probabilidad.
- Verificación de imágenes frente a requisitos definidos en las instrucciones de la pregunta.
- Identificación de acciones en vídeo a partir de fotogramas.
- Preguntas de elección entre opciones y preguntas de puntuación (score).
- Localización de objetos en imagen mediante preguntas `bbox`, con bounding box, punto y confianza normalizados.
- Salida estructurada y tipada (image-text-to-typed-output), sin necesidad de parsear texto libre.
- Estado compartido entre preguntas de una misma petición.
- Entrada multimodal: texto, imagen y fotogramas de vídeo.
- Inferencia en CPU (variantes fp32 y q8-mlp) y en GPU NVIDIA mediante `CUDAExecutionProvider` (variante cuda-fp16).
- SDK oficial en Python y en JavaScript/Node.js, con descarga selectiva de la variante y caché reutilizable.
- No se documenta soporte de tool calling, modo de razonamiento explícito ni capacidades de audio en la información disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo responde preguntas de tipo predicado como "¿el cliente solicita un cambio de dirección?" y devuelve una probabilidad que puede alimentar reglas de asignación a colas o agentes. El Cookbook oficial incluye un tutorial específico de ticket routing.
- Clasificación de mensajes de atención al cliente: con preguntas de elección y puntuación se pueden etiquetar intenciones, urgencia o sentimiento sin postprocesar texto libre, lo que simplifica la integración en sistemas de ticketing.
- Cribado de imágenes de producto: mediante preguntas de predicado y `bbox` se comprueba si una imagen cumple requisitos (presencia de objeto, encuadre, elemento concreto) y se localiza el objeto relevante; el Cookbook incluye un tutorial de product-image screening.
- Etiquetado de vídeo: el modelo procesa fotogramas y responde preguntas sobre acciones presentes, lo que permite generar etiquetas estructuradas para catálogos o sistemas de moderación; hay un tutorial de video tagging en el Cookbook.
- Control de calidad en pipelines de visión por computador: las preguntas `bbox` devuelven caja, punto y confianza normalizados, útiles para validar detecciones o generar anotaciones preliminares antes de revisión humana.
- Despliegue en entornos sin PyTorch: la variante ONNX se ejecuta sobre ONNX Runtime con los SDK de Python o JavaScript, lo que facilita integrarla en servicios Node.js o en contenedores ligeros de CPU.
- Evaluación de cumplimiento de requisitos sobre documentos con imagen: combinando preguntas de predicado y de elección se puede verificar si una captura o foto cumple una lista de condiciones definidas por el negocio.
- Ajuste fino con datos propios: el código de entrenamiento publicado en GitHub permite adaptar el modelo a dominios específicos cuando las preguntas de decisión son muy particulares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye una validación de la exportación ONNX frente al modelo nativo en FP32 sobre CPU:

| Variante | Dispositivo | Peticiones | Resultado |
|---|---|---|---|
| `fp32` | CPU | 13 recetas del Cookbook (texto, imagen, fotogramas de vídeo), 215 números | Concordancia de decisión 100,00 %; MAE de probabilidad 2,8e-05, máximo 0,00057 |
| `q8-mlp` | CPU | 13 recetas del Cookbook (texto, imagen, fotogramas de vídeo), 215 números | Concordancia de decisión 100,00 %; MAE de probabilidad 0,00086, máximo 0,012 |
| `cuda-fp16` | NVIDIA H200, CUDA | Peticiones de texto, imagen y bbox, 44 números | Concordancia de decisión 100,00 %; MAE de probabilidad 0,00018, máximo 0,001; máximo de caja 0,00022 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; como referencia, el tamaño de descarga de cada variante es 8,97 GB (fp32), 6,36 GB (q8-mlp) y 5,20 GB (cuda-fp16), incluyendo el grafo de visión.
- GPU recomendadas: la model card valida `cuda-fp16` en una NVIDIA H200 con CUDA. No se especifican otras GPU probadas.
- Compatibilidad con GPU de consumo: no se documenta; el tamaño de la variante `cuda-fp16` (5,20 GB) es compatible en principio con GPU de consumo de gama alta, pero no hay validación publicada.
- Opciones de despliegue: ONNX Runtime con `CUDAExecutionProvider` o `CPUExecutionProvider`, a través del SDK de Python (`valen-sdk[onnx]==0.5.1` o `valen-sdk[cuda]==0.5.1`) o del SDK de JavaScript/Node.js (`@valen-team/sdk@0.4.0` con `onnxruntime-node@1.30.0`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la información proporcionada. Como referencia estructural, el modelo se construye sobre Qwen/Qwen3.5-2B, pero no se aportan métricas que permitan compararlos. La tabla siguiente recoge únicamente los datos disponibles:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Valen-Decision-1.5-2B-ONNX | ~2B | No disponible | Apache 2.0 | ONNX | Especializado en decisión estructurada multimodal |
| Valen-Decision-1.5-2B (nativo) | ~2B | No disponible | Apache 2.0 | No disponible | Modelo nativo del que deriva la exportación ONNX |
| Qwen/Qwen3.5-2B | ~2B | No disponible | No disponible | No disponible | Modelo base |

## Limitaciones y advertencias

- Los datos de entrenamiento de Valen-Decision-1.5 no son públicos, lo que limita la evaluación de sesgos y de cobertura de dominios.
- No se documentan sesgos conocidos ni tasas de alucinación; al tratarse de un modelo de decisión con salida tipada, el riesgo principal es de clasificación errónea o de confianza mal calibrada, no de generación libre.
- No se especifican los idiomas soportados; la ausencia de datos impide asumir multilingüismo.
- La longitud de contexto no está disponible, por lo que no se puede garantizar el comportamiento con entradas largas.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen/Qwen3.5-2B antes de un uso comercial en producción.
- La exportación ONNX requiere los SDK de Valen y no es directamente compatible con pipelines estándar de Transformers; la inferencia se realiza sobre ONNX Runtime.
- La validación publicada se limita a 13 recetas del Cookbook (215 números) y a 44 números en el caso de CUDA; no hay evaluación a gran escala.
- El repositorio ocupa 21,3 GB, aunque el SDK descarga solo la variante seleccionada.
- No se documenta soporte de tool calling ni de modo de razonamiento explícito, por lo que no debe asumirse para flujos de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B-ONNX
- Modelo nativo: https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B
- Paper (arXiv): https://arxiv.org/abs/2612.19976
- Paper en Hugging Face: https://huggingface.co/papers/2612.19976
- API y demo web: https://valen-team.github.io/
- Playground Space: https://huggingface.co/spaces/Valen-Team/Valen-API
- Codigo de entrenamiento: https://github.com/Valen-Team/Valen
- SDK de Python: https://github.com/valen-team/valen-sdk-python
- SDK de JavaScript: https://github.com/valen-team/valen-sdk-js
- Guia ONNX: https://valen-team.github.io/docs/valen/onnx/
- Cookbook: https://valen-team.github.io/cookbook/
- Cookbook: API basics: https://valen-team.github.io/cookbook/api-quickstart/
- Cookbook: inferencia local: https://valen-team.github.io/cookbook/local-inference/
- Cookbook: ticket routing: https://valen-team.github.io/cookbook/ticket-routing/
- Cookbook: product-image screening: https://valen-team.github.io/cookbook/product-screening/
- Cookbook: video tagging: https://valen-team.github.io/cookbook/
