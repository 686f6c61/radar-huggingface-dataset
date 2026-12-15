# Valen-Team/Valen-Decision-1.5-2B-ONNX

## Resumen

Valen-Decision-1.5-2B-ONNX es la exportación a ONNX Runtime del modelo Valen-Decision-1.5-2B, desarrollado por Valen-Team y construido sobre el modelo base Qwen/Qwen3.5-2B. No es un modelo generativo de texto al uso: está especializado en clasificación y decisión estructurada sobre entradas multimodales (texto, imagen y fotogramas de vídeo), devolviendo probabilidades para preguntas de tipo predicado, elección y puntuación, así como cajas delimitadoras (bbox) para preguntas de localización visual.

El modelo incorpora dos innovaciones técnicas destacables: atención bidireccional por bloques (block-bidirectional attention) y una cabeza de grounding para bbox, de modo que una única pasada hacia adelante resuelve todas las preguntas de una petición. La distribución en ONNX permite inferencia sin PyTorch ni Transformers, únicamente con ONNX Runtime, lo que facilita el despliegue en CPU y en GPU NVIDIA mediante el proveedor CUDA.

La relevancia actual del modelo radica en su enfoque de "decisión estructurada" con salida tipada y probabilística, orientado a pipelines de producción donde se necesita una señal calibrada y verificable (por ejemplo, enrutado de tickets o cribado de imágenes) en lugar de texto libre. El repositorio ocupa 21,3 GB e incluye tres variantes de precisión con tamaños de descarga entre 5,20 GB y 8,97 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-2B con atención bidireccional por bloques y cabeza de grounding para bbox; exportado a grafos ONNX (backbone, embedding, vision, decision y grounding) |
| Parametros totales | 2B (según el nombre del modelo; no se detalla desglose por componente) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 (variante `fp32`), 8-bit weight-only en capas MLP (variante `q8-mlp`), FP16 en backbone y embedding (variante `cuda-fp16`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos bajo `onnx/`, con SHA256 listados en `valen_onnx.json`) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-2B y añade atención bidireccional por bloques, lo que permite que el modelo procese la entrada de forma no estrictamente causal y devuelva, en una sola pasada, probabilidades para preguntas de tipo predicado, elección y puntuación, además de una caja delimitadora para cada pregunta de tipo bbox. La arquitectura se descompone en cinco grafos ONNX (backbone, embedding, vision, decision y grounding) que se cargan mediante los SDK oficiales de Python y JavaScript sobre ONNX Runtime.

Los datos de entrenamiento de Valen-Decision-1.5 no son públicos, por lo que no se dispone de información sobre el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El código de entrenamiento sí está publicado en el repositorio de GitHub de Valen-Team, lo que permite afinar el modelo con datos propios. La model card referencia el paper arXiv:2612.19976 como documentación técnica asociada.

## Capacidades

- Clasificación y decisión estructurada sobre texto: preguntas de tipo predicado, elección y puntuación con salida probabilística.
- Procesamiento multimodal: entradas de texto, imagen y fotogramas de vídeo en una misma petición.
- Localización visual mediante preguntas de tipo bbox, que devuelven `bbox` [x1, y1, x2, y2], `point` [x, y] y `confidence` normalizados en el rango 0–1.
- Salida tipada y estructurada (image-text-to-typed-output) apta para consumo programático.
- Soporte de estado compartido (shared-state) entre preguntas de una misma petición.
- Capacidad conversacional según los tags del repositorio.
- Inferencia sin PyTorch ni Transformers, únicamente con ONNX Runtime.
- No se documentan capacidades de generación de texto libre, tool calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Enrutado de tickets de soporte: el modelo evalúa preguntas de tipo predicado sobre el mensaje del cliente (por ejemplo, "¿solicita un cambio de dirección?") y devuelve probabilidades que alimentan reglas de enrutado o umbrales de confianza. El Cookbook oficial incluye un tutorial específico de ticket routing.
- Cribado de imágenes de producto: mediante preguntas de tipo predicado y elección sobre imágenes, se verifica si un producto cumple requisitos (fondo, encuadre, presencia de elementos) antes de publicarlo en catálogo; hay un tutorial dedicado de product-image screening.
- Etiquetado de vídeo: procesando fotogramas como entradas de imagen dentro de la misma petición, el modelo identifica acciones y eventos; el Cookbook incluye un tutorial de video tagging.
- Localización de objetos en imágenes: las preguntas de tipo bbox devuelven caja, punto y confianza normalizados, útiles para recortes automáticos, anotación asistida o verificación de presencia de un objeto descrito en lenguaje natural.
- Clasificación documental con umbral de confianza: al devolver probabilidades calibradas (con MAE frente a la versión nativa del orden de 1e-4 a 1e-3 según variante), permite aplicar políticas de incertidumbre y derivar casos dudosos a revisión humana.
- Despliegue en entornos sin GPU: la variante `q8-mlp` (6,36 GB de descarga) y la variante `fp32` (8,97 GB) ejecutan en CPU con ONNX Runtime, lo que habilita servicios de decisión en servidores sin acelerador.
- Integración en aplicaciones JavaScript/Node.js: el SDK `@valen-team/sdk` permite incorporar la decisión estructurada directamente en backends Node sin dependencias de Python.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K, etc.), pero sí una validación de equivalencia entre las variantes ONNX y el modelo nativo Valen-Decision-1.5-2B en FP32 sobre CPU, a partir de `validation.json`:

| Variante | Dispositivo | Peticiones | Resultado |
|---|---|---|---|
| `fp32` | CPU | 13 recetas del Cookbook (texto, imagen, fotogramas de vídeo), 215 números | Concordancia de decisión 100,00 %; MAE de probabilidad 2,8e-05, máximo 0,00057 |
| `q8-mlp` | CPU | 13 recetas del Cookbook (texto, imagen, fotogramas de vídeo), 215 números | Concordancia de decisión 100,00 %; MAE de probabilidad 0,00086, máximo 0,012 |
| `cuda-fp16` | NVIDIA H200, CUDA | Peticiones de texto, imagen y bbox, 44 números | Concordancia de decisión 100,00 %; MAE de probabilidad 0,00018, máximo 0,001; máximo de caja 0,00022 |

No se han publicado resultados de benchmarks comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se indica explícitamente; los tamaños de descarga de cada variante son 8,97 GB (`fp32`), 6,36 GB (`q8-mlp`) y 5,20 GB (`cuda-fp16`). La variante `cuda-fp16` está pensada para GPU NVIDIA mediante `CUDAExecutionProvider`.
- GPU recomendadas: la validación de `cuda-fp16` se realizó en una NVIDIA H200. No se especifican otras GPU probadas.
- Compatibilidad con GPU de consumo: no disponible. No se documenta si el modelo cabe en tarjetas como RTX 4090 o similares.
- Opciones de despliegue: ONNX Runtime (CPU y CUDAExecutionProvider), SDK de Python `valen-sdk` (extras `onnx` y `cuda`) y SDK de JavaScript `@valen-team/sdk` con `onnxruntime-node`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card indica que las variantes se compararon en precisión y concordancia, no en velocidad.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos alternativos en la información proporcionada. Como referencia estructural, el modelo se apoya en Qwen/Qwen3.5-2B como base, pero no se han publicado métricas que permitan comparar rendimiento, contexto o licencia frente a otros modelos de decisión multimodal.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Valen-Decision-1.5-2B-ONNX | 2B | No disponible | Apache 2.0 | Hugging Face (ONNX) |
| Valen-Decision-1.5 (nativo) | 2B | No disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | No disponible en la información | Hugging Face |
| Alternativas de decisión multimodal | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los datos de entrenamiento de Valen-Decision-1.5 no son públicos, lo que impide auditar sesgos, composición del dataset o cobertura idiomática.
- No se especifican los idiomas soportados; no hay garantía de rendimiento multilingüe más allá de lo que herede del modelo base.
- La longitud de contexto no está documentada, lo que dificulta dimensionar entradas largas en producción.
- El modelo está orientado a decisión estructurada, no a generación de texto libre; no debe emplearse como modelo conversacional general.
- Riesgo de alucinación en las probabilidades: aunque la salida es numérica y calibrada frente a la versión nativa, no se documentan métricas de calibración absoluta sobre datos externos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe verificarse por separado.
- El repositorio ocupa 21,3 GB, aunque el SDK descarga solo la variante seleccionada; conviene planificar el almacenamiento en caché.
- La validación publicada se limita a 13 recetas del Cookbook (215 números) y 44 números para `cuda-fp16`; la cobertura de pruebas es reducida.
- No se documentan requisitos mínimos de hardware ni latencias, por lo que el dimensionamiento en producción requiere pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B-ONNX
- Modelo nativo Valen-Decision-1.5-2B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B
- API gratuita y demo web: https://valen-team.github.io/
- Playground Space: https://huggingface.co/spaces/Valen-Team/Valen-API
- Código de entrenamiento (GitHub): https://github.com/Valen-Team/Valen
- SDK de Python: https://github.com/valen-team/valen-sdk-python
- SDK de JavaScript: https://github.com/valen-team/valen-sdk-js
- Guía ONNX: https://valen-team.github.io/docs/valen/onnx/
- Guía ONNX, sección bbox: https://valen-team.github.io/docs/valen/onnx/#bbox-questions
- Cookbook oficial: https://valen-team.github.io/cookbook/
- Cookbook, API basics: https://valen-team.github.io/cookbook/api-quickstart/
- Cookbook, inferencia local: https://valen-team.github.io/cookbook/local-inference/
- Cookbook, ticket routing: https://valen-team.github.io/cookbook/ticket-routing/
- Cookbook, product screening: https://valen-team.github.io/cookbook/product-screening/
- Cookbook, video tagging: https://valen-team.github.io/cookbook/video-tagging/
- Paper de referencia: arXiv:2612.19976
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
