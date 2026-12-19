# Xylolabs/Qwen3-32B-NVFP4

## Resumen

Qwen3-32B-NVFP4 es una version cuantizada en NVFP4 del modelo Qwen3-32B de Alibaba Qwen, publicada por Xylolabs. Se trata de un checkpoint de 32.000 millones de parametros en formato NVFP4 (W4A16, pesos de 4 bits con activaciones en 16 bits) generado con ModelOpt, en el que las capas `embed_tokens`, `lm_head` y las normalizaciones de capa se mantienen en BF16. El resultado ocupa 20,666 GB repartidos en 5 shards, con licencia Apache 2.0.

El modelo hereda las capacidades del Qwen3-32B original: generacion de texto, razonamiento, codigo, matematicas y soporte multilingue, con modo de pensamiento (etiquetas think) y tool calling. La relevancia de esta version radica en que reduce el espacio de pesos respecto al BF16 original manteniendo una fidelidad alta frente al modelo de referencia: la model card reporta una divergencia KL media de 0,030-0,049 y una tasa de acuerdo top-1 del 90,7-94,1 % en WikiText-2, chat y texto reservado.

Es un modelo orientado a despliegue en hardware NVIDIA con soporte de FP4 (H200, Blackwell), donde la cuantizacion de 4 bits permite reducir la huella de memoria y aumentar el rendimiento de inferencia con una perdida de precision medida y documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-32B, denso) |
| Parametros totales | 32.000 millones (modelo base Qwen3-32B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 (W4A16, ModelOpt); `embed_tokens`, `lm_head` y layer norms en BF16 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards, 20,666 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde al Qwen3-32B original de Alibaba Qwen, un transformer denso de 32.000 millones de parametros. Esta version no se ha entrenado desde cero: es una cuantizacion post-entrenamiento del checkpoint `9216db5781bf21249d130ec9da846c4624c16137` de Qwen/Qwen3-32B, realizada con ModelOpt en el esquema W4A16_NVFP4. Los pesos lineales se almacenan en NVFP4 (4 bits) mientras que las activaciones se procesan en 16 bits, y las capas criticas para la estabilidad numerica (`embed_tokens`, `lm_head` y normalizaciones de capa) se conservan en BF16.

La model card documenta la fidelidad de la cuantizacion frente al modelo BF16 medido en NVIDIA H200 con PyTorch y `transformers 5.27.0`. No se proporcionan datos sobre el proceso de entrenamiento original de Qwen3-32B (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion disponible; esos detalles deben consultarse en la model card del modelo base.

## Capacidades

- Generacion de texto conversacional y de proposito general, con pipeline `text-generation`.
- Razonamiento y modo de pensamiento (etiquetas think), heredados de Qwen3.
- Generacion de codigo y resolucion de problemas matematicos, capacidades propias de la familia Qwen3.
- Soporte de tool calling / function calling, segun las capacidades del modelo base.
- Capacidades multilingues: el modelo base Qwen3 es multilingue, aunque la lista concreta de idiomas no esta disponible en la informacion proporcionada.
- Compatibilidad con `transformers` y con text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`).
- Inferencia acelerada en hardware NVIDIA con soporte de FP4 (H200, arquitecturas Blackwell).

## Casos de uso

- Asistente conversacional de proposito general: el modelo puede gestionar dialogos multi-turno con calidad cercana al BF16 (acuerdo top-1 del 94,07 % en el conjunto de chat medido), lo que lo hace adecuado para chatbots de atencion al cliente o asistentes internos desplegados en infraestructura NVIDIA.
- Generacion de codigo en produccion: al heredar las capacidades de Qwen3-32B y soportar tool calling, puede integrarse en pipelines de CI/CD o en asistentes de programacion que invocan herramientas externas.
- Razonamiento multi-paso y agentes: el modo de pensamiento del modelo base permite tareas de planificacion y resolucion de problemas que requieren cadenas de razonamiento antes de responder.
- Despliegue con restricciones de memoria: con 20,666 GB de pesos, el modelo cabe en GPUs de 24 GB (por ejemplo RTX 4090) con margen reducido para KV cache, o en GPUs de 48-80 GB con contexto amplio, lo que facilita su uso en entornos con presupuesto de VRAM limitado frente al BF16.
- Servicio de inferencia de alto rendimiento: en H200 o Blackwell, el formato NVFP4 aprovecha las unidades de computo FP4 para aumentar el throughput respecto a BF16, adecuado para APIs de generacion de texto con muchas peticiones concurrentes.
- Evaluacion y experimentacion en investigacion: la model card incluye metricas de fidelidad (KL, top-1, answer check) y scripts de comparacion, lo que permite reproducir el analisis de degradacion por cuantizacion en nuevos dominios.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad de la cuantizacion frente al modelo BF16, medidas en NVIDIA H200 con PyTorch y `transformers 5.27.0` en modo W4A16:

| Metrica | WikiText-2 | Chat | Texto reservado |
|---|---:|---:|---:|
| KL divergence | 0,048747 | 0,036234 | 0,030479 |
| Top-1 agreement | 90,72 % | 94,07 % | 92,92 % |
| Answer check | 38/40 (BF16: 39/40) | - | - |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Para esos datos debe consultarse la model card del modelo base Qwen/Qwen3-32B.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 20,666 GB en NVFP4. Con KV cache y overhead de runtime, se recomienda al menos 24 GB para contextos cortos y 48-80 GB para contextos largos o batches grandes.
- GPU recomendadas: NVIDIA H200 (donde se midieron las metricas de fidelidad) y GPUs Blackwell con soporte nativo de FP4. En GPUs sin soporte FP4 (Ampere, Ada), el formato NVFP4 puede requerir emulacion o no estar soportado por el runtime.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) con margen limitado para KV cache; en RTX 3090 (24 GB) la compatibilidad con NVFP4 depende del soporte del runtime.
- Opciones de despliegue: `transformers` (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`). No se indica soporte de llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano en disco | Contexto | Licencia | Notas |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3-32B-NVFP4 | 32B | NVFP4 (W4A16) | 20,666 GB | No disponible | Apache 2.0 | Fidelidad medida vs BF16: KL 0,030-0,049 |
| Qwen/Qwen3-32B (BF16) | 32B | BF16 | ~64 GB (estimado) | No disponible en esta ficha | Apache 2.0 | Modelo base de referencia |
| Otras cuantizaciones de Qwen3-32B (GPTQ, AWQ, GGUF) | 32B | 4-8 bits | Variable | No disponible | Apache 2.0 | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa con alternativas concretas (por ejemplo, Qwen3-32B en GPTQ o AWQ) no esta disponible en la informacion proporcionada; solo se dispone de la comparacion frente al BF16 del propio modelo base.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una degradacion medible: KL de hasta 0,0487 en WikiText-2 y acuerdo top-1 del 90,72 % en ese conjunto, con una respuesta incorrecta adicional en el answer check (38/40 frente a 39/40 en BF16).
- El soporte de NVFP4 depende del hardware y del runtime; en GPUs sin unidades FP4 el modelo puede no ejecutarse o hacerlo con menor rendimiento.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 32B; no se han publicado evaluaciones especificas de alucinacion para esta version cuantizada.
- Sesgos conocidos: no se documentan en la informacion proporcionada; deben asumirse los del modelo base Qwen3-32B.
- Limitaciones de contexto e idioma: la longitud de contexto y la lista de idiomas no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia y el NOTICE del repositorio.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos o VRAM; el dato fiable es el tamano del repo (20,7 GB).
- El modelo tiene un uso muy bajo en la comunidad (180 descargas, 0 likes en el momento de la consulta), por lo que la validacion externa es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-32B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-32B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3-32B-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
