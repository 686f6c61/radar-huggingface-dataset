# staccs/gemma-3-27b-it-lecore-GGUF

## Resumen

`staccs/gemma-3-27b-it-lecore-GGUF` es una cuantizacion no oficial en formato GGUF del modelo `google/gemma-3-27b-it`, publicada por el usuario independiente staccs. El modelo base es el Gemma 3 de 27.000 millones de parametros de Google, un transformer denso con ventana de contexto larga y capacidades multimodales en su version original. Esta publicacion concreta ofrece pesos cuantizados con un esquema propio denominado "lecore-mix" (10,88 GiB) y una cuantizacion estandar Q4_K_M (15,41 GiB), pensados para ejecucion local con llama.cpp, Ollama y LM Studio.

La relevancia de esta ficha es doble. Por un lado, permite ejecutar un modelo de 27B en GPUs de consumo de 24 GB o en equipos con memoria unificada de 36 GB, algo imposible con los pesos originales en bf16. Por otro, la model card del autor es inusualmente confusa: mezcla referencias a "open bake", "circuits", "Qwencoin" y "Leanify" que no corresponden a ninguna funcionalidad verificable, y el propio autor reconoce que las afirmaciones de versiones anteriores se retiran para este commit. El estado del repositorio es, segun su propia tabla de comprobacion, "pending" en todas las filas, bloqueado por un error 403 al acceder al repositorio restringido de Google.

Conviene tratar esta publicacion como un artefacto de cuantizacion experimental, no como un modelo con garantias. La unica metrica publicada es un conjunto de benchmarks sobre subconjuntos parciales, con ruido de muestreo declarado de mas o menos 2 a 4 puntos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de google/gemma-3-27b-it) |
| Parametros totales | 27.009.346.304 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base, no verificada aqui) |
| Tipos de cuantizacion | lecore-mix (10,88 GiB), Q4_K_M (15,41 GiB) |
| Idiomas soportados | en (segun metadatos del repo) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF |
| Tamano del repositorio | 31,3 GB |
| Modelo base | google/gemma-3-27b-it |
| Estado declarado | cuantizado, "open bake", comprobaciones pendientes |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 3 27B instruct de Google: un transformer denso con atencion multi-cabeza y las innovaciones propias de la familia Gemma 3 (atencion local y global intercalada, normalizacion RMSNorm, activacion GeGLU). El autor de esta publicacion no aporta detalles adicionales sobre la arquitectura ni sobre el entrenamiento original; toda la informacion de entrenamiento corresponde al modelo base de Google y no se documenta en esta model card.

Lo unico propio de esta publicacion es el proceso de cuantizacion. El autor describe un esquema "lecore-mix" que, segun sus propias mediciones, preserva mejor el rendimiento en GSM8K que una cuantizacion afin de 3 bits con grupo 64 simulada (89,0 por ciento frente a 68,0 por ciento en modo estricto). No se documenta la metodologia de calibracion, el conjunto de datos usado para calcular las escalas, ni el algoritmo exacto de mezcla de precisiones. La model card menciona ademas un fichero `model-qwencoin-circuits.safetensors` que ningun manifiesto cubre, y afirma que las afirmaciones anteriores sobre "circuits" en los pesos se retiran para este commit. No hay evidencia publicada de que exista ninguna innovacion tecnica verificable mas alla de la cuantizacion.

## Capacidades

Las capacidades tecnicas son las del modelo base Gemma 3 27B instruct, no verificadas de forma independiente en esta cuantizacion:

- Generacion de texto conversacional y razonamiento de proposito general.
- Generacion de codigo y matematicas (el autor reporta GSM8K, pero solo sobre 100 problemas).
- Capacidades multilingues del modelo base, aunque el repositorio declara unicamente `en` en sus metadatos.
- Soporte de plantilla de chat instruct (hereda el formato de turnos de Gemma 3).
- Vision: el modelo base Gemma 3 27B es multimodal, pero esta publicacion GGUF es solo de texto; no se incluye proyector visual.
- Tool calling y agentes: no documentado en esta model card; depende del modelo base y del runtime, no verificado aqui.
- Modo "thinking": no documentado.

## Casos de uso

- Inferencia local en GPU de consumo: con el fichero lecore-mix de 10,88 GiB cabe en una RTX 4090 de 24 GB con margen para contexto, lo que permite ejecutar un 27B en estacion de trabajo sin servidor dedicado.
- Despliegue en portatiles Apple Silicon: el autor indica que en un Mac de 36 GB de memoria unificada el fichero lecore-mix es el que encaja; util para prototipado offline sin conexion.
- Sustitucion de API en prototipos: mediante `ollama run hf.co/staccs/gemma-3-27b-it-lecore-GGUF:Q4_K_M` se puede levantar un endpoint compatible con la API de Ollama para pruebas de integracion sin coste por token.
- Evaluacion de tecnicas de cuantizacion: investigadores que comparen esquemas de cuantizacion pueden usar este repo como caso de estudio de un esquema mixto no estandar frente a Q4_K_M.
- Generacion de texto asistida en local con requisitos de privacidad: al ejecutarse en llama.cpp sin salida a red, sirve para procesar documentos sensibles en maquina propia.
- Educacion y experimentacion con llama.cpp: el repo documenta comandos para llama-cli, Ollama y LM Studio, lo que lo hace util como ejemplo practico de carga de GGUF con arquitectura gemma3.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor, sobre subconjuntos parciales (10 preguntas por asignatura en MMLU, 100 problemas en GSM8K) y con ruido declarado de mas o menos 2 a 4 puntos:

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 75,1 % | 89,0 % | 89,0 % |
| 3-bit affine grupo 64 (simulado) | 75,3 % | 68,0 % | 74,0 % |

No hay comparacion con el modelo base en bf16 ni con otras cuantizaciones publicadas. Los resultados no son directamente comparables con cifras oficiales de Gemma 3 27B por el uso de subconjuntos reducidos.

## Requisitos de hardware

- VRAM estimada: unos 11 GB para el fichero lecore-mix y unos 15,5 GB para Q4_K_M, mas el espacio de contexto y la cache KV.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 40 GB, H100; el autor declara compatibilidad con builds HIP (AMD), Vulkan y Metal.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB con ambos ficheros; en 16 GB solo el lecore-mix con contexto moderado.
- Memoria unificada: el autor cita un equipo Strix Halo de 128 GB y un Mac de 36 GB como objetivos validos.
- Opciones de despliegue: llama.cpp (builds HIP, Vulkan, Metal), Ollama, LM Studio. El soporte de TensorFold (ROCm, MLX, MPS) esta en PRs abiertos y, segun el autor, aun no ha generado ni un token.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| staccs/gemma-3-27b-it-lecore-GGUF | 27B | no disponible | lecore-mix, Q4_K_M | gemma | Cuantizacion no oficial, estado "pending" |
| google/gemma-3-27b-it (oficial) | 27B | contexto largo (consultar model card oficial) | safetensors bf16 | gemma | Modelo base oficial, acceso restringido |
| Otras cuantizaciones GGUF de Gemma 3 27B | 27B | depende del runtime | Q4_K_M, Q5_K_M, etc. | gemma | Publicadas por terceros, sin esquema lecore |

No se dispone de datos de benchmarks comparativos entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio con todas las comprobaciones en estado "pending": el autor no ha podido verificar identidad del modelo base, lectura del "circuit" en la pasada forward, ni trazas SHA-256, por un error 403 al acceder al repo restringido de Google.
- Model card confusa y con terminologia no estandar ("open bake", "Qwencoin", "Leanify", "circuits") que no corresponde a ninguna funcionalidad verificable; el propio autor retira afirmaciones de versiones anteriores.
- Fichero `model-qwencoin-circuits.safetensors` presente sin manifiesto que lo cubra: riesgo de confundir a quien lo descargue.
- Benchmarks sobre subconjuntos parciales: no extrapolables a resultados completos de MMLU o GSM8K.
- Metadatos declaran solo ingles; el modelo base es multilingue, pero esta cuantizacion no lo verifica.
- Licencia Gemma: uso comercial sujeto a los terminos de Google, con restricciones de redistribucion y obligaciones de atribucion. Verificar antes de produccion.
- Riesgo de alucinacion inherente al modelo base; no se ha evaluado en esta cuantizacion.
- Sin soporte verificado en TensorFold (ROCm, MLX, MPS): no usar en esos runtimes esperando resultados.
- La cuantizacion lecore-mix no tiene metodologia publicada; no hay garantia de que preserve capacidades fuera de GSM8K.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/gemma-3-27b-it-lecore-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-27b-it
- PRs de TensorFold citados en la model card: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- Terminos de licencia Gemma: no disponible en la informacion proporcionada (consultar la pagina oficial de Google).
