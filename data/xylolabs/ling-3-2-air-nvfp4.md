# Xylolabs/Ling-3.2-air-NVFP4

## Resumen

Ling-3.2-air-NVFP4 es una version cuantizada en NVFP4 del modelo multimodal inclusionAI/Ling-3.2-air, publicada por Xylolabs. Se trata de una arquitectura MoE (mixture of experts) con encoder de vision y pipeline image-text-to-text, orientada a generacion de texto conversacional a partir de entradas de imagen y texto. La cuantizacion reduce el peso del repositorio a 77,89 GB repartidos en 17 shards, manteniendo en BF16 las capas densas, atencion, routers, embeddings, encoder de vision y `lm_head`.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue en precision FP4 con requisitos de memoria notablemente menores que el modelo base en BF16, con metricas de degradacion medidas frente al original (KL y top-1 en WikiText-2, chat y texto reservado). El modelo hereda la licencia MIT del modelo base, lo que facilita su uso comercial y su integracion en pipelines de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (bailing_moe_v3_vl) con encoder de vision |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4, group-16 en expertos enrutados), BF16 en capas densas, atencion, shared experts, routers, vision encoder, embeddings y lm_head |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors), 17 shards, 77,89 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `bailing_moe_v3_vl`, un transformer de mezcla de expertos con capacidad multimodal (image-text-to-text). Los expertos enrutados de las capas 2 a 41, ademas de la capa MTP 42, se cuantizan a FP4 con agrupacion de 16; el resto de componentes (capas densas 0 y 1, atencion, shared experts, routers, encoder de vision, embeddings y `lm_head`) permanecen en BF16. Esta mezcla busca preservar la precision en los modulos sensibles mientras se reduce el peso de los expertos, que concentran la mayor parte de los parametros.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La cuantizacion se realizo mediante `compressed-tensors` y se evaluo frente al modelo base en BF16 en WikiText-2, chat y texto reservado, con metricas de divergencia KL y acuerdo top-1.

## Capacidades

- Generacion de texto conversacional en formato image-text-to-text.
- Procesamiento de imagenes combinadas con texto (multimodal).
- Razonamiento y generacion de texto de proposito general.
- Soporte de cuantizacion NVFP4 para inferencia eficiente en memoria.
- Compatibilidad con `transformers` y con vLLM mediante `--trust-remote-code`.
- Capacidades de codigo, matematicas, tool calling, agentes o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente multimodal de atencion al cliente: el modelo puede recibir capturas de pantalla o imagenes adjuntas por el usuario y responder en texto, aprovechando su naturaleza image-text-to-text para resolver dudas sobre productos o interfaces.
- Analisis de documentos con imagenes: extraccion de informacion de facturas, tickets o formularios escaneados combinando el encoder de vision con la generacion de texto.
- Despliegue en servidores con VRAM limitada: la cuantizacion NVFP4 reduce el peso a 77,89 GB, lo que permite servir el modelo en configuraciones donde la version BF16 no cabria, usando vLLM.
- Chat conversacional de proposito general: el modelo esta etiquetado como conversational y puede integrarse en aplicaciones de chat multi-turno.
- Pipelines de vision-lenguaje en investigacion: evaluacion de modelos MoE multimodales cuantizados frente a sus equivalentes BF16 usando las metricas KL y top-1 publicadas.
- Integracion en entornos con requisitos de licencia permisiva: la licencia MIT permite uso comercial y modificacion sin restricciones copyleft, adecuada para productos propietarios.
- Comparacion de tecnicas de cuantizacion: el repositorio incluye BENCHMARKS.md y accuracy-by-size.csv, utiles para estudiar el impacto de W4A16 frente a W4A4 en modelos MoE.

## Benchmarks y rendimiento

Metricas de fidelidad frente al modelo base en BF16 (posiciones 256..510):

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 77,89 GB | 0,063899 | 90,82% | 0,023379 | 94,62% | 0,031913 | 92,73% | 0,039730 | 6/7 |
| Xylolabs NVFP4 (W4A4) | 77,89 GB | 0,116903 | 87,78% | 0,045701 | 92,86% | 0,061222 | 90,07% | 0,074609 | 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 77,89 GB en FP4/BF16 mixto; se requiere al menos esa cantidad de memoria para cargar los pesos, mas overhead de KV cache y activaciones. No se dispone de una estimacion oficial de VRAM total.
- GPU recomendadas: no disponible en la informacion proporcionada; por el volumen de pesos, se necesitan GPUs de centro de datos con memoria agregada suficiente (multi-GPU o GPUs de gran capacidad).
- Cabe en consumer GPU: no disponible; el tamano de 77,89 GB supera la VRAM de las GPU de consumo habituales.
- Opciones de despliegue: vLLM (`vllm serve Xylolabs/Ling-3.2-air-NVFP4 --trust-remote-code`), transformers con `--trust-remote-code`. Existe una version GGUF en Xylolabs/Ling-3.2-air-GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Ling-3.2-air-NVFP4 | no disponible | no disponible | NVFP4 + BF16 | MIT | Hugging Face |
| inclusionAI/Ling-3.2-air (base) | no disponible | no disponible | BF16 | MIT | Hugging Face |
| Xylolabs/Ling-3.2-air-GGUF | no disponible | no disponible | GGUF | MIT | Hugging Face |

No se dispone de datos de parametros, contexto ni benchmarks de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce degradacion medible frente a BF16: Mean KL de 0,039730 en W4A16 y 0,074609 en W4A4, con acuerdo top-1 entre 90,07% y 94,62% segun configuracion.
- El resultado "Answers" es 6/7 en ambas configuraciones, lo que indica que al menos una respuesta de evaluacion no coincide con el modelo base.
- Requiere `--trust-remote-code` en vLLM, lo que implica ejecutar codigo personalizado del repositorio.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- La cuantizacion FP4 puede no ser compatible con todos los backends de inferencia; el soporte depende de vLLM y compressed-tensors.
- No se dispone de informacion sobre restricciones adicionales de licencia mas alla de MIT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ling-3.2-air-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Version GGUF: https://huggingface.co/Xylolabs/Ling-3.2-air-GGUF
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
- Model card del modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
