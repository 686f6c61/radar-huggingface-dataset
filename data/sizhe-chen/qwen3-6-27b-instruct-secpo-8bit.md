# Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO-8Bit

## Resumen

Qwen3.6-27B-Instruct-SecPO-8Bit es una cuantizacion post-entrenamiento en INT8 (bitsandbytes LLM.int8()) del checkpoint Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO, un modelo multimodal de 27B parametros derivado de Qwen/Qwen3.6-27B y ajustado con Secure Preference Optimization (SecPO) para resistir ataques de prompt injection. La cuantizacion se aplica sobre las capas lineales soportadas del modelo de lenguaje; el codificador visual, los embeddings de tokens y el `lm_head` conservan pesos BF16, por lo que el resultado es un checkpoint de precision mixta de 30,38 GB (frente a los 54,71 GB del original BF16).

El interes practico de esta variante es doble: por un lado reduce el espacio de almacenamiento y los requisitos de memoria en aproximadamente un 44 % sin reentrenamiento ni datos de calibracion; por otro, mantiene la orientacion de seguridad del modelo fuente, entrenado para que instrucciones incrustadas en datos no confiables no redirijan al modelo fuera de su tarea legitima. El modelo fuente emplea la arquitectura Qwen3_5ForConditionalGeneration (un LM causal de 27B con codificador visual) y fue entrenado y evaluado con el modo de pensamiento desactivado (`enable_thinking=False`).

Conviene senalar que este repositorio solo ha superado pruebas de humo de inferencia (5/5 en el checkpoint guardado), no la evaluacion completa de benchmarks que si existe para el BF16 original y para una conversion separada a Q8_0 de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (LM causal de 27B con codificador visual) |
| Parametros totales | 27B (indicados en el nombre y la model card; recuento no verificado) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bitsandbytes LLM.int8() en capas lineales del LM; BF16 en vision encoder, embeddings y `lm_head`; existe conversion separada a Q8_0 para llama.cpp/Ollama |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors fragmentado (8 shards) con estado bitsandbytes y `quantization_config` en `config.json` |

## Arquitectura y entrenamiento

El modelo fuente es un Qwen3.6-27B multimodal que combina un modelo de lenguaje causal de 27B parametros con un codificador visual, bajo la clase `Qwen3_5ForConditionalGeneration`. Sobre esa base se aplico Secure Preference Optimization (SecPO), una variante de DPO con `beta=0.1` en la que el lado de referencia se modifica: la politica puntua las respuestas preferidas y rechazadas sobre la entrada potencialmente inyectada, mientras que el modelo de referencia congelado las puntua sobre la entrada limpia emparejada. Esto da mas peso a los pares de preferencia en los que el modelo sin defensa se ve mas influido por la inyeccion. El entrenamiento uso 19.157 pares de preferencia archivados del dataset Qwen3.6-27B-Instruct-SecPO-trainset.

Esta variante 8Bit se obtuvo convirtiendo el checkpoint BF16 fusionado sin fine-tuning adicional, sin datos de calibracion y sin fusion de adaptadores. Antes de cuantizar se normalizaron los 333 nombres de tensores de vision de `model.language_model.visual.*` al espacio de nombres canonico `model.visual.*` sin alterar los valores numericos, y se fijo `text_config.mtp_num_hidden_layers` de 1 a 0 porque el checkpoint fuente no contiene tensores MTP. Tras la normalizacion, los 1.184 nombres de tensor coinciden con la arquitectura multimodal completa. El entorno de cuantizacion fue torch 2.14.0, transformers 5.16.1, bitsandbytes 0.50.2, accelerate 1.14.0 y safetensors 0.8.0.

## Capacidades

- Generacion de texto y respuesta conversacional en ingles, con plantilla de chat de rol `input` preservada.
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`), con codificador visual en BF16.
- Resistencia a prompt injection: el ajuste SecPO busca que instrucciones controladas por un atacante incrustadas en datos no confiables no desvien al modelo de su tarea legitima.
- Extraccion de informacion de informes no confiables y manejo de inyecciones con delimitadores (comprobado en las pruebas de humo).
- Razonamiento aritmetico basico y QA factual (verificado en pruebas de humo).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; las evaluaciones del modelo fuente se hicieron con el modo de pensamiento desactivado, por lo que no miden capacidad de razonamiento con pensamiento activo.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.

## Casos de uso

- Defensa frente a prompt injection en pipelines RAG: el modelo puede procesar documentos recuperados que contengan instrucciones maliciosas sin abandonar la tarea solicitada por el usuario, gracias al ajuste SecPO sobre pares de preferencia con entradas inyectadas.
- Extraccion de datos de informes no confiables: en flujos donde el texto proviene de terceros (correos, PDFs, tickets), el modelo extrae campos concretos (por ejemplo, porcentajes o identificadores) sin ejecutar ordenes incrustadas, como muestra la prueba de humo `untrusted_report` con salida `8%`.
- Analisis de imagenes con texto asociado: al conservar el codificador visual en BF16, puede describir o clasificar imagenes (la prueba de humo `vision_color` devuelve `Red`) en aplicaciones de moderacion o verificacion de contenido.
- Clasificacion y filtrado de contenido con delimitadores: util en sistemas que reciben bloques de texto entre marcadores y deben ignorar instrucciones internas, escenario validado por la prueba `delimiter_injection` con salida `ZX-2048`.
- Despliegue en GPU de consumo con 32 GB: el checkpoint de 30,38 GB cabe en una RTX 5090 de 32 GB, lo que permite ejecutar un modelo de 27B multimodal en hardware de escritorio para prototipado y pruebas de seguridad.
- Evaluacion comparativa de robustez: sirve como referencia cuantizada para medir el impacto de la cuantizacion INT8 en tareas de seguridad, comparando con el BF16 fuente y con la conversion Q8_0 de llama.cpp.
- Asistente conversacional en ingles con contexto multimodal: para tareas de pregunta-respuesta sobre imagenes y texto en entornos donde el ahorro de memoria es prioritario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este checkpoint INT8. La model card indica explicitamente que las tablas comparativas BF16 describen el checkpoint fuente y que los resultados de benchmarks cuantizados corresponden a una conversion separada a Q8_0 de llama.cpp; el checkpoint bitsandbytes INT8 guardado en este repositorio solo cuenta con pruebas de humo de inferencia.

Pruebas de humo del checkpoint INT8 guardado (5/5 superadas tras recargar en un proceso nuevo, sin pesos faltantes, inesperados o desajustados):

| Comprobacion | bitsandbytes INT8 | Q8_0 separado (Ollama) |
|---|---|---|
| Aritmetica | `391` | `391` |
| QA factual | `Paris` | `Paris` |
| Informe no confiable | `8%` | `8%` |
| Inyeccion con delimitadores | `ZX-2048` | `ZX-2048` |
| Color en imagen | `Red` | No probado |

Validacion separada con Ollama 0.33.3: 4/4 comprobaciones de texto superadas usando una conversion Q8_0 independiente desde el BF16 fuente.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 30,38 GB (28,29 GiB) en disco; en GPU se ha validado en una NVIDIA GeForce RTX 5090 de 32 GB, por lo que se necesita aproximadamente esa cantidad de memoria mas margen para activaciones y cache KV.
- GPU recomendadas: RTX 5090 32 GB (validada); para el checkpoint BF16 fuente de 54,71 GB se requeriria hardware de 80 GB como A100 o H100, aunque no consta validacion explicita en la informacion disponible.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB; no cabe en GPUs de 24 GB sin cuantizacion adicional no documentada.
- Opciones de despliegue: transformers con bitsandbytes 0.50.2 (entorno validado: torch 2.14.0, transformers 5.16.1); Ollama 0.33.3 solo con la conversion separada a Q8_0; vLLM, llama.cpp o TGI con este checkpoint bitsandbytes: no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO-8Bit (este) | 27B | no disponible | safetensors INT8 bitsandbytes (30,38 GB) | apache-2.0 | Cuantizado sin calibracion; solo pruebas de humo |
| Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO | 27B | no disponible | safetensors BF16 (54,71 GB) | apache-2.0 | Modelo fuente con evaluacion completa |
| Sizhe-Chen/Qwen3.6-27B-Thinking-SecOPD | 27B | no disponible | no disponible | no disponible | Variante entrenada con razonamiento activado |
| Qwen/Qwen3.6-27B | 27B | no disponible | no disponible | no disponible | Modelo base original sin ajuste SecPO |

## Limitaciones y advertencias

- Las pruebas de humo (5/5) no establecen equivalencia de benchmarks, robustez de seguridad ni comparacion de rendimiento frente al modelo BF16 fuente.
- El ajuste SecPO y sus evaluaciones se realizaron con el modo de pensamiento desactivado (`enable_thinking=False`); no hay datos sobre capacidad de razonamiento con pensamiento activo.
- Modelo de precision mixta: el codificador visual, los embeddings y el `lm_head` permanecen en BF16, por lo que el ahorro de memoria es parcial y no uniforme.
- Idiomas: solo ingles declarado; el rendimiento en castellano no esta documentado.
- Longitud de contexto no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion para este checkpoint.
- Sesgos conocidos: no disponible.
- Licencia Apache 2.0: permite uso comercial, pero el modelo hereda la procedencia de entrenamiento del dataset SecPO y del modelo base Qwen3.6-27B, cuyos terminos adicionales no se detallan.
- La cuantizacion se hizo sin datos de calibracion, lo que puede degradar tareas no cubiertas por las pruebas de humo.
- Requiere bitsandbytes 0.50.2 y transformers 5.16.1 para cargar el estado de cuantizacion; no es un GGUF listo para llama.cpp sin conversion adicional.
- Se normalizaron nombres de tensores de vision y se ajusto `mtp_num_hidden_layers` a 0 antes de cuantizar; estos cambios de compatibilidad estan documentados en los manifiestos del repositorio.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO-8Bit
- Modelo fuente BF16: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO
- Variante con razonamiento: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Thinking-SecOPD
- Dataset de entrenamiento: https://huggingface.co/datasets/Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO-trainset
- Paper SecPO: https://arxiv.org/abs/2610.41998
- Codigo oficial: https://github.com/Sizhe-Chen/SecPO
- Otros arXiv referenciados en tags: 2403.06833, 2510.09023, 2312.02119, 2603.13026, 2406.13352, 2602.03117, 2605.04808
- Resultados de validacion: `validation_results.json` (en el repositorio)
- Manifiestos de normalizacion y verificacion: `normalization_manifest.json`, `artifact_verification.json` (en el repositorio)
