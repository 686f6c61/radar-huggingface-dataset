# Xylolabs/Hy4.1-flash-Strata

## Resumen

Hy4.1-flash-Strata es una reempaquetado cuantizado del modelo multimodal Hy4.1-flash de Tencent, publicado por Xylolabs en formato Strata/GGUF. El modelo base es un modelo de lenguaje y vision (`image-text-to-text`) de 220 000 millones de parametros totales, de los cuales solo 12 000 millones estan activos por token, lo que lo convierte en una opcion MoE de coste reducido para inferencia. Acepta texto e imagenes como entrada y genera texto, con una ventana de contexto de hasta 1 millon de tokens en el modelo original.

Xylolabs distribuye el modelo en tres variantes cuantizadas (Q4_K_M de 160,9 GB, IQ2_AH de 124,8 GB e IQ2_CH de 115,9 GB) diseñadas para ejecutarse con el motor Strata, con soporte de decodificacion especulativa mediante el drafter DFly2.1 y una API compatible con OpenAI. El interes practico radica en que reduce requisitos de memoria (de ~94 GiB a ~52 GiB en GPU en el caso mas agresivo) manteniendo una fidelidad al modelo BF16 original del 90,52 % a 97,55 % de Top-1.

El modelo conserva la evaluacion de la model card de Tencent: arquitectura con tabla Engram de 63,4 GB, soporte de trabajo de conocimiento, desarrollo front-end y uso de computador ("computer use").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoETransformer con tabla Engram (42 capas, segun datos parciales de la model card) |
| Parametros totales | 218 938 353 741 (~218,9 B) |
| Parametros activos | 12 B por token |
| Longitud de contexto | Hasta 1M tokens en el modelo base; 131 072 tokens por defecto en Strata (16-96 GB de VRAM), configurable hasta 196 608 |
| Tipos de cuantizacion | Q4_K_M (160,9 GB), IQ2_AH (124,8 GB), IQ2_CH (115,9 GB); otros formatos disponibles: GGUF, NVFP4, INT4, MLX, EXL3, Sushi, Basalt |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Tencent Hy License 1.0 (licencia propietaria "other") |
| Formato de pesos | Strata / GGUF (cuantizado), safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base Hy4.1-flash de Tencent es un transformer MoE (Mixture of Experts) con 42 capas y 220B de parametros totales, de los cuales 64B corresponden a parametros Engram (una tabla de memoria/recuperacion de 63,4 GB que Xylolabs mantiene sin modificar respecto al modelo base de AngelSlim). Solo se activan 12B de parametros por token, lo que reduce el coste computacional por paso de inferencia frente a modelos densos de tamaño similar.

No se dispone de informacion detallada sobre el dataset de entrenamiento, la composicion de datos ni si se aplicaron tecnicas de RLHF o DPO. La model card de Tencent menciona mejoras en "trabajo de conocimiento cotidiano", "desarrollo front-end" y "computer use", pero no cuantifica la metodologia de entrenamiento. La model card de Xylolabs no describe el proceso de cuantizacion mas alla de los resultados de fidelidad.

Xylolabs ofrece la version Strata con decodificacion especulativa mediante el drafter DFly2.1, que acelera la generacion: Q4_K_M alcanza 117 tok/s con drafter frente a 77 tok/s sin el; IQ2_AH llega a 109 tok/s (75 sin drafter) e IQ2_CH a 106 tok/s (66 sin drafter), todo ello en una NVIDIA H200.

## Capacidades

- Generacion de texto y razonamiento multimodal: acepta imagen y texto como entrada (pipeline `image-text-to-text`) y produce texto.
- Ventana de contexto muy extensa: hasta 1M tokens en el modelo base; configurable a 131 072 o 196 608 tokens en Strata.
- Soporte multilingue: ingles y chino.
- Orientado a tareas de conocimiento general, desarrollo front-end y "computer use" segun la documentacion de Tencent.
- Inferencia con API compatible con OpenAI (`/v1`) y servidor web integrado en `serve.sh`.
- Decodificacion especulativa con el drafter DFly2.1.
- Capacidad conversacional y multi-turno (tag `conversational`).
- Capacidades de agente y tool calling: no confirmadas en la model card; la documentacion menciona "Quickstart with agents" pero como instruccion para un agente de codificacion que dirija la instalacion, no como funcion del modelo.
- Capacidades de audio y modo "thinking": no disponibles.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con imagenes adjuntas (por ejemplo, capturas de pantalla de errores) gracias a su pipeline `image-text-to-text` y a una ventana de contexto que Strata configura en 131 072 tokens por defecto.
- Analisis de documentos e imagenes en ingles y chino: adecuado para tareas de extraccion y resumen en entornos bilingues en/zh, como clasificacion de facturas o lectura de formularios.
- Desarrollo front-end asistido: la model card de Tencent destaca mejoras en desarrollo front-end; el modelo puede generar y corregir codigo de interfaces a partir de capturas de pantalla y descripciones.
- Automatizacion con "computer use": la documentacion de Tencent lo orienta a tareas de uso de computador; util para agentes que interpretan la pantalla y proponen acciones.
- Despliegue en infraestructura limitada: las variantes IQ2_AH e IQ2_CH reducen la VRAM a ~60 GiB y ~52 GiB (en H200 a 4096 tokens), lo que permite sacar el modelo de un requisito de 94 GiB a nodos mas pequenos, a cambio de una fidelidad Top-1 del 91,16 % y 90,52 % frente al BF16 original.
- Servicio local con API OpenAI: mediante `serve.sh` y Strata, se puede levantar un servidor en `http://127.0.0.1:8080/v1` consumible por aplicaciones existentes, con eleccion de cuantizacion y planificacion de contexto por VRAM.
- Generacion de texto rapida con decodificacion especulativa: para escenarios de alto throughput (117 tok/s en Q4_K_M sobre H200 con DFly2.1), integrable como backend textual en pipelines de ejecucion por lotes.

## Benchmarks y rendimiento

La model card de Xylolabs no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Si proporciona metricas de fidelidad respecto a los pesos BF16 de Tencent:

| Cuantizacion | Tamaño (GB) | Mean KL (menor mejor) | Top-1 (%) |
|---|---|---|---|
| Xylolabs Q4_K_M | 160,9 | 0,0208 | 97,55 |
| Xylolabs IQ2_AH | 124,8 | 0,2119 | 91,16 |
| Xylolabs IQ2_CH | 115,9 | 0,2394 | 90,52 |

No se han publicado resultados de benchmarks de tareas estandar en la informacion disponible mas alla de las metricas de fidelidad anteriores.

## Requisitos de hardware

- VRAM estimada en inferencia con Strata a 4 096 tokens (arranque): Q4_K_M usa ~94 GiB en H200 y 93 GiB de RAM; IQ2_AH ~60 GiB en GPU y 58 GiB de RAM; IQ2_CH ~52 GiB en GPU y 50 GiB de RAM.
- Tamano de descarga: Q4_K_M 163 GB, IQ2_AH 127 GB, IQ2_CH 118 GB (incluye la tabla Engram de 63,4 GB).
- GPU recomendadas: NVIDIA H200 (unica plataforma con datos publicados), con CUDA 13 en Linux x86-64. Requiere GPU NVIDIA: no se menciona soporte CPU ni Apple Silicon.
- Cabe en GPU consumer: no confirmado. Strata sugiere IQ2_CH para tarjetas de 12 a 24 GB con 64 GB de RAM e IQ2_AH para 24 a 32 GB con 80-128 GB de RAM, pero la propia model card advierte que no se ha ejecutado en tales tarjetas.
- Opciones de despliegue: servidor Strata (`serve.sh`), vLLM y SGLang (documentados para el modelo base), API compatible con OpenAI.
- Latencia y throughput: en una NVIDIA H200 con DFly2.1, Q4_K_M 117 tok/s (77 sin drafter), IQ2_AH 109 tok/s (75 sin drafter) e IQ2_CH 106 tok/s (66 sin drafter). La primera imagen tras el arranque tarda aproximadamente un minuto.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy4.1-flash-Strata (este) | ~218,9 B / 12 B | hasta 1M (131 072 por defecto en Strata) | Tencent Hy License 1.0 | Hugging Face (Xylolabs) |
| Hy4.1-flash (base, BF16) | 220 B / 12 B | hasta 1M | Tencent Hy License 1.0 | Hugging Face, ModelScope, AtomGit |
| AngelSlim Hy4.1-flash (misma nomenclatura de cuantizacion) | 220 B / 12 B | hasta 1M | Tencent Hy License 1.0 | Hugging Face (AngelSlim) |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento cualitativo frente a los formatos de AngelSlim; la model card solo afirma que los ficheros de Xylolabs son mas pequenos que los de AngelSlim con la misma nomenclatura y mas cercanos al original.

## Limitaciones y advertencias

- Licencia propietaria Tencent Hy License 1.0: no es una licencia open source estandar; es necesario revisar el fichero LICENSE y NOTICE antes de uso comercial.
- Solo ingles y chino: no hay soporte declarado de castellano; el rendimiento en otros idiomas no esta documentado.
- Fidelidad de cuantizacion: IQ2_AH e IQ2_CH pierden ~8-9 puntos de Top-1 respecto al BF16 original (91,16 % y 90,52 %), lo que puede degradar tareas sensibles.
- Tabla Engram sin cuantizar: 63,4 GB del fichero no se comprimen, lo que fija un suelo de memoria y de descarga elevado (~118 GB minimo).
- Requisitos de ejecucion no verificados: Xylolabs indica que no ha probado IQ2_CH en GPUs de 12-24 GB ni IQ2_AH en GPUs de 24-32 GB; el uso en hardware consumer es por tanto no confirmado.
- Dependencia de todo el stack Xylolabs (Strata v0.2.44, script `serve.sh`, drafter DFly2.1) y de CUDA 13 en Linux x86-64: no se documenta soporte para Mac, Windows ni AMD.
- Riesgo de alucinacion: no se documentan evaluaciones de hallucination; en tareashistorico de conocimiento general y computer use la fiabilidad depende del motor de ejecucion.
- Capacidades de agente y tool calling no confirmadas: la tag `endpoints_compatible` sugiere compatibilidad de API, pero no hay documentacion de function calling.
- Tiempo de primer arranque: la primera imagen tarda aproximadamente un minuto tras el inicio segun la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy4.1-flash-Strata
- Modelo base (Tencent): https://huggingface.co/tencent/Hy4.1-flash
- Modelo base en revision concreta: https://huggingface.co/tencent/Hy4.1-flash/tree/0db369642c550cab91645d0c4a6bc1739da2ac0c
- Modelo base en ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash
- Modelo base en AtomGit: https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash
- Web oficial de Tencent Hy4 flash: https://hy.tencent.ai/research/hy4-flash
- Repositorio GitHub de Tencent: https://github.com/Tencent-Hunyuan/Hy4.1-flash
- Guia de ejecucion en Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/hy4.1-flash-strata/
- Strata v0.2.44 (releases): https://github.com/Niko1221/Strata/releases/tag/v0.2.44
- Guia de Strata para Hy4 flash: https://github.com/Niko1221/Strata/blob/v0.2.44/docs/hy4-flash/README.md
- Listado de otros formatos de Xylolabs para Hy4.1-flash: https://huggingface.co/Xylolabs/models?search=Hy4.1-flash
- Fichero BENCHMARKS.md (repo del modelo): https://huggingface.co/Xylolabs/Hy4.1-flash-Strata/blob/main/BENCHMARKS.md
- Fichero LICENSE: https://huggingface.co/Xylolabs/Hy4.1-flash-Strata/blob/main/LICENSE
- Fichero NOTICE: https://huggingface.co/Xylolabs/Hy4.1-flash-Strata/blob/main/NOTICE
- Grafico de divergencia KL: https://huggingface.co/Xylolabs/Hy4.1-flash-Strata/resolve/main/accuracy-mean-kl-dark.png
- README chino del modelo base: https://huggingface.co/tencent/Hy4.1-flash/blob/main/README_CN.md
