# Xylolabs/clairic-MLX-4bit

## Resumen

Clairic MLX 4-bit es una conversión al framework MLX de Apple del modelo Cloudflare/clairic, un modelo multimodal de 27B parámetros construido sobre Qwen3.8-27B. La versión que nos ocupa, publicada por Xylolabs, elimina la torre de visión y la cabeza de scoring del modelo original y conserva únicamente la parte de texto, cuantizada a 4 bits en formato mixto para su uso con `mlx-lm`. Está pensada para ejecutarse en hardware Apple Silicon mediante la librería MLX.

El modelo original de Cloudflare tiene un propósito muy específico: transformar un estado (texto o JSON) y un esquema de campos tipados en respuestas estructuradas, con valores tipados, listas, nulos, estimaciones y trayectorias de previsión. Es decir, no es un modelo conversacional generalista, sino un extractor y estimador estructurado con información de confianza por campo.

Esta conversión resulta relevante para desarrolladores que trabajan en el ecosistema Apple y necesitan un modelo de extracción estructurada de gran tamaño sin depender de CUDA. El repositorio ocupa 17,9 GB y la model card reporta una divergencia KL media de 0,0121 frente al modelo BF16 de texto en WikiText-2, con una concordancia top-1 del 94,77 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B), conversión MLX solo texto |
| Parametros totales | 27B (según model card del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit mixto (MLX); existe variante 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), cuantizado 4-bit |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.8-27B, un transformer denso de 27B parámetros según la model card original de Cloudflare. El modelo original incorpora una torre de visión para entradas de imagen y una cabeza de scoring que devuelve confianza de extracción y probabilidades de nulo, además de cuantiles opcionales para estimaciones. Esta conversión de Xylolabs elimina explícitamente ambas componentes y conserva solo el camino de texto, de modo que las capacidades multimodales y de scoring del modelo original no están disponibles en esta versión.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ni en la model card de la conversión ni en el fragmento disponible de la model card original. La cuantización se realizó con el pipeline tensix-bfp-gptq de Xylolabs, y la model card documenta la fidelidad de la cuantización mediante divergencia KL y concordancia top-1 frente al modelo BF16 de texto a 512 tokens de contexto.

## Capacidades

- Generación de texto y respuestas conversacionales (pipeline `text-generation`, tag `conversational`).
- Extracción estructurada de campos tipados a partir de un estado de entrada y un esquema de campos (texto, número con decimales, fecha, listas).
- Estimación numérica con rangos declarados (tipo `estimate` con mínimo y máximo).
- Previsión con horizonte e intervalo (tipo `forecast`), incluyendo cuantiles opcionales en el modelo original.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Visión: no disponible en esta conversión (la torre de visión fue eliminada).
- Scoring de confianza y probabilidades de nulo: no disponible en esta conversión (la cabeza de scoring fue eliminada).

## Casos de uso

- Extracción de datos de facturas y recibos: dado el texto de una factura y un esquema con campos como proveedor, total, fecha e ítems, el modelo devuelve valores tipados. Es adecuado porque el modelo original está diseñado exactamente para esta tarea de estado más esquema.
- Procesamiento de documentos en pipelines de back office: integrado en un flujo que alimente texto extraído por OCR, el modelo puede poblar estructuras JSON tipadas para su inserción en bases de datos.
- Estimación de magnitudes con rango: declarando un campo de tipo `estimate` con mínimo y máximo, el modelo produce una estimación numérica acotada, útil en informes financieros o de inventario.
- Previsión de series cortas: con un estado que contenga observaciones históricas y un campo de tipo `forecast` con horizonte e intervalo, el modelo genera trayectorias de previsión para planificación operativa.
- Prototipado local en Apple Silicon: gracias al formato MLX y a los 17,9 GB del repositorio, un desarrollador con un Mac de memoria unificada alta puede ejecutar el modelo con `mlx-lm` sin GPU dedicada.
- Evaluación de la fidelidad de cuantización: el repositorio incluye métricas KL y top-1 frente al BF16, lo que permite a investigadores comparar el impacto de la cuantización 4-bit en sus propias tareas de extracción.
- Clasificación y normalización de entidades en texto libre: usando campos de tipo texto con instrucciones, el modelo puede normalizar nombres de proveedores, fechas y categorías en un formato consistente.

## Benchmarks y rendimiento

La model card de la conversión reporta métricas de fidelidad de cuantización frente al modelo BF16 de texto a 512 tokens de contexto (divergencia KL media y concordancia top-1):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit mixto | 17,83 GB | 0,012139 | 94,765 % | 0,079188 | 91,510 % | 0,028625 | 94,412 % |
| MLX 8-bit | 28,58 GB | 0,001003 | 98,230 % | 0,009460 | 97,858 % | 0,001054 | 98,451 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 17,9 GB, por lo que se necesita al menos esa cantidad de memoria unificada para cargar los pesos, más overhead de activaciones y contexto.
- El formato MLX está orientado a Apple Silicon; no está pensado para GPU NVIDIA ni CUDA.
- Cabe en equipos Apple con memoria unificada de 24 GB o superior, aunque 32 GB o más ofrece margen para contexto largo y activaciones.
- Despliegue mediante `mlx-lm` (versión 0.32.2 indicada en la model card), con los comandos `mlx_lm.generate` y `mlx_lm.chat`.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no disponibles para este formato MLX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/clairic-MLX-4bit | 27B | no disponible | MLX 4-bit | Apache 2.0 | Solo texto, sin visión ni scoring |
| Xylolabs/clairic-MLX-8bit | 27B | no disponible | MLX 8-bit | Apache 2.0 | Mayor fidelidad (KL 0,0010 en WikiText-2) |
| Cloudflare/clairic | 27B | no disponible | PyTorch/Transformers | Apache 2.0 | Modelo original completo, con visión y scoring |
| Cloudflare/clairic-flash | no disponible | no disponible | no disponible | no disponible | Otro modelo de la familia Clairic |

## Limitaciones y advertencias

- Esta conversión elimina la torre de visión y la cabeza de scoring; no puede procesar imágenes ni devolver confianza de extracción ni probabilidades de nulo, a diferencia del modelo original.
- El modelo está orientado a extracción estructurada y estimación, no a conversación generalista; su uso como chatbot puede dar resultados pobres.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en campos de texto libre y en estimaciones fuera del rango declarado.
- No hay información sobre idiomas soportados; no se garantiza un rendimiento adecuado en castellano.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso NOTICE con la revisión de origen y los cambios en los pesos.
- La cuantización 4-bit introduce degradación medible: la KL en el conjunto de chat (0,0792) es notablemente superior a la de WikiText-2 (0,0121), lo que sugiere mayor pérdida en dominios conversacionales.
- Solo funciona en el ecosistema MLX (Apple Silicon); no es portable a CUDA sin reconversión.
- No se dispone de datos sobre longitud de contexto, por lo que no puede garantizarse el manejo de entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clairic-MLX-4bit
- Modelo base original: https://huggingface.co/Cloudflare/clairic
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/clairic-MLX-8bit
- Modelo Clairic Flash: https://huggingface.co/Cloudflare/clairic-flash
- Modelo Qwen3.8-27B (base del original): https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio MLX: https://github.com/ml-explore/mlx
- Pipeline de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
