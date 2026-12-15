# Valen-Team/Valen-Decision-1.5-0.8B-ONNX

## Resumen

Valen-Decision-1.5-0.8B-ONNX es la exportación a ONNX Runtime del modelo Valen-Decision-1.5-0.8B, desarrollado por Valen-Team y construido sobre el backbone Qwen/Qwen3.5-0.8B. No es un modelo generativo de texto al uso: está especializado en toma de decisiones estructurada, es decir, responde preguntas tipadas (predicados booleanos, elecciones, puntuaciones y localización de objetos con bbox) sobre entradas multimodales de texto, imagen y fotogramas de vídeo. El resultado es una salida estructurada con probabilidades y confianza, no texto libre.

El modelo resuelve tareas de clasificación y verificación que normalmente requieren pipelines ad hoc: comprobar si un mensaje de cliente pide un cambio de dirección, validar si una imagen cumple unos requisitos o identificar acciones en vídeo. Con 0,8B parámetros y licencia Apache 2.0, está pensado para ejecutarse en CPU, GPU NVIDIA o incluso en navegador vía WebGPU, sin depender de PyTorch ni de Transformers en inferencia.

Su relevancia actual radica en el formato de distribución: cuatro variantes ONNX cuantizadas (fp32, q8-mlp, cuda-fp16 y web-portable) con SDK oficial en Python y JavaScript, lo que facilita el despliegue en entornos de producción ligeros y en el cliente. El repositorio ocupa 10,4 GB e incluye grafos separados de backbone, embedding, visión, decisión y grounding.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Qwen3.5 (transformer) con cabezas de decisión y grounding; exportado a grafos ONNX Runtime |
| Parametros totales | 0,8B (según el nombre del modelo; no se detalla desglose) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32, q8-mlp (MLP en 8 bits weight-only), FP16 (cuda-fp16), mixto FP16/FP32 (web-portable) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos separados: backbone, embedding, vision, decision, grounding) |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen/Qwen3.5-0.8B y añade cabezas específicas para producir salidas tipadas: predicados (probabilidad booleana), elecciones, puntuaciones y preguntas de tipo bbox que devuelven coordenadas `[x1, y1, x2, y2]`, punto `[x, y]` y confianza normalizados entre 0 y 1. La exportación ONNX separa el grafo de visión, el de embedding, el de decisión y el de grounding, de modo que una misma petición puede combinar preguntas de texto, imagen y localización espacial.

No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card indica explícitamente que los datos de entrenamiento de Valen-Decision-1.5 no son públicos. Sí se publica el código de entrenamiento en el repositorio de GitHub de Valen-Team, lo que permite afinar el modelo con datos propios. Se referencia el paper arXiv:2612.19976 como documentación técnica asociada.

## Capacidades

- Clasificación de mensajes de cliente mediante preguntas de tipo predicado con probabilidad asociada.
- Verificación de imágenes contra requisitos definidos en lenguaje natural.
- Identificación de acciones en vídeo a partir de fotogramas.
- Preguntas de tipo elección y puntuación, además de predicados booleanos.
- Localización de objetos en imagen mediante preguntas bbox con coordenadas y confianza normalizadas.
- Salida estructurada y tipada, adecuada para integrarse en lógica de negocio sin postprocesado de texto libre.
- Procesamiento multimodal de texto, imagen y vídeo (fotogramas) en una misma petición.
- Ejecución en CPU, GPU NVIDIA (CUDAExecutionProvider) y navegador (WebGPU) mediante ONNX Runtime.
- SDK oficial en Python (`valen-sdk`) y JavaScript (`@valen-team/sdk`), con caché de variantes descargadas.
- No se documenta soporte de tool calling, agentes multi-paso ni modo de razonamiento explícito.

## Casos de uso

- Clasificación de solicitudes de atención al cliente: el modelo evalúa predicados como "¿el cliente pide un cambio de dirección?" y devuelve una probabilidad que puede enrutar el ticket al departamento correspondiente sin generar texto.
- Validación automática de imágenes en flujos de subida: comprobar si una foto cumple requisitos (por ejemplo, presencia de un objeto concreto o calidad mínima) antes de aceptarla en un formulario o marketplace.
- Localización de objetos en imagen para recortes automáticos: las preguntas bbox devuelven coordenadas normalizadas y confianza, útiles para generar miniaturas o regiones de interés en pipelines de visión.
- Análisis de vídeo por fotogramas: identificar acciones o eventos concretos en secuencias extraídas de vídeo, con salidas estructuradas aptas para indexación o alertas.
- Enrutado de intenciones en asistentes conversacionales: sustituir clasificadores ligeros por un modelo multimodal que evalúe varias preguntas tipadas en una sola petición.
- Ejecución en navegador para demos y herramientas internas: la variante `web-portable` con WebGPU permite clasificar texto e imagen en el cliente sin enviar datos a un servidor.
- Despliegue en CPU para entornos sin GPU: las variantes `fp32` y `q8-mlp` están pensadas para inferencia en CPU con ONNX Runtime, reduciendo la huella de infraestructura.
- Filtrado y moderación de contenido estructurado: preguntas de tipo puntuación o predicado permiten asignar niveles de riesgo o cumplimiento a entradas de texto e imagen.

## Benchmarks y rendimiento

La model card publica una validación de fidelidad de las variantes ONNX frente al modelo nativo Valen-Decision-1.5-0.8B en FP32 sobre CPU, no benchmarks académicos estándar:

| Variante | Dispositivo | Peticiones | Resultado |
|---|---|---|---|
| `fp32` | CPU | 13 recetas Cookbook (texto, imagen, fotogramas de vídeo), 216 números | Concordancia de decisión 100,00 %; MAE de probabilidad 4,5e-05, máximo 0,0032 |
| `q8-mlp` | CPU | 13 recetas Cookbook (texto, imagen, fotogramas de vídeo), 216 números | Concordancia de decisión 98,39 %; MAE de probabilidad 0,002, máximo 0,028 |
| `cuda-fp16` | NVIDIA H200, CUDA | Peticiones de texto, imagen y bbox, 44 números | Concordancia de decisión 100,00 %; MAE de probabilidad 5,9e-05, máximo 0,00032; caja máximo 0,0002 |
| `web-portable` | CPU | Peticiones de texto, imagen y bbox, 44 números | Concordancia de decisión 100,00 %; MAE de probabilidad 0,00019, máximo 0,001; caja máximo 0,0002 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Tamaño de descarga por variante: `fp32` 3,52 GB (CPU por defecto), `q8-mlp` 2,76 GB (CPU, menor descarga), `cuda-fp16` 2,01 GB (GPU NVIDIA), `web-portable` 2,46 GB (navegador WebGPU). Los tamaños incluyen el grafo de visión.
- VRAM estimada: no se especifica de forma explícita; con 0,8B parámetros y pesos FP16 (variante `cuda-fp16`, 2,01 GB en disco) el modelo cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: la validación oficial se realizó en NVIDIA H200 con `CUDAExecutionProvider`; por tamaño, cualquier RTX con soporte CUDA debería ser suficiente, aunque no hay cifras publicadas para consumer GPU.
- Cabe en GPU consumer: sí, por tamaño de pesos (2,01 GB en `cuda-fp16`); no se publican requisitos mínimos verificados.
- Despliegue: ONNX Runtime con SDK de Python (`valen-sdk[onnx]` o `valen-sdk[cuda]`, versión 0.5.1) o JavaScript (`@valen-team/sdk` 0.4.0 con `onnxruntime-node` 1.30.0); en navegador, `onnxruntime-web` 1.31.0-dev con WebGPU. No requiere PyTorch ni Transformers en inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de alternativas comparables en la información proporcionada. Como referencia estructural, el modelo se apoya en Qwen/Qwen3.5-0.8B, pero no se han publicado comparativas con otros modelos de decisión estructurada o clasificadores multimodales.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Valen-Decision-1.5-0.8B-ONNX | 0,8B | No disponible | Apache 2.0 | ONNX | Decisión estructurada multimodal, 4 variantes |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | No disponible | No disponible | No disponible | Backbone subyacente; no especializado en decisión |
| Alternativas de clasificación multimodal | No disponible | No disponible | No disponible | No disponible | No se han identificado comparables en la información disponible |

## Limitaciones y advertencias

- Los datos de entrenamiento no son públicos, lo que impide auditar la composición del dataset y los posibles sesgos.
- No se documentan idiomas soportados; el comportamiento multilingüe no está garantizado.
- No se especifica la longitud de contexto, un dato crítico para entradas largas o vídeos con muchos fotogramas.
- El modelo produce probabilidades y coordenadas, no texto; no debe usarse como generador conversacional.
- La variante `q8-mlp` reduce la concordancia de decisión al 98,39 % frente al 100 % de las demás, con un error máximo de probabilidad de 0,028; conviene tenerlo en cuenta en decisiones sensibles.
- La variante `web-portable` requiere una versión de desarrollo de `onnxruntime-web` (1.31.0-dev), lo que implica riesgo de inestabilidad en producción.
- Aunque la licencia es Apache 2.0, no se detallan restricciones adicionales de uso comercial en la información disponible.
- No se han publicado benchmarks estándar ni comparativas con modelos alternativos, lo que dificulta evaluar su rendimiento relativo.
- El repositorio ocupa 10,4 GB pese a que cada variante pesa entre 2 y 3,5 GB, debido a que incluye todas las variantes y grafos; el SDK descarga solo la variante seleccionada.

## Enlaces

- Hugging Face: https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B-ONNX
- Modelo nativo: https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B
- API y demo web: https://valen-team.github.io/
- Playground Space: https://huggingface.co/spaces/Valen-Team/Valen-API
- Código de entrenamiento: https://github.com/Valen-Team/Valen
- SDK Python: https://github.com/valen-team/valen-sdk-python
- SDK JavaScript: https://github.com/valen-team/valen-sdk-js
- Ejemplo Vite en navegador: https://github.com/valen-team/valen-sdk-js/tree/main/examples/browser
- Guía ONNX: https://valen-team.github.io/docs/valen/onnx/
- Preguntas bbox: https://valen-team.github.io/docs/valen/onnx/#bbox-questions
- Cookbook: https://valen-team.github.io/cookbook/
- Paper: arXiv:2612.19976
