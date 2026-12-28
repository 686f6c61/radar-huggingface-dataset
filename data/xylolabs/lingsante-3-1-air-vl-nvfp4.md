# Xylolabs/LingSante-3.1-air-VL-NVFP4

## Resumen

LingSante-3.1-air-VL-NVFP4 es una cuantizacion en formato NVFP4 del modelo multimodal inclusionAI/LingSante-3.1-air-VL, publicada por Xylolabs sobre el repositorio original (revision 1f398c937d60). El modelo base es una arquitectura MoE (mixture of experts) con torre de vision, pensada para tareas de image-text-to-text, y esta cuantizacion reduce los pesos a FP4 con el formato `compressed-tensors` para hacer viable el despliegue en GPUs de centro de datos.

La cuantizacion afecta unicamente a los expertos enrutados de las capas 2 a 41, que usan FP4 de grupo 16 tanto para pesos como para activaciones (W4A16 y W4A4), mientras que el codificador de vision, las capas densas 0 a 1, la atencion, los expertos compartidos, los routers, las embeddings y la `lm_head` permanecen en BF16. El resultado son 76,08 GB repartidos en 16 shards, lo que permite servir el modelo con vLLM en una H200 (141 GB) con contexto de 32K.

Su relevancia practica esta en que el modelo original no esta pensado para GPUs consumer ni para nodos de memoria reducida, y esta version cuantizada mantiene una fidelidad alta respecto al modelo original (KL de 0,0353 en held-out con solo pesos cuantizados y 93,32% de coincidencia top-1), ofreciendo un compromiso razonable entre precision y requisitos de memoria para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal con torre de vision (arquitectura `bailing_moe_v3_vl`) |
| Parametros totales | no disponible (el recuento de parametros del repositorio no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (la cache de 32K ocupa 1,6 GB segun la model card) |
| Tipos de cuantizacion | NVFP4 (`compressed-tensors`, `nvfp4-pack-quantized`), FP4 de grupo 16 en expertos enrutados (W4A16 y W4A4); BF16 en vision encoder, capas densas 0-1, atencion, expertos compartidos, routers, embeddings y `lm_head` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors, 76,08 GB en 16 shards) |

## Arquitectura y entrenamiento

El modelo base es `bailing_moe_v3_vl`, una arquitectura de mezcla de expertos (MoE) con capacidades de vision, orientada a generacion de texto condicionada por imagenes (pipeline `image-text-to-text`). La model card de la cuantizacion indica que los expertos enrutados se encuentran en las capas 2 a 41, y que las capas 0 y 1 son densas; el resto de componentes (atencion, routers, expertos compartidos, embeddings, `lm_head` y el codificador de vision) se mantienen sin cuantizar en BF16.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de alineacion (RLHF/DPO) ni innovaciones tecnicas especificas del modelo base. La cuantizacion se aplico con `compressed-tensors` en modo `nvfp4-pack-quantized`, con calibracion documentada en el archivo BENCHMARKS.md del repositorio. La inferencia esta pensada para vLLM con `--trust-remote-code` y `--moe-backend marlin`; en H100 y H200 se recomienda mantener ese backend porque el kernel por defecto de vLLM limita las activaciones de los expertos a 7 en las ultimas capas, mientras que el limite propio del modelo es 4.

## Capacidades

- Generacion de texto multimodal: el pipeline es `image-text-to-text`, por lo que acepta imagenes junto con texto como entrada.
- Conversacion multi-turno (tag `conversational`).
- Generacion de codigo y razonamiento: no disponible de forma explicita en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento (thinking): no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Descripcion automatica de imagenes en catalogo: el modelo puede recibir una imagen y generar texto descriptivo para fichas de producto, aprovechando la torre de vision y el contexto de 32K para procesar multiples imagenes por sesion.
- Analisis de documentos escaneados: extraccion de informacion de imagenes y capturas en pipelines de procesamiento documental, combinando texto e imagen en la misma conversacion.
- Asistencia visual en herramientas internas: integracion en interfaces de chat que muestran capturas de pantalla y requieren explicaciones o resumenes, servido via vLLM con `image-text-to-text`.
- Moderacion de contenido visual: clasificacion y descripcion de imagenes subidas por usuarios en sistemas de revision, con la ventaja de una ventana de 32K para lotes grandes de imagenes y texto.
- Generacion de texto en produccion con requisitos de memoria ajustados: la cuantizacion NVFP4 reduce el peso a 76,1 GB, permitiendo servir el modelo en una H200 en lugar de necesitar multiples GPUs de BF16.
- Investigacion en cuantizacion: el repositorio incluye metricas de KL y top-1 agreement frente al modelo original, lo que lo convierte en un caso de referencia para estudios de cuantizacion FP4 en MoE multimodales.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente al modelo original (no de tareas como MMLU o HumanEval). Las metricas son divergencia KL (menor es mejor), frecuencia de coincidencia top-1 entre modelo original y cuantizado, y siete preguntas cortas.

| Variante | WikiText-2 KL | Chat KL | Held-out KL | Mean top-1 |
|---|---:|---:|---:|---:|
| Xylolabs NVFP4, solo pesos | 0,0723 | 0,0220 | 0,0353 | 93,32% |
| Xylolabs NVFP4, pesos y activaciones | 0,1363 | 0,0404 | 0,0658 | 90,59% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las activaciones se redondearon en software con las escalas almacenadas, segun indica la model card; el metodo y la calibracion estan en BENCHMARKS.md.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 76,1 GB y la cache para 32K de contexto 1,6 GB; sumando los buffers de vLLM, la propia model card recomienda una NVIDIA H200 (141 GB).
- GPUs recomendadas: NVIDIA H200 (141 GB) segun la model card; tambien menciona H100 y H200 para el backend marlin de vLLM.
- GPUs consumer: no disponible. Por el volumen de pesos (76,1 GB) no cabe en GPUs consumer tipicas de 24 GB; la model card no menciona soporte para ellas.
- Opciones de despliegue: vLLM con `--trust-remote-code` y `--moe-backend marlin`. La model card no menciona llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos en la informacion proporcionada para comparar parametros, contexto o rendimiento con el modelo original en BF16 ni con otras variantes cuantizadas del mismo modelo. La unica referencia disponible es la propia cuantizacion frente al modelo base en metricas de fidelidad (KL y top-1 agreement), recogidas en la seccion de benchmarks.

| Modelo | Parametros | Contexto | Fidelidad frente al original | Licencia |
|---|---|---|---|---|
| LingSante-3.1-air-VL-NVFP4 | no disponible | 32K | KL held-out 0,0353 (solo pesos) / 0,0658 (pesos y activaciones) | MIT |
| inclusionAI/LingSante-3.1-air-VL | no disponible | no disponible | referencia | MIT (segun el repositorio de la cuantizacion) |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no hay datos publicados especificos para este modelo; aplican las caveats habituales de los modelos generativos multimodales.
- Limitaciones de contexto o idioma: el idioma de los datos de entrenamiento no esta disponible; el contexto es de 32K segun la model card.
- Restricciones de licencia: la cuantizacion se distribuye bajo MIT, pero la model card remite a los archivos LICENSE y NOTICE del repositorio y al modelo base para condiciones adicionales; conviene revisarlos antes de uso comercial.
- Metricas de fidelidad medidas en software: las activaciones se redondearon en software con las escalas almacenadas, no necesariamente con el kernel real de vLLM, por lo que la degradacion en produccion puede diferir.
- Backend de inferencia requirido: es necesario usar `--moe-backend marlin` en H100/H200; con el kernel por defecto de vLLM se limita a 7 las activaciones de los expertos en las ultimas capas, frente al limite de 4 del modelo.
- Requisitos de memoria altos: aun cuantizado, el modelo necesita una GPU de 141 GB (H200) segun la propia model card, lo que excluye GPUs consumer.
- Recuento de parametros no verificado: el repositorio indica explicitamente que no se debe inferir el tamano de pesos ni la VRAM a partir del recuento de parametros no verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/LingSante-3.1-air-VL-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/LingSante-3.1-air-VL
- Revision del modelo base: https://huggingface.co/inclusionAI/LingSante-3.1-air-VL/tree/1f398c937d6069994a156689636832c47d8c09be
- Guia de despliegue de Xylolabs: https://modelzoo.xylolabs.com/m/lingsante-3.1-air-vl-nvfp4/
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Repositorio de la metodologia de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de benchmarks en el repositorio: https://huggingface.co/Xylolabs/LingSante-3.1-air-VL-NVFP4/blob/main/BENCHMARKS.md
- Manifiesto de hashes: https://huggingface.co/Xylolabs/LingSante-3.1-air-VL-NVFP4/blob/main/MANIFEST
