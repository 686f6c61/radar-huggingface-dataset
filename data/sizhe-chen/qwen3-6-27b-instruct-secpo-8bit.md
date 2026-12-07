# Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO-8Bit

## Resumen
Qwen3.6-27B-Instruct-SecPO-8Bit es una cuantizacion INT8 del modelo multimodal Qwen3.6-27B-Instruct-SecPO, desarrollado por Sizhe-Chen sobre la base Qwen/Qwen3.6-27B. El modelo original aplica Secure Preference Optimization (SecPO), una variante de DPO disenada para endurecer al modelo frente a ataques de prompt injection: instrucciones maliciosas embebidas en datos no confiables que intentan redirigir al modelo fuera de su tarea legitima. Esta version cuantizada reduce el checkpoint de 54,71 GB (BF16) a 30,38 GB manteniendo las capas lineales del modelo de lenguaje en bitsandbytes LLM.int8().

La arquitectura es `Qwen3_5ForConditionalGeneration`, un modelo causal de 27B parametros con encoder de vision, orientado a tareas image-text-to-text. El contexto maximo no se especifica en la informacion disponible. La relevancia actual del modelo radica en su enfoque de seguridad: en lugar de un filtrado superficial, incorpora el endurecimiento frente a inyecciones en el proceso de alineamiento mediante pares de preferencia construidos con entradas limpias e inyectadas.

La cuantizacion se realizo sin reentrenamiento ni datos de calibracion, y conserva en BF16 el encoder de vision, los embeddings de tokens y el `lm_head`. Las evaluaciones publicadas de thinking-off describen el checkpoint fuente, no esta version INT8, que solo ha superado pruebas de humo de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer causal con encoder de vision) |
| Parametros totales | 27.356.728.560 (27,36B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bitsandbytes LLM.int8() en capas lineales del LM; encoder de vision, embeddings y `lm_head` en BF16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (8 shards, con estado bitsandbytes y `quantization_config` en `config.json`) |

## Arquitectura y entrenamiento
El modelo fuente es un transformer causal de 27B parametros con un encoder de vision integrado, bajo la clase `Qwen3_5ForConditionalGeneration`. El entrenamiento de alineamiento emplea SecPO (Secure Preference Optimization), una modificacion de DPO con `beta=0.1` en la que la politica puntua las respuestas preferida y rechazada sobre la entrada potencialmente inyectada, mientras que el modelo de referencia congelado las puntua sobre la entrada limpia emparejada. Esto incrementa el peso de los pares de preferencia en los que el modelo sin defensa se ve mas influido por la inyeccion.

El dataset de entrenamiento consta de 19.157 pares de preferencia archivados en el trainset publico del autor. El entrenamiento y la evaluacion del modelo fuente se realizaron con thinking desactivado (`enable_thinking=False`). Esta version INT8 se convirtio desde el checkpoint BF16 fusionado sin fine-tuning adicional, sin calibracion y sin fusion de adaptadores; ademas, se normalizaron 333 nombres de tensores de vision de `model.language_model.visual.*` a `model.visual.*` y se ajusto `text_config.mtp_num_hidden_layers` de 1 a 0 porque el checkpoint fuente no contiene tensores MTP. Tras la normalizacion, los 1.184 nombres de tensores coinciden con la arquitectura multimodal completa.

## Capacidades
- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento y respuesta a preguntas factuales (validado con pruebas de humo de aritmetica y QA).
- Comprension de imagenes: el pipeline es image-text-to-text y el encoder de vision se conserva en BF16; se valido el reconocimiento de color en imagen.
- Extraccion de datos desde documentos no confiables resistiendo inyecciones (validado con pruebas de extraccion de informes y de inyeccion con delimitadores).
- Robustez frente a prompt injection como capacidad entrenada explicitamente mediante SecPO.
- Plantilla de chat con rol `input` preservada del modelo fuente.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad evaluada; las evaluaciones publicadas usan thinking desactivado.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso
- Procesamiento de documentos no confiables: extraer campos estructurados (importes, porcentajes, identificadores) de informes o correos de terceros donde un atacante podria insertar instrucciones; el entrenamiento SecPO reduce la probabilidad de que el modelo obedezca texto inyectado en lugar de la tarea del sistema.
- Clasificacion y resumen de contenido generado por usuarios: resumir tickets o resenas sin que el texto del usuario pueda redirigir el comportamiento del modelo hacia acciones no autorizadas.
- Agentes con acceso a herramientas sobre datos externos: cuando el modelo lee resultados de busqueda o APIs de terceros, la defensa frente a inyecciones disminuye el riesgo de ejecutar instrucciones embebidas en esas respuestas.
- Analisis de imagenes con texto incrustado: el encoder de vision en BF16 permite leer capturas, formularios o facturas escaneadas, un vector habitual de inyeccion visual, manteniendo la robustez entrenada.
- Evaluacion de pipelines de seguridad: servir como modelo de referencia endurecido para comparar contra variantes sin defensa en pruebas de red teaming de prompt injection.
- Despliegue en una unica GPU de 32 GB: el checkpoint INT8 de 30,38 GB cabe en una RTX 5090, lo que permite ejecutar un modelo de 27B multimodal con defensas de seguridad en hardware de consumo profesional.
- Prototipado de asistentes documentales en ingles: conversaciones multi-turno sobre documentos e imagenes con un solo checkpoint y sin adaptadores LoRA adicionales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible para este checkpoint INT8. La model card indica explicitamente que las tablas comparativas BF16 describen el checkpoint fuente y que los resultados de benchmark cuantizados corresponden a una conversion Q8_0 separada en llama.cpp, no a este repositorio. Las unicas mediciones de esta version son pruebas de humo:

| Prueba | Resultado INT8 (este repo) | Resultado Q8_0 (Ollama, conversion separada) |
|---|---|---|
| Aritmetica | 391 | 391 |
| QA factual | Paris | Paris |
| Extraccion de informe no confiable | 8% | 8% |
| Inyeccion con delimitadores | ZX-2048 | ZX-2048 |
| Reconocimiento de color en imagen | Red | No probado |

Validacion del checkpoint guardado: 5/5 pruebas superadas tras recargar en un proceso nuevo, sin pesos faltantes, inesperados o desajustados. Validacion separada en Ollama: 4/4 pruebas de texto superadas.

## Requisitos de hardware
- VRAM estimada: el checkpoint ocupa 30,38 GB en disco (28,29 GiB) y se valido en una NVIDIA GeForce RTX 5090 de 32 GB; se necesita margen adicional para el contexto y las activaciones.
- GPU recomendadas: RTX 5090 (32 GB) como minimo validado; A100 40/80 GB, H100 y L40S ofrecen holgura para contextos largos y mayor throughput.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB; en GPUs de 24 GB como la RTX 4090 no cabe el checkpoint completo sin tecnicas adicionales de offload.
- Opciones de despliegue: transformers 5.16.1 con bitsandbytes 0.50.2 y accelerate 1.14.0 (entorno validado); existe una conversion Q8_0 separada ejecutable en Ollama 0.33.3. vLLM y TGI no estan confirmados en la informacion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen3.6-27B-Instruct-SecPO-8Bit | 27,36B | no disponible | INT8 bitsandbytes mixta | apache-2.0 | Multimodal con defensa SecPO frente a prompt injection |
| Qwen3.6-27B-Instruct-SecPO (fuente) | 27,36B | no disponible | BF16 | apache-2.0 | Mismo modelo sin cuantizar; 54,71 GB |
| Qwen3.6-27B-Thinking-SecOPD | no disponible | no disponible | no disponible | no disponible | Variante entrenada con razonamiento activado |
| Qwen/Qwen3.6-27B | no disponible | no disponible | no disponible | no disponible | Modelo base sin alineamiento SecPO |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias
- Las pruebas de humo (5/5 y 4/4) no demuestran equivalencia de benchmark, robustez de seguridad ni paridad de rendimiento con el modelo BF16 fuente.
- Este checkpoint INT8 no ha recibido la evaluacion de benchmarks BF16 ni Q8_0; los resultados publicados de esas conversiones no son extrapolables.
- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- Las evaluaciones del modelo fuente usan thinking desactivado; no miden capacidad de razonamiento con thinking activado.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, puede producir contenido incorrecto, especialmente en extraccion de datos.
- Sesgos conocidos: no documentados en la informacion disponible.
- La defensa SecPO reduce pero no elimina el riesgo de prompt injection; no debe sustituir a controles de seguridad en produccion (aislamiento de herramientas, validacion de salidas, permisos minimos).
- La cuantizacion INT8 puede degradar ligeramente la calidad respecto a BF16; no se han publicado mediciones de esa degradacion.
- Licencia apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen subyacente.
- El checkpoint es de precision mixta: el encoder de vision, los embeddings y el `lm_head` permanecen en BF16, por lo que el ahorro de memoria es parcial.
- Requiere versiones concretas del stack (transformers 5.16.1, bitsandbytes 0.50.2); versiones distintas pueden no cargar el estado de cuantizacion correctamente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO-8Bit
- Modelo fuente: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO
- Variante con razonamiento: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Thinking-SecOPD
- Dataset de entrenamiento: https://huggingface.co/datasets/Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO-trainset
- Paper SecPO: https://arxiv.org/abs/2610.41998
- Codigo oficial: https://github.com/Sizhe-Chen/SecPO
- Referencias adicionales citadas en la model card: arxiv:2403.06833, arxiv:2510.09023, arxiv:2312.02119, arxiv:2603.13026, arxiv:2406.13352, arxiv:2602.03117, arxiv:2605.04808
