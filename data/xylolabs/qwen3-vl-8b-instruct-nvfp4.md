# Xylolabs/Qwen3-VL-8B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen3-VL-8B-Instruct-NVFP4 es una cuantizacion en formato NVFP4 (W4A16, 4 bits de peso con activaciones en 16 bits) del modelo multimodal Qwen3-VL-8B-Instruct de Alibaba Qwen, publicada por Xylolabs con el formato `compressed-tensors`. El modelo base es un vision-language de 8.000 millones de parametros orientado a tareas image-text-to-text (comprension de imagenes y generacion de texto a partir de ellas), y esta version reduce el peso total a 7,55 GB en dos shards, lo que facilita su despliegue en GPUs con memoria limitada o aceleradores como NVIDIA DGX Spark.

La cuantizacion se ha aplicado con OBS/GPTQ sobre las 36 capas del decoder, manteniendo en BF16 los pesos de vision (`model.visual.*`), embeddings, normas y `lm_head`. El autor reporta una divergencia KL media de 0,02209 frente al modelo BF16 y un 93,86 % de acuerdo top-1 en ventanas de 512 tokens, ademas de una perplejidad en WikiText-2 de 12,5 (NVFP4) frente a 12,3 (BF16), lo que indica una degradacion muy contenida.

Su relevancia actual radica en que permite ejecutar un VLM de 8B con contexto de 32.768 tokens en vLLM sobre hardware de gama media o aceleradores de borde con soporte FP4, manteniendo la licencia Apache 2.0 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con encoder de vision (Qwen3-VL), cuantizado en NVFP4 W4A16 con `compressed-tensors` |
| Parametros totales | 8B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de vLLM; no se especifica el maximo nativo) |
| Tipos de cuantizacion | NVFP4 (W4A16) en las 36 capas del decoder; BF16 en `model.visual.*`, embeddings, normas y `lm_head` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3-VL-8B-Instruct) |
| Formato de pesos | safetensors, 2 shards, 7,55 GB en total; compatible con `compressed-tensors` en vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-8B-Instruct es un vision-language model de arquitectura transformer con un encoder de vision acoplado a un decoder de lenguaje de 8B parametros y 36 capas. La version NVFP4 de Xylolabs no reentrena el modelo: aplica cuantizacion post-entrenamiento con OBS/GPTQ (metodo de cuantizacion basado en reconstruccion de pesos con informacion de segundo orden) sobre las capas del decoder, dejando en BF16 los componentes sensibles a la precision (encoder visual, embeddings, capas de normalizacion y cabeza de salida `lm_head`).

Los pesos se empaquetan en formato NVFP4 (`nvfp4-pack-quantized`), un formato de 4 bits con escala por bloque pensado para aceleradores NVIDIA con soporte FP4. El autor indica que una actualizacion del 2026-12-23 reemplazo los pesos para que las capas que vLLM fusiona compartan una unica escala, corrigiendo una perdida de precision que presentaban los ficheros anteriores al servir con vLLM. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto multimodal a partir de imagenes (pipeline `image-text-to-text`): descripcion de imagenes, respuesta a preguntas visuales y extraccion de informacion de documentos.
- Razonamiento y comprension de lenguaje natural en conversaciones multi-turno (etiqueta `conversational`).
- Capacidades de codigo y matematicas heredadas del modelo base Qwen3-VL-8B-Instruct (no se detallan en la informacion disponible).
- Soporte de contexto largo de hasta 32.768 tokens en el ejemplo de despliegue con vLLM.
- Capacidades multilingues: no disponible (el campo de idiomas no esta poblado en la ficha de Hugging Face).
- Tool calling y uso en agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno en las que el usuario adjunta capturas de pantalla o fotos de productos, con hasta 32.768 tokens de contexto para mantener el historial completo de la conversacion.
- Extraccion de informacion de documentos: procesamiento de facturas, formularios y recibos escaneados para extraer campos estructurados, aprovechando el encoder visual en BF16 (sin cuantizar) que preserva la precision en la lectura de la imagen.
- Analisis de imagenes medicas o tecnicas de baja sensibilidad: descripcion y clasificacion de imagenes en entornos donde la cuantizacion W4A16 no compromete la tarea, con un footprint de 7,55 GB que cabe en una sola GPU de gama media.
- Asistentes de accesibilidad: generacion de descripciones textuales de imagenes para personas con discapacidad visual, desplegable en hardware de borde con aceleracion FP4.
- Moderacion de contenido visual: clasificacion de imagenes y texto asociado en pipelines de moderacion, con la ventaja de la licencia Apache 2.0 para uso comercial sin restricciones.
- Prototipado rapido de aplicaciones VLM: al reducir el peso a 7,55 GB y mantener un KL medio de 0,022 frente a BF16, es adecuado para entornos de desarrollo con GPUs de 16-24 GB donde el modelo BF16 completo no cabe.
- Despliegue en aceleradores de borde: el autor valida el modelo en una NVIDIA DGX Spark con vLLM 0.35.0rc1.dev499, lo que lo hace apto para entornos con memoria unificada y soporte FP4.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente al modelo BF16 (no benchmarks estandar como MMLU o HumanEval):

| Metrica | Xylolabs NVFP4 (W4A16) | BF16 |
|---|---|---|
| Tamano | 7,55 GB | no indicado |
| WikiText-2 KL | 0,02122 | referencia |
| Chat KL | 0,02429 | referencia |
| Held-out KL | 0,02077 | referencia |
| Mean KL | 0,02209 | referencia |
| Top-1 agreement | 93,86 % | 100 % (referencia) |
| Respuestas correctas | 7/7 | 6/7 |
| Perplejidad WikiText-2 (vLLM, DGX Spark) | 12,5 | 12,3 |
| Perplejidad held-out (vLLM, DGX Spark) | 10,5 | 10,4 |

Las metricas KL se calcularon sobre 80 ventanas de WikiText-2, 39 ventanas de chat y 40 ventanas held-out de 512 tokens, usando las escalas de peso que aplica vLLM. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,55 GB de pesos en NVFP4, mas overhead de KV cache y activaciones; con contexto de 32.768 tokens el consumo total dependera del batch y de la implementacion.
- GPU recomendadas: NVIDIA DGX Spark (validado por el autor con vLLM 0.35.0rc1.dev499); en general, GPUs NVIDIA con soporte FP4 (arquitecturas Blackwell y posteriores) para aprovechar la aceleracion nativa del formato NVFP4.
- Cabe en consumer GPU: si, en GPUs con 16 GB o mas de VRAM que soporten el formato, aunque el rendimiento optimo requiere hardware con instrucciones FP4.
- Opciones de despliegue: vLLM con `--quantization compressed-tensors` (comando validado por el autor); existen releases hermanos en GGUF (`Xylolabs/Qwen3-VL-8B-Instruct-GGUF`) para llama.cpp/Ollama y en MLX (8/6/4/3 bits) para Apple Silicon, ademas de una version para Tenstorrent Tensix.
- Latencia y throughput: no disponible (no se publican datos de tokens por segundo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-8B-Instruct-NVFP4 | 8B (no verificado) | 32.768 (configurado) | NVFP4 W4A16, 7,55 GB | Apache 2.0 | Cuantizacion GPTQ/OBS, validada en vLLM sobre DGX Spark |
| Qwen/Qwen3-VL-8B-Instruct | 8B | no disponible | BF16 | Apache 2.0 | Modelo base sin cuantizar; mayor huella de memoria |
| Xylolabs/Qwen3-VL-8B-Instruct-GGUF | 8B | no disponible | GGUF | Apache 2.0 | Release hermano para llama.cpp/Ollama |
| Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit/6bit/4bit/3bit | 8B | no disponible | MLX | Apache 2.0 | Releases hermanos para Apple Silicon |

No se dispone de datos de benchmarks comparativos frente a otros VLM de 8B (como Llama 3.2 Vision 11B o InternVL) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion W4A16 introduce una divergencia KL media de 0,02209 y un acuerdo top-1 del 93,86 % frente a BF16; en tareas sensibles a la precision (razonamiento numerico, codigo) la degradacion puede ser mayor que en generacion de texto general.
- Los pesos de vision se mantienen en BF16, por lo que la huella de memoria no se reduce tanto como en una cuantizacion completa; el repo ocupa 7,6 GB.
- El autor advierte de que los pesos anteriores al 2026-12-23 producian una salida mucho menos precisa en vLLM; es imprescindible usar la version actualizada.
- El recuento de parametros no esta verificado en la ficha de Hugging Face; no se debe inferir el tamano exacto ni la VRAM a partir de el.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos de esta cuantizacion.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente no afiliada a Tenstorrent Inc.; las marcas mencionadas (Tensix, Blackhole, Wormhole) son propiedad de Tenstorrent Inc.
- El soporte de NVFP4 depende de hardware NVIDIA con instrucciones FP4; en GPUs anteriores el formato puede no ejecutarse o hacerlo con rendimiento reducido.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Release GGUF: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-GGUF
- Release MLX 8-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit
- Release MLX 6-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-6bit
- Release MLX 4-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit
- Release MLX 3-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-3bit
- Release Tenstorrent Tensix: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
