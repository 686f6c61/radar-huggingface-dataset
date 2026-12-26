# Xylolabs/ETA0-preview-27B-1204-MLX-4bit

## Resumen

ETA0-preview-27B-1204-MLX-4bit es una version cuantizada a 4 bits en formato MLX del modelo multimodal OpenMOSS-Team/ETA0-preview-27B-1204, publicada por Xylolabs. El modelo base es un derivado de Qwen3.8-27B entrenado por continuacion 1.575 pasos adicionales sobre datos de tool calling en XML, y esta pensado para tareas de imagen-texto a texto con soporte de razonamiento previo a la respuesta y llamadas a herramientas.

La relevancia de esta publicacion radica en que reduce el peso del modelo a 17,382 GB (frente a los 18 shards safetensors en BF16 del original), manteniendo los 333 tensores de vision `qwen3_5_vision` en BF16 sin perdida. La cuantizacion es de tipo OBS/GPTQ y esta orientada a ejecucion en Apple Silicon mediante mlx-lm, aunque la model card indica que la variante de 3 bits se ha probado tambien sobre una NVIDIA H200 con el build CUDA de MLX 0.33.0.

El contexto configurado es de 262.144 tokens y la licencia es Apache 2.0, heredada del modelo base. La pipeline declarada es image-text-to-text y el repo ocupa 17,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con torre de vision `qwen3_5_vision`) |
| Parametros totales | 27B (segun la denominacion del modelo; no verificado en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (limite configurado) |
| Tipos de cuantizacion | 4 bits (OBS/GPTQ sobre MLX); vision en BF16 sin perdida |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 4-bit) |

## Arquitectura y entrenamiento

El modelo sigue la configuracion `Qwen3_5ForConditionalGeneration`, una arquitectura multimodal que combina un backbone de lenguaje con una torre de vision `qwen3_5_vision` de 333 tensores en 27 capas. El checkpoint base OpenMOSS-Team/ETA0-preview-27B-1204 parte del checkpoint step6000 del ETA0-preview-27B original y se continuo entrenando durante 1.575 pasos adicionales con datos de tool calling en XML, dando lugar al checkpoint `hf-step-0001575`. El export original se distribuye en 18 shards safetensors en BF16 con configuracion, tokenizer, processor y chat template, y declara Transformers 5.12.1.

La cuantizacion de Xylolabs aplica un esquema OBS/GPTQ a 4 bits sobre los pesos de lenguaje, conservando la torre de vision en BF16 para no degradar la entrada multimodal. Segun la model card, la variante de 4 bits obtiene una divergencia KL de 0,016096 frente a la referencia BF16 en WikiText-2, con un acuerdo top-1 del 94,54 %, y un KL de 0,216285 con top-1 del 91,34 % en el conjunto de chat. No se detalla en la informacion disponible si el entrenamiento de continuacion incluyo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento previo a la respuesta (la model card indica que el modelo "piensa antes de responder").
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Tool calling en formato XML, reforzado en los 1.575 pasos de entrenamiento adicionales; la evaluacion reporta "XML tool-call OK".
- Conversacion multi-turno.
- Ventana de contexto configurada de 262.144 tokens.
- Capacidades multilingues: no disponible.
- Capacidades de audio o voz: no disponibles.

## Casos de uso

- Asistentes conversacionales con imagenes: el modelo acepta entradas image-text-to-text y puede gestionar conversaciones multi-turno con hasta 262.144 tokens de contexto configurado, lo que permite mantener historicos largos con imagenes adjuntas.
- Agentes con llamadas a herramientas: el entrenamiento adicional sobre datos de tool calling en XML y la comprobacion "XML tool-call OK" lo hacen adecuado para pipelines de agentes que necesitan invocar funciones externas con formato XML.
- Ejecucion local en Apple Silicon: al estar en formato MLX 4-bit con 17,382 GB de pesos, puede cargarse con mlx-lm en Macs con memoria unificada suficiente para pruebas y prototipado sin depender de GPU dedicada.
- Analisis de documentos con imagenes: combinando la torre de vision en BF16 y el contexto largo, sirve para extraer y resumir informacion de capturas, formularios o figuras dentro de flujos de trabajo de back office.
- Razonamiento previo a la respuesta en tareas matematicas o logicas: el modo de pensamiento permite resolver problemas paso a paso antes de emitir la respuesta final, util en entornos de evaluacion y tutoring.
- Despliegue en servidores con GPU unica: la variante de 3 bits se ha ejecutado en una NVIDIA H200 con MLX CUDA 0.33.0, por lo que la familia de cuantizaciones MLX permite servir el modelo en hardware de un solo nodo.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks academicos estandar (MMLU, HumanEval, GSM8K).

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Xylolabs MLX 4-bit | 17,382 GB | 0,016096 | 94,54 % | 0,216285 | 91,34 % | 0,027406 | 93,90 % | 32/33, 7/7 | XML tool-call OK |
| Xylolabs MLX 3-bit | 14,573 GB | 0,060999 | 89,34 % | 0,409673 | 85,56 % | 0,093208 | 88,63 % | 32/33, 7/7 | Por debajo de 4,5 bits por peso: para uso con memoria limitada |
| Xylolabs MLX 6-bit | 23,419 GB | 0,001779 | 97,98 % | 0,057379 | 96,24 % | 0,002524 | 98,19 % | 33/33, 6/7 | - |
| Xylolabs MLX 8-bit | 29,704 GB | 0,000521 | 98,47 % | 0,033274 | 97,48 % | 0,000532 | 98,68 % | 33/33, 6/7 | - |

No se han publicado resultados de benchmarks en la informacion disponible para el modelo base OpenMOSS-Team/ETA0-preview-27B-1204 (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: el repo de 4 bits pesa 17,382 GB, por lo que se necesita al menos esa cifra de memoria unificada o VRAM mas el margen para el contexto KV; con 262.144 tokens de contexto el consumo de KV crece de forma sustancial y no se especifica en la informacion disponible.
- GPU recomendadas: la model card indica que la variante de 3 bits se ha ejecutado en una NVIDIA H200 con MLX CUDA 0.33.0; no se detallan pruebas con otras GPU.
- Cabe en GPU de consumo: no disponible; no se indica soporte verificado en RTX 4090 u otras tarjetas consumer. En Apple Silicon se requiere memoria unificada superior a los 17,382 GB del archivo de 4 bits.
- Opciones de despliegue: mlx-lm 0.32.2 (comando `mlx_lm.generate`), build CUDA de MLX 0.33.0; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La model card advierte que sin `--max-tokens` mlx-lm se detiene tras 100 tokens y recomienda `--max-tokens 2048` porque el modelo razona antes de responder.
- Nota de compatibilidad: la model card indica que la ejecucion con la variante de 3 bits se ha probado en H200 y que aun no se ha probado en un Mac.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/ETA0-preview-27B-1204-MLX-4bit | 27B (segun denominacion) | 262.144 tokens | 4 bits (OBS/GPTQ, MLX) | Apache 2.0 | safetensors MLX | Publico en Hugging Face |
| Xylolabs/ETA0-preview-27B-1204-MLX-3bit | 27B (segun denominacion) | 262.144 tokens | 3 bits (MLX) | Apache 2.0 | safetensors MLX | Publico en Hugging Face |
| Xylolabs/ETA0-preview-27B-1204-MLX-6bit | 27B (segun denominacion) | 262.144 tokens | 6 bits (MLX) | Apache 2.0 | safetensors MLX | Publico en Hugging Face |
| Xylolabs/ETA0-preview-27B-1204-MLX-8bit | 27B (segun denominacion) | 262.144 tokens | 8 bits (MLX) | Apache 2.0 | safetensors MLX | Publico en Hugging Face |
| OpenMOSS-Team/ETA0-preview-27B-1204 | 27B (segun denominacion) | 262.144 tokens | BF16 sin cuantizar | Apache 2.0 | safetensors (18 shards) | Publico en Hugging Face |

No se dispone en la informacion proporcionada de comparativas con modelos de otros autores de la misma categoria.

## Limitaciones y advertencias

- Es una publicacion preview: el propio nombre del modelo incluye "preview" y el checkpoint base es de continuacion de entrenamiento, por lo que los resultados del step6000 original no deben atribuirse sin una evaluacion separada.
- La cuantizacion a 4 bits introduce degradacion medible: KL de 0,016096 en WikiText-2 y 0,216285 en chat frente al BF16, con un top-1 de 91,34 % en chat.
- La comprobacion de respuestas reporta 32/33 y 7/7, es decir, no hay acierto perfecto; el riesgo de alucinacion existe y no se ha caracterizado con benchmarks estandar.
- El limite de contexto de 262.144 tokens es una configuracion, no una evaluacion; el rendimiento real en contextos largos depende del runtime y de la memoria disponible.
- El modo de pensamiento previo a la respuesta implica latencia adicional y puede consumir el limite de 100 tokens por defecto de mlx-lm si no se ajusta `--max-tokens`.
- No se especifican idiomas soportados ni sesgos conocidos en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo hereda obligaciones del modelo base; se debe revisar el archivo LICENSE del repo.
- La torre de vision se conserva en BF16, por lo que no se beneficia de la reduccion de memoria de la cuantizacion y aumenta el consumo frente a un modelo solo de texto.
- Los pesos estan en formato MLX: requieren mlx-lm para inferencia, no son directamente utilizables en runtimes CUDA como vLLM sin una conversion previa.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-4bit
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B-1204
- ETA0-preview-27B (step6000): https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B
- Variante 3-bit: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-3bit
- Variante 6-bit: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-8bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/eta0-preview-27b-1204-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- BENCHMARKS.md del repo: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-4bit/blob/main/BENCHMARKS.md
