# OneNexus/GLM-5.4-MXFP4

## Resumen
GLM-5.4-MXFP4 es una cuantizacion a 4 bits (formato MXFP4) del checkpoint oficial zai-org/GLM-5.4-BF16, publicada por el usuario OneNexus y optimizada especificamente para GPU AMD Instinct MI350X con ROCm y SGLang. El modelo base es un transformer de tipo GLM-5.4 con 391.597.995.010 parametros totales segun los metadatos del Hub, orientado a generacion de texto, razonamiento, codigo, matematicas y tool calling, con soporte de contexto largo.

La relevancia de esta ficha radica en la reduccion de huella de memoria: el checkpoint MXFP4 ocupa 443,5 GB frente a los 780 GB del checkpoint oficial MXFP8, lo que permite servir el modelo en 2 GPUs MI350X ademas de las 4 requeridas por la version oficial, con un aumento de velocidad declarado de 1,8x en un solo usuario y 2,4x mas capacidad de cache KV. El autor reporta paridad o ligeras mejoras en los benchmarks evaluados respecto al checkpoint oficial, y una ventana de contexto que alcanza hasta 1M tokens en sus pruebas NIAH.

La licencia es la GLM-5.4 (etiquetada como "other"), y los idiomas declarados son ingles y chino. La model card esta orientada a despliegues de investigacion y produccion sobre hardware AMD, con SGLang como motor principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLM-5.4 (transformer, tipo "glm_loop" segun tags; capa MTP para decodificacion especulativa) |
| Parametros totales | 391.597.995.010 |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens por defecto en el comando de despliegue; hasta 1.048.576 tokens con `--context-length 1048576` |
| Tipos de cuantizacion | MXFP4 (4 bits, microscaling), 8 bits genérico segun tag; base BF16 disponible |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | GLM-5.4 (license "other", `license_name: glm-5.4`, `license_link: LICENSE`) |
| Formato de pesos | safetensors (repo de 997,1 GB; checkpoint de 443,5 GB) |

## Arquitectura y entrenamiento
El modelo es una cuantizacion del checkpoint base zai-org/GLM-5.4-BF16, etiquetado en el Hub con el tag de arquitectura `glm_loop`. La model card menciona la existencia de una capa MTP (multi-token prediction) propia que se activa mediante decodificacion especulativa EAGLE en SGLang. Las etiquetas del repositorio incluyen GPTQ y Quark, lo que indica que el proceso de cuantizacion se ha realizado con herramientas del ecosistema AMD; el formato final es MXFP4 con soporte de los backends Triton para prefill y decode (`--dsa-prefill-backend triton`, `--dsa-decode-backend triton`).

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base. La model card unicamentedescribe el proceso de cuantizacion y la evaluacion; declara que la precision resultante es practicamente identica a la del checkpoint oficial MXFP8 en los benchmarks reportados, y no menciona cambios en los pesos mas alla de la cuantizacion. Tampoco se detalla si hubo calibracion especifica con un dataset concreto.

## Capacidades
- Generacion de texto en ingles y chino, con soporte de modo de razonamiento ("thinking") controlado mediante la plantilla de chat. Segun la model card, la plantilla de GLM-5.4 no tiene modo "thinking-off"; "Low" es el minimo nivel de razonamiento disponible y "Max" el nivel por defecto.
- Razonamiento matematico y resolucion de problemas: alcanza 97,80% en GSM8K y 93,33% avg@4 en AIME 2025 segun la evaluacion del autor.
- Generacion de codigo: 98,78% pass@1 en HumanEval, con sandbox de ejecucion de 10 segundos en las pruebas.
- Capacidades multilingues limitadas a ingles y chino (por ejemplo, C-Eval con 94,21% en el conjunto de validacion).
- Tool calling y function calling: 30/30 conversaciones (20 de un turno y 10 de varios turnos) con `tool_calls` validos; tambien 20/20 en salidas `json_schema` estrictas y 20/20 en comprobaciones de razonamiento.
- Soporte de agentes y razonamiento multi-paso: el autor reporta tool calling multi-turno correcto y uso de la capa MTP para decodificacion especulativa.
- Contexto largo: en pruebas NIAH el modelo encuentra todas las agujas en 16K, 64K, 128K, 256K, 512K y hasta aproximadamente 1M tokens.
- Despliegue en SGLang sobre ROCm, con parsers especificos (`--reasoning-parser glm45`, `--tool-call-parser glm47`).

## Casos de uso
- Razonamiento matematico y resolucion de problemas complejos: el modelo puede usarse en pipelines de analisis cuantitativo, generacion de demostraciones o tutoria automatica, aprovechando el modo de razonamiento Max y la capa MTP para reducir latencia en despliegues con muchos usuarios.
- Generacion de codigo en produccion: con 98,78% pass@1 en HumanEval y soporte de tool calling, puede integrarse en asistentes de completado, revision de codigo o pipelines de CI/CD que invocan funciones externas mediante `tool_calls`.
- Atencion al cliente automatizada: las pruebas de tool calling multi-turno (10/10 validos) y la ventana de contexto de hasta 131.072 tokens por defecto permiten gestionar conversaciones largas con historial y llamadas a APIs internas para consultas de pedidos, facturacion o soporte tecnico.
- Analisis de documentos extensos y recuperacion de informacion: con capacidad NIAH verificada hasta 1M tokens, es adecuado para tareas de resumen, respuesta a preguntas y extraccion de datos sobre normativas, contratos o informes largos.
- Evaluacion academica y educativa en ingles y chino: el modelo puede generar examenes, resolver ejercicios de matematicas (GSM8K, AIME) o explicar conceptos, con soporte de C-Eval para el contexto chino.
- Agentes de automatizacion con herramientas: la combinacion de salidas `json_schema` estrictas (20/20) y tool calling multidireccional permite construir agentes que consultan bases de datos, ejecutan acciones en sistemas externos y encadenan pasos de razonamiento.
- Investigacion sobre cuantizacion y despliegue en hardware AMD: el checkpoint sirve como referencia para estudios de eficiencia de MXFP4 frente a MXFP8 en MI350X, con reduccion del 43% en el tamano de pesos por GPU (103 GB frente a 182 GB).
- Inferencia en contexto muy largo para sintesis de codigo base o analisis de repositorios: la capacidad comprobada hasta ~1M tokens permite procesar repositorios o documentos tecnicos completos en una sola ventana, algo que el checkpoint oficial MXFP8 no consigue por limite del servidor (963.770 tokens).

## Benchmarks y rendimiento

| Benchmark | Configuracion | Official MXFP8 | GLM-5.4-MXFP4 | Delta |
|---|---|---:|---:|---:|
| GSM8K | 1.319 problemas, thinking on, T=1,0, top_p=0,95 | 97,57% (1.287/1.319) | 97,80% (1.290/1.319) | +0,23 |
| HumanEval | 164 problemas, pass@1, thinking on, T=0,6 | 98,78% (162/164) | 98,78% (162/164) | 0 |
| MMLU-Pro | 1.000 preguntas, thinking on, T=0,6 | 87,60% (876/1.000) | 88,40% (884/1.000) | +0,80 |
| AIME 2025 | 30 problemas x 4 muestras, avg@4, max_tokens=120K, T=0,6 | 92,50% (111/120) | 93,33% (112/120) | +0,83 |
| C-Eval | conjunto de validacion, 1.346 preguntas, 0-shot, thinking on, T=1,0, top_p=0,95 | 94,35% (1.270/1.346) | 94,21% (1.268/1.346) | −0,15 |
| Long-context NIAH | 16K / 64K / 128K / 256K / 512K | todas las agujas encontradas (20/20, 20/20, 100/100, 100/100, 20/20) | todas las agujas encontradas (20/20, 20/20, 100/100, 100/100, 20/20) | igual |
| 1M-context NIAH | ~1M tokens | no cabe (limite del servidor 963.770 tokens) | todas las agujas encontradas (20/20) | solo MXFP4 |
| Tool calling | single y multi-turn, `tool_calls` validas | 30/30 | 30/30 | 0 |

| En 4x MI350X (TP4), MTP activado | Official MXFP8 | GLM-5.4-MXFP4 | Mejora |
|---|---:|---:|---:|
| Velocidad de salida, 1 usuario (tok/s) | 83,0 | 146,6 | 1,8x |
| Velocidad de salida, 16 usuarios (tok/s) | 578 | 882 | 1,5x |
| Capacidad de cache KV (tokens) | 1,16M | 2,82M | 2,4x |
| Pesos por GPU | 182 GB | 103 GB | −43% |
| Tamano del checkpoint | 780 GB | 443,5 GB | −43% |

Notas de evaluacion reportadas por el autor: las respuestas cortadas por limite de tokens cuentan como incorrectas (28 de 3.949 respuestas del checkpoint oficial, 23 del MXFP4). MMLU-Pro se evaluo re-preguntando una vez con limite de 120.000 tokens a las respuestas que agotaron los 32.768 tokens. AIME 2025 usa la media de 4 muestras por problema. HumanEval usa sandbox de 10 segundos. NIAH oculta 4 agujas clave-valor en profundidades aleatorias, con 5 prompts a 16K, 64K, 512K y 1M y 25 prompts a 128K y 256K.

## Requisitos de hardware
- VRAM estimada: aproximadamente 103 GB de pesos por GPU en configuracion TP4 sobre 4x MI350X; el checkpoint completo ocupa 443,5 GB en disco. En TP2, la model card indica que cabe en 2x MI350X (unos 110 tok/s para un usuario y 625 tok/s a 16 usuarios, con cache KV de 595K tokens).
- GPU recomendadas: AMD Instinct MI350X (objetivo principal segun la model card). No se proporcionan resultados para NVIDIA A100, H100 u otras GPU.
- GPU de consumo: no disponible; no hay datos de despliegue en consumer GPU dada la magnitud del modelo (391.597.995.010 parametros).
- Opciones de despliegue: SGLang sobre ROCm (imagen `lmsysorg/sglang-rocm:glm-5.4`, sglang 1.0.1.dev20261223), con `--tp-size 4` o `--tp-size 2`, backends Triton para prefill y decode (`--dsa-prefill-backend triton`, `--dsa-decode-backend triton`), parsers `glm45` y `glm47`, cache KV en fp8_e4m3, y decodificacion especulativa EAGLE con la capa MTP del propio modelo (`--speculative-algorithm EAGLE`, `--speculative-num-steps 3`, `--speculative-eagle-topk 1`, `--speculative-num-draft-tokens 4`).
- Latencia y throughput: con TP4 y MTP activado en 4x MI350X, 146,6 tok/s para un usuario y 882 tok/s a 16 usuarios; con TP2 y MTP, 110 tok/s para un usuario y 625 tok/s a 16 usuarios.
- Variables de entorno sugeridas por la model card: `SGLANG_USE_AITER=1`, `SGLANG_OPT_SPEC_PACKED_VERIFY_BCAST=1`, `--mem-fraction-static 0.85`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4-MXFP4 (este) | 391.597.995.010 segun Hub | 131.072 por defecto, hasta 1.048.576 | MMLU-Pro 88,40%, GSM8K 97,80%, AIME 2025 93,33% | GLM-5.4 (other) | Hugging Face, 276 descargas, 16 likes |
| zai-org/GLM-5.4 (official MXFP8) | no disponible en la informacion proporcionada | hasta 963.770 tokens en el servidor evaluado | MMLU-Pro 87,60%, GSM8K 97,57%, AIME 2025 92,50% | GLM-5.4 | Hugging Face |
| zai-org/GLM-5.4-BF16 (modelo base) | no disponible en la informacion proporcionada | no disponible | no disponible | GLM-5.4 | Hugging Face |

No se proporcionan datos de comparativas con modelos de otros autores en la informacion disponible. El autor recomienda usar los numeros del checkpoint oficial MXFP8 como referencia para comparar directamente, dado que comparten configuracion de evaluacion.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la model card; al ser heredados del modelo base GLM-5.4-BF16, no se dispone de informacion sobre sesgos especificos en la fuente proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; las metricas reportadas son de tareas con respuesta verificable (matematicas, codigo, opcion multiple, NIAH) y no cubren generacion abierta.
- Limitaciones de contexto o idioma: la ventana por defecto es 131.072 tokens; para longitudes superiores hay que lanzar el servidor con `--context-length` explicito (hasta 1.048.576). Los idiomas declarados son unicamente ingles y chino; no hay soporte documentado para castellano.
- Restricciones de licencia: la licencia es GLM-5.4, marcada como "other" en el Hub (no es una licencia OSI estandar). Es necesario revisar `LICENSE` en el repositorio antes de uso comercial; no se dispone de un resumen de las condiciones en la informacion proporcionada.
- Caveats para produccion: el modelo esta optimizado para AMD MI350X con SGLang; la model card no indica compatibilidad con NVIDIA. Requiere imagenes recientes de SGLang ROCm (1.0.1.dev20261223) y variables de entorno especificas. La plantilla de chat de GLM-5.4 no tiene modo "thinking-off", lo que implica cierto coste computacional minimo de razonamiento incluso en modo "Low". Los resultados de evaluacion provienen del autor y no de una evaluacion independiente. El limite de contexto practico depende de la cache KV (2,82M tokens en TP4, 595K en TP2). El tamano del repo es de 997,1 GB, lo que exige almacenamiento significativo durante la descarga.
- El tag "8-bit" aparece en los metadatos del Hub junto a "mxfp4"; la model card describe claramente el formato como MXFP4 (4 bits).

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/OneNexus/GLM-5.4-MXFP4
- Modelo base oficial MXFP8 mencionado en la model card: https://huggingface.co/zai-org/GLM-5.4
- Modelo base BF16 (segun metadatos del Hub): https://huggingface.co/zai-org/GLM-5.4-BF16
- Imagen SGLang ROCm utilizada: lmsysorg/sglang-rocm:glm-5.4 (no se proporciona URL en la informacion disponible)
- No se han proporcionado URLs adicionales de papers, blogs, repositorios o demos en la informacion disponible.
