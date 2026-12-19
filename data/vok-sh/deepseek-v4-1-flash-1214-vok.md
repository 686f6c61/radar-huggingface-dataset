# vok-sh/DeepSeek-V4.1-Flash-1214-Vok

## Resumen

DeepSeek-V4.1-Flash-1214-Vok es una conversion cuantizada en precision mixta del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek, publicada por el usuario vok-sh para el motor de inferencia GizStack. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) orientado a generacion de texto y conversacion, que conserva los 384 expertos enrutados por capa del modelo original pero con pesos reducidos a 2 bits, mientras que otros pesos seleccionados usan FP4 y la cabeza de salida usa FP8. El codificador de vision del modelo base se ha eliminado, por lo que la variante es exclusivamente textual.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran escala (el paquete completo ocupa 356,9 GB) en una unica GPU de consumo RTX 5090 de 32 GB de VRAM apoyandose en 249 GiB de RAM del sistema, con una velocidad de decodificacion de 46,5 tokens/s en cargas de chat. Sin embargo, la principal advertencia es que los pesos solo son legibles por el runtime GizStack (Giz CLI 0.3.6 o superior): ni Transformers, ni vLLM, ni llama.cpp pueden cargarlos directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), 384 expertos enrutados por capa |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de servidor usa `--context 16384` |
| Tipos de cuantizacion | Precision mixta: expertos enrutados a 2 bits, otros pesos en FP4, cabeza de salida en FP8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en formato propietario GizStack (dos ficheros: 150,1 GB y 202,8 GB; total 352,9 GB) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, un transformer con arquitectura Mixture-of-Experts que mantiene 384 expertos enrutados por capa. Esta variante de vok-sh no reentrena el modelo: aplica una cuantizacion de precision mixta tensor a tensor para el motor GizStack, con expertos enrutados a 2 bits, pesos seleccionados en FP4 y la cabeza de salida en FP8. El codificador de vision del modelo original se ha omitido, de modo que la variante es solo de texto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF o DPO. La model card tampoco describe innovaciones tecnicas de atencion o decodificacion especulativa propias del modelo base; si menciona que el repositorio incluye pesos opcionales de draft (4,0 GB) para decodificacion especulativa, aunque en las pruebas del autor activarla con hasta cuatro tokens de draft redujo el rendimiento de chat a 32,5 tokens/s.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: las pruebas incluyen cargas de codigo, prosa y JSON con velocidades de 51,1 a 60,8 tokens/s.
- Salida estructurada en JSON: la carga JSON alcanzo 60,8 tokens/s en una sola peticion.
- Procesamiento de prompts largos: 2.407 tokens de entrada procesados a 594 tokens/s (TTFT de 4,05 s).
- Servidor compatible con clientes OpenAI: el ejemplo de despliegue expone una API compatible con OpenAI.
- Capacidades de vision: no disponibles (el codificador de vision se elimino en esta conversion).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con prompts de varios miles de tokens; en las pruebas, un prompt de 2.407 tokens produjo el primer token en 4,05 s con 594 tokens/s de procesamiento de entrada, lo que resulta adecuado para historiales de conversacion largos.
- Generacion de codigo asistida en local: con 53,5 tokens/s en decodificacion para cargas de codigo y una ventana de contexto configurable (el ejemplo usa 16.384 tokens), es viable como asistente de programacion en una estacion de trabajo con una RTX 5090.
- Generacion de salidas JSON estructuradas: los 60,8 tokens/s en la carga JSON lo hacen apto para pipelines que requieren respuestas estructuradas, como extraccion de datos o generacion de configuraciones.
- Procesamiento por lotes de peticiones concurrentes: con 32 slots y 2.048 filas, el servidor sostuvo 84,0 tokens/s agregados en 32 peticiones simultaneas sin errores de transporte, util para tareas de enriquecimiento de datos o generacion masiva.
- Redaccion de prosa y documentacion: la carga de prosa alcanzo 51,1 tokens/s, adecuada para generacion de textos largos en local sin depender de servicios en la nube.
- Despliegue en entornos con GPU de consumo y RAM abundante: al repartir el modelo entre 32 GB de VRAM y 249 GiB de RAM del sistema, permite ejecutar un MoE de gran escala en hardware de escritorio (Ryzen 9 9950X + RTX 5090) que de otro modo requeriria GPUs de datacenter.

## Benchmarks y rendimiento

Resultados autoinformados por el autor (GizBench, servidor en caliente, una RTX 5090 de 32 GB y 249 GiB de RAM):

| Carga | Tokens de entrada | Tokens de salida | TTFT | Decodificacion (tokens/s) | Tiempo total |
|---|---:|---:|---:|---:|---:|
| Chat | 53 | 392 | 753 ms | 46,5 | 9,16 s |
| Prosa | 47 | 512 | 596 ms | 51,1 | 10,60 s |
| Codigo | 42 | 512 | 686 ms | 53,5 | 10,23 s |
| JSON | 57 | 512 | 948 ms | 60,8 | 9,36 s |
| Prompt largo | 2.407 | no disponible | 4,05 s | 594 tokens/s de entrada | no disponible |

Peticiones concurrentes de codigo (`--slots 32 --rows 2048`, limite de 256 tokens de salida por peticion):

| Peticiones | Tokens de salida | Tiempo de pared | TTFT mediano | Tokens/s por lote | Tasa por peticion |
|---:|---:|---:|---:|---:|---:|
| 2 | 512 | 11,60 s | 938 ms | 44,1 | 22,1 |
| 4 | 1.024 | 17,41 s | 989 ms | 58,8 | 14,7 |
| 8 | 2.048 | 31,45 s | 1.314 ms | 65,1 | 8,1 |
| 32 | 8.064 | 96,00 s | 2.146 ms | 84,0 | 2,6 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 32 GB en una RTX 5090, combinados con 249 GiB de RAM del sistema; el motor usa GPU y memoria del sistema de forma conjunta y el minimo de RAM no ha sido medido.
- GPU recomendadas: el autor solo ha publicado pruebas con una RTX 5090 (32 GB, limite de 400 W), PCIe 5.0 x16 y Ryzen 9 9950X.
- Almacenamiento: 356,9 GB para el paquete completo (352,9 GB en dos ficheros safetensors) mas espacio temporal; se recomienda SSD rapido.
- Opciones de despliegue: exclusivamente Giz CLI 0.3.6 o superior con el motor GizStack; Transformers, vLLM y llama.cpp no pueden leer estos pesos. El servidor expone una API compatible con OpenAI.
- Latencia y throughput: TTFT de 596-948 ms en peticiones cortas y 4,05 s con 2.407 tokens de entrada; decodificacion de 46,5 a 60,8 tokens/s en una sola peticion y hasta 84,0 tokens/s agregados con 32 peticiones concurrentes. La decodificacion especulativa con hasta cuatro tokens de draft redujo el chat a 32,5 tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Vok (este) | no disponible (MoE, 384 expertos/capa) | no disponible (ejemplo con 16.384) | 46,5-60,8 tokens/s en RTX 5090 + 249 GiB RAM | MIT | Hugging Face, solo runtime GizStack |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1214-GizStack (gizai) | no disponible | no disponible | mismas pruebas GizBench | no disponible | Hugging Face (gizai) |

No se dispone de datos suficientes para comparar con alternativas de otros autores en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Dependencia total del runtime: los pesos solo son legibles por Giz CLI 0.3.6 o superior con el motor GizStack; no funcionan con Transformers, vLLM ni llama.cpp.
- Requisito de memoria inusual: necesita 32 GB de VRAM mas 249 GiB de RAM del sistema en la configuracion probada; el minimo de RAM no esta medido.
- Tamano de descarga muy elevado: 356,9 GB mas espacio temporal, con dos ficheros safetensors obligatorios (150,1 GB y 202,8 GB).
- Sin vision: el codificador de vision del modelo base se ha eliminado; el servidor debe arrancarse con `--no-vision`.
- Decodificacion especulativa contraproducente: activar drafts con hasta cuatro tokens redujo el rendimiento de chat de 46,5 a 32,5 tokens/s en las pruebas del autor.
- Benchmarks autoinformados: todos los datos de rendimiento provienen del propio autor, con una build del motor desde codigo fuente y copia local de los pesos.
- Idiomas soportados no disponibles, por lo que no se puede garantizar el comportamiento multilingue.
- Riesgo de alucinacion y sesgos: no se ha publicado informacion sobre evaluaciones de sesgo, seguridad o fiabilidad; la cuantizacion agresiva a 2 bits en los expertos puede degradar la calidad respecto al modelo base.
- Licencia MIT: permite uso comercial, pero el modelo base y los terminos del runtime GizStack deben verificarse por separado.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano real del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/vok-sh/DeepSeek-V4.1-Flash-1214-Vok
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Conversion GizStack de gizai: https://huggingface.co/gizai/DeepSeek-V4.1-Flash-1214-GizStack/tree/main
- Rama fp4: https://huggingface.co/gizai/DeepSeek-V4.1-Flash-1214-GizStack/tree/fp4
- Documentacion del formato GizStack: https://gizstack.com/docs/platform/llm-formats#gizstack-the-gizstack-weights-format
- Guia de instalacion: https://gizstack.com/download
- Catalogo de releases: https://gizstack.com/api/releases
- Benchmarks GizBench: https://bench.gizstack.com/models/deepseek-v4.1-flash-1214
- Ejecucion de chat: https://bench.gizstack.com/runs/run-01a275195e36d61c80fd
- Ejecucion de prosa: https://bench.gizstack.com/runs/run-01a275195e38d84024cc
- Ejecucion de codigo: https://bench.gizstack.com/runs/run-01a275195e39cc66738a
- Ejecucion JSON: https://bench.gizstack.com/runs/run-01a275195e3a4ffee220
- Ejecucion con prompt largo: https://bench.gizstack.com/runs/run-01a275195e3be0e7758d
- Ejecucion con decodificacion especulativa: https://bench.gizstack.com/runs/run-01a275149e1faba9788d
