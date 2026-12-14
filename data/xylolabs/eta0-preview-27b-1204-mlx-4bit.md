# Xylolabs/ETA0-preview-27B-1204-MLX-4bit

## Resumen

ETA0-preview-27B-1204-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo multimodal OpenMOSS-Team/ETA0-preview-27B-1204, publicada por Xylolabs. El modelo base es un derivado de Qwen3.8-27B (arquitectura `Qwen3_5ForConditionalGeneration`) afinado mediante entrenamiento continuado sobre el checkpoint step6000 de ETA0-preview-27B, con 1.575 pasos adicionales usando datos de entrenamiento de tool calling en XML. Esta version cuantizada permite ejecutar el modelo en Apple Silicon con `mlx-lm` 0.32.2 o superior, reduciendo el peso a 17,382 GB frente al export BF16 completo.

El modelo resuelve el problema de desplegar un modelo multimodal de ~27B en hardware de consumo Apple con perdida de calidad medida y documentada. La cuantizacion OBS/GPTQ preserva los 333 tensores de la torre de vision `qwen3_5_vision` en BF16 sin perdida, de modo que las capacidades imagen-texto no se degradan por el proceso de cuantizacion. La ventana de contexto configurada es de 262.144 tokens, aunque la model card advierte que el limite configurado no constituye una evaluacion del comportamiento a todas las longitudes.

Es relevante ahora porque ofrece una ruta practica para probar un modelo multimodal de 27B con tool calling en Macs, con benchmarks de fidelidad respecto al BF16 publicados (KL de WikiText-2 de 0,016096 y top-1 del 94,54%), y porque la licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `Qwen3_5ForConditionalGeneration` (derivado de Qwen3.8-27B via ETA0-preview-27B) |
| Parametros totales | no disponible (el recuento del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (limite configurado) |
| Tipos de cuantizacion | 4 bits (OBS/GPTQ) en MLX; torre de vision en BF16; existen variantes 3-bit, 6-bit y 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 4 bits, repo de 17,4 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de la familia Qwen3.5, configurado como `Qwen3_5ForConditionalGeneration` con Transformers 5.12.1. Incluye una torre de vision `qwen3_5_vision` con 333 tensores en 27 capas, que en esta cuantizacion se conservan en BF16 sin perdida. El export original consta de 18 shards safetensors con configuracion, tokenizer, processor y chat template.

El entrenamiento del modelo base parte de Qwen3.8-27B, pasa por ETA0-preview-27B (checkpoint step6000) y continua 1.575 pasos adicionales con datos de tool calling en XML, dando lugar al checkpoint `hf-step-0001575`. La cuantizacion de Xylolabs aplica OBS/GPTQ a 4 bits sobre los pesos, manteniendo la torre de vision intacta. No se detalla en la informacion disponible la composicion del dataset de entrenamiento, el numero total de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con torre de vision preservada en BF16.
- Tool calling / function calling, entrenado explicitamente con datos XML; la model card reporta "XML tool-call OK" en la comprobacion de respuesta.
- Razonamiento multi-paso y uso en agentes, derivado del entrenamiento en tool calling.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Asistente multimodal en local para Mac: ejecutar el modelo con `mlx-lm` en Apple Silicon para responder preguntas sobre imagenes y texto sin enviar datos a la nube, aprovechando los 17,382 GB de pesos que caben en memoria unificada de equipos con 32 GB o mas.
- Agentes con tool calling: integrar el modelo en flujos que requieran invocar funciones externas mediante XML, ya que fue entrenado especificamente para ello y la cuantizacion conserva la capacidad (verificado en la comprobacion de respuesta).
- Prototipado de pipelines imagen-texto: usar la torre de vision en BF16 para tareas de descripcion de imagenes, extraccion de informacion de documentos escaneados o respuesta visual a preguntas, con calidad de vision intacta.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo gracias a la ventana configurada de 262.144 tokens, adecuada para historiales extensos, aunque la capacidad real depende del runtime y la memoria.
- Evaluacion y experimentacion en investigacion: comparar el comportamiento del modelo cuantizado frente al BF16 usando los benchmarks de fidelidad publicados (KL y top-1) para decidir el nivel de cuantizacion segun el presupuesto de memoria.
- Generacion de codigo asistida: usar el modelo en entornos de desarrollo sobre Mac para autocompletado y explicacion de codigo, con la ventaja de ejecucion local y licencia Apache 2.0 para uso comercial.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion respecto al BF16 de referencia, no benchmarks de tareas (MMLU, HumanEval, GSM8K no estan disponibles).

| Quant | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| MLX 4-bit | 17,382 GB | 0,016096 | 94,54% | 0,216285 | 91,34% | 0,027406 | 93,90% | 32/33, 7/7 |
| MLX 3-bit | 14,573 GB | 0,060999 | 89,34% | 0,409673 | 85,56% | 0,093208 | 88,63% | 32/33, 7/7 |
| MLX 6-bit | 23,419 GB | 0,001779 | 97,98% | 0,057379 | 96,24% | 0,002524 | 98,19% | 33/33, 6/7 |
| MLX 8-bit | 29,704 GB | 0,000521 | 98,47% | 0,033274 | 97,48% | 0,000532 | 98,68% | 33/33, 6/7 |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 17,382 GB solo para los pesos en 4 bits; se necesita memoria adicional para el contexto KV, el processor y la torre de vision en BF16.
- Hardware: Apple Silicon exclusivamente, ya que el formato es MLX y requiere `mlx-lm` 0.32.2 o superior. No es compatible con CUDA ni con GPUs NVIDIA (A100, H100, RTX 4090) sin conversion previa a otro formato.
- Cabe en equipos Apple con memoria unificada de 24 GB o superior, aunque 32 GB o mas es recomendable para contextos largos.
- Opciones de despliegue: `mlx-lm` (libreria indicada); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ETA0-preview-27B-1204-MLX-4bit (este) | no disponible | 262.144 | 4 bits MLX | Apache 2.0 | Hugging Face, 44 descargas |
| ETA0-preview-27B-1204-MLX-3bit | no disponible | 262.144 | 3 bits MLX | Apache 2.0 | Hugging Face |
| ETA0-preview-27B-1204-MLX-6bit | no disponible | 262.144 | 6 bits MLX | Apache 2.0 | Hugging Face |
| ETA0-preview-27B-1204-MLX-8bit | no disponible | 262.144 | 8 bits MLX | Apache 2.0 | Hugging Face |

Las alternativas directas son las otras cuantizaciones del mismo autor, que permiten ajustar el equilibrio entre memoria y fidelidad. No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Es una version cuantizada a 4 bits: la fidelidad respecto al BF16 no es total (top-1 del 94,54% en WikiText-2 y 91,34% en Chat), por lo que puede degradar respuestas en tareas sensibles.
- El modelo base es un release de entrenamiento continuado; la model card advierte que las puntuaciones del step6000 original no deben atribuirse a este checkpoint sin una evaluacion separada.
- El limite de contexto de 262.144 tokens es una configuracion, no una evaluacion del comportamiento a todas las longitudes; la capacidad real depende del runtime y la memoria.
- Solo funciona en Apple Silicon con MLX; no es desplegable en GPUs NVIDIA ni en entornos CUDA sin conversion.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero inherentes a modelos de lenguaje de esta familia.
- Idiomas soportados no especificados; no se garantiza un rendimiento multilingue concreto.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base es un derivado de Qwen3.8-27B y la licencia heredada debe respetarse.
- El recuento de parametros del repo no esta verificado; no debe inferirse el tamano del modelo a partir del tamano de los pesos.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-4bit
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B-1204
- ETA0-preview-27B (checkpoint step6000): https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B
- Variante 3-bit: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-3bit
- Variante 6-bit: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-8bit
- Benchmarks completos: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-4bit/blob/main/BENCHMARKS.md
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
