# rbourgeat/Xing4.1-Flash-oQ4e

## Resumen

Xing4.1-Flash es un modelo de lenguaje de tipo Mixture of Experts (MoE) disperso desarrollado por China Telecom Artificial Intelligence Technology Co., Ltd. (TeleAI). Es la iteracion mas reciente de la serie Xing 4, disenada especificamente para tareas agenticas, generacion de codigo y ejecucion de tareas complejas de largo horizonte, con una longitud de contexto nativa de 1 millon de tokens. Cuenta con 285.000 millones de parametros totales y 17.000 millones activados por token.

La ficha corresponde a la variante cuantizada publicada por el usuario rbourgeat (rbourgeat/Xing4.1-Flash-oQ4e), derivada del checkpoint BF16 original y cuantizada localmente con oMLX 0.8.10.dev1 a 4 bits (formato oQ4e, cuantizacion afin con matriz de importancia, group size 64). El repositorio ocupa 150,6 GB repartidos en 27 shards de safetensors, frente a los 572,3 GB del modelo en BF16; la capa draft MTP fue eliminada (`num_nextn_predict_layers` = 0).

Su relevancia radica en dos factores: la arquitectura eficiente de atencion (MLA + DSA + IndexShare) que reduce el coste de atencion y KV en contextos muy largos, y el entrenamiento integro sobre hardware domestico chino (8.192 chips Ascend 910C con el framework MindSpore), lo que lo convierte en un caso de estudio de co-diseno hardware-software para chips no occidentales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) disperso con Multi-head Latent Attention (MLA), DeepSeek Sparse Attention (DSA) e IndexShare; 45 capas, hidden size 4096, FFN denso intermedio 18432 |
| Parametros totales | 285B |
| Parametros activos | 17B por token |
| Longitud de contexto | 1M (nativa, configurada) |
| Tipos de cuantizacion | oQ4e: 4-bit imatrix-enhanced affine (group size 64); tensores no cuantizados en bfloat16 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (27 shards, 150,6 GB en oQ4e); el formato nativo del original es MindSpore, convertido a PyTorch/Hugging Face |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de tipo MoE disperso con atencion optimizada para secuencias largas. La combinacion MLA + DSA + IndexShare funciona asi: MLA comprime la cache KV mediante proyecciones de bajo rango; DSA aplica atencion dispersa dinamica seleccionando los Top-K tokens mas relevantes; e IndexShare comparte un mismo conjunto de indices Top-K cada 4 capas, reduciendo en un 75% las ejecuciones del Indexer dentro de cada grupo y manteniendo el calculo de atencion independiente en cada capa. El diseno "ancho y poco profundo" (45 capas, hidden size 4096) busca maximizar la intensidad aritmetica y la utilizacion de las unidades matriciales (Cube) del Ascend 910C, cuyo cuello de botella relativo esta en las unidades vectoriales.

El entrenamiento se realizo con 8.192 chips Ascend 910C sobre el framework MindSpore, con estrategia de paralelismo hibrido (sharding dentro de super-pods, replicacion entre super-pods) que sustituye el paralelismo de pipeline para eliminar burbujas. No se dispone de informacion en la documentacion proporcionada sobre el numero total de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La variante cuantizada oQ4e empleo calibracion transmitida (streamed calibration) desde el checkpoint BF16 original con matriz de importancia por tensor (detalles en `oq_imatrix_report.json`).

## Capacidades

- Generacion de texto conversacional y razonamiento de largo horizonte con hasta 1M tokens de contexto.
- Generacion de codigo y tareas agenticas de programacion; compatible con arneses agente como Codex, OpenCode, Pi, Claude Code y WorkBuddy.
- Capacidades especializadas en generacion de contenido 3D y Blender, y en ciberseguridad.
- Analisis de datos y generacion de frontend web.
- Comprension de documentos largos (hasta 1M tokens de contexto nativo).
- Capacidad multilingue en ingles y chino; no se documentan otros idiomas.
- Soporte de tool calling / function calling y despliegue en pipelines agenticos multietapa (segun la orientacion agentica declarada por el autor del modelo original).
- Carga directa en Transformers, SGLang y vLLM mediante los pesos safetensors convertidos.

## Casos de uso

- Tareas agenticas de programacion de largo horizonte: el modelo puede encadenar multiples pasos de edicion, ejecucion y depuracion dentro de arneses como Codex o Claude Code, aprovechando su orientacion especifica a ejecucion de agentes.
- Analisis de documentos extensos: con 1M tokens de contexto, permite procesar informes, libros tecnicos o repositorios completos sin fragmentacion, gracias a la atencion dispersa DSA/IndexShare que mantiene el coste controlado.
- Generacion de frontend web: generacion de interfaces y componentes desde especificaciones textuales, integrable en flujos de desarrollo asistido.
- Generacion de contenido 3D y Blender: creacion de escenas y scriptable contenido 3D, una capacidad destacada por el autor y poco comun en modelos de proposito general.
- Ciberseguridad asistida: analisis de codigo y configuraciones orientado a deteccion de vulnerabilidades y tareas de seguridad, segun la especializacion declarada.
- Asistencia en analisis de datos: procesamiento de tablas y generacion de conclusiones sobre conjuntos de datos de gran tamano en entornos de investigacion.
- Despliegue en servicio de chat multi-turno: modelo con plantilla de chat y tokenizador incluidos, adecuado para atencion conversacional en ingles y chino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en oQ4e: el repositorio pesa 150,6 GB en 27 shards de safetensors, por lo que la carga completa en GPU requiere al menos ~151 GB de VRAM, mas el overhead de activaciones y cache KV (que depende de la longitud de contexto).
- GPU recomendadas: no disponible en la informacion proporcionada. El modelo original fue entrenado sobre Ascend 910C; los pesos convertidos se cargan con Transformers, SGLang y vLLM, con soporte de GPU habitual en esos frameworks.
- GPU de consumo: no cabe en GPUs de consumo individuales (RTX 4090 con 24 GB y similares) por el tamano del checkpoint cuantizado.
- Opciones de despliegue: Transformers, SGLang y vLLM segun la model card del original; se requieren frameworks que soporten custom_code (`xing4_1_flash`). No se documenta soporte de llama.cpp ni Ollama.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No disponible: no se han proporcionado datos de benchmarks ni de modelos comparables de la misma categoria (MoE de ~285B con contexto de 1M) en la informacion disponible.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos; al entrenarse con datos en ingles y chino, el sesgo linguistico y cultural estara dominado por esos idiomas.
- Riesgo de alucinacion: inherente a modelos de lenguaje; no se han publicado evaluaciones de veracidad en la informacion disponible.
- Limitaciones de idioma: solo se declaran ingles y chino; el rendimiento en castellano u otros idiomas no esta evaluado.
- Licencia Apache-2.0: permite uso comercial con atribucion y conservacion de avisos; el original es apache-2.0 y la variante cuantizada mantiene la misma.
- Variante cuantizada: la calidad puede diferir del BF16 original al ser 4-bit; ademas, la capa draft MTP fue eliminada, por lo que no se dispone de decodificacion especulativa MTP en esta variante.
- Tamano de despliegue: con 150,6 GB de pesos es inviable en GPUs de consumo; requiere infraestructura multi-GPU o de centro de datos.
- Recuento de parametros sin verificar por la plataforma; no se deben inferir tamanos de pesos ni VRAM a partir de ese dato.
- Requiere código personalizado (`custom_code`, `xing4_1_flash` en Transformers); conviene verificar compatibilidad de la version de Transformers y de SGLang/vLLM en produccion.

## Enlaces

- Repositorio Hugging Face de la variante cuantizada: https://huggingface.co/rbourgeat/Xing4.1-Flash-oQ4e
- Modelo original: https://huggingface.co/XingChen-AGI/Xing4.1-Flash
- Technical Report: https://huggingface.co/papers/2611.22115
- Articulo IndexShare: https://arxiv.org/abs/2603.12201
- TeleAI Open Platform: https://www.teleai.com.cn/
- Herramienta de cuantizacion oMLX: https://github.com/jundot/omlx
