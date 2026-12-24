# Valen-Team/Valen-Decision-1.5-27B-ONNX

## Resumen

Valen-Decision-1.5-27B-ONNX es la exportación a formato ONNX Runtime de Valen-Decision-1.5-27B, un modelo de decisión multimodal de 27B parámetros desarrollado por Valen-Team y derivado de Qwen/Qwen3.8-27B. Su propósito no es la generación libre de texto, sino la clasificación y la toma de decisiones estructuradas sobre entradas multimodales: mensajes de cliente, imágenes y vídeos, devolviendo respuestas tipadas (predicados booleanos con probabilidad, elecciones, puntuaciones y cajas delimitadoras normalizadas).

La relevancia de esta versión concreta reside en su empaquetado: se distribuye como grafos ONNX (backbone, embedding, visión, decisión y grounding) que se ejecutan sin PyTorch ni Transformers, mediante los SDK oficiales de Valen para Python y JavaScript. El repositorio ocupa 301,7 GB e incluye tres variantes de precisión (fp32, q8-mlp y cuda-fp16) con validación numérica frente al modelo nativo en FP32.

La arquitectura se etiqueta como `valen_qwen` (código personalizado, `custom_code`) y el modelo está publicado bajo licencia Apache 2.0, con pipeline `image-text-to-text` y soporte de salida estructurada y estado compartido (`shared-state`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `valen_qwen` (transformer multimodal con grafos separados de backbone, embedding, vision, decision y grounding; requiere `custom_code`) |
| Parametros totales | 27B (según nombre del modelo y base Qwen/Qwen3.8-27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (variante `fp32`), 8 bits weight-only en capas MLP con atención/embedding/visión/heads en FP32 (`q8-mlp`), FP16 en backbone y embedding con visión y heads en FP32 (`cuda-fp16`) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (grafos bajo `onnx/`, listados con SHA256 en `valen_onnx.json`) |

Tamaños de descarga por variante (sumando los ficheros listados en `valen_onnx.json`, incluido el grafo de visión):

| Variante | Uso | Precisión | Descarga |
|---|---|---|---:|
| `fp32` | CPU por defecto | FP32 en todo el modelo | 104,49 GB |
| `q8-mlp` | Descarga CPU reducida | MLP weight-only 8 bits; atención, embedding, visión y heads en FP32 | 55,29 GB |
| `cuda-fp16` | GPU NVIDIA vía `CUDAExecutionProvider` | Backbone y embedding en FP16; visión y heads en FP32 | 53,24 GB |

Tamaño total del repositorio: 301,7 GB.

## Arquitectura y entrenamiento

El modelo es una adaptación de Qwen/Qwen3.8-27B orientada a decisión estructurada en lugar de generación abierta. La exportación ONNX separa explícitamente cinco grafos —backbone, embedding, visión, decisión y grounding—, lo que permite ejecutar cada etapa con ONNX Runtime y seleccionar precisión por componente (por ejemplo, atención en FP32 y MLP en 8 bits en la variante `q8-mlp`).

La API expone preguntas tipadas: `predicate` (devuelve probabilidad de una condición), `choice`, `score` y `bbox` (que devuelve `bbox` `[x1, y1, x2, y2]`, `point` `[x, y]` y `confidence`, normalizados en el rango 0–1). Las preguntas de tipo `bbox` se resuelven en la misma petición que las de predicado, elección y puntuación mediante el grafo de grounding.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La model card indica explícitamente que los datos de entrenamiento de Valen-Decision-1.5 no son públicos. Se publica el código de entrenamiento en el repositorio de GitHub del proyecto para permitir el ajuste fino con datos propios. El modelo está asociado al artículo arXiv:2612.19976.

## Capacidades

- Clasificación de mensajes de cliente mediante preguntas de tipo `predicate` con probabilidad asociada.
- Verificación de imágenes frente a requisitos definidos por el usuario (preguntas de tipo `predicate` y `score` sobre entrada de imagen).
- Localización de objetos en imágenes: preguntas `bbox` que devuelven caja delimitadora, punto y confianza normalizados.
- Identificación de acciones en vídeos, según la descripción del autor.
- Salida estructurada y tipada (`structured-output`, `image-text-to-typed-output`), no texto libre.
- Estado compartido (`shared-state`) entre preguntas dentro de una misma petición.
- Preguntas de elección (`choice`) y puntuación (`score`) además de predicados y cajas.
- Ejecución sin PyTorch ni Transformers: inferencia sobre ONNX Runtime con SDK de Python y de JavaScript/Node.js.
- Soporte de proveedores de ejecución de ONNX Runtime: CPU y `CUDAExecutionProvider` (con opción `use_tf32`).
- Caché local de variantes: el SDK descarga solo la variante seleccionada y reutiliza la caché en ejecuciones posteriores.
- Uso offline documentado en la guía ONNX del proyecto.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo evalúa predicados como "¿el cliente solicita un cambio de dirección de entrega?" sobre el texto del ticket y devuelve una probabilidad, lo que permite dirigir el ticket a la cola adecuada con un umbral configurable. El Cookbook oficial incluye un tutorial específico de ticket routing.
- Clasificación de intenciones en atención al cliente: con preguntas `choice` se asignan mensajes entrantes a categorías predefinidas, y con `predicate` se detectan condiciones concretas (devolución, reclamación, cambio de dirección) sin generar texto libre.
- Cribado de imágenes de producto: el modelo comprueba si una imagen cumple requisitos definidos (fondo, presencia de objeto, calidad) mediante preguntas `predicate` y `score`, integrándose en un pipeline de moderación previo a la publicación. El Cookbook incluye el tutorial product-image screening.
- Etiquetado de vídeo: detección de acciones en vídeos para generar metadatos de catálogo o moderación, según el tutorial video tagging del Cookbook.
- Localización visual para automatización: las preguntas `bbox` devuelven coordenadas normalizadas 0–1, útiles para recortar regiones, señalar elementos en interfaces o alimentar pipelines de inspección visual.
- Despliegue en entorno Node.js: mediante `@valen-team/sdk` y `onnxruntime-node`, el modelo puede ejecutarse dentro de un servicio JavaScript sin pila Python, útil en backends ya existentes en Node.
- Ejecución en CPU sin GPU: la variante `q8-mlp` reduce la descarga a 55,29 GB y mantiene la atención, el embedding, la visión y las cabezas en FP32, permitiendo servir el modelo en infraestructura CPU con una pérdida numérica máxima documentada de 0,0006 en texto y bbox.
- Ajuste fino con datos propios: el código de entrenamiento publicado en GitHub permite adaptar Valen-Decision a dominios específicos cuando las preguntas del catálogo estándar no cubren las necesidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card únicamente incluye una validación numérica de las variantes ONNX frente al modelo nativo Valen-Decision-1.5-27B en FP32 sobre CPU, a partir de `validation.json`:

| Variante | Dispositivo | Peticiones | Resultado |
|---|---|---|---|
| `fp32` | CPU | Texto, imagen y bbox | Diferencia máxima: texto 1,3e-06, imagen 2,7e-07, bbox 2,6e-07 |
| `q8-mlp` | CPU | Texto, imagen y bbox | Diferencia máxima: texto 0,00058, imagen 1,1e-05, bbox 0,0006 |
| `cuda-fp16` | GPU NVIDIA, CUDA | Texto, imagen y bbox, 44 números | Concordancia de decisión 100,00 %; MAE de probabilidad 3e-05, máximo 0,00016; máximo en caja 0,0001 |

## Requisitos de hardware

- VRAM/almacenamiento para inferencia según variante: `fp32` 104,49 GB, `q8-mlp` 55,29 GB, `cuda-fp16` 53,24 GB de descarga. El repositorio completo ocupa 301,7 GB.
- GPU recomendadas: no se especifican modelos concretos en la información disponible. La variante `cuda-fp16` está pensada para GPU NVIDIA mediante `CUDAExecutionProvider`; el resto de variantes se ejecutan en CPU.
- GPU de consumo: no disponible. Con 53–104 GB de pesos por variante, no cabe en GPUs de consumo tipo RTX 4090 (24 GB) en una sola unidad según los tamaños publicados.
- Opciones de despliegue: ONNX Runtime con los SDK oficiales `valen-sdk[onnx]==0.5.1` (Python) o `@valen-team/sdk@0.4.0` (JavaScript/Node.js, junto con `onnxruntime-node@1.30.0`, `@huggingface/tokenizers@0.2.0`, `@huggingface/jinja@0.5.10` y `@huggingface/transformers@4.3.1`). Para GPU NVIDIA, extra `valen-sdk[cuda]==0.5.1` en un entorno separado.
- Latencia y throughput: no disponibles.
- Alternativa sin instalación: API gratuita y demo web del proyecto, más un Space de playground con variantes de 0.8B, 2B y 4B.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de contexto que permitan una comparativa cuantitativa fiable con alternativas. La referencia más directa es el propio modelo nativo del que deriva esta exportación:

| Modelo | Formato | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Valen-Decision-1.5-27B-ONNX | ONNX (3 variantes) | 27B | no disponible | apache-2.0 | Hugging Face, 68 descargas, 0 likes |
| Valen-Decision-1.5-27B (nativo) | no disponible | 27B | no disponible | no disponible | Hugging Face (referenciado en la model card) |
| Qwen/Qwen3.8-27B (modelo base) | no disponible | 27B | no disponible | no disponible | Hugging Face (referenciado como `base_model`) |

Otras alternativas de la misma categoría (clasificación multimodal con salida estructurada): no disponible.

## Limitaciones y advertencias

- El modelo está diseñado para responder preguntas tipadas, no para generación de texto libre; usarlo como chatbot general no es su caso de uso previsto.
- Los datos de entrenamiento de Valen-Decision-1.5 no son públicos, por lo que no se puede evaluar la composición del dataset ni los sesgos potenciales derivados de él.
- No se han publicado benchmarks estándar; el único dato de rendimiento disponible es la validación numérica de las variantes ONNX frente al modelo nativo, que mide fidelidad de la exportación, no calidad de las decisiones.
- Los idiomas soportados no están documentados; no hay garantía explícita de rendimiento multilingüe.
- La longitud de contexto no está documentada, lo que limita la planificación de cargas con entradas largas.
- El modelo requiere `custom_code` y los SDK propietarios de Valen para cargar los grafos ONNX; no es un checkpoint estándar de Transformers ni un GGUF para llama.cpp u Ollama.
- Los tamaños de descarga (53–104 GB por variante, 301,7 GB el repositorio) implican requisitos de almacenamiento y ancho de banda considerables.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.8-27B tiene su propia licencia, no documentada en la información disponible; conviene verificarla antes de un despliegue comercial.
- Las variantes `q8-mlp` y `cuda-fp16` introducen pequeñas diferencias numéricas frente al FP32 nativo (hasta 0,0006 en `q8-mlp`), relevantes si se usan umbrales de probabilidad muy ajustados.
- El repositorio tiene 68 descargas y 0 likes en el momento de la consulta, lo que indica una adopción todavía muy limitada y poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Valen-Team/Valen-Decision-1.5-27B-ONNX
- Modelo nativo Valen-Decision-1.5-27B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-27B
- Modelo base Qwen/Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Artículo arXiv: https://arxiv.org/abs/2612.19976
- Página del artículo en Hugging Face Papers: https://huggingface.co/papers/2612.19976
- API gratuita y demo web: https://valen-team.github.io/
- Playground Space (0.8B, 2B y 4B): https://huggingface.co/spaces/Valen-Team/Valen-API
- Código de entrenamiento: https://github.com/Valen-Team/Valen
- SDK de Python: https://github.com/valen-team/valen-sdk-python
- SDK de JavaScript: https://github.com/valen-team/valen-sdk-js
- Guía de ONNX: https://valen-team.github.io/docs/valen/onnx/
- Sección de preguntas bbox: https://valen-team.github.io/docs/valen/onnx/#bbox-questions
- Cookbook: https://valen-team.github.io/cookbook/
- Cookbook, API basics: https://valen-team.github.io/cookbook/api-quickstart/
- Cookbook, inferencia local: https://valen-team.github.io/cookbook/local-inference/
- Cookbook, enrutamiento de tickets: https://valen-team.github.io/cookbook/ticket-routing/
- Cookbook, cribado de imágenes de producto: https://valen-team.github.io/cookbook/product-screening/
- Cookbook, etiquetado de vídeo: https://valen-team.github.io/cookbook/video-tagging/
