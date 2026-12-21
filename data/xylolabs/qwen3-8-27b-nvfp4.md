# Xylolabs/Qwen3.8-27B-NVFP4

## Resumen

Xylolabs/Qwen3.8-27B-NVFP4 es una cuantizacion en formato NVFP4 (FP4 E2M1 con grupos de 16, generada con ModelOpt y OBS/GPTQ) del modelo Qwen/Qwen3.8-27B. El repositorio lo publica Xylolabs y esta pensado para servir el modelo base en GPUs NVIDIA con soporte de FP4 (por ejemplo, H200) reduciendo el peso de 20,59 GB frente a la version en BF16, con una perdida de precision medida y documentada.

El modelo base es multimodal (etiqueta image-text-to-text en el pipeline) y esta orientado a generacion de texto conversacional. La ficha del autor no detalla arquitectura interna, numero de parametros, contexto ni idiomas: solo indica el origen (Qwen3.8-27B), el metodo de cuantizacion y las metricas de fidelidad frente a BF16. Es relevante ahora porque permite desplegar un modelo de 27B en precision de 4 bits con un impacto medido en calidad (KL de 0,017965 en WikiText-2 y 94,30 % de coincidencia top-1), lo que facilita la inferencia en hardware NVIDIA de ultima generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base Qwen/Qwen3.8-27B, tag qwen3_5) |
| Parametros totales | no disponible (el identificador indica 27B, dato no verificado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, grupos de 16, W4A16) generada con ModelOpt y OBS/GPTQ |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base ni su proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo unico documentado es el procedimiento de cuantizacion: se parte de Qwen/Qwen3.8-27B y se aplica una cuantizacion NVFP4 con ModelOpt, usando FP4 E2M1 con grupos de 16 y una tecnica OBS/GPTQ. El esquema de computo es W4A16 (pesos en 4 bits, activaciones en 16 bits), segun la seccion de accuracy de la model card.

La validacion se realizo en NVIDIA H200 con PyTorch y transformers 5.27.0, comparando frente a BF16 en WikiText-2, conversacion (chat) y texto reservado (held-out). No se mencionan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Capacidad multimodal de entrada imagen-texto segun el tag image-text-to-text del repositorio.
- Cuantizacion NVFP4 con precision medida: top-1 del 94,30 % en WikiText-2, 93,02 % en chat y 93,94 % en held-out frente a BF16.
- Verificacion de respuestas: 7/7 en el "Answer check" reportado por el autor.
- Compatibilidad con endpoints (tag endpoints_compatible) y con el flujo de vLLM indicado en la model card.
- No se documentan capacidades de tool calling, agentes, modo thinking, audio ni razonamiento multi-paso.

## Casos de uso

- Despliegue de chat conversacional en produccion: el modelo base es conversacional y la cuantizacion NVFP4 reduce el peso a 20,59 GB, lo que permite servirlo en GPUs NVIDIA con soporte FP4 manteniendo una coincidencia top-1 del 93,02 % en conversacion frente a BF16.
- Inferencia de bajo coste en H200: la model card valida el formato en NVIDIA H200 con W4A16, por lo que es adecuado para entornos donde se quiere maximizar el rendimiento por GPU sin reentrenar.
- Integracion en pipelines de transformers: el repositorio usa la libreria transformers y safetensors, lo que facilita cargarlo con la API estandar en scripts de evaluacion o prototipado.
- Servicio via vLLM: la model card enlaza vllm-project/vllm, de modo que el modelo puede exponerse como endpoint compatible con la API de vLLM para aplicaciones de generacion de texto.
- Evaluacion comparativa de cuantizaciones: al incluir metricas KL y top-1 frente a BF16 en tres conjuntos, sirve como referencia para decidir si la perdida de precision es aceptable en una tarea concreta.
- Procesamiento de entradas imagen-texto: el tag image-text-to-text indica soporte multimodal de entrada, util en tareas que combinan imagen y texto (no se detallan capacidades concretas en la model card).
- Experimentacion en investigacion: util para estudiar el impacto de NVFP4 con grupos de 16 y OBS/GPTQ sobre un modelo de 27B en tareas de lenguaje.

## Benchmarks y rendimiento

Datos de fidelidad frente a BF16 reportados por el autor (NVIDIA H200, PyTorch, transformers 5.27.0, W4A16):

| Metrica | Valor |
|---|---|
| Tamano | 20,59 GB |
| WikiText-2 KL | 0,017965 |
| WikiText-2 top-1 | 94,30 % |
| Chat KL | 0,044054 |
| Chat top-1 | 93,02 % |
| Held-out KL | 0,029068 |
| Held-out top-1 | 93,94 % |
| Answer check | 7/7 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 20,6 GB en safetensors; con overhead de activaciones y KV cache se requiere algo mas, aunque la model card no da una cifra de VRAM total.
- GPU recomendadas: NVIDIA H200 es la GPU usada en la validacion del autor; el formato NVFP4 requiere GPUs NVIDIA con soporte de FP4.
- Cabe en GPU consumer: no disponible; no se documenta compatibilidad con GPUs consumer (la cuantizacion NVFP4 es especifica de hardware NVIDIA de ultima generacion).
- Opciones de despliegue: transformers (libreria declarada), vLLM (enlazado en la model card) y el Model Zoo run guide de Xylolabs.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.8-27B-NVFP4 | no disponible (base 27B) | no disponible | NVFP4 (W4A16) | apache-2.0 | Hugging Face, 303 descargas |
| Qwen/Qwen3.8-27B (BF16) | no disponible (base 27B) | no disponible | BF16 | no disponible en esta ficha | Hugging Face (modelo base) |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni riesgo de alucinacion; al ser una cuantizacion de un modelo base, hereda las limitaciones del original, que no se detallan aqui.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue.
- Longitud de contexto no disponible: no se debe planificar el despliegue en funcion de una ventana concreta.
- La cuantizacion introduce una perdida de precision medible: KL de 0,017965 en WikiText-2, 0,044054 en chat y 0,029068 en held-out, con top-1 entre el 93,02 % y el 94,30 % frente a BF16.
- Requiere hardware NVIDIA con soporte NVFP4 (validado en H200); no es un formato portable a GPUs consumer ni a CPUs.
- El recuento de parametros del repositorio esta sin verificar y no debe usarse para inferir tamano de pesos ni VRAM.
- Licencia apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.8-27B.
- El repositorio tiene 0 likes y 303 descargas, por lo que la comunidad de validacion es reducida.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3.8-27b-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio de assets/quantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.8-27B-NVFP4/blob/main/BENCHMARKS.md
