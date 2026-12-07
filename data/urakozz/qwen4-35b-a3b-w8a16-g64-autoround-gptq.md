# urakozz/Qwen4-35B-A3B-W8A16-g64-AutoRound-GPTQ

## Resumen

Qwen4-35B-A3B-W8A16-g64-AutoRound-GPTQ es una cuantizacion de 8 bits del modelo Qwen4-35B-A3B, publicada por el usuario urakozz en Hugging Face. El modelo base es un transformer causal multimodal (lenguaje y vision) desarrollado por el equipo Qwen (Alibaba), con arquitectura MoE dispersa y un diseno hibrido de atencion lineal y atencion dispersa que le permite operar con una ventana de contexto nativa de 1.048.576 tokens. La variante cuantizada emplea la tecnica AutoRound con formato GPTQ, pesos W8A16 y tamano de grupo 64, reduciendo el peso del repositorio a 61,7 GB.

El modelo base declara 35.000 millones de parametros totales con 3.000 millones activados por token, mas 20.000 millones de parametros de embeddings n-gram y 2.000 millones de parametros de MTP (multi-token prediction). El checkpoint safetensors de esta cuantizacion registra 11.198.130.835 parametros reales, un dato que no coincide con la cifra nominal de 35B del modelo original y que conviene verificar antes de usarlo en produccion.

La relevancia de esta ficha radica en que ofrece una via de despliegue de un modelo de la familia Qwen4 en hardware mas modesto que el checkpoint en precision completa, manteniendo el pipeline image-text-to-text y la licencia Apache 2.0. Ahora bien, el repositorio no incluye informacion sobre el proceso de cuantizacion, la perdida de calidad asociada ni resultados de evaluacion de la variante cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con encoder de vision; híbrido de atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention); MoE con 256 expertos |
| Parametros totales | 35B nominales en el modelo base (3B activados); 11.198.130.835 en el checkpoint safetensors de esta cuantizacion |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | W8A16 GPTQ con AutoRound, grupo de 64 (solo esta variante) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base combina 40 capas organizadas en un patron de 10 bloques, cada uno con tres subcapas de Gated DeltaNet seguidas de una de Qwen Sparse Attention, todas intercaladas con capas MoE. La Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128; la atencion dispersa emplea 16 cabezas para Q y 2 para KV con dimension 256, un indexador MQA de 4 cabezas de consulta y 1 cabeza de clave compartida, y un presupuesto de 512 bloques o 2048 tokens. El MoE cuenta con 256 expertos de dimension intermedia 512, de los que se activan 8 enrutados mas 1 compartido. La dimension oculta es 2048 y el vocabulario esta rellenado a 248.320 tokens. Incorpora un bloque de residual con compuerta de 4 ramas y rango de cuello de botella 256, ademas de una capa MTP entrenada con multiples pasos.

El modelo base se entrena en dos fases, preentrenamiento y postentrenamiento, e incorpora embeddings n-gram de 10 millones de entradas (bigramas y trigramas en la capa 2) que mejoran la calidad sin coste adicional de computo ni memoria de acelerador. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO. La variante aqui descrita anade una cuantizacion AutoRound GPTQ W8A16 con grupo 64, pero el autor no documenta el calibrado, el error de reconstruccion ni las metricas de degradacion.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 1.048.576 tokens.
- Comprension de imagenes y texto (pipeline image-text-to-text) mediante encoder de vision.
- Razonamiento de multiples pasos y modos de pensamiento con niveles de esfuerzo separados, segun la model card del modelo base.
- Capacidades agenticas de largo horizonte, orientadas a flujos de trabajo profesionales sostenidos.
- Generacion de codigo, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales, segun el autor del modelo base.
- Soporte de tool calling y function calling, implícito en el uso con frameworks de servicio como vLLM y SGLang.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Prediccion multi-token (MTP) para decodificacion especulativa.

## Casos de uso

- Analisis de repositorios completos: con 1.048.576 tokens de contexto, el modelo puede ingerir un monorepositorio o una base de codigo extensa y responder preguntas de arquitectura sin trocear el contenido.
- Agentes de automatizacion de oficina: el modo agentico de largo horizonte permite encadenar tareas de varias horas con herramientas externas, reduciendo el numero de rondas de interaccion gracias a la eficiencia de tokens declarada.
- Atencion al cliente con historial largo: la ventana de contexto permite mantener conversaciones multi-turno con todo el historial de tickets y documentacion adjunta en una sola llamada.
- Procesamiento de documentos escaneados: al aceptar entrada de imagen y texto, puede extraer informacion de facturas, formularios e informes combinando OCR implicito con razonamiento sobre el contenido.
- Generacion de codigo en pipelines de CI/CD: el soporte de tool calling y su integracion con vLLM y SGLang permiten desplegarlo como servicio de revision de parches y generacion de pruebas.
- Desarrollo frontend y prototipado visual: a partir de capturas o maquetas, el modelo puede generar componentes de interfaz, segun las capacidades declaradas para entregables visuales.
- Asistencia en investigacion documental: resumen y extraccion de conclusiones sobre corpus de articulos cientificos que superan el millon de tokens.

## Benchmarks y rendimiento

La model card del modelo base referencia una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numericos no estan disponibles en el texto proporcionado. No se han publicado resultados de benchmarks de la variante cuantizada W8A16-g64-AutoRound-GPTQ en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 61,7 GB, por lo que la inferencia en W8A16 requiere al menos unos 62-70 GB de VRAM contando cache KV y overhead; el modelo base en BF16 requeriria aproximadamente el doble.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para despliegue en una sola GPU; configuraciones multi-GPU para GPUs de 40-48 GB.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) en esta cuantizacion; seria necesario recurrir a cuantizaciones de 4 bits no incluidas en este repositorio.
- Opciones de despliegue: transformers, vLLM, SGLang y TokenSpeed, segun la model card del modelo base; llama.cpp y Ollama no estan confirmados para este formato GPTQ.
- Latencia y throughput: no disponibles; la model card solo indica que varian significativamente entre frameworks y recomienda usar las versiones mas recientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales, 3B activos | 1.048.576 | Apache 2.0 | safetensors BF16 | Hugging Face |
| Qwen4-35B-A3B-W8A16-g64-AutoRound-GPTQ | 35B nominales, 3B activos; 11,2B en checkpoint | 1.048.576 | Apache 2.0 | safetensors GPTQ W8A16 | Hugging Face (0 descargas) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de la familia Qwen4 ni de competidores directos con arquitectura MoE dispersa y contexto de un millon de tokens en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion W8A16 con AutoRound y grupo 64 puede introducir degradacion de calidad respecto al modelo base; el autor no publica metricas de evaluacion de la variante cuantizada.
- Discrepancia entre los 35B nominales del modelo base y los 11.198.130.835 parametros del checkpoint safetensors: conviene validar la integridad del checkpoint antes de usarlo en produccion.
- El repositorio no documenta el proceso de calibrado de AutoRound ni el dataset empleado, lo que dificulta reproducir o auditar la cuantizacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en esta variante.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento en castellano.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no anade garantias ni soporte.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en comunidad.
- El despliegue en GPU de consumo no es viable en esta cuantizacion por el tamano del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/urakozz/Qwen4-35B-A3B-W8A16-g64-AutoRound-GPTQ
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud: https://www.qwencloud.com
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- Recipe de vLLM para Qwen4-35B-A3B: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- SGLang: https://www.sglang.io/
- vLLM: https://vllm.ai/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
