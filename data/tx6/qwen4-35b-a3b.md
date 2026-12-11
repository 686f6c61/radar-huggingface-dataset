# tx6/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de vision publicado por el equipo Qwen (Alibaba) bajo licencia Apache 2.0. Se trata de un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales con solo 3.000 millones activos por token, al que se suman 20.000 millones de parametros en embeddings n-gram y 2.000 millones en un modulo de prediccion multi-token (MTP). El repositorio de Hugging Face, alojado por el usuario tx6, contiene los pesos en formato Transformers y suma 56.823.261.843 parametros reales segun safetensors, con un tamano de repo de 113,7 GB.

La propuesta central del modelo es la eficiencia en secuencias largas: combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention) para ofrecer una ventana de contexto nativa de 1.048.576 tokens con una huella de cache muy reducida. Esta orientado a cargas de trabajo agenticas de largo horizonte, generacion de codigo para entregables visuales (frontend, modelado 3D, desarrollo de videojuegos) y tareas profesionales que requieren multiples rondas de interaccion.

Es relevante ahora porque representa la apertura de la arquitectura Qwen4, previamente disponible solo en modelos propietarios como Qwen4-Max, y porque su naturaleza multimodal (image-text-to-text) y su contexto de un millon de tokens lo colocan en la categoria de modelos abiertos de proposito general con capacidades de agente sostenido. La model card indica compatibilidad con Transformers, vLLM, SGLang y TokenSpeed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention + MoE, con codificador de vision |
| Parametros totales | 35B en el LM + 20B en embeddings n-gram + 2B en MTP (56,82B reales en safetensors) |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

Otros datos de configuracion: dimension oculta 2048, 40 capas, embedding de tokens 248320 (con padding), embedding n-gram de 10.000.000 (bigramas/trigramas en la capa 2), layout 10 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Qwen Sparse Attention -> MoE)). Gated DeltaNet: 32 cabezas lineales para V y 16 para QK, dimension de cabeza 128. Qwen Sparse Attention: 16 cabezas para Q y 2 para KV, dimension de cabeza 256, RoPE de 64 dimensiones, indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida, presupuesto de 512 bloques o 2048 tokens. MoE: 256 expertos, 8 enrutados + 1 compartido, dimension intermedia de experto 512. Gated Residual: 4 ramas, rango de cuello de botella 256. MTP: 1 capa entrenada con multiples pasos.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida que alterna bloques de atencion lineal Gated DeltaNet con bloques de atencion dispersa Qwen Sparse Attention, cada uno seguido de una capa MoE. Este diseno busca reducir el coste computacional y la memoria de cache KV en secuencias muy largas, lo que permite sostener el contexto nativo de 1.048.576 tokens sin el crecimiento cuadratico tipico de la atencion completa. La incorporacion de embeddings n-gram (bigramas y trigramas en la capa 2) anade capacidad de modelado sin incrementar el coste de computo ni la memoria del acelerador, segun la model card.

El entrenamiento consta de fases de preentrenamiento y postentrenamiento. La model card no detalla el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modulo MTP de una capa, entrenado con multiples pasos, actualizado el 2026/12/07 para mejorar la velocidad de generacion sin alterar los pesos principales, actua como mecanismo de decodificacion especulativa interna. El modelo incluye un codificador de vision, lo que lo habilita para tareas image-text-to-text.

## Capacidades

- Generacion de texto y razonamiento de proposito general con modo de pensamiento (thinking) configurable en distintos niveles de esfuerzo, segun la model card.
- Generacion de codigo, con enfasis declarado en entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas de largo horizonte: ejecucion sostenida de tareas multipaso y uso de herramientas a lo largo de sesiones prolongadas.
- Procesamiento de imagen y texto (pipeline image-text-to-text): el modelo acepta entradas visuales junto con texto.
- Eficiencia de tokens mejorada: la model card afirma que las tareas requieren menos rondas de interaccion y un razonamiento mas conciso en cada nivel de esfuerzo.
- Compatibilidad con motores de servicio de produccion: Transformers, vLLM, SGLang y TokenSpeed.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible, aunque la orientacion agentica y la mencion de herramientas integradas en la API oficial lo sugieren.
- Capacidades multilingues: no disponible.

## Casos de uso

- Desarrollo frontend asistido: el modelo puede generar y refactorizar componentes de interfaz a partir de descripciones y capturas de pantalla, aprovechando su codificador de vision y su contexto de un millon de tokens para mantener coherente todo el arbol de componentes de una aplicacion.
- Agentes de automatizacion de flujos de trabajo profesionales: con 1.048.576 tokens de contexto y capacidad de razonamiento multipaso, puede sostener tareas largas de gestion documental, analisis de repositorios o coordinacion de subtareas sin perder el hilo.
- Analisis de documentos extensos y multimodal: procesamiento de informes, contratos o manuales tecnicos de cientos de paginas junto con sus figuras y tablas, gracias a la ventana de contexto nativa y al codificador de vision.
- Asistencia en modelado 3D y desarrollo de videojuegos: generacion de scripts, configuraciones y codigo de herramientas profesionales, un nicho que la model card destaca explicitamente como objetivo de entrenamiento.
- Despliegue self-hosted de bajo coste: al activar solo 3B parametros por token, es adecuado para servir en infraestructura propia con vLLM o SGLang, reduciendo el coste por token frente a modelos densos de tamano comparable.
- Copiloto de codigo en pipelines de CI/CD: integrable mediante API compatible con OpenAI (tag endpoints_compatible) para revision de cambios, generacion de tests y explicacion de fallos en entornos de integracion continua.
- Investigacion sobre atencion hibrida y contextos largos: su combinacion de Gated DeltaNet, atencion dispersa y embeddings n-gram lo convierte en una plataforma de estudio para tecnicas de eficiencia en secuencias de un millon de tokens.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numericos no estan disponibles en formato textual en la informacion proporcionada. No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 113,7 GB de pesos, mas cache KV; requiere al menos 2 GPU de 80 GB (A100/H100) para comodidad, o 4 x RTX 4090/5090 de 24-32 GB con tensor parallelism.
- Cuantizacion a 8 bits: en torno a 57-60 GB, viable en 1 x H100 80 GB o 2 x RTX 4090.
- Cuantizacion a 4 bits: en torno a 30-35 GB, viable en 1 x RTX 5090 de 32 GB o 2 x RTX 4090, dependiendo del soporte del motor.
- GPU recomendadas: H100 80 GB, A100 80 GB, H200 para produccion; RTX 4090/5090 para experimentacion con cuantizacion.
- Opciones de despliegue: vLLM, SGLang, TokenSpeed (recomendados para produccion por la model card), Transformers para integracion y prototipado. Soporte de llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput estimados: no disponible. La model card afirma mejoras de velocidad de generacion gracias al modulo MTP actualizado y a la reduccion de la huella de cache, pero no publica cifras.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables en la informacion proporcionada. A continuacion se comparan caracteristicas estructurales con alternativas de la misma categoria (MoE abiertos de tamano medio con contexto largo):

| Modelo | Parametros totales / activos | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B / 3B (+20B n-gram, +2B MTP) | 1.048.576 | Apache 2.0 | Si (vision) | Hugging Face, API Qwen Cloud |
| Alternativas MoE abiertas de ~30-50B | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos densos de ~30B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks comparativos en la informacion disponible que permitan establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. La model card no documenta evaluaciones de sesgo ni de seguridad.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, puede producir contenido factualmente incorrecto, especialmente en tareas de codigo y datos numericos.
- Idiomas soportados: no disponible, lo que impide garantizar calidad fuera de los idiomas principales del entrenamiento.
- Contexto: aunque la ventana nativa es de 1.048.576 tokens, el rendimiento efectivo en el extremo superior de la ventana no esta documentado con benchmarks publicos en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar los terminos de los componentes de terceros y del codificador de vision.
- El repositorio de Hugging Face pertenece al usuario tx6, no a una organizacion oficial de Qwen; conviene verificar la procedencia e integridad de los pesos antes de usarlos en produccion.
- El modelo se publico el 2026-12-11 y registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente.
- La cuantizacion no esta documentada oficialmente; el soporte en motores como llama.cpp u Ollama no esta confirmado.
- El tag endpoints_compatible sugiere compatibilidad con API estilo OpenAI, pero los detalles de implementacion no estan disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/tx6/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (API oficial): https://www.qwencloud.com
- Pagina del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb (enlace truncado en la model card)
- Artificial Analysis (fuente de benchmarks citados): https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de resultados de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
