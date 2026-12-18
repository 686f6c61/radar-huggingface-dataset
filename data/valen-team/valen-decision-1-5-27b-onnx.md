# Valen-Team/Valen-Decision-1.5-27B-ONNX

## Resumen

Valen-Decision-1.5-27B-ONNX es la exportación a ONNX Runtime del modelo Valen-Decision-1.5-27B, desarrollado por Valen-Team sobre el modelo base Qwen/Qwen3.8-27B. No es un modelo generativo al uso: está especializado en toma de decisiones estructurada, es decir, responde preguntas tipificadas (predicados booleanos, elección entre opciones, puntuaciones y localización de objetos mediante bounding boxes) sobre entradas de texto e imagen, devolviendo salidas tipadas con probabilidad o confianza asociada.

El modelo resuelve un problema concreto de producción: sustituir clasificadores ad-hoc y prompts frágiles por una interfaz única de "decisiones" con salida estructurada, aplicable a clasificación de mensajes de cliente, verificación de imágenes contra requisitos y etiquetado de acciones en vídeo. Su relevancia actual radica en que se distribuye como grafos ONNX (backbone, embedding, visión, decisión y grounding) que se ejecutan sin PyTorch ni Transformers, con variantes para CPU (FP32 y cuantización 8 bits solo en capas MLP) y para GPU NVIDIA (FP16).

El repositorio ocupa 301,7 GB e incluye tres variantes descargables de 104,49 GB (fp32), 55,29 GB (q8-mlp) y 53,24 GB (cuda-fp16). La licencia es Apache 2.0 y el modelo base es Qwen3.8-27B, de ahí el tamaño nominal de 27B parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.8-27B) con grafos ONNX separados: backbone, embedding, vision, decision y grounding |
| Parametros totales | 27B (según denominación del modelo base Qwen3.8-27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (variante fp32); 8-bit weight-only en capas MLP con atención, embedding, visión y cabezas en FP32 (variante q8-mlp); FP16 en backbone y embedding con visión y cabezas en FP32 (variante cuda-fp16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos bajo `onnx/`, listados con SHA256 en `valen_onnx.json`); el modelo nativo asociado se distribuye en formato transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B y se especializa mediante un pipeline de decisión con estado compartido ("shared-state") que produce salidas tipadas: preguntas de tipo predicado (probabilidad booleana), elección (selección entre opciones), puntuación (score) y bbox (coordenadas normalizadas 0–1 más punto y confianza). La exportación ONNX separa el grafo en backbone, embedding, visión, decisión y grounding, de modo que la inferencia se ejecuta íntegramente en ONNX Runtime sin dependencias de PyTorch ni de la librería Transformers.

No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La model card indica explícitamente que los datos de entrenamiento de Valen-Decision-1.5 no son públicos. Sí se publica el código de entrenamiento en el repositorio de GitHub del proyecto, lo que permite afinar el modelo sobre datos propios. La validación de las variantes ONNX frente al modelo nativo en FP32 sobre CPU reporta diferencias máximas de 1,3e-06 (texto), 2,7e-07 (imagen) y 2,6e-07 (bbox) para fp32; 0,00058, 1,1e-05 y 0,0006 para q8-mlp; y, en cuda-fp16 sobre NVIDIA H200, una concordancia de decisión del 100,00 % con MAE de probabilidad de 3e-05 (máximo 0,00016) y error máximo de caja de 0,0001.

## Capacidades

- Clasificación de mensajes de texto mediante preguntas de tipo predicado con probabilidad asociada.
- Verificación de imágenes frente a requisitos definidos por instrucciones en lenguaje natural.
- Localización de objetos en imágenes mediante preguntas de tipo bbox, con salida de coordenadas `[x1, y1, x2, y2]`, punto `[x, y]` y confianza normalizados a 0–1.
- Identificación de acciones en vídeo (etiquetado de vídeo).
- Salida estructurada y tipada (predicado, elección, puntuación, bbox) en una misma petición.
- Preguntas de elección entre opciones y de puntuación (score).
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`).
- Ejecución local mediante SDK de Python y de JavaScript/Node.js sobre ONNX Runtime, con caché de variantes.
- Soporte de proveedores de ejecución de ONNX Runtime, incluido `CUDAExecutionProvider` para GPU NVIDIA.
- No se documentan capacidades de generación libre de texto, tool calling, agentes ni modo de razonamiento extendido; el modelo está orientado a decisión estructurada, no a generación conversacional abierta.

## Casos de uso

- Enrutado de tickets de soporte: el modelo evalúa predicados como "¿el cliente solicita un cambio de dirección?" sobre el texto del ticket y devuelve una probabilidad, lo que permite dirigir la conversación al flujo adecuado sin un clasificador entrenado a medida.
- Clasificación de intenciones en atención al cliente: preguntas de tipo elección entre categorías predefinidas (devolución, reclamación, consulta de pedido) con salida estructurada lista para consumir por un sistema de gestión.
- Cribado de imágenes de producto: verificación de que una imagen cumple requisitos (fondo blanco, producto completo visible, ausencia de marcas de agua) mediante preguntas de predicado sobre la imagen.
- Localización de elementos en imagen: preguntas de tipo bbox para obtener coordenadas normalizadas de un objeto descrito por instrucciones, útil en pipelines de recorte automático, moderación o anotación asistida.
- Etiquetado de acciones en vídeo: identificación de acciones concretas en secuencias de vídeo para indexación, búsqueda o generación de metadatos.
- Moderación de contenido multimodal: combinación de preguntas de predicado sobre texto e imagen en una misma petición para decidir si un contenido requiere revisión humana.
- Automatización de control de calidad en líneas de inspección: verificación de imágenes industriales contra criterios descritos en lenguaje natural, con umbral de probabilidad configurable por el integrador.
- Despliegue en entornos sin PyTorch: integración en servicios Node.js o Python que solo disponen de ONNX Runtime, usando la variante q8-mlp para reducir la descarga a 55,29 GB en CPU o cuda-fp16 (53,24 GB) en GPU NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única comparación numérica publicada es la validación de las variantes ONNX frente al modelo nativo en FP32 sobre CPU:

| Variante | Dispositivo | Peticiones | Resultado |
|---|---|---|---|
| fp32 | CPU | Texto, imagen y bbox | Diferencia máxima: texto 1,3e-06; imagen 2,7e-07; bbox 2,6e-07 |
| q8-mlp | CPU | Texto, imagen y bbox | Diferencia máxima: texto 0,00058; imagen 1,1e-05; bbox 0,0006 |
| cuda-fp16 | NVIDIA H200, CUDA | Texto, imagen y bbox (44 números) | Concordancia de decisión 100,00 %; MAE de probabilidad 3e-05 (máx. 0,00016); error máximo de caja 0,0001 |

No se proporcionan cifras de latencia ni de throughput.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: la variante fp32 requiere 104,49 GB de descarga y ejecuta en CPU; q8-mlp requiere 55,29 GB (pesos MLP en 8 bits, resto en FP32); cuda-fp16 requiere 53,24 GB y está pensada para GPU NVIDIA con `CUDAExecutionProvider`.
- GPU recomendadas: la validación de cuda-fp16 se realizó sobre NVIDIA H200. No se especifican requisitos mínimos de VRAM para otras GPU.
- GPU de consumo: no se documenta compatibilidad con GPU de consumo (RTX 4090 u otras); el tamaño de las variantes (más de 50 GB) hace inviable su carga completa en GPU de consumo sin cuantización adicional no publicada.
- Opciones de despliegue: ONNX Runtime mediante el SDK de Python (`valen-sdk[onnx]==0.5.1` o `valen-sdk[cuda]==0.5.1`) y el SDK de JavaScript/Node.js (`@valen-team/sdk@0.4.0` con `onnxruntime-node@1.30.0`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota de despliegue: el SDK descarga solo la variante seleccionada y reutiliza la caché en ejecuciones posteriores; existe guía de uso offline.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. La comparación más directa disponible es con el propio modelo nativo Valen-Decision-1.5-27B, del que esta exportación ONNX es una conversión con diferencias numéricas mínimas verificadas (véase la tabla de validación). Como alternativas de la misma categoría (clasificación y decisión multimodal estructurada) no se han identificado modelos comparables documentados en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Valen-Decision-1.5-27B-ONNX | 27B | no disponible | Apache 2.0 | ONNX | Hugging Face, SDK Python y JS |
| Valen-Decision-1.5-27B (nativo) | 27B | no disponible | Apache 2.0 | transformers | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los datos de entrenamiento de Valen-Decision-1.5 no son públicos, lo que impide auditar la composición del dataset y los posibles sesgos heredados de Qwen3.8-27B.
- El modelo está diseñado para responder preguntas tipificadas (predicado, elección, puntuación, bbox); no debe usarse como modelo generativo de texto libre ni como asistente conversacional.
- No se documentan idiomas soportados; la cobertura multilingüe no está garantizada y debe validarse antes de usarlo en producción con idiomas distintos del inglés.
- No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros), por lo que no hay evidencia pública de rendimiento frente a alternativas.
- El tamaño de las variantes (más de 50 GB) limita el despliegue a servidores con CPU de gran capacidad de memoria o GPU NVIDIA de gama alta; no hay variante cuantizada para GPU de consumo.
- La variante q8-mlp introduce diferencias numéricas de hasta 0,0006 en bbox y 0,00058 en texto frente al modelo nativo; conviene fijar umbrales de decisión con margen si se usa esta variante.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B y la exportación ONNX deben verificarse contra sus respectivas condiciones; la información disponible no detalla restricciones adicionales.
- El repositorio tiene 70 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.
- La model card menciona una API gratuita y un playground Space con modelos de 0.8B, 2B y 4B; no se detallan límites de uso ni condiciones de servicio de esos servicios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Valen-Team/Valen-Decision-1.5-27B-ONNX
- Modelo nativo: https://huggingface.co/Valen-Team/Valen-Decision-1.5-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Artículo arXiv: https://arxiv.org/abs/2612.19976
- HF Daily Paper: https://huggingface.co/papers/2612.19976
- API y demo web: https://valen-team.github.io/
- Playground Space: https://huggingface.co/spaces/Valen-Team/Valen-API
- Código de entrenamiento: https://github.com/Valen-Team/Valen
- SDK Python: https://github.com/valen-team/valen-sdk-python
- SDK JavaScript: https://github.com/valen-team/valen-sdk-js
- Guía ONNX: https://valen-team.github.io/docs/valen/onnx/
- Guía de preguntas bbox: https://valen-team.github.io/docs/valen/onnx/#bbox-questions
- Cookbook: https://valen-team.github.io/cookbook/
- Cookbook, inicio rápido de API: https://valen-team.github.io/cookbook/api-quickstart/
- Cookbook, inferencia local: https://valen-team.github.io/cookbook/local-inference/
- Cookbook, enrutado de tickets: https://valen-team.github.io/cookbook/ticket-routing/
- Cookbook, cribado de imágenes de producto: https://valen-team.github.io/cookbook/product-screening/
- Cookbook, etiquetado de vídeo: https://valen-team.github.io/cookbook/video-tagging/
