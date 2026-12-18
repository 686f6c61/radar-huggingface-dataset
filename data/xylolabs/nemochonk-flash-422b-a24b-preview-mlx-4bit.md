# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-4bit

## Resumen

NemoChonk-Flash-422B-A24B-Preview-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview (tambien denominado Mistral 5 Flash Preview), un modelo de lenguaje de tipo mixture-of-experts con 422,1B de parametros totales y 24,1B activos por token. Lo publica Xylolabs y esta pensado para ejecutarse en Apple Silicon mediante Metal, ya que el soporte oficial de `mlx-lm` para la arquitectura `mistral_large5` todavia no esta disponible.

El modelo base es multimodal (entrada de texto e imagen, salida de texto), con una ventana de contexto de 1M tokens y tres niveles de esfuerzo de razonamiento (low, high, max). Su punto fuerte declarado son las cargas de trabajo agenticas y de programacion, incluyendo uso de herramientas en varios pasos y tareas de largo horizonte. Fue preentrenado conjuntamente con NVIDIA en el marco del Nemotron Coalition.

La relevancia de esta publicacion concreta es que reduce un modelo de 422B a un repositorio de aproximadamente 236,6 GB con 4,48 bits por peso, manteniendo los expertos enrutados en MXFP4 nativo (group_size=32), las proyecciones de texto no enrutadas en 8 bits afines calibrados (group_size=64) y los pesos de vision en BF16. Segun la model card, la divergencia media frente a la referencia nativa MXFP4+BF16 es de 0,00271 KL, con un top-1 del 98,16% y 7/7 en la comprobacion de respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (familia `mistral_large5`) |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 4 bits MLX (expertos enrutados en MXFP4 nativo con group_size=32; proyecciones de texto no enrutadas en 8 bits afines calibrados con group_size=64; vision en BF16) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other`) |
| Formato de pesos | safetensors MLX, con `tekken.json` y cargador Metal propio `mlx_mistral_large5.py` |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con 422,1B de parametros totales y 24,1B activos, disenado para ofrecer rendimiento de frontera con un coste de inferencia por token mucho menor que un modelo denso de tamano equivalente. El tokenizador es `n4-v6`, con un vocabulario de aproximadamente 262k tokens. El modelo base se preentreno de forma conjunta con NVIDIA a traves del Nemotron Coalition, aunque la informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion tecnica mas destacable de esta ficha es la propia receta de cuantizacion: los expertos enrutados se mantienen en MXFP4 nativo sin recuantizar, las proyecciones de texto no enrutadas usan 8 bits afines con calibracion (group_size=64) y la torre de vision permanece en BF16. El resultado son 4,48 bits por peso efectivos sobre un repositorio de 236,54 GB. Ademas, el modelo expone un parametro de esfuerzo de razonamiento (low, high, max) que permite ajustar latencia frente a precision por peticion.

## Capacidades

- Generacion de texto y razonamiento con tres niveles de esfuerzo configurables (low, high, max; por defecto high).
- Entrada multimodal: texto e imagen de entrada, salida de texto.
- Programacion y tareas agenticas, con enfasis declarado en uso de herramientas en varios pasos y tareas de largo horizonte.
- Ventana de contexto de 1M tokens, adecuada para documentos extensos y sesiones agenticas prolongadas.
- Soporte de tool calling y function calling para flujos de agentes.
- Razonamiento multi-paso con descomposicion explicita de tareas cuando se le indica en el mensaje de sistema.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento controlable por peticion mediante el parametro `reasoning_effort` del tokenizador `mistral-common`.

## Casos de uso

- Copiloto de programacion en produccion: el modelo puede integrarse en pipelines de CI/CD y editores para revisar codigo, proponer parches y ejecutar llamadas a herramientas, aprovechando su rendimiento declarado en programacion y su soporte de tool calling.
- Agentes autonomos de largo horizonte: sesiones agenticas de muchos pasos que requieren mantener estado y contexto durante miles de tokens se benefician de la ventana de 1M tokens y del modo de razonamiento max para tareas complejas.
- Analisis de documentos extensos: contratos, informes tecnicos o expedientes de cientos de miles de tokens pueden procesarse en una sola pasada sin troceado agresivo, con la torre de vision para paginas escaneadas.
- Atencion al cliente automatizada: conversaciones multi-turno con historial largo, donde el nivel de esfuerzo low reduce la latencia en consultas sencillas y high se reserva para incidencias complejas.
- Extraccion estructurada de informacion: con few-shot y un mensaje de sistema que fije el esquema de salida, el modelo puede extraer campos de facturas, formularios o imagenes de documentos.
- Investigacion y prototipado en Apple Silicon: desarrolladores con Mac Studio o Mac Pro con memoria unificada amplia pueden ejecutar el modelo en local mediante el cargador Metal incluido, sin depender de GPUs NVIDIA.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas KL frente a la referencia nativa, util para equipos que quieran medir el impacto de la cuantizacion 4-bit en sus propias tareas.

## Benchmarks y rendimiento

La model card incluye datos de calidad de la cuantizacion frente a la referencia nativa MXFP4+BF16 (160x512 tokens en WikiText-2, chat de Mistral v15 y texto reservado):

| Variante | Tamano | bpw | KL media | KL Wiki | KL chat | KL reservado | Top-1 | Comprobacion de respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-4bit (MXFP4 + 8-bit) | 236,54 GB | 4,48 | 0,00271 | 0,00268 | 0,00169 | 0,00375 | 98,16% | 7/7 |

La model card del modelo base incluye tambien una comparativa parcial del Artificial Analysis Intelligence Index v5.0.2:

| Benchmark | Mistral 5 Flash Preview (Max) 422,1B total, 24,1B activos | DeepSeek V4.1 Flash 1214 (Max) 552B total, 8B prefill / 16B decode | GLM-5.3 744B total, 40B activos | Amazon Ergo 1,1T total, 55B activos |
| --- | --- | --- | --- | --- |
| Intelligence Index total | 40,4 | 40,6 | 31,3 | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks clasicos como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- El repositorio ocupa 236,6 GB, por lo que la inferencia requiere al menos esa cantidad de memoria disponible para los pesos, mas la memoria de trabajo del contexto KV.
- El modelo base declara hardware de referencia de 8xH100, 4xH200, 2xB200 o 2xB300 para el modelo sin cuantizar; esta variante MLX 4-bit esta orientada a Apple Silicon.
- En Apple Silicon, la memoria unificada es el factor limitante: harian falta equipos con 256 GB o mas de memoria unificada (Mac Studio o Mac Pro de gama alta) para cargar los pesos completos con margen para el contexto.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) ni en configuraciones de una o dos GPU de 80 GB.
- Despliegue: el repositorio incluye un cargador Metal propio (`mlx_mistral_large5.py`) porque el soporte de `mlx-lm` para `mistral_large5` esta pendiente. Se necesitan `mlx`, `mistral-common` y `huggingface-hub`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Mistral 5 Flash Preview (este modelo, cuantizado MLX 4-bit) | 422,1B | 24,1B | 1M | Mistral 5 Ecosystem Open-Weight License | Hugging Face, formato MLX |
| DeepSeek V4.1 Flash 1214 | 552B | 8B (prefill) / 16B (decode) | no disponible | no disponible | no disponible |
| GLM-5.3 | 744B | 40B | no disponible | no disponible | no disponible |
| Amazon Ergo | 1,1T | 55B | no disponible | no disponible | no disponible |

En el Intelligence Index v5.0.2, Mistral 5 Flash Preview (Max) obtiene 40,4 frente a 40,6 de DeepSeek V4.1 Flash 1214 y 31,3 de GLM-5.3, segun los datos parciales de la model card.

## Limitaciones y advertencias

- La model card declara explicitamente que el modelo no esta disenado para diagnostico medico, asesoramiento legal ni otras decisiones de alto riesgo sin revision humana.
- Riesgo de alucinacion: no se documentan tasas de alucinacion en la informacion disponible; en tareas de codigo y agentes conviene validar las salidas con pruebas y herramientas.
- La cuantizacion introduce una divergencia medible frente a la referencia nativa (KL media 0,00271, top-1 98,16%); en tareas sensibles a la precision puede ser preferible usar los pesos sin cuantizar.
- El soporte de `mlx-lm` para `mistral_large5` esta pendiente, por lo que la carga depende de un script incluido en el repositorio; esto puede afectar a la mantenibilidad y a la integracion con herramientas estandar.
- La licencia Mistral 5 Ecosystem Open-Weight License es de tipo `other`: hay que revisar sus terminos antes de un uso comercial en produccion.
- No se dispone de la lista de idiomas soportados ni de evaluaciones multilingues.
- El modelo base es multimodal de entrada, pero la salida es solo texto; no genera imagenes.
- El esfuerzo de razonamiento max incrementa el tiempo de respuesta y el consumo de tokens, lo que puede encarecer cargas de alto volumen.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-4bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Benchmarks de la cuantizacion: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-4bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-4bit/blob/main/LICENSE.md
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
