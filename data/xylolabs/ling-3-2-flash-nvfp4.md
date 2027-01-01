# Xylolabs/Ling-3.2-flash-NVFP4

## Resumen

Ling-3.2-flash-NVFP4 es una version cuantizada en NVFP4 del modelo multimodal inclusionAI/Ling-3.2-flash, publicada por Xylolabs. Se trata de un modelo MoE (mixture of experts) con arquitectura `bailing_moe_v3_vl` que acepta entradas de texto e imagen (pipeline `image-text-to-text`) y esta orientado a generacion de texto conversacional. La cuantizacion emplea el formato NVFP4 de `compressed-tensors` (`nvfp4-pack-quantized`, FP4 E2M1 con grupos de 16) mediante GPTQ/OBS.

El objetivo de esta ficha es ofrecer una version reducida en precision pero con un tamano de pesos de 346,44 GB, pensada para servir en GPUs Hopper (H100 y H200) con el backend Marlin de vLLM 0.35.0. Las proyecciones de expertos enrutados (capas 4 a 71 y capa MTP 72) se cuantizan a W4A16 y W4A4, mientras que el resto de componentes (encoder de vision, capas densas 0 a 3, atencion, expertos compartidos, routers, normas, embeddings y `lm_head`) permanecen en BF16.

Es relevante ahora porque la cuantizacion NVFP4 con GPTQ/OBS mantiene una fidelidad alta frente al checkpoint FP8 original (KL medio de 0,035 en W4A16) y permite desplegar un modelo MoE multimodal con contexto de 32K en un nodo de cuatro H200, algo que con el original en BF16 resultaria prohibitivo. El repositorio cuenta con 412 descargas y fue actualizado el 30 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bailing MoE v3 VL (transformer MoE multimodal) |
| Parametros totales | no disponible (recuento de parametros sin verificar; no inferir tamano a partir de la tabla) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (cache de 0,4 GB) |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, group-16) W4A16 y W4A4 en proyecciones de expertos enrutados; BF16 en el resto |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`compressed-tensors`, `nvfp4-pack-quantized`); disponible tambien en GGUF en repositorio hermano |
| Tamano del repositorio | 346,5 GB (pesos 346,44 GB) |
| Modelo base | inclusionAI/Ling-3.2-flash (revision e3042e5f03c6) |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos multimodal con codificador de vision integrado (`bailing_moe_v3_vl`), con 333 tensores de encoder de vision y proyector que se conservan en BF16 en esta version cuantizada. Las capas densas (0 a 3), los modulos de atencion, los expertos compartidos, los routers, las capas de normalizacion, los embeddings y `lm_head` permanecen tambien en BF16, de modo que la cuantizacion NVFP4 se aplica exclusivamente a las proyecciones de los expertos enrutados entre las capas 4 y 71 y la capa 72 (MTP).

La cuantizacion se realizo con GPTQ/OBS (optimizacion de minimos cuadrados al cuantizar) sobre el checkpoint FP8 original de inclusionAI. No se informa en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre el uso de RLHF o DPO; esos datos corresponden al modelo base y no estan disponibles en el material proporcionado. La innovacion tecnica principal de esta version es la cuantizacion NVFP4 con grupo de 16 que minimiza la perdida de fidelidad frente a la cuantizacion RTN de mismo tamano.

## Capacidades

- Generacion de texto conversacional multilingue y multimodal (image-text-to-text).
- Entrada de imagenes con codificador de vision conservado en BF16.
- Razonamiento en multiples pasos y soporte de agentes (se menciona explicitamente el uso con agentes de codigo en la guia de inicio rapido).
- Soporte de MTP (multi-token prediction) en la capa 72.
- Funcionamiento en vLLM con backend Marlin en H100 y H200, y en llama.cpp mediante los ficheros GGUF del repositorio hermano.
- Modo de cuantizacion W4A16 (mayor fidelidad) y W4A4 (mayor ahorro de compute).
- No se documentan en el material disponible capacidades de tool calling, function calling, audio o thinking mode explicitas; las etiquetas de la model card no las mencionan.

## Casos de uso

- Despliegue de un asistente multimodal de codigo con agentes: el modelo puede integrarse en un flujo tipo coding agent dado que la model card incluye un prompt listo para un agente que lo ejecuta en llama.cpp con Q4_K_M y expertos en RAM del host.
- Analisis de imagenes y texto en un pipeline de documentacion tecnica: al mantener el encoder de vision y el proyector en BF16, se conserva la calidad visual mientras que las proyecciones de expertos se sirven en FP4, reduciendo el coste por peticion.
- Servicio de atencion al cliente conversacional multi-turno con ventana de 32K tokens: la cache de contexto ocupa solo 0,4 GB, lo que permite mantener conversaciones largas con coste de memoria bajo.
- Evaluacion comparativa de modelos cuantizados: el repositorio incluye tablas de KL y top-1 frente a RTN y BF16, util para decidir entre W4A16 y W4A4 en funcion del presupuesto de precision.
- Investigacion en MoE con expertos en host RAM: el flujo documentado con llama.cpp y `-ot 'exps=CPU'` permite probar el modelo en una maquina con RAM abundante y pocas GPUs.
- Inferencia en cluster con vLLM 0.35.0 y backend Marlin en H100/H200: el despliegue recomendado ocupa cuatro H200 (141 GB cada) y permite servir el modelo a traves de la API de vLLM.
- Experimentacion con cuantizacion GPTQ/OBS a NVFP4: el repositorio sirve de referencia reproducible para reproducir cuantizacion group-16 de un MoE multimodal.

## Benchmarks y rendimiento

Se ha medido en NVIDIA H200 (PyTorch, `transformers`, streaming de shards de expertos desde RAM del host; W4A4 emulado en software sobre SM90) frente al checkpoint FP8 original despotenciado a BF16, en WikiText-2, chat y texto reservado:

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | KL medio |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 346,44 GB | 0,050570 | 94,22% | 0,022749 | 94,79% | 0,031596 | 93,62% | 0,034972 |
| Xylolabs NVFP4 (W4A4) | 346,44 GB | 0,098348 | 91,97% | 0,038394 | 93,67% | 0,058078 | 91,32% | 0,064940 |
| RTN NVFP4 mismo tamano (W4A16) | 346,44 GB | 0,058840 | 93,81% | 0,030728 | 93,99% | 0,037964 | 93,26% | 0,042511 |
| RTN NVFP4 mismo tamano (W4A4) | 346,44 GB | 0,107260 | 91,63% | 0,045659 | 92,23% | 0,060534 | 91,14% | 0,071151 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Solo se ofrecen metricas de fidelidad frente al checkpoint FP8 original.

## Requisitos de hardware

- Los pesos ocupan 346,4 GB; la cache de un contexto de 32K suma 0,4 GB. vLLM anade sus propios buffers.
- Despliegue recomendado: cuatro NVIDIA H200 de 141 GB cada uno (o cuatro H100 con equivalente, con `--moe-backend marlin`).
- En consumer GPU no cabe en una unica tarjeta; el flujo alternativo con GGUF Q4_K_M (345,8 GB) en llama.cpp permite mantener los expertos en RAM del host con `-ot 'exps=CPU'` y `-ngl 99`.
- Backends de despliegue: vLLM 0.35.0 (loader `compressed-tensors`), llama.cpp (via repositorio GGUF hermano). No se documentan TGI ni Ollama.
- Latencia y throughput: no disponible.
- En capas finales el kernel por defecto de vLLM hace clamp de activaciones de expertos a 7, mientras que el limite propio del modelo es 10; requiere ajuste si se busca maxima precision.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Ling-3.2-flash-NVFP4 | MoE multimodal, NVFP4 (W4A16/W4A4) | 32K | KL medio 0,035 (W4A16) frente a FP8 | MIT | Hugging Face (412 descargas) |
| inclusionAI/Ling-3.2-flash (FP8/BF16 base) | MoE multimodal | no disponible en el material | Referencia (se usa como base de comparacion) | no disponible | Hugging Face |
| Xylolabs/Ling-3.2-flash-GGUF (Q4_K_M) | MoE multimodal, GGUF | 4.096 en el ejemplo documentado | no disponible | MIT (heredada del repo) | Hugging Face |
| RTN NVFP4 mismo tamano | MoE multimodal, NVFP4 | no disponible | KL medio 0,043 (W4A16) | no disponible | benchmark interno |

No se dispone de datos en el material para comparar con modelos equivalentes de la misma categoria fuera del linaje Ling.

## Limitaciones y advertencias

- La cuantizacion a FP4 introduce perdida de fidelidad frente al checkpoint FP8 original (KL medio 0,035 en W4A16 y 0,065 en W4A4); la variante W4A4 degrada mas la calidad.
- En vLLM las capas finales aplican un clamp de activaciones de expertos a 7 mientras el modelo define 10; sin ajuste del kernel puede perderse precision en esas capas.
- No se documentan idiomas soportados; la model card no lista lenguas verificadas.
- El recuento de parametros no esta verificado; no inferir tamano de pesos ni VRAM a partir de esa cifra.
- El modelo base proviene de inclusionAI con revision e3042e5f; los cambios de Xylolabs se limitan a la cuantizacion, segun la model card.
- La emulacion W4A4 se realizo en software sobre SM90 (H200); el rendimiento real en SM100 y otras arquitecturas no esta documentado.
- No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan comparar calidad de tarea con otros modelos.
- Aunque la licencia es MIT, deben revisarse `LICENSE` y `NOTICE` del repositorio por los terminos del modelo base.
- No se dispone de informacion sobre sesgos, alucinacion o restricciones de uso comercial mas alla de la licencia publicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ling-3.2-flash-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Revision upstream: https://huggingface.co/inclusionAI/Ling-3.2-flash/tree/e3042e5f03c61d012b1574a0956bb03b16f464fc
- Repositorio GGUF hermano: https://huggingface.co/Xylolabs/Ling-3.2-flash-GGUF
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/ling-3.2-flash-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
