# Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit

## Resumen

Qwen3-4B-Instruct-2507-MLX-8bit es una cuantizacion de 8 bits del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion en Apple Silicon. El modelo base es un transformer denso de 4.022 millones de parametros (4B), afinado para instrucciones y conversacion, y esta disenado para tareas de generacion de texto, razonamiento y codigo en entornos con recursos limitados.

La relevancia de esta publicacion radica en su fidelidad respecto al modelo original: segun la model card, la version 8-bit mantiene una divergencia KL de 0.000614 en WikiText-2 y un top-1 del 98,63% frente a la referencia BF16, con un tamano de solo 4,27 GB. Esto la convierte en una opcion practica para desplegar Qwen3-4B en Macs con memoria unificada, manteniendo una calidad muy cercana al modelo sin cuantizar.

El modelo conserva la licencia Apache 2.0 del original, lo que permite uso comercial sin restricciones adicionales. La ficha se centra en esta variante cuantizada; los detalles de arquitectura y entrenamiento provienen del modelo base Qwen3-4B-Instruct-2507.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit (MLX); existen variantes 3-bit, 4-bit y 6-bit del mismo autor |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, libreria mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Instruct-2507 es un transformer denso de 4B parametros de la familia Qwen3, afinado para seguir instrucciones y mantener conversaciones multi-turno. Esta variante concreta es una cuantizacion de 8 bits realizada por Xylolabs mediante su herramienta tensix-bfp-gptq, empaquetada en formato MLX para inferencia en Apple Silicon con la libreria mlx-lm (version 0.32.2 segun la model card).

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La model card de esta variante se centra en la evaluacion de la cuantizacion: reporta divergencia KL y acuerdo top-1 frente a la referencia BF16 en tres conjuntos (WikiText-2, Chat y Held-out), lo que permite cuantificar la perdida de calidad introducida por la compresion a 8 bits.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Instruct.
- Razonamiento y resolucion de problemas de complejidad media.
- Generacion de codigo y tareas de programacion basicas-intermedias.
- Capacidades matematicas propias de un modelo de 4B afinado para instrucciones.
- Soporte de tool calling y function calling segun las capacidades del modelo base (no verificado de forma independiente en esta variante).
- Uso en flujos de agente y razonamiento multi-paso, limitado por el tamano del modelo.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Inferencia local en Apple Silicon mediante MLX, con contexto de hasta 32K.

## Casos de uso

- Asistente de desarrollo local en Mac: el modelo puede ejecutarse con mlx-lm en un equipo Apple Silicon y usarse como asistente de codigo en el editor, aprovechando sus 4,27 GB de pesos para no saturar la memoria unificada.
- Prototipado rapido de aplicaciones conversacionales: al caber en memoria de un portatil, permite iterar sobre prompts y flujos de chat sin depender de APIs externas ni de GPUs dedicadas.
- Generacion de codigo en pipelines de CI/CD: su soporte de tool calling (heredado del base) permite integrarlo en tareas de revision o generacion de fragmentos de codigo en entornos con recursos acotados.
- Procesamiento de documentos con contexto largo: la ventana de 32K permite resumir o extraer informacion de documentos de varias decenas de paginas en una sola pasada.
- Atencion al cliente automatizada en despliegues on-device: el modelo puede gestionar conversaciones multi-turno en local, lo que resulta util cuando los datos no deben salir del dispositivo.
- Educacion y experimentacion: su licencia Apache 2.0 y su bajo requisito de hardware lo hacen adecuado para laboratorios docentes donde se ensenan tecnicas de cuantizacion e inferencia local.
- Evaluacion de cuantizacion: la model card incluye metricas KL y top-1 que permiten usar esta variante como referencia para comparar estrategias de compresion en MLX.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad de la cuantizacion frente a la referencia BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 4,27 GB | 0,000614 | 98,63% | 0,000708 | 98,69% | 0,000567 | 98,96% |
| MLX 6-bit | 3,366 GB | 0,002537 | 97,09% | 0,002420 | 97,57% | 0,002365 | 97,41% |
| MLX 4-bit | 2,318 GB | 0,061853 | 87,951% | 0,051801 | 88,941% | 0,055271 | 88,922% |
| MLX 3-bit | 2,039 GB | 0,115213 | 85,83% | 0,116386 | 85,57% | 0,104573 | 86,02% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 4,3 GB para los pesos en 8 bits; la model card recomienda equipos Apple Silicon con 128 GB, 256 GB o 512 GB de memoria unificada para contexto de 32K, aunque en la practica el modelo cabe en configuraciones mucho menores.
- GPU recomendadas: no aplica GPU dedicada; el formato MLX esta pensado para Apple Silicon (series M1/M2/M3/M4).
- Cabe en consumer hardware: si, en cualquier Mac con memoria unificada suficiente (el propio modelo ocupa 4,3 GB).
- Opciones de despliegue: mlx-lm (version 0.32.2 segun la model card) mediante `mlx_lm.generate`; no esta pensado para vLLM, llama.cpp, Ollama ni TGI, que requieren otros formatos de pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia |
|---|---|---|---|---|
| Xylolabs Qwen3-4B-Instruct-2507 MLX 8-bit | 4B | 32K | MLX safetensors | Apache 2.0 |
| Xylolabs Qwen3-4B-Instruct-2507 MLX 4-bit | 4B | 32K | MLX safetensors | Apache 2.0 |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | safetensors | Apache 2.0 |

La comparativa se limita a las variantes del mismo autor presentes en la model card; no se dispone de datos de rendimiento de tareas para comparar con otros modelos de 4B.

## Limitaciones y advertencias

- Al ser una cuantizacion de 8 bits, existe una perdida minima pero no nula de calidad frente al modelo BF16 (KL de 0,000614 en WikiText-2).
- El modelo esta empaquetado exclusivamente para MLX; no es directamente utilizable en ecosistemas CUDA, vLLM o llama.cpp sin conversion.
- Al tratarse de un modelo de 4B, su capacidad de razonamiento complejo y de seguir instrucciones muy largas es inferior a la de modelos mayores.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de sesgo o robustez en la informacion disponible.
- Idiomas soportados no documentados en esta variante; conviene validar el comportamiento en castellano antes de usarlo en produccion.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los ficheros LICENSE y NOTICE del repositorio.
- La model card recomienda configuraciones de memoria muy altas (128-512 GB) que no reflejan el requisito real del modelo; el peso de 4,3 GB sugiere que funciona en equipos mucho mas modestos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-3bit
- Repositorio MLX: https://github.com/ml-explore/mlx
- Herramienta de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
