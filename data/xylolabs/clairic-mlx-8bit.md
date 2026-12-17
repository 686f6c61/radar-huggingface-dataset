# Xylolabs/clairic-MLX-8bit

## Resumen

Clairic MLX 8-bit es una conversión cuantizada a 8 bits del modelo Cloudflare/clairic, orientada al framework MLX de Apple para su uso con `mlx-lm`. El modelo original es un sistema multimodal de 27B parámetros construido sobre Qwen3.8-27B que transforma un estado (texto o JSON) y un esquema de campos tipados en respuestas estructuradas con valores, listas, nulos, estimaciones y pronósticos, junto con puntuaciones de confianza y probabilidades de nulo.

Esta versión de Xylolabs elimina el vision tower y la scoring head del modelo original, quedando como un modelo solo de texto cuantizado a 8 bits en formato MLX safetensors. El repositorio ocupa 28,6 GB y está pensado para ejecutarse en Apple Silicon mediante `mlx-lm`, ofreciendo una fidelidad de cuantización muy alta respecto al modelo BF16 original (KL media de 0,001003 en WikiText-2 y 98,230% de acuerdo top-1).

La relevancia actual radica en que permite desplegar localmente en hardware Apple un modelo de extracción estructurada de 27B con pérdida mínima de precisión, algo útil para pipelines de extracción de datos, facturación o análisis documental sin depender de GPUs dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B), cuantizada a 8 bits para MLX |
| Parametros totales | 27B (según model card del modelo base; no verificado en este repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en esta ficha (evaluado a 512 tokens en las métricas de cuantización) |
| Tipos de cuantizacion | 8-bit MLX (existe también versión 4-bit mixed del mismo autor) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx` / `mlx-lm` |
| Tamano del repo | 28,6 GB |
| Modelo base | Cloudflare/clairic (relación: quantized) |
| Pipeline | text-generation |
| Descargas | 244 |
| Creado / actualizado | 2026-11-28 / 2026-12-17 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de 27B parámetros basado en Qwen3.8-27B, según indica la model card del modelo original Cloudflare/clairic. El modelo original es multimodal (texto e imagen) y está especializado en extracción estructurada: recibe un estado (texto o JSON), imágenes opcionales y un esquema de campos tipados, y devuelve valores tipados, listas, nulos, estimaciones y trayectorias de pronóstico, además de información de scoring (confianza de extracción, probabilidades de nulo y cuantiles opcionales).

Esta conversión concreta de Xylolabs aplica cuantización a 8 bits para MLX y elimina el vision tower y la scoring head, quedando como modelo solo de texto para `mlx-lm`. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO en el modelo original. La innovación técnica destacable de esta versión es la propia cuantización: el autor publica métricas de fidelidad frente al BF16 (KL media y acuerdo top-1 en WikiText-2, chat y held-out), lo que permite evaluar el impacto de la cuantización.

## Capacidades

- Generación de texto y extracción estructurada de campos tipados (texto, número, fecha, hora, datetime, duración, booleano, etc.).
- Estimación numérica y pronóstico con horizontes e intervalos, con cuantiles opcionales.
- Soporte de listas y valores nulos en la salida estructurada.
- En el modelo original: entrada de imágenes (PIL o base64) y documentos PDF embebidos. Esta versión MLX 8-bit es solo texto, sin vision tower.
- Scoring de confianza y probabilidades de nulo en el modelo original (eliminado en esta conversión).
- Restricción de esquema mediante `xgrammar` en el modelo original (logits processor de Transformers); no confirmado en la versión MLX.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Extracción de datos de facturas: el modelo puede recibir el texto de una factura y un esquema de campos (proveedor, total, fecha, items) y devolver valores tipados, aprovechando su especialización en extracción estructurada.
- Procesamiento de documentos en pipelines locales en Apple Silicon: al ejecutarse con `mlx-lm` en hardware Apple, permite integrar extracción estructurada en flujos de trabajo sin GPU dedicada.
- Pronóstico de demanda: con el tipo de campo `forecast` y un horizonte definido, el modelo puede generar trayectorias de pronóstico a partir de series numéricas cortas.
- Estimación de valores con rangos: usando el tipo `estimate` con `min`/`max`, el modelo produce estimaciones acotadas y cuantiles opcionales.
- Enriquecimiento de registros JSON: el modelo serializa estados JSON a texto y devuelve campos estructurados, útil para normalizar datos heterogéneos.
- Asistentes de extracción conversacional: con la pipeline `text-generation` y el formato de chat, puede integrarse en interfaces conversacionales que piden campos concretos al usuario.
- Evaluación de fidelidad de cuantización: el repo publica métricas KL y top-1 frente a BF16, útil como referencia para equipos que comparan configuraciones de cuantización.

## Benchmarks y rendimiento

Métricas de fidelidad de cuantización publicadas por el autor (KL media y acuerdo top-1 frente al modelo BF16 de texto a 512 tokens de contexto):

| Cuantización | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 28,58 GB | 0,001003 | 98,230% | 0,009460 | 97,858% | 0,001054 | 98,451% |
| Xylolabs MLX 4-bit mixed | 17,83 GB | 0,012139 | 94,765% | 0,079188 | 91,510% | 0,028625 | 94,412% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repo pesa 28,6 GB en 8 bits, por lo que se necesita al menos ~28,6 GB de memoria unificada disponible para cargar los pesos, más overhead de contexto y activaciones.
- GPU recomendadas: hardware Apple Silicon con memoria unificada suficiente (Mac Studio / MacBook Pro con 32 GB o más); no está pensado para GPUs NVIDIA porque usa MLX.
- Cabe en consumer GPU: no aplica en el sentido habitual; requiere Apple Silicon con al menos 32 GB de memoria unificada para funcionar con holgura.
- Opciones de despliegue: `mlx-lm` (versión 0.32.2 según la model card), comando `mlx_lm.generate`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta conversión.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/clairic-MLX-8bit | 27B (base) | No disponible | MLX safetensors 8-bit | Apache-2.0 | Solo texto, sin vision tower ni scoring head |
| Xylolabs/clairic-MLX-4bit | 27B (base) | No disponible | MLX safetensors 4-bit mixed | Apache-2.0 | 17,83 GB, menor fidelidad (KL 0,012 en WikiText-2) |
| Cloudflare/clairic | 27B | No disponible | PyTorch/Transformers | Apache-2.0 | Modelo original multimodal con vision tower y scoring head |
| Cloudflare/clairic-flash | No disponible | No disponible | No disponible | No disponible | Otro modelo de la familia Clairic |

## Limitaciones y advertencias

- Esta conversión elimina el vision tower y la scoring head del modelo original: no procesa imágenes ni devuelve puntuaciones de confianza.
- Es un modelo solo de texto; cualquier caso de uso con imágenes o PDF requiere el modelo original Cloudflare/clairic.
- Solo funciona con MLX (`mlx-lm`), por lo que queda restringido a hardware Apple Silicon; no es desplegable en GPUs NVIDIA sin reconversión.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación específica de esta versión.
- Las métricas publicadas son de fidelidad de cuantización frente a BF16, no de rendimiento en tareas; no deben interpretarse como benchmarks de calidad.
- El recuento de parámetros no está verificado en este repo; el tamaño de 27B proviene de la model card del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar el archivo NOTICE del repositorio.
- No se ha confirmado soporte de tool calling, modo thinking ni restricción de esquema con `xgrammar` en la versión MLX.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clairic-MLX-8bit
- Modelo base: https://huggingface.co/Cloudflare/clairic
- Versión 4-bit mixed: https://huggingface.co/Xylolabs/clairic-MLX-4bit
- Clairic Flash: https://huggingface.co/Cloudflare/clairic-flash
- Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- MLX: https://github.com/ml-explore/mlx
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
