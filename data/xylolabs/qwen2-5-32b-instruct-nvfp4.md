# Xylolabs/Qwen2.5-32B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen2.5-32B-Instruct-NVFP4 es una version cuantizada en NVFP4 (formato de coma flotante de 4 bits de NVIDIA) del modelo Qwen/Qwen2.5-32B-Instruct, publicado por el usuario Xylolabs. No se trata de un modelo nuevo entrenado desde cero, sino de un checkpoint derivado que reduce el peso del modelo original de aproximadamente 65 GB en BF16 a 20,67 GB manteniendo `embed_tokens`, `lm_head` y las capas de normalizacion en BF16. La cuantizacion se realizo con ModelOpt en el esquema `W4A16_NVFP4`, es decir, pesos en 4 bits y activaciones en 16 bits.

El modelo base, Qwen2.5-32B-Instruct, es un transformer decoder-only denso de 32.763.876.352 parametros desarrollado por Alibaba Qwen, con una ventana de contexto nativa de 131.072 tokens (ampliable a 32.768 tokens de salida generada) y entrenamiento sobre 18 billones de tokens. Esta version cuantizada hereda todas las capacidades del original (generacion de texto, razonamiento, codigo, matematicas, tool calling, capacidades multilingues en mas de 29 idiomas) y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha es practica: permite desplegar un modelo de 32B en hardware con menos memoria de la que exigiria el BF16, con una degradacion medida muy baja (KL de 0,048 en WikiText-2 y 0,049 en chat, con una tasa de acuerdo top-1 del 92,5 % y 93,75 % respectivamente frente al BF16). El checkpoint esta pensado para entornos con GPUs NVIDIA que soporten NVFP4 (arquitecturas Blackwell y posteriores) y para pipelines de `transformers` y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2) |
| Parametros totales | 32.763.876.352 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens en el modelo base (heredado; no se explicita en la model card de la version cuantizada) |
| Tipos de cuantizacion | NVFP4 (W4A16), pesos en 4 bits y activaciones en 16 bits; `embed_tokens`, `lm_head` y layer norms en BF16 |
| Idiomas soportados | no disponible en la model card de la version cuantizada (el modelo base declara mas de 29 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards, 20,670 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-32B-Instruct: un transformer decoder-only denso con atencion causal estandar, RoPE, normalizacion RMSNorm y activacion SwiGLU, sin mezcla de expertos. El modelo base fue preentrenado por Alibaba Qwen sobre 18 billones de tokens y posteriormente ajustado con instrucciones y preferencias (SFT y optimizacion de preferencias) para el modo conversacional. La version de Xylolabs no reentrena el modelo: aplica cuantizacion post-entrenamiento con NVIDIA ModelOpt en el esquema `W4A16_NVFP4`, manteniendo en BF16 las partes mas sensibles a la precision (embeddings, cabeza de salida y layer norms) para preservar la calidad.

La innovacion tecnica de esta ficha es la cuantizacion NVFP4, un formato de 4 bits con escala de bloque y escala global que NVIDIA introduce en sus GPUs Blackwell. Segun la model card, la evaluacion se realizo en una NVIDIA H200 con PyTorch y `transformers 5.27.0` en modo W4A16, comparando frente al checkpoint BF16 en WikiText-2, conversacion y texto reservado. El resultado es una divergencia KL de 0,048424 en WikiText-2, 0,049843 en chat y 0,014290 en texto reservado, con acuerdos top-1 del 92,50 %, 93,75 % y 94,86 % respectivamente, y una comprobacion de respuestas de 33/33 frente a 32/33 del BF16 sin regresiones. No se detalla en la informacion disponible si se aplicaron tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del ajuste de instrucciones de Qwen2.5-32B-Instruct.
- Razonamiento y resolucion de problemas de matematicas y logica, con capacidad de cadena de pensamiento en el modelo base.
- Generacion y comprension de codigo en multiples lenguajes de programacion.
- Soporte de tool calling y function calling, tal como declara el modelo base Qwen2.5.
- Capacidad para agentes y razonamiento multi-paso, incluyendo uso de herramientas externas.
- Capacidades multilingues amplias (el modelo base declara mas de 29 idiomas; la model card cuantizada no detalla la lista).
- Generacion de texto largo: el modelo base soporta hasta 8.192 tokens de salida en el ajuste original y contexto de 131.072 tokens.
- No se documentan capacidades de vision ni audio en esta version.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a la ventana de 131.072 tokens del modelo base, manteniendo el hilo de la conversacion y recuperando informacion de historiales extensos sin truncar.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para generar parches, tests o documentacion, con la ventaja de que el checkpoint de 20,67 GB reduce el coste de memoria frente al BF16.
- Asistente de razonamiento y matematicas: util para resolver problemas paso a paso en entornos educativos o de analisis, aprovechando la capacidad de cadena de pensamiento del modelo base.
- Despliegue en GPUs con memoria limitada: al ocupar 20,67 GB en NVFP4, permite servir un modelo de 32B en GPUs de 24 GB o 48 GB que no podrian alojar el BF16 completo, siempre que la GPU soporte NVFP4 (Blackwell o posterior).
- Procesamiento de documentos largos: resumen, extraccion de entidades y question answering sobre contratos, informes o articulos que superen los 100.000 tokens, gracias al contexto extendido del modelo base.
- Agentes autonomos con herramientas: integracion en flujos multi-paso donde el modelo decide que funcion invocar, interpreta el resultado y continua la tarea, apoyandose en el soporte de function calling.
- Generacion de contenido multilingue: redaccion y traduccion en los idiomas cubiertos por el modelo base, con la ventaja de un checkpoint mas ligero para servir en produccion.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion frente al BF16, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K). Se reproducen a continuacion los datos disponibles:

| Metrica | Xylolabs NVFP4 | Referencia BF16 |
|---|---:|---:|
| Tamano del checkpoint | 20,670 GB | no disponible en la ficha |
| WikiText-2 KL | 0,048424 | 0 (referencia) |
| WikiText-2 top-1 | 92,50 % | 100 % (referencia) |
| Chat KL | 0,049843 | 0 (referencia) |
| Chat top-1 | 93,75 % | 100 % (referencia) |
| Held-out KL | 0,014290 | 0 (referencia) |
| Held-out top-1 | 94,86 % | 100 % (referencia) |
| Answer check | 33/33 | 32/33 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para esta version cuantizada. Para esos datos habria que consultar la model card del modelo base Qwen/Qwen2.5-32B-Instruct.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20,7 GB solo para los pesos en NVFP4; anadir memoria para el contexto KV cache (crece con la longitud de contexto y el batch) y overhead del runtime. Para contexto completo de 131.072 tokens se requiere bastante mas memoria adicional.
- GPU recomendadas: NVIDIA H200 (usada en la evaluacion de la model card) y GPUs Blackwell (B200, RTX 50xx) que soporten NVFP4 de forma nativa. La model card indica que la medicion se hizo en H200 con PyTorch y `transformers 5.27.0`.
- Compatibilidad con consumer GPU: el tamano de 20,67 GB encaja teoricamente en GPUs de 24 GB (RTX 4090, RTX 3090), pero NVFP4 requiere soporte hardware especifico; en GPUs Ampere o Ada la cuantizacion podria no ejecutarse de forma nativa y degradar el rendimiento o requerir emulacion.
- Opciones de despliegue: `transformers` (libreria declarada), text-generation-inference (tag `text-generation-inference` en el repo) y endpoints compatibles (tag `endpoints_compatible`). No se confirma soporte de vLLM, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-32B-Instruct-NVFP4 | 32,76 B | 131.072 (heredado) | NVFP4 W4A16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-32B-Instruct (BF16) | 32,76 B | 131.072 | BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-32B-Instruct-GPTQ-Int4 | 32,76 B | 131.072 | GPTQ 4 bits | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-32B-Instruct-AWQ | 32,76 B | 131.072 | AWQ 4 bits | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye datos de rendimiento de tareas que permitan comparar con otros modelos de 32B de la competencia. La diferencia practica entre esta version y las alternativas GPTQ/AWQ es el formato NVFP4, orientado a GPUs NVIDIA Blackwell, y el mayor peso de las capas en BF16 (embeddings, lm_head, norms) para preservar precision.

## Limitaciones y advertencias

- Alucinacion: como todo modelo generativo, puede producir afirmaciones falsas con apariencia de verosimilitud; no se han publicado evaluaciones especificas de factualidad en esta version.
- Sesgos: no se documentan analisis de sesgo en la model card de la version cuantizada; hereda los sesgos del modelo base Qwen2.5-32B-Instruct, que no se detallan aqui.
- Degradacion por cuantizacion: aunque la divergencia KL es baja (0,048 en WikiText-2), existe una perdida medible frente al BF16 (top-1 del 92,5 % en WikiText-2). En tareas muy sensibles a la precision puede requerir validacion adicional.
- Dependencia de hardware: NVFP4 esta pensado para GPUs NVIDIA con soporte nativo (Blackwell y posteriores); en hardware sin soporte, el rendimiento o la compatibilidad pueden verse comprometidos.
- Idiomas: la model card de la version cuantizada no especifica la lista de idiomas; la cobertura real depende del modelo base y no esta validada para esta version.
- Contexto: la longitud de contexto de 131.072 tokens se hereda del modelo base, pero no se confirma en la ficha de la version cuantizada que se haya validado a esa longitud tras la cuantizacion.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar el archivo NOTICE y la licencia del modelo base para cumplir con las atribuciones.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-32B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- BENCHMARKS.md (en el repo): https://huggingface.co/Xylolabs/Qwen2.5-32B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv (en el repo): https://huggingface.co/Xylolabs/Qwen2.5-32B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Revision del modelo base citada: `5ede1c97bbab6ce5cda5812749b4c0bdf79b18dd`
