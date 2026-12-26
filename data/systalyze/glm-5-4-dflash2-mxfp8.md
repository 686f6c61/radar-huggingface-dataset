# systalyze/GLM-5.4-DFlash2-MXFP8

## Resumen

GLM-5.4-DFlash2-MXFP8 es un modelo borrador (drafter) de decodificacion especulativa disenado para acelerar la inferencia de `zai-org/GLM-5.4`. Lo publica el usuario `systalyze` sobre la base arquitectonica Qwen3 y emplea el metodo DFlash2, basado en difusion por bloques: en lugar de proponer tokens uno a uno, el drafter genera un bloque completo que GLM-5.4 verifica en un unico paso y del que conserva unicamente los tokens aceptados. El modelo verificador sigue decidiendo cada token final.

El modelo tiene 2,38 mil millones de parametros (4,8 GB en BF16, 9,5 GB de repositorio) y comparte con GLM-5.4 el vocabulario de 154.880 entradas. Segun la model card, propone 7 tokens por paso frente a los 5 del drafter MTP integrado, lo que eleva la longitud media de aceptacion de 3,94 a 5,19 tokens en MATH-500 y de 4,24 a 5,44 en HumanEval, un 28-32 % de mejora en dominios de matematicas y codigo.

Su relevancia radica en que permite reducir la latencia de generacion de un modelo de gran tamano sin modificar la calidad de las respuestas, integrandose directamente en SGLang y vLLM. No obstante, es un componente auxiliar: no puede generar texto por si solo, ya que requiere los estados ocultos, los embeddings y la cabeza de salida de GLM-5.4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con difusion por bloques (draft model DFlash2, base Qwen3) |
| Parametros totales | 2,38 mil millones (2.383.926.016 segun metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | No definida de forma autonoma; el drafter hereda el contexto de GLM-5.4 (experimentos hasta 500K tokens) |
| Tipos de cuantizacion | MXFP8 (indicado en el nombre del repositorio); pesos publicados en BF16 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura del drafter se describe en la model card con los siguientes valores: 2,38 mil millones de parametros, 6 capas (4 con atencion de ventana deslizante y 2 con atencion completa), tamano oculto de 6.144, tamano de bloque de 8 y selector de candidatos con top 16 y rango 256. Comparte el vocabulario de 154.880 entradas con GLM-5.4 y se distribuye en precision BF16.

El metodo DFlash2 opera como un borrador de difusion por bloques: genera una propuesta de bloque de tokens que el modelo objetivo valida simultaneamente, aplicando un muestreo de rechazo por bloque (`rejection_sample_method: block` en la configuracion de vLLM). La model card no detalla el numero de tokens de entrenamiento, la composicion del corpus ni si se emplearon tecnicas de ajuste como RLHF o DPO. Si se indica que GSM8K se evalua sobre las 192 preguntas que no aparecen en los datos de entrenamiento del drafter. En SGLang el algoritmo se invoca como `DFLASH` y en vLLM como `dflash`, con un maximo de 8 tokens de borrador (`--speculative-num-draft-tokens`, que equivale al tamano de bloque).

## Capacidades

- Decodificacion especulativa por bloques para GLM-5.4: propone hasta 7 tokens por paso que el modelo verificador acepta o rechaza en un unico ciclo de atencion.
- Compatibilidad nativa con SGLang (imagen `lmsysorg/sglang:glm-5.4`) y vLLM (imagen `vllm/vllm-openai:glm54`) mediante configuracion declarativa.
- Ajuste del tamano de borrador segun la longitud del prompt: 7 tokens por defecto y 5 para prompts de 128K tokens o mas.
- Soporte de decodificacion probabilistica (`draft_sample_method: probabilistic`) y rechazo por bloque.
- No genera texto de forma autonoma; requiere los estados ocultos, embeddings y cabeza de salida de GLM-5.4.
- Idiomas: ingles y chino, heredados del vocabulario compartido con el modelo objetivo.
- No incluye capacidades de vision, audio, tool calling ni razonamiento propios: esas funciones las aporta GLM-5.4.

## Casos de uso

- Serving de baja latencia en produccion: desplegar GLM-5.4 con este drafter en vLLM o SGLang reduce el numero de pasos necesarios para emitir una respuesta, con ganancias de aceptacion del 28-32 % en codigo y matematicas frente al drafter MTP integrado.
- Asistentes de programacion interactivos: en tareas de autocompletado y generacion de codigo (HumanEval, MBPP) la longitud de aceptacion alcanza 5,44 y 5,27 tokens por paso, lo que se traduce en menor tiempo hasta el primer token completo percibido por el usuario.
- Razonamiento matematico en produccion: con GSM8K y MATH-500 como cargas representativas, la aceptacion media sube a 5,39 y 5,19 tokens por paso, adecuado para pipelines de resolucion de problemas con respuestas de hasta 2.048 tokens.
- Procesamiento de documentos largos: el drafter mantiene una aceptacion de 3,50 tokens por paso a 100K de contexto y 3,34 a 500K, por lo que es util en resumen y analisis de documentos extensos con GLM-5.4.
- Agentes de ingenieria de software: en SWE-bench Verified la aceptacion es de 4,04 tokens por paso, lo que reduce el coste por iteracion en bucles multi-paso de edicion de codigo.
- Despliegues con restricciones de memoria: el drafter ocupa 4,8 GB en BF16 y puede ejecutarse con `draft_tensor_parallel_size: 1`, anadiendo poca huella sobre el modelo objetivo en configuraciones de 8 GPU.
- Evaluacion comparativa de tecnicas de aceleracion: sirve como referencia reproducible para medir el impacto de DFlash2 frente a MTP en el mismo servidor y con los mismos parametros de muestreo.

## Benchmarks y rendimiento

Longitud de aceptacion (media de tokens generados por paso de GLM-5.4; maximo 8) con longitud de borrador 7:

| Dominio | Dataset | Prompts | Longitud de aceptacion |
|:---|:---|---:|---:|
| Codigo | HumanEval | 164 | 5,44 |
| Matematicas | GSM8K | 192 | 5,39 |
| Codigo | MBPP | 500 | 5,27 |
| Matematicas | MATH-500 | 500 | 5,19 |
| Documentos largos | LongBench v2 | 32 | 4,59 |
| Ingenieria de software | SWE-bench Verified | 64 | 4,04 |
| Conocimiento | MMLU-Pro | 64 | 3,62 |

Comparacion frente al drafter MTP integrado de GLM-5.4 (borrador de 7 tokens frente a 5 del MTP):

| Dataset | Preguntas | MTP integrado | Este drafter | Ganancia |
|:---|---:|---:|---:|---:|
| MATH-500 | 500 | 3,94 | 5,19 | +32 % |
| HumanEval | 164 | 4,24 | 5,44 | +28 % |
| MBPP | 500 | 4,12 | 5,27 | +28 % |

Longitud de aceptacion segun longitud de contexto (8 documentos de LongBench v2 recortados):

| Longitud de contexto | Longitud de aceptacion |
|---:|---:|
| 1K | 3,87 |
| 10K | 3,95 |
| 100K | 3,50 |
| 200K | 3,47 |
| 500K | 3,34 |

Configuracion de evaluacion: `vllm/vllm-openai:glm54` con `zai-org/GLM-5.4` sobre 8x NVIDIA B300, temperatura 1.0, top-p 0.95, longitud de borrador 7, respuestas de hasta 2.048 tokens (1.024 en la tabla de contexto) y 64 peticiones concurrentes. HumanEval, MBPP y MATH-500 son conjuntos de test completos.

## Requisitos de hardware

- VRAM del drafter: 4,8 GB en BF16 (9,5 GB de repositorio, que incluye ficheros adicionales).
- GPU de referencia en las evaluaciones: 8x NVIDIA B300 con tensor parallelism 8 para GLM-5.4 y `draft_tensor_parallel_size: 1` para el drafter.
- Las opciones de atencion y KV cache de la configuracion de vLLM (`FLASHINFER_MLA_SPARSE`, `nvfp4_ds_mla`) estan pensadas para GPU NVIDIA Blackwell.
- No se han publicado mediciones de VRAM total ni de latencia para GPUs de consumo; el modelo objetivo GLM-5.4 no esta pensado para ejecutarse en una unica GPU de consumo.
- Despliegue soportado: SGLang (`--speculative-algorithm DFLASH`) y vLLM (`--speculative-config` con `method: dflash`). La model card no menciona llama.cpp, Ollama ni TGI.
- Throughput y latencia: no disponibles de forma absoluta; la unica metrica publicada es la longitud de aceptacion por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| GLM-5.4-DFlash2-MXFP8 | 2,38B | No autonomo (hereda de GLM-5.4) | Aceptacion 5,19 en MATH-500 y 5,44 en HumanEval con borrador 7 | Apache 2.0 | Hugging Face, 228 descargas |
| Drafter MTP integrado en GLM-5.4 | no disponible | No autonomo | Aceptacion 3,94 en MATH-500 y 4,24 en HumanEval con borrador 5 | Licencia de GLM-5.4 | Incluido en GLM-5.4 |
| Otros drafters de decodificacion especulativa para GLM-5.4 | no disponible | No disponible | No disponible | no disponible | no disponible |

No se han encontrado en la informacion disponible otros drafters comparables para GLM-5.4 aparte del MTP integrado.

## Limitaciones y advertencias

- No es un modelo autonomo: no puede generar texto sin GLM-5.4, y la model card lo marca explicitamente como `not-for-standalone-use`.
- La ganancia de aceptacion es menor en cargas distintas de codigo y matematicas (por ejemplo, 3,62 en MMLU-Pro y 4,04 en SWE-bench Verified) y decae con el contexto: de 3,95 a 10K a 3,34 a 500K.
- Para prompts de 128K tokens o mas debe reducirse `num_speculative_tokens` a 5; el maximo permitido es 8.
- Requiere versiones concretas de los servidores (`lmsysorg/sglang:glm-5.4`, `vllm/vllm-openai:glm54`); otras versiones pueden no soportar el metodo DFlash2.
- La configuracion de atencion y KV cache documentada depende de GPU NVIDIA Blackwell; no se documenta soporte para generaciones anteriores.
- La licencia del drafter es Apache 2.0, pero GLM-5.4 se rige por su propia licencia, que debe revisarse antes de uso comercial.
- Idiomas limitados a ingles y chino.
- El modelo se publica en BF16 pese al sufijo MXFP8 del nombre; deben verificarse los pesos reales antes de planificar presupuesto de memoria.
- Riesgo de alucinacion y sesgos: no evaluados de forma especifica para el drafter; dependen del modelo verificador.
- Los autores advierten de que la ganancia se reduce en cargas de trabajo distintas de las evaluadas, por lo que conviene medir en el dominio de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/systalyze/GLM-5.4-DFlash2-MXFP8
- Modelo base GLM-5.4: https://huggingface.co/zai-org/GLM-5.4
- Licencia de GLM-5.4: https://huggingface.co/zai-org/GLM-5.4/blob/main/LICENSE
- SGLang: https://github.com/sgl-project/sglang
- vLLM: https://github.com/vllm-project/vllm
- Dataset MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- Dataset HumanEval: https://huggingface.co/datasets/openai/openai_humaneval
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset LongBench v2: https://huggingface.co/datasets/THUDM/LongBench-v2
- Dataset SWE-bench Verified: https://huggingface.co/datasets/princeton-nlp/SWE-bench_Verified
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
