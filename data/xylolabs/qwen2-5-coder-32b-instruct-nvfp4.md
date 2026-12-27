# Xylolabs/Qwen2.5-Coder-32B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen2.5-Coder-32B-Instruct-NVFP4 es una version cuantizada en formato NVFP4 (4 bits, W4A16) del modelo Qwen/Qwen2.5-Coder-32B-Instruct, realizada por Xylolabs con ModelOpt. El modelo base pertenece a la familia Qwen2.5-Coder de 32.000 millones de parametros, especializada en generacion de codigo e instrucciones conversacionales. Al cuantizar los pesos a NVFP4 manteniendo `embed_tokens`, `lm_head` y las layer norms en BF16, el repositorio ocupa 20,67 GB en cinco shards, frente a los aproximadamente 65 GB que necesitaria la version BF16, lo que permite desplegar un modelo Coder de 32B en GPUs con menos memoria.

La relevancia de esta variante reside en que permite ejecutar un modelo de codigo de 32B en vLLM sobre hardware con cuantizacion FP4 nativa, como NVIDIA DGX Spark, con una perdida de fidelidad medida frente a BF16 de un KL medio de 0,01297 y un 95,07% de acuerdo top-1 en ventanas de 512 tokens. Es una propuesta orientada a entornos de inferencia donde la huella de memoria es critica y se dispone de soporte para `modelopt_fp4`.

Esta ficha describe la version cuantizada; los datos de entrenamiento, capacidades y arquitectura del modelo base no aparecen detallados en la informacion del repositorio y se indican como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2, del modelo base Qwen2.5-Coder-32B-Instruct) |
| Parametros totales | 32B en el modelo base (Qwen2.5-Coder-32B-Instruct); el recuento del repositorio cuantizado no esta verificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens documentada en el comando de vLLM (`--max-model-len 32768`); el modelo base Qwen2.5-Coder soporta hasta 128K segun Qwen, dato no recogido en la model card |
| Tipos de cuantizacion | NVFP4 (W4A16, aprox. 4 bits en pesos) con ModelOpt; `embed_tokens`, `lm_head` y layer norms en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (5 shards, 20,67 GB totales) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Qwen/Qwen2.5-Coder-32B-Instruct, un transformer de la familia Qwen2.5-Coder orientado a generacion de codigo e instrucciones. La model card de esta variante no documenta los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO) ni innovaciones tecnicas especificas del transformer; todos esos datos figuran como no disponibles en la informacion proporcionada.

La aportacion de esta ficha es la cuantizacion: pesos cuantizados a NVFP4 mediante ModelOpt en el esquema W4A16, es decir, 4 bits en los pesos y activaciones en 16 bits, con `embed_tokens`, `lm_head` y layer norms conservados en BF16. La revision fuente del modelo base es `381fc969f78efac66bc87ff7ddeadb7e73c218a7`. El autor publica una comparacion de fidelidad frente a BF16 sobre 80 ventanas de WikiText-2, 39 de chat y 40 ventanas held-out de 512 tokens: KL medio de 0,01297, top-1 del 95,07% y 7/7 respuestas correctas (BF16 tambien 7/7). Las perplejidades medidas en NVIDIA DGX Spark son 10,3 en WikiText-2 y 13,3 en held-out para NVFP4, frente a 10,0 y 13,3 para BF16.

El 23 de diciembre de 2026 se reemplazaron los cinco shards de pesos para unificar la escala en las capas que vLLM fusiona; quienes hayan descargado la version anterior deben volver a descargar.

## Capacidades

- Generacion de texto e instrucciones conversacionales derivadas del modelo base Qwen2.5-Coder-32B-Instruct.
- Generacion y asistencia de codigo, capacidad principal de la familia Qwen2.5-Coder (no se detallan tareas concretas en la model card de esta variante).
- Modo conversacional, indicado en las tags (`conversational`).
- Compatibilidad con text-generation-inference y con endpoints compatibles segun las tags.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Capacidades de vision o audio: no disponibles; el modelo es solo de texto.

## Casos de uso

- Asistente de codigo en vLLM: desplegando el modelo con `vllm serve Xylolabs/Qwen2.5-Coder-32B-Instruct-NVFP4 --quantization modelopt_fp4` se obtiene un asistente de generacion de codigo de 32B en memoria NVFP4 de 20,67 GB, adecuado para entornos con GPU de memoria limitada como DGX Spark.
- Integracion en pipelines de CI/CD: como endpoint compatible con text-generation-inference y endpoints compatibles, el modelo puede exponerse como servicio HTTP para generacion de parches o explicaciones de codigo dentro de un flujo automatizado.
- Generacion de codigo con contexto largo: la configuracion documentada permite `--max-model-len 32768`, suficiente para incluir varios archivos de un proyecto en un mismo prompt de generacion o revision.
- Evaluacion offline de calidad de codigo: su tamano reducido (20,67 GB) facilita calentar el modelo en un nodo y procesar lotes de funciones para clasificar, documentar o detectar errores.
- Prototipos de agentes de codigo: la model card incluye instrucciones para lanzar el modelo desde un agente de codigo automatico en vLLM, pensadas para delegar la instalacion del endpoint desde el propio agente.
- Experimentacion con cuantizacion FP4: como referencia publicada de fidelidad NVFP4 frente a BF16 (KL medio 0,01297, top-1 95,07%), sirve para validar pipelines de despliegue con `--quantization modelopt_fp4`.
- Chat tecnico multiuso: el modelo admite generacion conversacional, de modo que puede atender consultas sobre codigo y documentacion en una interfaz textual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. Si se publican metricas de fidelidad de la cuantizacion frente al modelo BF16:

| Metrica (512 tokens, pesos con escalas de vLLM) | Valor |
|---|---|
| Tamanio | 20,67 GB |
| WikiText-2 KL | 0,01277 |
| Chat KL | 0,01440 |
| Held-out KL | 0,01174 |
| KL medio | 0,01297 |
| Acuerdo top-1 | 95,07% |
| Respuestas correctas | 7/7 (BF16: 7/7) |

| Inferencia en vLLM (NVIDIA DGX Spark) | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---|---|
| Xylolabs NVFP4 | solo pesos | 10,3 | 13,3 |
| BF16 | - | 10,0 | 13,3 |

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 20,67 GB en 5 shards; la model card no publica una cifra de VRAM total en inferencia. El comando documentado utiliza `--gpu-memory-utilization 0.8` en un unico NVIDIA DGX Spark.
- GPU recomendadas: la unica configuracion validada en la model card es un NVIDIA DGX Spark. Al requerir `--quantization modelopt_fp4`, hace falta hardware y version de vLLM con soporte FP4; no se documentan otras GPU.
- GPU de consumo: no disponible; no hay datos que confirmen ejecucion en GPUs de consumo.
- Opciones de despliegue: vLLM (probado en 0.35.0rc1.dev1031 con `--quantization modelopt_fp4`), text-generation-inference y endpoints compatibles segun las tags. No se documentan despliegues con llama.cpp, Ollama ni TGI en la model card.
- Latencia y throughput: no disponibles; no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Rendimiento | Licencia |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-Coder-32B-Instruct-NVFP4 | 32B (base), 20,67 GB en NVFP4 | 32.768 tokens en la configuracion de vLLM | NVFP4 W4A16, safetensors | KL medio 0,01297 frente a BF16, top-1 95,07% | apache-2.0 |
| Qwen/Qwen2.5-Coder-32B-Instruct (BF16) | 32B | no disponible en esta ficha | BF16, safetensors | Referencia de fidelidad; perplejidad WikiText-2 10,0 en DGX Spark | apache-2.0 |
| Otras variantes cuantizadas del mismo modelo base | 32B (base) | no disponible | no disponible | El autor publica `BENCHMARKS.md` y `accuracy-by-size.csv` con otras cuantizaciones | apache-2.0 |

## Limitaciones y advertencias

- La model card no documenta sesgos ni riesgos de alucinacion propios del modelo base.
- La cuantizacion introduce perdidas: KL medio de 0,01297 y acuerdo top-1 del 95,07% frente a BF16, con perplejidad en WikiText-2 de 10,3 frente a 10,0. En tareas sensibles a precision no conviene asumir equivalencia exacta con BF16.
- Requiere `--quantization modelopt_fp4` en vLLM; no hay documentacion de soporte en otros motores, lo que limita la portabilidad.
- Los shards de pesos se reemplazaron el 23 de diciembre de 2026; descargas anteriores no son equivalentes y deben renovarse.
- Idiomas soportados: no disponible; no se garantiza cobertura multilingue por la model card.
- La licencia apache-2.0 permite uso comercial con las obligaciones de atribucion habituales; se deben revisar `LICENSE` y `NOTICE` del repositorio.
- El recuento de parametros del repositorio cuantizado no esta verificado; el dato de 32B procede del modelo base.
- No hay datos publicados de latencia, throughput ni compatibilidad con GPU de consumo, lo que dificulta planificar despliegues de produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-Coder-32B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-32B-Instruct
- Guia de ejecucion de Xylolabs: https://modelzoo.xylolabs.com/m/qwen2.5-coder-32b-instruct-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Metricas adicionales del autor: https://huggingface.co/Xylolabs/Qwen2.5-Coder-32B-Instruct-NVFP4/blob/main/BENCHMARKS.md y https://huggingface.co/Xylolabs/Qwen2.5-Coder-32B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
