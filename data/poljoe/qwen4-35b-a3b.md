# poljoe/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de vision publicado por el equipo Qwen (Alibaba) y distribuido en Hugging Face bajo el identificador `poljoe/Qwen4-35B-A3B`. Pertenece a la serie abierta Qwen4, construida sobre la misma arquitectura y tecnicas de entrenamiento que el modelo insignia Qwen4-Max. Su diseno esta orientado a la inferencia eficiente: combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention) y una capa de mezcla de expertos (MoE) de 256 expertos, de los cuales se activan 8 enrutados mas 1 compartido por token.

El modelo declara 35.000 millones de parametros en el modelo de lenguaje con 3.000 millones activos, a los que se suman 20.000 millones en embeddings n-gram y 2.000 millones en el modulo de prediccion multi-token (MTP). El recuento real de pesos en safetensors asciende a 56.823.261.843 parametros totales, coherente con la suma de esos componentes. Su ventana de contexto nativa es de 1.048.576 tokens, lo que lo situa en la categoria de modelos de contexto ultralargo.

La relevancia actual del modelo radica en dos frentes: por un lado, lleva al terreno abierto las mejoras arquitectonicas de la generacion Qwen4 (atencion hibrida, embeddings n-gram, MTP) con una huella de cache mucho menor en secuencias largas; por otro, esta disenado explicitamente para cargas de trabajo agenticas de horizonte largo, con enfasis en eficiencia de tokens, codificacion para entregables visuales y uso intensivo de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention, con MoE y embeddings n-gram |
| Parametros totales | 56.823.261.843 (pesos en safetensors); 35B en el LM + 20B en embeddings n-gram + 2B en MTP |
| Parametros activos | 3B en el LM (8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Transformers) |

## Arquitectura y entrenamiento

El modelo sigue un layout hibrido de 40 capas organizado en bloques de 10 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Qwen Sparse Attention -> MoE)). La dimension oculta es 2048. Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, con dimension de cabeza 256, RoPE de dimension 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida (dimension 128); el presupuesto de atencion dispersa es de 512 bloques o 2048 tokens. La capa MoE contiene 256 expertos con dimension intermedia 512, activando 8 enrutados mas 1 compartido. Incorpora ademas residual con compuerta de 4 ramas y rango de cuello de botella 256.

Los embeddings n-gram son una innovacion destacable: 10.000.000 de bigramas y trigramas insertados en la capa 2, que mejoran la calidad del modelo sin coste adicional de computo ni memoria de acelerador. El modulo MTP consta de 1 capa entrenada con multiples pasos y fue actualizado el 2026/12/07 para mejorar la velocidad de generacion sin alterar los pesos principales ni la calidad de salida. El vocabulario de entrada y salida es de 248320 tokens (con padding).

El modelo se distribuye tras las fases de preentrenamiento y postentrenamiento. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO; esos datos figuran como no disponibles.

## Capacidades

- Generacion de texto y razonamiento en contexto de hasta 1.048.576 tokens, con cache reducida gracias a la atencion lineal.
- Capacidades de vision: es un modelo image-text-to-text con codificador de vision, orientado a tareas de comprension y generacion sobre imagenes.
- Codigo y entregables visuales y creativos: la model card destaca mejoras en desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas de horizonte largo: disenado para tareas sostenidas de entrega a largo plazo y flujos de trabajo profesionales.
- Eficiencia de tokens: menos rondas de interaccion y razonamiento mas conciso en todos los niveles de esfuerzo, con niveles de esfuerzo claramente separados.
- Modo de razonamiento con etiquetas think implicito en el paradigma Qwen4 (la model card menciona niveles de esfuerzo de pensamiento).
- Prediccion multi-token (MTP) para acelerar la generacion.
- Compatibilidad con tool calling y function calling: la model card menciona herramientas integradas oficiales en el servicio Qwen Cloud y el enfoque agentico del modelo.
- Despliegue compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed.

## Casos de uso

- Analisis de documentos extensos: con 1.048.576 tokens de contexto nativo, el modelo puede procesar corpus completos (informes anuales, expedientes, bases de codigo) en una sola pasada sin fragmentacion ni recuperacion externa.
- Asistentes de desarrollo frontend: la model card subraya mejoras en codificacion para entregables visuales; el modelo puede generar y iterar componentes de interfaz a partir de capturas o especificaciones visuales gracias a su codificador de vision.
- Agentes de automatizacion de flujos de trabajo profesionales: su enfoque en tareas de horizonte largo y su eficiencia de tokens lo hacen adecuado para pipelines multi-paso con llamadas a herramientas, donde el coste por tarea completada es critico.
- Modelado 3D y desarrollo de videojuegos asistido: integracion con software profesional y herramientas para generar scripts, assets descriptivos y logica de juego a partir de referencias visuales.
- Atencion al cliente con contexto largo: conversaciones multi-turno con historial extenso y documentos de producto adjuntos, aprovechando la cache reducida para mantener costes bajos en sesiones largas.
- Procesamiento de imagenes y texto combinados en produccion: pipelines image-text-to-text para extraccion de datos de documentos escaneados, catalogacion visual o generacion de descripciones tecnicas.
- Razonamiento sobre repositorios de codigo: analisis de codebases completas dentro de la ventana de contexto para refactorizaciones, auditorias o generacion de pruebas.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Qwen4-35B-A3B Benchmark Results) y cita fuentes externas: Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA (Artificial Analysis), APEX-Agents v1.1 (leaderboard de Mercor), Work360 (benchmark interno) y ChartoGraphy. Los valores numericos no estan disponibles en formato textual en la informacion proporcionada.

No se han publicado resultados de benchmarks en formato numerico en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 113,7 GB en safetensors, lo que corresponde a los pesos en precision completa (BF16 aproximadamente para 56.800 millones de parametros).
- VRAM estimada para inferencia en BF16: en torno a 114 GB solo para pesos, mas cache KV y activaciones; requiere multiples GPU de clase数据中心 (A100 80 GB, H100 80 GB) o configuraciones multi-GPU.
- Al activar solo 3B parametros del LM por token, el coste computacional por token es bajo en comparacion con un denso de 35B, pero la memoria residente sigue dominada por los 56.800 millones de parametros totales.
- Cuantizacion: la model card no detalla tipos de cuantizacion soportados; no disponible. No se confirma que quepa en GPU de consumo (RTX 4090, 24 GB) sin cuantizacion agresiva no documentada.
- Despliegue recomendado: SGLang, vLLM y TokenSpeed para produccion y alto throughput; compatible tambien con Hugging Face Transformers. Existe un cookbook de SGLang para este modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card afirma mejoras de velocidad gracias al modulo MTP actualizado y a la arquitectura de atencion hibrida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B LM (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Pesos abiertos en Hugging Face |
| Qwen4-Max | no disponible | no disponible | no disponible | Servicio/insignia de la serie Qwen4 |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar con Qwen4-Max, citado como el modelo insignia de la serie con arquitectura y tecnicas de entrenamiento compartidas, pero sin especificaciones numericas publicadas en la model card. No se dispone de datos de otros modelos comparables.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; cabe esperar los sesgos habituales de los corpus web a gran escala, pero no hay evaluacion publicada.
- Riesgo de alucinacion: no cuantificado en la model card; como modelo generativo de gran escala, requiere verificacion en produccion.
- Idiomas soportados: no disponibles; no se confirma cobertura multilingue ni calidad por idioma.
- La ventana de 1.048.576 tokens es nativa, pero el rendimiento efectivo en el extremo de la ventana no esta cuantificado en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del servicio Qwen Cloud si se usa la API oficial.
- El modulo MTP se actualizo el 2026/12/07; versiones antiguas del repositorio pueden tener velocidades de generacion distintas con los mismos pesos principales.
- El modelo se publico el 2026/12/13 con 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente sin validacion comunitaria extensa.
- El identificador de Hugging Face corresponde a `poljoe/Qwen4-35B-A3B`, no a una organizacion oficial; conviene verificar la procedencia de los pesos antes de usarlos en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/poljoe/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio API oficial): https://www.qwencloud.com
- Pagina del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb (enlace truncado en la model card)
- Artificial Analysis (fuente de benchmarks): https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de resultados de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
