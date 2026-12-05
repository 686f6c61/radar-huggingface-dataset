# Xylolabs/clairic-MLX-4bit

## Resumen

Clairic MLX 4-bit es una conversión cuantizada a 4 bits en formato MLX del modelo Cloudflare/clairic, publicada por Xylolabs para su uso con la librería `mlx-lm` en hardware Apple Silicon. El modelo original es un sistema multimodal de 27B parámetros construido sobre Qwen3.8-27B, disenado especificamente para transformar un estado (texto o JSON) y un esquema de campos tipados en respuestas estructuradas, con soporte para extraccion, estimacion numerica y prevision. Esta version elimina la torre de vision y la cabeza de scoring del modelo original, por lo que es exclusivamente de texto.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 27B en equipos Apple con memoria unificada mediante cuantizacion 4-bit mixta, manteniendo una divergencia KL media de 0.012 frente al modelo BF16 en WikiText-2. El repositorio ocupa 17.9 GB y el modelo cuenta con 26.895.993.856 parametros segun los safetensors publicados.

La licencia es Apache 2.0, lo que facilita su adopcion comercial, aunque al ser una conversion de un modelo base con capacidades especificas de extraccion estructurada, su uso mas adecuado es el de tareas de parsing y generacion de datos tipados mas que el de chat generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B), conversion MLX |
| Parametros totales | 26.895.993.856 (aproximadamente 27B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit mixta (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria `mlx-lm` 0.32.2 |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clairic es un transformer multimodal de 27B derivado de Qwen3.8-27B. Su diseno se orienta a la extraccion estructurada: recibe un estado (texto o JSON), opcionalmente imagenes, y un mapeo de nombres de campo a especificaciones tipadas, y devuelve valores tipados, listas, nulos, estimaciones y trayectorias de prevision. Incorpora una cabeza de scoring que proporciona confianza de extraccion y probabilidades de nulo, ademas de cuantiles opcionales para estimaciones. El runtime original usa PyTorch y Transformers, con `xgrammar` para restringir la salida mediante un procesador de logits.

Esta version MLX 4-bit de Xylolabs es una conversion de pesos que elimina la torre de vision y la cabeza de scoring, quedando como modelo solo de texto. La cuantizacion es mixta a 4 bits y se ha evaluado contra el modelo BF16 de texto con contexto de 512 tokens: divergencia KL media de 0.012139 en WikiText-2 con 94.765% de acuerdo top-1, 0.079188 en chat con 91.510% top-1, y 0.028625 en held-out con 94.412% top-1. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y respuestas estructuradas a partir de esquemas de campos tipados.
- Extraccion de campos con tipos text, number, date, list, null, estimate y forecast.
- Estimacion numerica con rangos (min/max) y cuantiles opcionales.
- Prevision con horizonte e intervalo configurables.
- Entrada de imagenes en el modelo original (no disponible en esta conversion MLX, que es solo texto).
- Scoring de confianza de extraccion y probabilidades de nulo (no disponible en esta conversion al eliminarse la cabeza de scoring).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.

## Casos de uso

- Extraccion de datos de facturas: el modelo recibe el texto de una factura y un esquema con campos como proveedor, total, fecha y lista de items, y devuelve valores tipados listos para insertar en una base de datos. Es adecuado por su diseno especifico para extraccion estructurada con tipos y decimales.
- Procesamiento de recibos y tickets: en la version original se pueden pasar imagenes PIL junto al estado; en esta conversion MLX, al ser solo texto, se usaria el texto OCR del recibo con un esquema de campos para obtener comercio y total.
- Prevision de demanda: dado un estado con una serie historica corta (por ejemplo, demanda diaria de los ultimos siete dias), se declara un campo de tipo forecast con horizonte e intervalo y se obtienen trayectorias de prevision acotadas por min/max.
- Estimacion de magnitudes con incertidumbre: para valores que no se pueden extraer literalmente, se declara un campo estimate con rango y se obtienen cuantiles que reflejan la incertidumbre del modelo.
- Normalizacion de datos JSON: se puede usar para mapear estados JSON heterogeneos a un esquema fijo de campos tipados, facilitando la integracion en pipelines ETL.
- Ejecucion local en Apple Silicon: gracias al formato MLX y a los 17.9 GB del repositorio, se puede desplegar en equipos Mac con memoria unificada suficiente para prototipado y pruebas de extraccion sin depender de GPUs dedicadas.
- Generacion de datos sinteticos estructurados: el modelo puede producir listas y valores tipados conformes a un esquema, util para aumentar datasets de entrenamiento o pruebas.

## Benchmarks y rendimiento

La model card proporciona unicamente metricas de fidelidad de cuantizacion frente al modelo BF16 de texto (contexto de 512 tokens), no benchmarks de tareas como MMLU o HumanEval.

| Metrica | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit mixta (17.83 GB) | 0.012139 | 94.765% | 0.079188 | 91.510% | 0.028625 | 94.412% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 17.9 GB en 4 bits, por lo que se necesita al menos esa cantidad de memoria unificada mas overhead para el contexto y el runtime.
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon (series M1, M2, M3, M4 y variantes Pro/Max/Ultra). No es compatible de forma nativa con CUDA.
- Cabe en consumer GPU: en el ecosistema Apple, si cabe en equipos con 24 GB o mas de memoria unificada; en GPUs NVIDIA consumer no es el formato adecuado.
- Opciones de despliegue: `mlx-lm` 0.32.2 mediante `mlx_lm.generate` y `mlx_lm.chat`. Para el modelo original en PyTorch/Transformers se usaria el runtime de Cloudflare con `xgrammar`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| Xylolabs/clairic-MLX-4bit | 27B | no disponible | MLX 4-bit | Apache 2.0 | Solo texto, sin vision ni scoring |
| Cloudflare/clairic | 27B | no disponible | PyTorch/Transformers | Apache 2.0 | Multimodal, con vision y scoring |
| Cloudflare/clairic-flash | no disponible | no disponible | no disponible | no disponible | Otro modelo de la familia Clairic |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Esta conversion elimina la torre de vision y la cabeza de scoring, por lo que no puede procesar imagenes ni devolver confianza de extraccion ni probabilidades de nulo.
- Es un modelo solo de texto pese a que el modelo base es multimodal.
- La cuantizacion 4-bit introduce divergencia respecto al BF16: KL de 0.079 en el conjunto de chat con 91.5% de acuerdo top-1, lo que puede degradar tareas sensibles.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni riesgo de alucinacion especifico.
- La longitud de contexto no esta documentada en la informacion disponible.
- Aunque la licencia es Apache 2.0, conviene revisar el fichero NOTICE y la licencia del modelo base Cloudflare/clairic para uso comercial.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a CUDA sin reconversion.
- El modelo esta disenado para extraccion estructurada, no para chat generalista; su uso fuera de ese dominio puede dar resultados pobres.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clairic-MLX-4bit
- Modelo base: https://huggingface.co/Cloudflare/clairic
- Modelo Clairic Flash: https://huggingface.co/Cloudflare/clairic-flash
- Model card original de Cloudflare/clairic: https://huggingface.co/Cloudflare/clairic/blob/2c161be5cc71bacd6605b99a8c07547e58cfa434/README.md
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Libreria MLX: https://github.com/ml-explore/mlx
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/clairic-MLX-4bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/clairic-MLX-4bit/blob/main/LICENSE
