# Valen-Team/Valen-Decision-1.5-27B-ONNX

## Resumen

Valen-Decision-1.5-27B-ONNX es la exportación a ONNX Runtime del modelo Valen-Decision-1.5-27B, desarrollado por Valen-Team sobre el modelo base Qwen/Qwen3.8-27B. No es un modelo generativo de texto al uso: está especializado en toma de decisiones estructurada, es decir, responde a preguntas tipificadas (predicados booleanos, elección entre opciones, puntuaciones y localización de objetos mediante bounding boxes) sobre entradas multimodales de texto e imagen, devolviendo salidas tipadas con probabilidades en una sola pasada.

El modelo cubre tres tipos de tarea principales: clasificación de mensajes de cliente, verificación de imágenes contra requisitos y detección de acciones en vídeo. Su relevancia práctica radica en que sustituye pipelines de clasificación ad hoc por un único modelo multimodal con salida estructurada y probabilística, y en que la exportación ONNX permite inferencia sin PyTorch ni Transformers, con variantes para CPU (FP32 y cuantización 8 bits en capas MLP) y para GPU NVIDIA (FP16).

La arquitectura se basa en el backbone Qwen3.8-27B con atención bidireccional por bloques y una cabeza de grounding para bounding boxes. La información pública no detalla el número de parámetros activos ni la longitud de contexto, y no se han publicado resultados de benchmarks estándar en la documentación disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone Qwen3.8-27B) con atención bidireccional por bloques y cabeza de grounding para bbox |
| Parametros totales | 27B (según nomenclatura del modelo y modelo base Qwen/Qwen3.8-27B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 (variante `fp32`), 8-bit weight-only en capas MLP (variante `q8-mlp`), FP16 en backbone y embedding (variante `cuda-fp16`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos backbone, embedding, vision, decision y grounding bajo `onnx/`, con SHA256 en `valen_onnx.json`) |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen/Qwen3.8-27B y añade dos elementos propios: atención bidireccional por bloques (block-bidirectional attention) y una cabeza de grounding para bounding boxes. En una única pasada hacia delante, el modelo devuelve probabilidades para preguntas de tipo predicate, choice y score, además de una caja delimitadora para cada pregunta de tipo bbox. La exportación ONNX separa los grafos de backbone, embedding, visión, decisión y grounding, lo que permite ejecutar la inferencia con ONNX Runtime sin depender de PyTorch ni de Transformers.

Los datos de entrenamiento de Valen-Decision-1.5 no son públicos según la model card. El código de entrenamiento sí está disponible en el repositorio de GitHub del proyecto, lo que permite afinar el modelo sobre datos propios. No se documenta en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Clasificación de mensajes de cliente mediante preguntas de tipo predicate (sí/no con probabilidad), choice (elección entre opciones) y score (puntuación).
- Verificación de imágenes contra requisitos definidos en lenguaje natural.
- Localización de objetos en imagen mediante preguntas de tipo bbox, que devuelven `bbox` [x1, y1, x2, y2], `point` [x, y] y `confidence`, normalizados en el rango 0-1.
- Identificación de acciones en vídeo (según la descripción del proyecto).
- Salida estructurada y tipada con probabilidades por pregunta, apta para umbrales y políticas de incertidumbre.
- Procesamiento multimodal texto-imagen en una misma petición, combinando preguntas de predicate, choice, score y bbox.
- Soporte de inferencia en CPU (FP32 y q8-mlp) y en GPU NVIDIA vía `CUDAExecutionProvider` (cuda-fp16).
- SDK oficial en Python (`valen-sdk`) y JavaScript/Node.js (`@valen-team/sdk`).
- No se documenta soporte de tool calling, agentes multi-paso, modo thinking ni generación libre de texto.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo evalúa preguntas predicate sobre el mensaje del cliente (por ejemplo, "¿solicita un cambio de dirección de entrega?") y devuelve una probabilidad que alimenta reglas de asignación a departamentos o colas, tal como se muestra en el ejemplo oficial del SDK.
- Clasificación de solicitudes de clientes en atención al cliente: preguntas choice y score permiten categorizar la intención y medir urgencia o sentimiento en una sola pasada, con salida estructurada lista para integrar en un CRM.
- Cribado de imágenes de producto: el modelo comprueba si una imagen cumple requisitos definidos en lenguaje natural (fondo, presencia de elementos, calidad) mediante preguntas predicate y bbox, adecuado para marketplaces que validan listados automáticamente.
- Localización de objetos en imágenes: las preguntas bbox devuelven caja, punto y confianza normalizados, útiles para recorte automático, verificación de encuadre o anotación asistida.
- Etiquetado de vídeo: identificación de acciones en vídeo para indexación, moderación o generación de metadatos, según el tutorial de video tagging del Cookbook oficial.
- Despliegue en entornos sin PyTorch: la exportación ONNX con variantes CPU (fp32, q8-mlp) permite ejecutar el modelo en infraestructura estándar con ONNX Runtime, sin pila de Transformers, útil en entornos restringidos o de borde con CPU.
- Inferencia en GPU NVIDIA en producción: la variante cuda-fp16, validada en H200 con acuerdo de decisión del 100 % frente al modelo nativo en FP32, sirve para servir peticiones multimodales con baja desviación numérica.
- Fine-tuning sobre datos propios: el código de entrenamiento público en GitHub permite adaptar el modelo a dominios específicos de clasificación o grounding.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye una validación numérica de las variantes ONNX frente al modelo nativo Valen-Decision-1.5-27B en FP32 sobre CPU:

| Variante | Dispositivo | Peticiones | Resultado |
|---|---|---|---|
| `fp32` | CPU | Texto, imagen y bbox | Diferencia máxima: texto 1.3e-06, imagen 2.7e-07, bbox 2.6e-07 |
| `q8-mlp` | CPU | Texto, imagen y bbox | Diferencia máxima: texto 0.00058, imagen 1.1e-05, bbox 0.0006 |
| `cuda-fp16` | NVIDIA H200, CUDA | Texto, imagen y bbox, 44 números | Acuerdo de decisión 100.00 %; MAE de probabilidad 3e-05, máximo 0.00016; máximo en caja 0.0001 |

## Requisitos de hardware

- Tamaño de descarga por variante (según `valen_onnx.json`, incluyendo el grafo de visión): `fp32` 104.49 GB, `q8-mlp` 55.29 GB, `cuda-fp16` 53.24 GB. El repositorio completo ocupa 301.7 GB.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de la variante `cuda-fp16` (53.24 GB de pesos), se requiere una GPU con al menos ~54 GB de VRAM para cargarla completa en FP16.
- GPU recomendadas: NVIDIA H200 (validada en la model card con `CUDAExecutionProvider`). No se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en GPUs de consumo (RTX 4090 con 24 GB) en la variante cuda-fp16 por tamaño de pesos; las variantes CPU (fp32, q8-mlp) están pensadas para ejecución en CPU, no en GPU de consumo.
- Opciones de despliegue: ONNX Runtime mediante el SDK oficial de Valen en Python (`valen-sdk[onnx]` o `valen-sdk[cuda]`) y en JavaScript/Node.js (`@valen-team/sdk` con `onnxruntime-node`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card no publica tiempos de inferencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. La comparación más directa disponible es con el propio modelo nativo del que deriva esta exportación:

| Modelo | Formato | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Valen-Decision-1.5-27B-ONNX | ONNX | 27B | No disponible | Apache 2.0 | Exportación ONNX; variantes fp32, q8-mlp y cuda-fp16; inferencia sin PyTorch |
| Valen-Decision-1.5-27B | Nativo (no ONNX) | 27B | No disponible | Apache 2.0 | Modelo de referencia en FP32 sobre CPU; usado como base de la validación numérica |
| Valen-Decision-1.5 (0.8B, 2B, 4B) | No disponible | 0.8B / 2B / 4B | No disponible | No disponible | Versiones pequeñas servidas en la API gratuita y el Space de playground |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: el modelo no genera texto libre, sino probabilidades y cajas; el riesgo se traslada a la calibración de las probabilidades y a la fiabilidad del grounding, para lo que la model card recomienda políticas de incertidumbre (documentadas en el Cookbook).
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles; no se debe asumir cobertura multilingüe sin verificación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.8-27B puede tener condiciones propias que conviene revisar antes de producción; la model card remite a notas de licencia en el Cookbook.
- Datos de entrenamiento no públicos: no se puede auditar la composición del dataset ni descartar sesgos de dominio.
- Requisitos de hardware elevados: incluso la variante más ligera (q8-mlp, 55.29 GB) exige un volumen de descarga y memoria considerable; no es apta para GPU de consumo.
- Dependencia de los SDK oficiales: la carga se realiza mediante `valen-sdk` o `@valen-team/sdk`, con versiones concretas documentadas (valen-sdk 0.5.1, @valen-team/sdk 0.4.0); el uso de otras herramientas de ONNX Runtime no está documentado.
- Formato de salida específico: las preguntas deben formularse con los tipos predicate, choice, score o bbox; no es un modelo de chat o generación abierta.
- Estado del repositorio: 56 descargas y 0 likes en el momento de la consulta; el ecosistema y la documentación son recientes y pueden cambiar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Valen-Team/Valen-Decision-1.5-27B-ONNX
- Modelo nativo: https://huggingface.co/Valen-Team/Valen-Decision-1.5-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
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
- Artículo de referencia: arxiv:2612.19976
