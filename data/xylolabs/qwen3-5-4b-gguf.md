# Xylolabs/Qwen3.5-4B-GGUF

## Resumen

Xylolabs/Qwen3.5-4B-GGUF es una cuantizacion en formato GGUF del modelo Qwen/Qwen3.5-4B, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer denso de Qwen con aproximadamente 4.205 millones de parametros, orientado a generacion de texto conversacional y con soporte multimodal a traves de los ficheros mmproj incluidos. La relevancia de esta publicacion radica en que ofrece un conjunto amplio de cuantizaciones (desde IQ1_M hasta Q8_0) con metricas de divergencia KL y top-1 frente a BF16, lo que permite elegir el compromiso entre tamano y fidelidad de forma informada.

El repositorio incluye ademas una matriz de importancia (imatrix) para Q4_K_M y ficheros de proyeccion multimodal, lo que habilita entrada de imagen mediante llama-mtmd-cli. El modelo base se distribuye bajo licencia Apache 2.0 y esta pensado para generacion de texto en ingles y coreano segun los metadatos declarados.

La ficha describe tanto el modelo base como el empaquetado GGUF, prestando atencion a las especificaciones de cuantizacion, los requisitos de hardware y las limitaciones del proceso de conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.5-4B); se excluye el modulo de prediccion multi-token en el GGUF |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | IQ1_M, IQ1_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0; mmproj en BF16 y Q8_0 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); ficheros mmproj para multimodal |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B es un transformer denso de aproximadamente 4.200 millones de parametros. La model card del repositorio GGUF no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO; esa informacion corresponde a la model card original de Qwen, que no se incluye en la informacion disponible. La model card indica que el fichero GGUF excluye el modulo de prediccion multi-token (multi-token prediction), por lo que la inferencia con llama.cpp no emplea decodificacion especulativa basada en dicho modulo.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: se ofrecen 18 variantes de cuantizacion con metricas de divergencia KL y acuerdo top-1 frente a BF16 medidas sobre WikiText-2, chat y texto reservado (held-out). Para Q4_K_M se ha generado una matriz de importancia (imatrix) que mejora la fidelidad: la KL en WikiText-2 pasa de 0.039976 a 0.009382 y la de held-out de 0.038364 a 0.010765. Los ficheros por debajo de 4.5 bits por peso se etiquetan como orientados a entornos con memoria limitada. Ademas se incluyen dos ficheros de proyeccion multimodal (mmproj) en BF16 y Q8_0 para entrada de imagen.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag `conversational` y el pipeline `text-generation`.
- Entrada multimodal (imagen) mediante los ficheros mmproj y `llama-mtmd-cli`.
- Compatibilidad con plantillas de chat a traves de la opcion `--jinja` de llama.cpp.
- Soporte de idiomas ingles y coreano segun los metadatos declarados.
- Inferencia local con llama.cpp, sin dependencia de servicios en la nube.
- Compatibilidad declarada con endpoints (tag `endpoints_compatible`).
- No se documentan en la informacion disponible capacidades especificas de tool calling, function calling, agentes, modo de razonamiento extendido ni audio.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU consumer: con Q4_K_M (2.910 GB) el modelo cabe holgadamente en una RTX 4090 o RTX 3090 de 24 GB y permite contexto de hasta 256K segun la tabla del autor, lo que facilita prototipos sin coste de API.
- Asistentes conversacionales en ingles o coreano: el modelo esta etiquetado como conversacional y soporta plantillas Jinja, adecuado para chatbots multi-turno en esos idiomas.
- Procesamiento de documentos largos: la ventana de 256K tokens permite resumir o extraer informacion de contratos, informes o transcripciones extensas en una sola pasada.
- Analisis de imagenes con texto: usando `llama-mtmd-cli` con el mmproj BF16 o Q8_0 se pueden describir capturas, diagramas o documentos escaneados combinando vision y generacion de texto.
- Entornos con memoria muy limitada: las variantes IQ1_M (1.433 GB) e IQ1_S (1.366 GB) permiten ejecutar el modelo en equipos con poca VRAM o en Raspberry Pi y mini-PC, a costa de mayor divergencia respecto a BF16.
- Evaluacion y benchmarking de cuantizaciones: el repositorio incluye metricas KL y top-1 por fichero, util para estudiar el impacto de la cuantizacion en la fidelidad del modelo.
- Integracion en pipelines de CI/CD o herramientas de desarrollo: al ser GGUF y compatible con llama.cpp, se puede empaquetar en contenedores para tareas de generacion de texto offline.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion frente a BF16 para Q4_K_M. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | Q4_K_M (2.910 GB) |
|---|---|
| WikiText-2 KL | 0.009382 |
| WikiText-2 top-1 | 95.235% |
| Chat KL | 0.008959 |
| Chat top-1 | 95.451% |
| Held-out KL | 0.010765 |
| Held-out top-1 | 95.088% |

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 1.4 GB (IQ1_S) hasta 4.5 GB (Q8_0) solo para los pesos; hay que sumar el coste del contexto KV, que crece con la ventana utilizada.
- GPU recomendadas segun el autor: RTX 4090 / RTX 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), B200 (192 GB), B300 (288 GB); tambien DGX Spark y Mac Studio M5 Max/Ultra con memoria unificada.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 4 GB o mas para Q4_K_M; las variantes IQ1 e IQ2 permiten incluso GPUs de 2 GB.
- Opciones de despliegue: llama.cpp (build indicado en la model card o superior), `llama-cli`, `llama-mtmd-cli` para multimodal; el modelo base es compatible con Transformers, vLLM y SGLang, aunque esta publicacion concreta es GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas que permitan una comparacion de rendimiento fiable. A continuacion se comparan caracteristicas estructurales con alternativas plausibles de la misma categoria (modelos densos de ~4B en GGUF).

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-GGUF | 4.205.751.296 | 256K (segun model card) | Apache 2.0 | GGUF + mmproj | 18 cuantizaciones, imatrix para Q4_K_M, multimodal |
| Qwen/Qwen3.5-4B (base) | 4.205.751.296 | no disponible en esta ficha | Apache 2.0 | safetensors | Pesos originales, compatible con Transformers, vLLM y SGLang |
| Otras cuantizaciones GGUF de Qwen3.5-4B | 4.205.751.296 | no disponible | Apache 2.0 | GGUF | La model card menciona comparaciones externas en BENCHMARKS.md |

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles y coreano; el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano; no se han publicado evaluaciones de veracidad en la informacion disponible.
- Las cuantizaciones por debajo de 4.5 bits por peso (IQ1, IQ2, Q3, Q2_K) estan pensadas para entornos con memoria limitada y presentan mayor divergencia respecto a BF16; no se recomiendan para produccion sensible a la fidelidad.
- El fichero GGUF excluye el modulo de prediccion multi-token, por lo que no se aprovecha esa posible aceleracion en llama.cpp.
- Varios ficheros de cuantizacion figuran como "pending" en la model card; conviene verificar su disponibilidad y validacion antes de usarlos en produccion.
- No se documentan capacidades de tool calling ni de agentes; no deben asumirse.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribuir correctamente al modelo base Qwen.
- El tamano del repositorio (42.4 GB) implica descargas largas si se quieren todas las variantes; conviene descargar solo el fichero necesario.
- No se han publicado resultados de benchmarks de tareas, por lo que las decisiones de adopcion deben basarse en pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Build de llama.cpp indicado: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Qwen Chat: https://chat.qwen.ai
- BENCHMARKS.md (comparativas de cuantizacion): https://huggingface.co/Xylolabs/Qwen3.5-4B-GGUF/blob/main/BENCHMARKS.md
- Repositorio de Xylolabs citado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
