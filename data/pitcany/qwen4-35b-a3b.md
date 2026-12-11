# pitcany/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado por el usuario pitcany en Hugging Face bajo licencia Apache 2.0, basado en la arquitectura Qwen4 de Alibaba. Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos, al que se suman 20.000 millones de parametros en embeddings n-gram y 2.000 millones en un modulo de prediccion multi-token (MTP). El repositorio, de 113,7 GB en safetensors, declara 56.823.261.843 parametros reales en sus pesos.

La propuesta central del modelo es la eficiencia en secuencias largas: combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention) para ofrecer una ventana de contexto nativa de 1.048.576 tokens con una huella de cache reducida. Incorpora ademas un encoder de vision, lo que lo situa en la categoria image-text-to-text, y esta orientado a cargas de trabajo agenticas de largo horizonte, generacion de codigo y entregables visuales.

Es relevante ahora porque representa la apertura de la serie Qwen4 tras el lanzamiento de Qwen4-Max, y porque su diseno MoE de activacion muy dispersa (8 expertos enrutados de 256 mas uno compartido) permite inferencia a coste reducido en entornos autoalojados. La model card indica compatibilidad con Transformers, vLLM, SGLang y TokenSpeed, y ofrece una API gestionada a traves de Qwen Cloud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con encoder de vision; hibrido de atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention); MoE con 256 expertos |
| Parametros totales | 35B en el LM (3B activos) + 20B de embeddings n-gram + 2B de MTP; 56.823.261.843 parametros reales en safetensors |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

Otros datos tecnicos declarados: dimension oculta de 2048, embedding de tokens de 248.320 (con padding), embedding n-gram de 10.000.000 (bigramas/trigramas en la capa 2), 40 capas con layout 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)), 32 cabezas de atencion lineal para V y 16 para QK con dimension 128, atencion dispersa con 16 cabezas Q y 2 KV de dimension 256, presupuesto de indexer de 512 bloques o 2048 tokens, 8 expertos enrutados mas 1 compartido con dimension intermedia 512, residual con compuerta de 4 ramas y rango de cuello de botella 256, y MTP de 1 capa entrenada con multiples pasos.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4, que sustituye la atencion completa clasica por un esquema hibrido: bloques de Gated DeltaNet (atencion lineal con estado recurrente) intercalados con bloques de Qwen Sparse Attention, que aplica un indexer MQA (4 cabezas de consulta y 1 cabeza de clave compartida, dimension 128) para seleccionar un presupuesto de 512 bloques o 2048 tokens por consulta. Este diseno reduce drasticamente la huella de cache KV en contextos largos y habilita la ventana nativa de 1.048.576 tokens. La capa MoE cuenta con 256 expertos de dimension intermedia 512, de los que se activan 8 enrutados mas 1 compartido, lo que da los 3B de parametros activos sobre 35B totales.

El entrenamiento consta de pre-entrenamiento y post-entrenamiento, e incluye un modulo MTP de una capa entrenado con multiples pasos, actualizado en diciembre de 2026 para mejorar la velocidad de generacion sin alterar los pesos principales. La model card menciona tambien el uso de embeddings n-gram (bigramas y trigramas en la capa 2) para mejorar la calidad sin coste adicional de computo o memoria de acelerador, y hace referencia a niveles de esfuerzo de razonamiento mejor separados, lo que sugiere un post-entrenamiento orientado a eficiencia de tokens. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables, con un modo de pensamiento mas conciso segun la model card (etiquetas think).
- Comprension de imagenes y generacion de texto a partir de imagen y texto (pipeline image-text-to-text con encoder de vision).
- Generacion de codigo, incluido codigo para entregables visuales: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas de largo horizonte: ejecucion sostenida de tareas multi-paso y uso de herramientas en flujos de trabajo prolongados.
- Soporte de tool calling y function calling, con herramientas integradas en la API oficial de Qwen Cloud.
- Ventana de contexto de 1.048.576 tokens, adecuada para documentos extensos, repositorios completos o historiales de agente largos.
- Prediccion multi-token (MTP) para acelerar la decodificacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de larga duracion: el modelo puede mantener un estado de tarea durante cientos de turnos gracias a su contexto nativo de 1.048.576 tokens y a la cache KV reducida de la atencion hibrida, lo que abarata el coste por tarea en flujos agenticos.
- Desarrollo frontend asistido: con soporte de vision y generacion de codigo, puede recibir una captura de diseno y producir componentes HTML/CSS/JS, e iterar sobre el resultado visual en el mismo hilo de conversacion.
- Analisis de repositorios completos: la ventana de contexto permite cargar un repositorio de tamano medio y realizar tareas de revision, refactorizacion o explicacion sin trocear el codigo.
- Automatizacion de flujos de trabajo profesionales: la model card menciona benchmarks de automatizacion y flujos industriales (Work360, AutomationBench), lo que lo hace adecuado para orquestar herramientas y software de oficina en procesos de knowledge work.
- Modelado 3D y desarrollo de juegos: la model card destaca su rendimiento en entregables creativos con software profesional, por lo que encaja en pipelines que generan scripts de escenas, shaders o assets procedurales.
- Atencion al cliente con contexto largo: puede gestionar conversaciones multi-turno con historial extenso y documentacion de producto adjunta, manteniendo coherencia gracias al contexto de un millon de tokens.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer y razonar sobre informacion de capturas, diagramas o documentos escaneados en el mismo flujo que el texto.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy) citando como fuentes Artificial Analysis y el leaderboard de Mercor, pero no proporciona los valores numericos en texto. No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia de orden de magnitud, los pesos en safetensors ocupan 113,7 GB, por lo que en BF16 se necesita un nodo multi-GPU; con cuantizacion a 8 bits o 4 bits el requisito baja aproximadamente a 57 GB o 28-30 GB respectivamente, aunque estos calculos no estan confirmados por el autor.
- GPU recomendadas: para servicio en produccion, nodos con multiples A100/H100 o GPUs de 80 GB; la model card recomienda SGLang, vLLM y TokenSpeed para alto rendimiento.
- GPU de consumo: no disponible de forma confirmada. Por el tamano de pesos, no cabe en una RTX 4090 de 24 GB sin cuantizacion agresiva y offloading; con cuantizacion de 4 bits podria ser viable en GPUs de 32 GB o superiores.
- Opciones de despliegue: Transformers, vLLM, SGLang, TokenSpeed; la model card no menciona llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles. La model card afirma mejoras de velocidad por el modulo MTP actualizado y por la reduccion de cache, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B / 3B (+20B n-gram, +2B MTP) | 1.048.576 | Apache 2.0 | Hugging Face y Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | Blog de Qwen |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos numericos de rendimiento ni de especificaciones completas de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; como modelo generativo de gran escala, es esperable, pero no hay evaluacion publicada en la informacion disponible.
- Idiomas soportados: no declarados; la ficha no confirma cobertura multilingue.
- La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset, lo que dificulta evaluar sesgos y cobertura.
- El repositorio pertenece al usuario pitcany, no a la organizacion oficial de Qwen; conviene verificar la procedencia de los pesos antes de usarlos en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card no incluye terminos adicionales ni clausulas de uso aceptable.
- El pipeline image-text-to-text requiere gestionar el encoder de vision y el preprocesado de imagenes, lo que anade complejidad frente a un modelo solo de texto.
- El contexto de un millon de tokens no implica que el modelo atienda igual de bien en todo el rango; no hay evaluaciones publicadas de recuperacion en el extremo de la ventana.

## Enlaces

- Hugging Face: https://huggingface.co/pitcany/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud, modelo qwen4-35b-a3b: https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
