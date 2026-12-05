# Valen-Team/Valen-Decision-1.5-9B-ONNX

## Resumen

Valen-Decision-1.5-9B-ONNX es la exportación a ONNX Runtime del modelo Valen-Decision-1.5-9B, desarrollado por Valen-Team. Se trata de un modelo especializado en toma de decisiones estructuradas sobre entradas multimodales (texto, imagen y fotogramas de vídeo): en lugar de generar texto libre, devuelve probabilidades y valores tipados para preguntas de tipo predicado, elección, puntuación y localización de objetos (bounding boxes). Deriva del modelo base Qwen/Qwen3.5-9B, sobre el que el equipo aplicó un ajuste específico para esta tarea.

El modelo resuelve un problema concreto: clasificar mensajes de clientes, verificar si imágenes cumplen requisitos y detectar acciones en vídeo, devolviendo salidas estructuradas y tipadas en una sola pasada hacia delante. Incorpora atención bidireccional por bloques y una cabeza de grounding para bounding boxes, lo que lo diferencia de un LLM generativo convencional.

Esta variante ONNX elimina la dependencia de PyTorch y Transformers en inferencia: se ejecuta sobre ONNX Runtime mediante los SDK oficiales de Python y JavaScript, con variantes fp32, q8-mlp (CPU) y cuda-fp16 (GPU NVIDIA). El repositorio ocupa 91,2 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5 con atención bidireccional por bloques y cabeza de grounding para bbox; exportado a grafos ONNX (backbone, embedding, vision, decision, grounding) |
| Parametros totales | 9B (según denominación del modelo base Qwen/Qwen3.5-9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (FP32 completo), q8-mlp (MLP con pesos de 8 bits, atención/embedding/visión/cabezas en FP32), cuda-fp16 (backbone y embedding en FP16, visión y cabezas en FP32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (ONNX Runtime); grafos listados con SHA256 en valen_onnx.json |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y añade dos modificaciones descritas en la model card: atención bidireccional por bloques y una cabeza de grounding para bounding boxes. Una única pasada hacia delante devuelve probabilidades para preguntas de tipo predicado, elección y puntuación, además de una caja delimitadora para cada pregunta de tipo bbox. La exportación ONNX se organiza en cinco grafos (backbone, embedding, vision, decision y grounding) y se ejecuta sin PyTorch ni Transformers.

Los datos de entrenamiento de Valen-Decision-1.5 no son públicos, según indica el autor. Tampoco se detalla el volumen de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El equipo publica el código de entrenamiento en GitHub para permitir el ajuste fino sobre datos propios.

## Capacidades

- Clasificación de mensajes de clientes mediante preguntas de tipo predicado (por ejemplo, si se solicita un cambio de dirección de entrega), devolviendo probabilidad.
- Preguntas de elección (choice) y de puntuación (score) con salida estructurada y tipada.
- Localización de objetos en imágenes mediante preguntas bbox: devuelve bbox [x1, y1, x2, y2], punto [x, y] y confianza, normalizados a 0–1.
- Procesamiento multimodal: texto, imagen y fotogramas de vídeo en la misma petición.
- Salida estructurada tipada (image-text-to-typed-output) en lugar de texto generativo libre.
- Soporte de estado compartido (shared-state) entre preguntas de una misma petición.
- Inferencia en CPU (fp32, q8-mlp) y en GPU NVIDIA vía CUDAExecutionProvider (cuda-fp16).
- SDK oficiales en Python y JavaScript/Node.js con descarga selectiva de variantes y caché.

## Casos de uso

- Enrutamiento de tickets de soporte: clasificar el mensaje del cliente con preguntas de predicado y elección para asignar el ticket al equipo correcto, como se documenta en el tutorial de ticket routing del Cookbook.
- Detección de solicitudes de cambio de dirección: el ejemplo oficial devuelve la probabilidad de que el cliente pida modificar la dirección de entrega, útil para automatizar flujos logísticos.
- Cribado de imágenes de producto: verificar si una imagen cumple requisitos (presencia de producto, encuadre, elementos esperados) mediante preguntas de predicado y puntuación, según el tutorial de product screening.
- Etiquetado de vídeo: identificar acciones en fotogramas de vídeo con preguntas de elección y predicado, como en el tutorial de video tagging.
- Localización de objetos en imágenes: responder preguntas bbox para obtener caja, punto y confianza, aplicable a inspección visual o anotación asistida.
- Moderación y evaluación de contenido visual: combinar preguntas de puntuación y predicado para asignar niveles de cumplimiento a imágenes.
- Despliegue en entornos sin PyTorch: usar la variante q8-mlp en CPU para servicios donde no se dispone de GPU ni de stack de Transformers.
- Clasificación por lotes en GPU: usar cuda-fp16 con CUDAExecutionProvider en servidores NVIDIA para procesar texto, imagen y bbox en una sola petición.

## Benchmarks y rendimiento

La model card incluye una validación de las variantes ONNX frente al modelo nativo en FP32 sobre CPU, según validation.json:

| Variante | Dispositivo | Peticiones | Resultado |
|---|---|---|---|
| fp32 | CPU | 13 recetas del Cookbook (texto, imagen, fotogramas de vídeo), 215 números | Acuerdo de decisión 100,00%; MAE de probabilidad 1,1e-06, máximo 1,9e-05 |
| q8-mlp | CPU | 13 recetas del Cookbook (texto, imagen, fotogramas de vídeo), 215 números | Acuerdo de decisión 100,00%; MAE de probabilidad 0,00054, máximo 0,013 |
| cuda-fp16 | NVIDIA H200, CUDA | Peticiones de texto, imagen y bbox, 44 números | Acuerdo de decisión 100,00%; MAE de probabilidad 0,00023, máximo 0,00098; caja máximo 0,0002 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: cuda-fp16 requiere aproximadamente 17,83 GB de descarga y espacio en GPU; fp32 (33,71 GB) y q8-mlp (19,81 GB) están pensados para CPU.
- GPU recomendadas: NVIDIA H200 validada en la model card; cualquier GPU NVIDIA compatible con CUDAExecutionProvider y suficiente memoria para la variante cuda-fp16.
- GPU de consumo: no se confirma compatibilidad con GPUs de consumo; la variante cuda-fp16 (17,83 GB) supera la VRAM de la mayoría de tarjetas consumer, por lo que no se garantiza que quepa en ellas.
- Opciones de despliegue: ONNX Runtime mediante valen-sdk (Python, extra onnx o cuda) o @valen-team/sdk (JavaScript/Node.js con onnxruntime-node); no requiere PyTorch ni Transformers.
- Latencia y throughput: no disponibles; la model card no publica cifras de latencia ni de peticiones por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| Valen-Decision-1.5-9B-ONNX | 9B | no disponible | Decisiones estructuradas multimodales (predicado, elección, puntuación, bbox) | Apache 2.0 | ONNX |
| Qwen/Qwen3.5-9B (modelo base) | 9B | no disponible | Generación de texto multimodal | no disponible | safetensors (habitual) |
| Valen-Decision-1.5-9B (nativo) | 9B | no disponible | Decisiones estructuradas multimodales | Apache 2.0 | no disponible |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en salidas estructuradas (probabilidades, elecciones, puntuaciones, bboxes); no está pensado como generador de texto libre.
- Los datos de entrenamiento no son públicos, lo que dificulta evaluar sesgos y cobertura.
- No se especifican los idiomas soportados; la validación mostrada usa entradas en inglés.
- No se publica la longitud de contexto, lo que limita la planificación de cargas con entradas largas.
- Riesgo de calibración imperfecta en las probabilidades: la variante q8-mlp presenta un error máximo de 0,013 frente al modelo nativo.
- La variante cuda-fp16 requiere una GPU NVIDIA con memoria suficiente (descarga de 17,83 GB); no se confirma funcionamiento en GPUs de consumo.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base Qwen3.5-9B antes de un uso comercial en producción.
- El repositorio ocupa 91,2 GB, por lo que el almacenamiento y la descarga selectiva de variantes son relevantes en despliegues.

## Enlaces

- Hugging Face: https://huggingface.co/Valen-Team/Valen-Decision-1.5-9B-ONNX
- Modelo nativo: https://huggingface.co/Valen-Team/Valen-Decision-1.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- API gratuita y demo web: https://valen-team.github.io/
- Playground Space: https://huggingface.co/spaces/Valen-Team/Valen-API
- Código de entrenamiento: https://github.com/Valen-Team/Valen
- SDK Python: https://github.com/valen-team/valen-sdk-python
- SDK JavaScript: https://github.com/valen-team/valen-sdk-js
- Guía ONNX: https://valen-team.github.io/docs/valen/onnx/
- Cookbook: https://valen-team.github.io/cookbook/
- Tutorial de enrutamiento de tickets: https://valen-team.github.io/cookbook/ticket-routing/
- Tutorial de cribado de imágenes de producto: https://valen-team.github.io/cookbook/product-screening/
- Tutorial de etiquetado de vídeo: https://valen-team.github.io/cookbook/video-tagging/
