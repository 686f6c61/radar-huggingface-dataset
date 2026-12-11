# oscar58785548/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) desarrollado por Alibaba Qwen, perteneciente a la serie abierta Qwen4. Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, al que se suman 20.000 millones de parametros en embeddings n-gram y 2.000 millones en un modulo MTP (multi-token prediction) para decodificacion especulativa. El repositorio aqui descrito es una cuantizacion GGUF publicada por el usuario oscar58785548, derivada de los GGUFs dinamicos de Unsloth.

El modelo resuelve dos problemas principales: la eficiencia en inferencia local y el trabajo agentico de largo horizonte. Su arquitectura hibrida combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention), lo que reduce drasticamente la huella de cache KV y permite una ventana de contexto nativa de 1.000.000 de tokens. Ademas, incorpora embeddings n-gram que mejoran la calidad sin coste adicional de computo ni memoria de acelerador.

Es relevante ahora porque representa el primer lanzamiento abierto de la serie Qwen4, tras Qwen4-Max, y porque su diseno esta optimizado para despliegue autoalojado: los GGUFs dinamicos v3.1 de Unsloth permiten ejecutar una cuantizacion de 3 bits en tan solo 18 GB de RAM mediante offload del Engram a SSD. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention + MoE, con encoder de vision |
| Parametros totales | 35B (3B activos) + 20B embeddings n-gram + 2B MTP; el repo safetensors reporta 56.376.690.560 parametros |
| Parametros activos | 3B (8 de 256 expertos enrutados) |
| Longitud de contexto | 1.000.000 de tokens (nativo) |
| Tipos de cuantizacion | GGUF dinamico v3.1 de Unsloth (incluye variante de 3 bits); resto de niveles no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantizacion); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo emplea un layout de 40 capas organizado en 10 bloques de la forma 3 x (Gated DeltaNet -> MoE) seguido de 1 x (Qwen Sparse Attention -> MoE). Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimension de cabeza 256, RoPE de 64 dimensiones y un indexador con estructura MQA (4 cabezas de query, 1 cabeza de key compartida, dimension 128) con un presupuesto de 512 bloques o 2048 tokens. La dimension oculta es 2048 y el embedding de tokens tiene 248320 entradas (con padding). Los embeddings n-gram (bigramas y trigramas) se aplican en la capa 2 con 10.000.000 de entradas.

La capa MoE cuenta con 256 expertos, de los que se activan 8 enrutados por token. El entrenamiento consta de pre-entrenamiento y post-entrenamiento; la model card no detalla el numero de tokens ni la composicion del dataset, ni si se emplearon RLHF o DPO. Las innovaciones destacables son la ventana de contexto nativa de 1M tokens con cache KV reducida, los embeddings n-gram que mejoran la calidad sin coste extra, el modulo MTP integrado en todas las cuantizaciones para decodificacion especulativa, y el soporte de offload del Engram a SSD para reducir el uso de RAM/VRAM.

## Capacidades

- Generacion de texto y razonamiento con multiples niveles de esfuerzo (effort levels) claramente separados y pensamiento mas conciso.
- Procesamiento de imagen y texto (pipeline image-text-to-text), gracias a su encoder de vision.
- Capacidades de codigo, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas de largo horizonte: ejecucion sostenida de tareas de knowledge work con menos rondas de interaccion.
- Soporte de tool calling y function calling (etiquetas compatibles con endpoints).
- Razonamiento multi-paso y uso de agentes.
- Decodificacion especulativa mediante MTP para acelerar la inferencia.
- Capacidades multilingues: no disponible el detalle de idiomas.

## Casos de uso

- Asistente de knowledge work de largo plazo: el modelo puede mantener tareas sostenidas durante muchas interacciones gracias a su contexto de 1M tokens y a su menor numero de rondas necesarias, lo que encaja en flujos de investigacion, redaccion y analisis documental extenso.
- Desarrollo frontend y creativo: genera interfaces y codigo de UI integrando tool calling con herramientas de build, aprovechando su entrenamiento especifico en entregables visuales y creativos.
- Modelado 3D y desarrollo de videojuegos: puede orquestar herramientas profesionales del sector mediante function calling, con razonamiento multi-paso para tareas de pipeline largas.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno con historiales muy largos sin truncamiento, gracias a la ventana de 1M tokens y a la cache KV reducida que abarata el coste por sesion.
- Agentes autonomos de automatizacion: su capacidad agentica de largo horizonte y su eficiencia de tokens permiten ejecutar bucles de planificacion y ejecucion con menos interacciones y menor coste por tarea.
- Despliegue local en estaciones de trabajo: con los GGUFs dinamicos de Unsloth y el offload del Engram a SSD, una cuantizacion de 3 bits puede correr en 18 GB de RAM, lo que habilita prototipado y uso personal en hardware de consumo.
- Analisis de documentos con imagenes: al ser image-text-to-text, puede procesar capturas, diagramas y documentos escaneados junto con texto en una misma ventana de contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. El autor indica que una cuantizacion de 3 bits puede ejecutarse en 18 GB de RAM con offload del Engram a SSD. El repo completo ocupa 743,7 GB, por lo que conviene descargar solo el archivo GGUF del nivel deseado.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano (35B totales, 3B activos), las cuantizaciones bajas son candidatas a GPU de consumo con suficiente memoria; las altas requieren GPU de datacenter (A100, H100).
- Cabe en GPU de consumo: si, segun el autor, la variante de 3 bits con offload del Engram corre en 18 GB de RAM; el resto de niveles no esta detallado.
- Opciones de despliegue: llama.cpp (indicado en la model card), Unsloth Desktop (automatiza el offload del Engram), y endpoints compatibles. vLLM, Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles. El modulo MTP integrado en todas las cuantizaciones esta pensado para acelerar la inferencia mediante decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este) | 35B + 20B n-gram + 2B MTP | 3B | 1.000.000 | Apache 2.0 | GGUF / safetensors |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | no disponible |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona Qwen4-Max (modelo insignia, ultra-disperso, orientado a agentes de largo horizonte) y Qwen3.8-Flash-Next como predecesor de la arquitectura Qwen4, pero no aporta especificaciones numericas de ninguno de los dos. No se dispone de datos de benchmarks para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la model card no aporta tasas ni evaluaciones especificas.
- Limitaciones de contexto o idioma: el contexto nativo es de 1M tokens, pero no se detalla el rendimiento mas alla de esa longitud ni la lista de idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B y de los GGUFs de Unsloth de los que deriva esta cuantizacion.
- El repositorio es una cuantizacion de terceros (autor oscar58785548, 0 descargas, 0 likes) creada el 2026-12-11; no es un artefacto oficial de Qwen ni de Unsloth, por lo que su calidad e integridad deben validarse antes de usarlo en produccion.
- La model card incluye un banner publicitario de un servicio de terceros (ablitmodels.com) ajeno al modelo; no debe interpretarse como recomendacion tecnica.
- El tamano del repo (743,7 GB) implica descargar unicamente el archivo GGUF necesario; descargar el repo completo no es practico.
- Las capacidades de vision dependen del encoder incluido; no se detalla que resoluciones o tipos de imagen soporta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oscar58785548/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog oficial Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Guia de Unsloth para ejecutar Qwen4: https://unsloth.ai/docs/models/qwen4
- Guia de GGUFs dinamicos v3.1 de Unsloth: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guia del Engram (offload a SSD): https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Guia de MTP (decodificacion especulativa): https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- App Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
- Banner de terceros citado en la model card: https://ablitmodels.com
