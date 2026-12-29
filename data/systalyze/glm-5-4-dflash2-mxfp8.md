# systalyze/GLM-5.4-DFlash2-MXFP8

## Resumen

GLM-5.4-DFlash2-MXFP8 es un modelo borrador (drafter) especulativo de 2,38B parametros publicado por el usuario systalyze en Hugging Face, disenado especificamente para acelerar la inferencia de zai-org/GLM-5.4 mediante decodificacion especulativa en SGLang y vLLM. No es un modelo autonomo: no puede generar texto por si solo y requiere los estados ocultos, los embeddings y la cabeza de salida de GLM-5.4 para funcionar.

El metodo DFlash2, basado en difusion por bloques, propone un bloque de tokens de una sola vez que GLM-5.4 verifica en un unico paso y conserva solo los tokens con los que coincide, de modo que el modelo objetivo sigue decidiendo cada token. Frente al drafter MTP integrado de GLM-5.4, la model card reporta una mejora de aceptacion del 29-30% en matemáticas y codigo (por ejemplo, 5,13 frente a 3,94 en MATH-500 y 5,52 frente a 4,24 en HumanEval), con un maximo teorico de 8 tokens por paso.

Su relevancia actual es practica: reduce la latencia y aumenta el throughput de un modelo objetivo grande (GLM-5.4 en MXFP8) sin modificar su calidad de salida, al precio de solo 4,8 GB adicionales en BF16. El repo pesa 14,3 GB y el checkpoint lleva 369 descargas y 3 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer drafter con difusion por bloques (DFlash2), 6 capas (4 de ventana deslizante y 2 de atencion completa), hidden size 6.144, selector de candidatos top 16 con rank 256 |
| Parametros totales | 2,38B (2.383.926.016 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma autonoma; depende de GLM-5.4. Evaluado en ventanas de 1K a 500K tokens; el ejemplo de vLLM configura --max-model-len 524288 |
| Tipos de cuantizacion | MXFP8 (etiqueta del repositorio, usado con GLM-5.4 en MXFP8); pesos del drafter en BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 (GLM-5.4 tiene su propia licencia) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El drafter tiene 2,38B parametros y 6 capas: 4 con atencion de ventana deslizante y 2 con atencion completa. El hidden size es de 6.144, el tamano de bloque de 8 y el vocabulario de 154.880 tokens, compartido con GLM-5.4. El selector de candidatos usa top 16 con rango 256. Los pesos se publican en BF16 (4,8 GB) y el metodo de borrador es DFlash2, de difusion por bloques: el drafter propone hasta 7 tokens por paso (bloque de 8, con el maximo permitido en SGLang), GLM-5.4 verifica el bloque completo en un unico paso y aplica rechazo a nivel de bloque (rejection_sample_method: block) para conservar solo los tokens coherentes.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF, DPO u otras tecnicas de alineacion, aunque la model card menciona que existe un conjunto de entrenamiento propio (se excluyeron de GSM8K las 192 preguntas que aparecen en los datos de entrenamiento). La innovacion clave frente al MTP integrado es la propuesta de bloques mas largos (7 frente a 5 tokens) con verificacion unica, lo que eleva la longitud de aceptacion.

## Capacidades

- Generacion de borradores especulativos para GLM-5.4: propone bloques de hasta 7 tokens por paso.
- Verificacion en un solo paso por parte de GLM-5.4 con rechazo a nivel de bloque (los tokens finales siempre los decide GLM-5.4).
- Integracion con decodificacion especulativa DFLASH en SGLang (algoritmo DFLASH, `--speculative-num-draft-tokens` de 1 a 8) y vLLM (metodo `dflash`, muestreo probabilistico y rechazo por bloque).
- Mejora selectiva según dominio: mayor ganancia en codigo y matematicas, menor en conocimiento general y tareas de ingenieria de software.
- Uso con prompts largos: recomendado `num_speculative_tokens` de 5 cuando el prompt supera 128K tokens.
- No soporta generacion autonoma de texto, tool calling, agentes, vision ni audio: no es un modelo independiente.
- Idiomas: en y zh (heredados del vocabulario y evaluaciones del objetivo).

## Casos de uso

- Servido de baja latencia de GLM-5.4 en produccion: configurado en vLLM o SGLang con `--speculative-draft-model-path`, reduce la latencia por token en codigo y matematicas con un impacto de 4,8 GB de VRAM y sin tocar la calidad de salida.
- Autocompletado de codigo en IDE: en HumanEval y MBPP la longitud de aceptacion alcanza 5,52 y 5,33 tokens por paso, lo que acorta el tiempo de respuesta percibido en entornos de edicion.
- Tutor o asistente de matematicas: con MATH-500 (5,13) y GSM8K (5,36) como dominios de maxima ganancia, acelera respuestas de razonamiento paso a paso de GLM-5.4.
- Procesamiento de documentos largos: con LongBench v2 la aceptacion se mantiene entre 3,38 (500K) y 4,75 (prompts mas cortos), util para resumen y Q&A sobre contexto extendido en la configuracion de 524.288 tokens de vLLM.
- Despliegue en infraestructura NVIDIA Blackwell: el ejemplo de vLLM usa `FLASHINFER_MLA_SPARSE` y `nvfp4_ds_mla`, orientado a B300/Blackwell, para maximizar el throughput del servidor con GLM-5.4 en MXFP8.
- Referencia de investigacion en decodificacion especulativa: las tablas por dominio y por longitud de contexto (1K a 500K) sirven para evaluar el metodo DFlash2 frente a MTP u otros drafters.
- Optimizacion de costes en clusters: al reducir el numero de pasos del modelo objetivo por token generado (hasta 5,52 tokens por paso), se reduce el coste computacional por peticion en cargas de codigo y matematicas.

## Benchmarks y rendimiento

Longitud de aceptacion media (tokens generados por paso de GLM-5.4; maximo 8; draft length 7). Comparativa con el MTP integrado en tres conjuntos completos:

| Dataset | Preguntas | MTP integrado | Este drafter | Ganancia |
|---|---:|---:|---:|---:|
| MATH-500 | 500 | 3,94 | 5,13 | +30% |
| HumanEval | 164 | 4,24 | 5,52 | +30% |
| MBPP | 500 | 4,12 | 5,33 | +29% |

Longitud de aceptacion por dominio (draft length 7):

| Dominio | Dataset | Prompts | Aceptacion |
|---|---|---:|---:|
| Codigo | HumanEval | 164 | 5,52 |
| Matematicas | GSM8K | 192 | 5,36 |
| Codigo | MBPP | 500 | 5,33 |
| Matematicas | MATH-500 | 500 | 5,13 |
| Documentos largos | LongBench v2 | 32 | 4,75 |
| Ingenieria de software | SWE-bench Verified | 64 | 4,13 |
| Conocimiento | MMLU-Pro | 64 | 3,74 |

Longitud de aceptacion según longitud de contexto (8 documentos de LongBench v2 recortados; respuestas hasta 1.024 tokens):

| Longitud de contexto | Aceptacion |
|---:|---:|
| 1K | 4,01 |
| 10K | 3,88 |
| 100K | 3,63 |
| 200K | 3,51 |
| 500K | 3,38 |

Configuracion de medida: `vllm/vllm-openai:glm54`, zai-org/GLM-5.4 en 8x NVIDIA B300, temperatura 1,0, top-p 0,95, draft length 7, respuestas hasta 2.048 tokens (1.024 en la tabla por contexto), 64 peticiones simultaneas en la comparativa MTP (mismo servidor). HumanEval, MBPP y MATH-500 son conjuntos de test completos; GSM8K son las 192 preguntas no incluidas en los datos de entrenamiento; el resto son muestras aleatorias del tamano indicado.

## Requisitos de hardware

- VRAM del drafter: 4,8 GB en BF16 (repo de 14,3 GB). Se suma a la VRAM de GLM-5.4, no la sustituye; no se proporcionan cifras totales del conjunto.
- Configuracion de referencia de la model card: 8x NVIDIA B300 (Blackwell) con GLM-5.4 por tensor parallel 8; las opciones `FLASHINFER_MLA_SPARSE` y `nvfp4_ds_mla` estan indicadas para GPU Blackwell.
- Consumer GPU: no se documenta soporte; el despliegue mostrado es de multiples GPU de datacenter y el drafter depende del modelo objetivo, por lo que no cabe en consumer GPU de forma practica.
- Despliegue: vLLM (`vllm/vllm-openai:glm54`) con `--speculative-config` y SGLang (`lmsysorg/sglang:glm-5.4`) con `--speculative-algorithm DFLASH`.
- Latencia y throughput: no se publican cifras absolutas de tok/s; la ganancia medida es de +29-30% en longitud de aceptacion en MATH-500, HumanEval y MBPP con respuestas hasta 2.048 tokens, y menor en otros dominios.

## Comparativa con modelos similares

| Modelo | Relacion con GLM-5.4 | Parametros | Contexto | Ganancia reportada | Licencia | Disponibilidad |
|---|---|---|---:|---|---|---|
| systalyze/GLM-5.4-DFlash2-MXFP8 (este) | Drafter DFlash2 | 2,38B | Hasta 524.288 (limitado por GLM-5.4) | 5,13 en MATH-500, 5,52 en HumanEval, 5,33 en MBPP | Apache 2.0 | Hugging Face, en SGLang y vLLM |
| Drafters DFlash (v1) | Drafter DFlash | no disponible | no disponible | no disponible | no disponible | no disponible |
| Glm47Mtp4B (configuracion de ejemplo) | Drafter MTP | no disponible | no disponible | no disponible | no disponible | referencia en la documentacion de vLLM |
| MTP integrado de GLM-5.4 | Drafter nativo | no disponible | depende de GLM-5.4 | 3,94 en MATH-500, 4,24 en HumanEval, 4,12 en MBPP | licencia de GLM-5.4 | incluido con GLM-5.4 |

No se dispone de datos publicados en la informacion proporcionada sobre otros drafters alternativos (Eagle, Medusa, etc.) para esta version de GLM-5.4.

## Limitaciones y advertencias

- No es un modelo autonomo: no puede generar texto sin los estados ocultos, embeddings y cabeza de salida de GLM-5.4; usarlo aislado no funciona.
- La ganancia es dependiente del dominio: cae a 3,74 en MMLU-Pro y 4,13 en SWE-bench Verified, y ~30% de mejora solo se alcanza en codigo y matematicas.
- La longitud de aceptacion se degrada con el contexto largo: de 4,01 en 1K a 3,38 en 500K, por lo que para prompts de 128K+ se recomienda bajar `num_speculative_tokens` a 5.
- Solo se evaluaron los idiomas en y zh; el comportamiento en otros idiomas no esta documentado.
- Licencia del drafter: Apache 2.0, pero GLM-5.4 tiene su propia licencia que debe revisarse antes de uso comercial.
- Depende de versiones concretas de SGLang y vLLM (imagenes `glm-5.4`) y del backend DFLASH; la integracion puede no estar disponible en versiones mas antiguas.
- El rechazo a nivel de bloque y el muestreo probabilistico son opciones de la configuracion de vLLM y deben respetarse para reproducir los resultados.
- No se documentan sesgos especificos ni tasas de alucinacion del drafter; como el modelo final es GLM-5.4, la bondad de las salidas depende del modelo objetivo.
- Las cifras de aceptacion son medidas en un entorno concreto (64 peticiones, determinados parametros de muestreo); el throughput real puede variar.

## Enlaces

- Hugging Face: https://huggingface.co/systalyze/GLM-5.4-DFlash2-MXFP8
- Modelo objetivo: https://huggingface.co/zai-org/GLM-5.4
- Licencia de GLM-5.4: https://huggingface.co/zai-org/GLM-5.4/blob/main/LICENSE
- SGLang: https://github.com/sgl-project/sglang
- vLLM: https://github.com/vllm-project/vllm
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Datasets de evaluacion: https://huggingface.co/datasets/HuggingFaceH4/MATH-500, https://huggingface.co/datasets/openai/openai_humaneval, https://huggingface.co/datasets/google-research-datasets/mbpp, https://huggingface.co/datasets/openai/gsm8k, https://huggingface.co/datasets/THUDM/LongBench-v2, https://huggingface.co/datasets/princeton-nlp/SWE-bench_Verified, https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
