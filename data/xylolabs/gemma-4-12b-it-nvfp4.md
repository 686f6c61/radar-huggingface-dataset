# Xylolabs/gemma-4-12B-it-NVFP4

## Resumen

`Xylolabs/gemma-4-12B-it-NVFP4` es una cuantizacion en NVFP4 del modelo `google/gemma-4-12B-it`, publicada por Xylolabs el 7 de diciembre de 2026 y actualizada el 28 de diciembre del mismo ano. El objetivo de esta version es reducir el peso en disco y en memoria de la variante instruct de Gemma 4 (12B nominales, 7.712.997.424 parametros reales segun los metadatos del Hub) hasta 9,3 GB, manteniendo la fidelidad de las respuestas respecto al modelo original en BF16.

La cuantizacion utiliza `compressed-tensors` en formato NVFP4: las capas de atencion usan FP8 con una escala por fila y la MLP de las 48 capas del decoder usa FP4 con grupos de 16, cuantizada mediante OBS/GPTQ. El resto de tensores permanecen en BF16. El repo incluye la configuracion de Transformers y esta preparado para servirse con vLLM; segun la model card, el comando de arranque con `--max-model-len 32768` funciona en una NVIDIA DGX Spark.

Su relevancia para desarrolladores es practica: permite desplegar un modelo multimodal de ~12B con contexto de 32K en GPUs de 16 GB, con una divergencia KL medida de 0,0581 y una concordancia top-1 del 95,2 % frente a BF16 en el conjunto de evaluacion propio del autor. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con atencion; modelo multimodal image-text-to-text (configuracion `gemma4_unified`) |
| Parametros totales | 7.712.997.424 (segun metadatos del Hub, tamano nominal 12B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (recomendado en el comando de arranque de vLLM) |
| Tipos de cuantizacion | NVFP4 (FP4 grupo-16) en MLP; FP8 por fila en atencion; BF16 en el resto de tensores; esquema `compressed-tensors` |
| Idiomas soportados | No disponible en los metadatos; la evaluacion publicada cubre ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en dos shards (9,3 GB totales), integrables con `transformers` y vLLM |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint `google/gemma-4-12B-it` (revision `43c9d014`), que conserva la arquitectura de Gemma 4 en su variante unificada para imagen y texto (`gemma4_unified`). El original es un decoder transformer de 48 capas con capacidades multimodales, aunque la model card no detalla la composicion del entrenamiento original: no hay datos sobre numero de tokens, composicion del dataset, ni si se aplico RLHF o DPO.

La innovacion tecnica de esta publicacion reside en la receta de cuantizacion. La atencion se mantiene en FP8 con una escala por fila, lo que preserva con mas margin la precision en los tensores sensibles, mientras que la MLP de las 48 capas se comprime a FP4 con grupos de 16 y calibracion OBS/GPTQ. El resto de parametros permanece en BF16. La actualizacion del 25 de diciembre de 2026 reemplazo ambos shards, aplicando este esquema de FP8 en atencion; el autor reporta que la divergencia KL sobre respuestas propias bajo de 0,0924 a 0,0581.

## Capacidades

- Generacion de texto conversacional y razonamiento, segun le pipeline `image-text-to-text` del Hub.
- Procesamiento de imagen y texto combinados; el modelo base `gemma-4-12B-it` esta etiquetado como multimodal image-text-to-text.
- Soporte de conversacion multi-turno con ventana de 32K tokens.
- Capacidades en ingles y coreano verificadas en la evaluacion del autor (120 preguntas, 60 en ingles y 60 en coreano).
- Compatibilidad con endpoints gestionados y libreria `transformers` (`endpoints_compatible`).
- Funcionamiento dentro de vLLM con batching (`--max-num-batched-tokens 4096`).
- Tool calling y soporte de agentes: no disponible; la model card no lo confirma explicitamente para esta cuantizacion.
- Modo "thinking", vision detallada, audio u otras capacidades especiales: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue de un asistente multimodal de ~12B en GPU de 16 GB: con 9,3 GB de pesos y cache de 2,0 GB para 32K de contexto, el modelo cabe en tarjetas como RTX 4080/4090 o NVIDIA DGX Spark, donde el modelo original en BF16 no cabria con el mismo contexto.
- Atencion al cliente automatizada: la ventana de 32K permite arrastrar el historial completo de una conversacion multi-turno, incluyendo imagenes adjuntas, sin reescribir manualmente el contexto.
- Procesamiento de documentos con imagenes: al ser un modelo `image-text-to-text`, sirve para extraer informacion de capturas, formularios o graficos y responder preguntas sobre ellos, con la ventaja de un coste de memoria reducido.
- Prototipado rapido en portatil o estacion de trabajo: el repo de 9,3 GB se descarga en minutos y puede servirse con `vllm serve Xylolabs/gemma-4-12B-it-NVFP4 --max-model-len 32768 --max-num-batched-tokens 4096 --gpu-memory-utilization 0.8`, lo que facilita entornos de desarrollo sin infraestructura pesada.
- Evaluacion comparativa de cuantizaciones: la card proporciona `accuracy-by-size.csv`, `BENCHMARKS.md` y figuras de KL y top-1 por tamano de fichero, utiles para estudios de trade-off precision/memoria en pipelines propios.
- Chatbot bilingue ingles-coreano: la evaluacion publicada valida la fidelidad de la cuantizacion en 60 preguntas por idioma, con una concordancia top-1 del 95,4 % en ingles y del 94,9 % en coreano frente a BF16.
- Investigacion sobre tecnicas de cuantizacion (NVFP4, OBS/GPTQ): el modelo sirve como caja de referencia reproducible, con metricas de KL documentadas y un script de correccion de errores publico (`tensix-bfp-gptq`).

## Benchmarks y rendimiento

El autor publica la fidelidad respecto a BF16 (solo redondeando pesos), medida en KL y concordancia top-1. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

| Conjunto de texto | KL | Top-1 |
|---|---:|---:|
| Respuestas propias, 120 preguntas (27.626 tokens) | 0,0581 | 95,2 % |
| Respuestas propias, ingles | 0,0615 | 95,4 % |
| Respuestas propias, coreano | 0,0552 | 94,9 % |
| WikiText-2 | 0,0428 | 92,8 % |
| Texto held-out | 0,0446 | 93,3 % |

Siete preguntas cortas en ingles y coreano: 7/7 correctas, frente a 7/7 del modelo en BF16. En la version anterior de los ficheros (antes de la actualizacion del 25 de diciembre), el KL sobre respuestas propias era 0,0924.

## Requisitos de hardware

- VRAM estimada: 9,3 GB de pesos + 2,0 GB de cache KV para 32K de contexto = ~11,3 GB; sumando buffers de vLLM, la model card recomienda planificar una GPU de 16 GB.
- GPU recomendada segun el autor: una NVIDIA DGX Spark (vLLM 0.35.0rc1.dev1031 verificada). No se especifican otras GPU recomendadas.
- Compatibilidad consumer: cabe en tarjetas de 16 GB o mas (RTX 4080, RTX 4090, RTX 5070 Ti, etc.) si se cumplen los requisitos de soporte de NVFP4/FP8 del hardware; el autor no detalla compatibilidad de hardware mas alla de DGX Spark.
- Opciones de despliegue: vLLM es la opcion documentada; no se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; la card solo indica que el comando de arranque funciona en DGX Spark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-it-NVFP4 | 7.712.997.424 | 32K | NVFP4 (MLP FP4, atencion FP8) | Apache 2.0 | Hugging Face, 399 descargas, 1 like |
| google/gemma-4-12B-it | 12B nominales | No disponible en la informacion | BF16 | Apache 2.0 | Hugging Face (base model) |
| Otras cuantizaciones de Gemma 4 12B | No disponible | No disponible | No disponible | No disponible | El autor menciona otras cuants y `BENCHMARKS.md`, sin listar URLs concretas |

No se dispone de datos de terceros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion: la perdida de fidelidad es medible. La concordancia top-1 frente a BF16 es del 95,2 % sobre respuestas propias y del 92,8 % en WikiText-2, por lo que no es equivalente al modelo original.
- Compatibilidad de hardware: NVFP4 necesita GPU con soporte de FP4 y la pila de `compressed-tensors` en vLLM; no se documenta uso en GPU consumer ni en otros runtimes como llama.cpp.
- Riesgo de alucinacion: no se publican evaluations especificas de alucinacion; el riesgo es equivalente al de `gemma-4-12B-it` y debe mitigarse con RAG o validacion.
- Idiomas: la card solo mide en ingles y coreano. No hay datos de calidad en espanol ni en otros idiomas; si se requiere castellano, conviene evaluar antes de produccion.
- Biblioteca y version: el comando de arranque solo esta validado en vLLM 0.35.0rc1.dev1031; en otras versiones puede ser necesaria configuracion adicional.
- Contexto: 32K es el valor recomendado en `--max-model-len`; no se especifica si el modelo original soporta mas.
- Licencia y procedencia: la licencia del repo de cuantizacion es Apache 2.0, pero el modelo base es de Google; revisar la licencia y las condiciones del modelo original antes de uso comercial.
- Tasa de uso baja: 399 descargas y 1 like en el Hub, sin verificaciones independientes publicadas.

## Enlaces

- [Xylolabs/gemma-4-12B-it-NVFP4](https://huggingface.co/Xylolabs/gemma-4-12B-it-NVFP4)
- [google/gemma-4-12B-it](https://huggingface.co/google/gemma-4-12B-it)
- [Guia de ejecucion en Model Zoo](https://modelzoo.xylolabs.com/m/gemma-4-12b-it-nvfp4/)
- [vllm-project/vllm](https://github.com/vllm-project/vllm)
- [Repositorio tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [BENCHMARKS.md](https://huggingface.co/Xylolabs/gemma-4-12B-it-NVFP4/blob/main/BENCHMARKS.md)
- [accuracy-by-size.csv](https://huggingface.co/Xylolabs/gemma-4-12B-it-NVFP4/blob/main/accuracy-by-size.csv)
