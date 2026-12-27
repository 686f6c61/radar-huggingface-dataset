# Xylolabs/clairic-MLX-4bit

## Resumen
Clairic MLX 4-bit es una cuantización en 4 bits del modelo Cloudflare/clairic (27B parámetros, multimodal de texto e imagen) realizada por Xylolabs para ejecutarse con MLX en Apple Silicon mediante `mlx-lm`. El modelo original está orientado a la extracción estructurada: recibe un estado textual o JSON, imágenes opcionales y un esquema de campos tipados, y devuelve valores tipados, estimaciones numéricas y pronósticos con información de confianza y probabilidad de nulo.

Esta conversión elimina el vision tower y la cabeza de scoring, por lo que el resultado es un modelo solo de texto en formato MLX cuantizado en 4 bits mixtos (17,83 GB). La relevancia práctica está en poder ejecutar un modelo de 27B de forma local en equipos Apple Silicon con memoria unificada, manteniendo un 94,765 % de acuerdo top-1 con el modelo BF16 de texto en WikiText-2 a 512 tokens de contexto.

Se distribuye bajo licencia Apache-2.0 y se apoya en Qwen3.8-27B como modelo base (según la model card original).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.8-27B); esta conversión elimina el vision tower y la cabeza de scoring |
| Parametros totales | 27B (modelo base), según la model card original; el recuento no verificado no permite inferir tamaño de pesos |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las métricas de precisión se evalúan a 512 tokens de contexto) |
| Tipos de cuantizacion | 4-bit mixto (MLX); existe también una versión 8-bit de Xylolabs |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX, librería `mlx-lm`) |

## Arquitectura y entrenamiento
El modelo base Cloudflare/clairic es un modelo transformer de 27B parámetros construido sobre Qwen3.8-27B, orientado a tareas de extracción estructurada: convierte un estado y un esquema de campos tipados en respuestas estructuradas, con soporte de entradas de texto e imagen, extracción, estimación numérica y forecasting. Cada campo devuelve su valor junto a información de scoring (confianza de extracción y probabilidad de nulo), y la respuesta informa de truncamiento de entrada y uso de tokens.

La conversión de Xylolabs aplica cuantización 4-bit mixta con MLX para `mlx-lm`. Esta versión concreta excluye el vision tower y la cabeza de scoring, por lo que solo procesa texto. La model card del repo indica que los pesos 4-bit se reemplazaron el 2026-12-02. No hay información disponible sobre el número de tokens de entrenamiento ni sobre el uso de RLHF o DPO del modelo base.

## Capacidades
- Extracción de campos tipados (texto, número, fecha, listas) a partir de un estado o JSON y un esquema de campos; en esta versión MLX sin visión, solo desde texto.
- Estimación numérica con rangos declarados (tipo `estimate`) y forecasting con horizonte e intervalo (tipo `forecast`), con cuantiles opcionales.
- Scoring de salida: confianza de extracción y probabilidad de nulo (en el modelo base; esta conversión elimina la cabeza de scoring, aunque la model card del original describe su uso).
- Procesamiento de documentos PDF y de imágenes (solo en el modelo base Cloudflare/clairic; no en esta conversión 4-bit de texto).
- Razonamiento multi-turno conversacional, etiquetado como pipeline `image-text-to-text` y `conversational` en los metadatos de Hugging Face.
- No se han documentado capacidades de tool calling, function calling ni agentes multiescalón en la información disponible.

## Casos de uso
- Extracción de campos de facturas en local: en un flujo de contabilidad sobre Apple Silicon, se le pasa el texto de una factura y un esquema (proveedor, total, fecha, ítems) y devuelve valores tipados listos para persistir en base de datos, sin salida a la nube.
- Clasificación y normalización de formularios textuales: dado un texto libre y una especificación de campos, el modelo produce valores estructurados y un indicador de confianza, útil para pipelines de ingestión de datos.
- Análisis de series temporales cortas: con el tipo `forecast` y un horizonte definido, se generan pronósticos con intervalos y cuantiles a partir de los últimos valores observados.
- Asistente conversacional de dominio acotado en escritorio: integrado con `mlx-lm`, puede mantener diálogos multi-turno para resumir documentos o responder sobre un estado dado.
- Generación de resúmenes estructurados de informes: se envía el texto de un informe y un esquema de resumen, y se obtienen campos con valores y metadatos de truncamiento y uso de tokens.
- Evaluación de modelos y pruebas de precisión en local: sirve como banco de pruebas para comparar cuantizaciones (4-bit frente a 8-bit) usando el mismo prompt y esquema de entrada.
- Prototipado de agentes de extracción: el prompt de "Quickstart with agents" permite integrar la conversión en un agente de programación que ejecute el modelo con `mlx-lm` para tareas de extracción repetibles.

## Benchmarks y rendimiento
Precisión de la cuantización frente al modelo BF16 de texto a 512 tokens de contexto (divergencia KL media y acuerdo top-1):

| Cuantización | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit mixed | 17,83 GB | 0,012139 | 94,765 % | 0,079188 | 91,510 % | 0,028625 | 94,412 % |
| Xylolabs MLX 8-bit | 28,58 GB | 0,001003 | 98,230 % | 0,009460 | 97,858 % | 0,001054 | 98,451 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- Tamaño de pesos de esta conversión: 17,83 GB (repo de 17,9 GB). La VRAM/memoria unificada necesaria es al menos ese tamaño, más overhead de activaciones y KV cache; el valor exacto no está disponible.
- Diseñado para MLX y Apple Silicon (memoria unificada). No hay información sobre GPUs CUDA o AMD para esta conversión.
- En Apple Silicon, un Mac con 24 GB o más de memoria unificada es el mínimo razonable para cargar 17,83 GB de pesos; el modelo no cabe en GPUs de consumo con 16 GB o menos.
- Despliegue: `mlx-lm==0.32.2` (según la model card) mediante `mlx_lm.generate`. No hay soporte documentado para vLLM, TGI, llama.cpp ni Ollama en esta conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión (KL top-1) | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs/clairic-MLX-4bit | 27B (base) | no disponible | 94,765 % WikiText-2 | Apache-2.0 | Hugging Face (468 descargas) |
| Xylolabs/clairic-MLX-8bit | 27B (base) | no disponible | 98,230 % WikiText-2 | Apache-2.0 | Hugging Face |
| Cloudflare/clairic (base) | 27B | no disponible | referencia BF16 | Apache-2.0 | Hugging Face |
| Cloudflare/clairic-flash | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a la propia familia Clairic; no se han identificado en la información disponible otros modelos cuantizados en 4 bits para MLX con la misma tarea de extracción estructurada.

## Limitaciones y advertencias
- Esta conversión no incluye el vision tower ni la cabeza de scoring: no procesa imágenes y no devuelve confianza ni probabilidad de nulo del modelo original.
- La cuantización 4-bit introduce pérdida de precisión medible: 0,012139 de KL en WikiText-2 y 91,510 % de top-1 en el conjunto de chat, frente al 97,858 % de la versión 8-bit.
- El modelo está orientado a extracción estructurada; su uso como chat general o razonamiento libre no está documentado y es probablemente subóptimo.
- Riesgo de alucinación en campos no presentes en la entrada: la probabilidad de nulo del modelo base existe para mitigarlo, pero no está disponible en esta conversión.
- No hay información sobre idiomas soportados; la evaluación de precisión solo cubre los conjuntos WikiText-2, chat y held-out descritos.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar `LICENSE` y `NOTICE`, y verificar las condiciones del modelo base Qwen3.8-27B.
- El recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de pesos ni la VRAM.
- Los pesos 4-bit se reemplazaron el 2026-12-02; verificad la fecha de la revisión descargada.
- La longitud de contexto no está documentada; las métricas se midieron a 512 tokens, por lo que no hay garantía de comportamiento en contextos largos.

## Enlaces
- Hugging Face (esta conversión): https://huggingface.co/Xylolabs/clairic-MLX-4bit
- Modelo base: https://huggingface.co/Cloudflare/clairic
- Versión 8-bit de Xylolabs: https://huggingface.co/Xylolabs/clairic-MLX-8bit
- Clairic Flash: https://huggingface.co/Cloudflare/clairic-flash
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Guía de ejecución de Model Zoo: https://modelzoo.xylolabs.com/m/clairic-mlx-4bit/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- MLX: https://github.com/ml-explore/mlx
