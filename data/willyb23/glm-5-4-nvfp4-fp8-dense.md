# willyb23/GLM-5.4-NVFP4-FP8-Dense

## Resumen

GLM-5.4-NVFP4-FP8-Dense es una cuantizacion post-entrenamiento de GLM-5.4, el modelo Mixture-of-Experts de Z.ai (zai-org), publicada por el usuario willyb23. Mantiene los 754B parametros completos del modelo original sin podar ningun experto, pero comprime los expertos a 4 bits en formato NVFP4 y las capas densas a 8 bits en FP8, reduciendo el peso del checkpoint de 780 GB a 451 GB.

El trabajo destaca por su calibracion de los 19.200 expertos sobre el texto real que el modelo enruta a cada uno, lo que reduce aproximadamente un tercio la divergencia KL respecto al modelo original (0,052 nats frente a 0,078 de la build NVFP4 de RadixArk). Ademas, renombra las capas bajo las dos numeraciones que usa vLLM para las capas repetidas 26-53, evitando que la ultima capa cargue en 16 bits (432 GiB frente a 122 GiB de memoria de GPU).

El modelo esta orientado a despliegue con vLLM sobre GPUs Blackwell (RTX PRO 6000, DGX Spark, B200, B300, GB300), con soporte de tool calling, razonamiento, agentes de codigo y decodificacion especulativa mediante el drafter DFlash2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (GLM-5.4 base; capas 26-53 repetidas) |
| Parametros totales | 754B (según la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens por peticion (691.000 tokens en cache de atencion agregada) |
| Tipos de cuantizacion | NVFP4 (expertos, 4 bits), FP8 (capas densas, 8 bits), mixed de ModelOpt |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | other (glm-5.4) |
| Formato de pesos | safetensors (libreria vLLM) |

## Arquitectura y entrenamiento

El modelo parte de zai-org/GLM-5.4, un transformer Mixture-of-Experts con 754B parametros y 19.200 expertos. Una particularidad estructural es que las capas 26 a 53 se ejecutan dos veces, por lo que vLLM cuenta 106 capas donde el checkpoint nombra 78; esta build etiqueta las capas bajo ambas numeraciones para que vLLM localice todos los expertos sin parches.

La cuantizacion combina NVFP4 para los expertos con FP8 para las capas densas. Cada experto se calibro sobre los tokens reales que GLM-5.4 le enruta, y el 99,99% de los valores fuera de expertos y capa draft conservan los pesos originales de Z.ai (una conversion habitual a 8 bits redondearia de nuevo el 79% de ellos). No se informa sobre datos de entrenamiento de GLM-5.4 (tokens, composicion, RLHF/DPO) ni sobre innovaciones de atencion; las mejoras de velocidad provienen del motor: kernel de atencion rapida, CUDA graphs, drafter DFlash2 y decodificacion especulativa con la capa draft propia del modelo. La model card menciona que las capas densas en 8 bits rinden igual que en 16 bits sobre 200 preguntas de GSM8K.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento (modo de esfuerzo de razonamiento configurable, etiquetas think compatibles con el parser glm47).
- Generacion de codigo y agentes de programacion multi-paso (lectura de codigo, correccion de bugs mediante tool calls, ejecucion de tests).
- Tool calling y function calling con parser dedicado y auto-seleccion de herramientas.
- Contexto largo: hasta 262.144 tokens por peticion.
- Decodificacion especulativa mediante drafter DFlash2.
- Retrieval en prompts muy largos (la model card reporta 86 de 100 registros similares localizados en un prompt de 247.000 tokens).

## Casos de uso

- Agentes de programacion autonomos en produccion: con 262.144 tokens de contexto y tool calling verificado, el modelo puede leer un repositorio de decenas de miles de tokens, aplicar parches y ejecutar la suite de tests en un bucle de varios pasos; la model card reporta hasta 8 agentes concurrentes con proyectos propios de 36.000 tokens.
- Integracion en pipelines de CI/CD para revision y correccion automatica: el soporte de function calling y el parser de tool calls del modelo permiten exponer herramientas de build y test al agente dentro de una imagen vLLM.
- Asistentes de codigo con contexto de repositorio completo: la ventana de 262.144 tokens y la cache de atencion de 691.000 tokens agregados permiten mantener el codigo de varios archivos simultaneamente sin truncado.
- Atencion al cliente multilingue (ingles y chino): conversaciones multi-turno con razonamiento y llamadas a funciones para consultar sistemas internos.
- Procesamiento de documentos largos sobre GPUs de workstation: en un RTX PRO 6000 Blackwell se procesan prompts de 104.000 tokens en 54 segundos (1.900 tokens/s de lectura), apto para analisis de contratos, informes tecnicos o bases de codigo.
- Busqueda precisa en corpus masivos: el modelo localiza datos concretos dentro de prompts de ~250.000 tokens, util para auditoria documental o extraccion de registros.
- Despliegue en cluster mixto RTX PRO 6000 + DGX Spark: los scripts en `serve/expert-servers/` reparten los expertos menos usados en servidores de expertos, ampliando la capacidad sin comprar GPUs B200.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| GSM8K (1.319 preguntas) | 1.281 correctas (97,1%) |
| HumanEval (164 tareas, tres ejecuciones) | 159, 159 y 161 resueltas |
| Divergencia KL del siguiente token vs. original | 0,052 nats (RadixArk NVFP4: 0,078) |
| Registros similares en prompt de 247.000 tokens | 86 de 100 |
| Agente unico (reasoning_effort high) | 50 tokens/s escribiendo, 0,9 s hasta primer token del siguiente paso, 19 s por ronda |
| 4 agentes concurrentes | 20 tokens/s cada uno, 1,2 s primer token, 46 s por ronda |
| 8 agentes concurrentes (inicio escalonado 25 s) | 15 tokens/s cada uno, 1,7 s primer token, 69 s por ronda |
| Lectura de prompts nuevos | 1.900 tokens/s: 5.900 / 23.800 / 104.000 tokens en 4 / 12 / 54 s |
| Tamano del checkpoint | 451 GB (RadixArk: 466 GB; original: 780 GB) |

Las pruebas se midieron en diciembre de 2026 con la configuracion de `serve/`; no se especifica la GPU exacta empleada en cada una. Los resultados de B200/B300/GB300 no se midieron segun la model card.

## Requisitos de hardware

- Checkpoint de 451 GB en disco; alrededor de 122 GiB de GPU para los expertos de las ultimas 24 capas en vLLM tras el renombrado de capas (frente a 432 GiB si no se corrige).
- GPUs objetivo: RTX PRO 6000 Blackwell, DGX Spark, B200, B300 y GB300. En B200/B300/GB300 se usa la imagen oficial vllm/vllm-openai:glm54 (build del 2026-12-24 o posterior) con tensor-parallel-size 4 y backend de atencion FLASHINFER_MLA_SPARSE.
- En RTX PRO 6000 con DGX Sparks se usa el reparto de servidores de expertos de `serve/expert-servers/` y una red RoCE dedicada segun la model card.
- Para cuatro DGX Spark exclusivamente, el autor recomienda su build MXFP4 (31 tokens/s).
- No cabe en GPUs de consumo convencionales: no se documenta ningun despliegue en RTX 4090 ni similares, y la libreria objetivo es vLLM exclusivamente (no se mencionan llama.cpp, Ollama ni TGI).
- Rendimiento de referencia en un agente sobre la configuracion de `serve/`: 50 tokens/s de generacion y 1.900 tokens/s de prefill. No se da el hardware exacto de esta medicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Rendimiento | Licencia | Notas |
|---|---|---|---|---|---|---|
| GLM-5.4-NVFP4-FP8-Dense (este) | 754B | 262.144 | 451 GB | KL 0,052; GSM8K 97,1%; 50 tok/s un agente | glm-5.4 (other) | Expertos calibrados; capas 26-53 a 4 bits en vLLM |
| GLM-5.4-NVFP4 (RadixArk) | 754B | no disponible | 466 GB | KL 0,078 | no disponible | 15 GB mayor y 14% mas lento segun la model card |
| GLM-5.4 original (zai-org) | 754B | 262.144 (segun esta ficha) | 780 GB | referencia | glm-5.4 | Pesos BF16/16 bits |
| GLM-5.4-MXFP4-FP8-Dense (willyb23) | 754B | no disponible | no disponible | 31 tok/s en 4 DGX Spark | no disponible | Variante MXFP4 para DGX Spark |

## Limitaciones y advertencias

- Solo se documentan ingles y chino; el resto de idiomas no esta cubierto.
- El checkpoint ocupa 451 GB y requiere infraestructura Blackwell con red RoCE dedicada en el caso de clusters; vLLM necesita la imagen glm54 reciente y la imagen oficial no arranca el modelo en RTX PRO 6000 y DGX Spark sin los scripts de `serve/`.
- La calibracion NVFP4 introduce desviacion respecto al original (KL de 0,052 nats): puede haber perdidas menores de precision en tareas muy sensibles, aunque se midio paridad en GSM8K (200 preguntas) con las capas densas en 8 bits.
- No se han publicado resultados de B200/B300/GB300 ni datos de sesgos, tasas de alucinacion o evaluaciones humanas.
- La licencia "other" con nombre glm-5.4 y el archivo LICENSE no detallan en el material disponible las condiciones de uso comercial; deben revisarse antes de desplegar en produccion.
- El renombrado de capas es critico: sin el, vLLM asigna 432 GiB a los expertos de las ultimas 24 capas en lugar de 122 y no cabria en las GPUs objetivo.
- No se conoce el numero de parametros activos por token, lo que dificulta estimar el coste de inferencia en hardware distinto al probado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/willyb23/GLM-5.4-NVFP4-FP8-Dense
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Build NVFP4 de RadixArk: https://huggingface.co/RadixArk/GLM-5.4-NVFP4
- Build MXFP4 del mismo autor: https://huggingface.co/willyb23/GLM-5.4-MXFP4-FP8-Dense
- Receta de vLLM para GLM-5.4: https://recipes.vllm.ai/zai-org/GLM-5.4
