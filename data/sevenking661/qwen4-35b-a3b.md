# Sevenking661/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de vision publicado por el equipo Qwen (Alibaba) dentro de la serie abierta Qwen4. Se trata de un modelo de mezcla de expertos (MoE) disperso: declara 35.000 millones de parametros en el modelo de lenguaje con solo 3.000 millones activados por token, a los que se suman 20.000 millones de parametros en embeddings n-gram y 2.000 millones en un modulo de prediccion multi-token (MTP). El repositorio de Hugging Face, alojado por el usuario Sevenking661, contiene 56.823.261.843 parametros reales en safetensors y ocupa 113,7 GB.

El modelo resuelve el problema del coste de inferencia en contextos largos y flujos agenticos sostenidos. Para ello combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention) en un layout hibrido de 40 capas, lo que reduce drasticamente la huella de cache KV y permite una ventana de contexto nativa de 1.048.576 tokens. La incorporacion de embeddings n-gram (bigramas y trigramas en la capa 2) busca mejorar la calidad sin incrementar el coste computacional ni la memoria del acelerador.

Es relevante ahora porque la serie Qwen4 traslada a pesos abiertos las tecnicas del modelo insignia Qwen4-Max, orientado a aplicaciones agenticas de horizonte largo, y porque el pipeline declarado es image-text-to-text: el modelo acepta imagen y texto como entrada. La licencia es Apache 2.0 y los pesos son compatibles con Transformers, vLLM, SGLang y TokenSpeed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention, con MoE, embeddings n-gram y MTP; incluye codificador de vision |
| Parametros totales | 56.823.261.843 en safetensors (35B de LM + 20B de embeddings n-gram + 2B de MTP) |
| Parametros activos | 3B en el LM (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers); compatible con vLLM, SGLang y TokenSpeed |

## Arquitectura y entrenamiento

El modelo es un transformer causal con codificador de vision, entrenado en dos fases (pre-entrenamiento y post-entrenamiento). El layout de 40 capas sigue el patron 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)), es decir, tres bloques de atencion lineal por cada bloque de atencion dispersa. Gated DeltaNet usa 32 cabezas lineales para V y 16 para QK, con dimension de cabeza 128. Qwen Sparse Attention emplea 16 cabezas de consulta y 2 de clave-valor con dimension 256, RoPE de dimension 64 y un indexador MQA (4 cabezas de consulta, 1 cabeza de clave compartida, dimension 128) con un presupuesto de 512 bloques o 2048 tokens.

La capa MoE contiene 256 expertos con dimension intermedia 512, de los que se activan 8 enrutados mas 1 compartido. La dimension oculta es 2048, el embedding de tokens es de 248.320 entradas (con padding) y el embedding n-gram alcanza 10.000.000 de bigramas y trigramas en la capa 2. El bloque de residual con compuerta tiene 4 ramas y rango de cuello de botella 256. El modulo MTP consta de una capa entrenada con multiples pasos; segun la model card, se actualizo el 7 de diciembre de 2026 para mejorar la velocidad de generacion sin cambiar los pesos principales. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo de pensamiento (thinking) claramente separados y mas concisos que en generaciones anteriores.
- Entrada multimodal imagen-texto: el pipeline declarado es image-text-to-text e incluye codificador de vision.
- Codigo, con enfasis declarado en entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas de horizonte largo: entrega sostenida de tareas y reduccion del numero de rondas de interaccion.
- Eficiencia de tokens: menos rondas por tarea y razonamiento mas breve en cada nivel de esfuerzo.
- Contexto ultralargo nativo de 1.048.576 tokens gracias a la atencion lineal y dispersa.
- Compatibilidad con tool calling y function calling a traves de la API oficial de Qwen Cloud, que ofrece herramientas integradas; no se detalla en la informacion disponible el soporte nativo de tool calling en los pesos abiertos.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de codigo de horizonte largo: el modelo puede mantener una tarea de refactorizacion o desarrollo de varias horas con contexto de hasta 1M tokens, reduciendo las rondas de interaccion gracias a su eficiencia de tokens y a su modulo MTP.
- Desarrollo frontend asistido: con entrada de imagen (mockups, capturas) y texto, puede generar y iterar componentes de interfaz; el enfasis declarado en entregables visuales lo hace adecuado para este flujo.
- Analisis de repositorios completos: la ventana nativa de 1.048.576 tokens permite cargar codebases enteras o documentacion extensa sin troceado agresivo, con menor huella de cache KV por la atencion lineal.
- Automatizacion de flujos de trabajo profesionales (Work360): tareas industriales y de conocimiento que requieren entrega sostenida, donde el modelo declara mejoras especificas.
- Procesamiento de documentos largos con imagenes: informes, facturas o manuales con graficos, aprovechando el codificador de vision y el contexto ultralargo en un solo paso.
- Despliegue autoalojado de bajo coste por token: con 3B parametros activos, es viable en infraestructura propia mediante vLLM, SGLang o TokenSpeed, orientado a equipos que quieren evitar costes de API.
- Asistencia en modelado 3D y desarrollo de videojuegos: el modelo declara capacidades para operar con software y herramientas profesionales en estos dominios.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados y cita fuentes (Artificial Analysis, leaderboard de Mercor, benchmark interno Work360 y ChartoGraphy), pero no presenta cifras numericas en texto. No se han publicado resultados de benchmarks en la informacion disponible.

| Benchmark | Resultado | Fuente |
|---|---|---|
| Terminal Bench 4.1 | no disponible (solo referencia grafica) | Artificial Analysis |
| FrontierCode-AA 2.0 | no disponible (solo referencia grafica) | Artificial Analysis |
| AA-Briefcase v1.1 | no disponible (solo referencia grafica) | Artificial Analysis |
| AutomationBench-AA | no disponible (solo referencia grafica) | Artificial Analysis |
| APEX-Agents v1.1 | no disponible (solo referencia grafica) | Mercor |
| Work360 | no disponible (solo referencia grafica) | Benchmark interno Qwen |
| ChartoGraphy | no disponible (solo referencia grafica) | Qwen (min_pixels 4096×32×32) |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 113,7 GB en safetensors; en precision completa requiere del orden de 114 GB o mas, y con cuantizacion de 8 bits o 4 bits se reduce aproximadamente a la mitad o a un cuarto, respectivamente (estimacion, no confirmada en la informacion disponible).
- GPU recomendadas: para pesos completos, multiples A100 80 GB o H100 80 GB; para cuantizaciones agresivas, una sola GPU de 80 GB o configuraciones multi-GPU consumer.
- Cabe en GPU consumer: no en precision completa; es plausible en cuantizacion de 4 bits en GPUs con 24-48 GB (RTX 4090, RTX 5090), aunque no se confirma en la informacion disponible.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed; la model card recomienda SGLang, vLLM y TokenSpeed para produccion y alta concurrencia. No se mencionan llama.cpp ni Ollama.
- Latencia y throughput: no disponibles; la model card solo indica que la eficiencia varia significativamente entre frameworks y que el MTP actualizado mejora la velocidad de generacion.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. La unica referencia interna es Qwen4-Max, el modelo insignia de la misma serie, descrito como ultra-disperso y orientado a aplicaciones agenticas de horizonte largo, sin cifras publicadas en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Pesos en Hugging Face y API en Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | Blog oficial de Qwen |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se documentan sesgos conocidos en la informacion disponible; como modelo entrenado con datos web, es previsible que herede sesgos de esos datos.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones de veracidad publicadas en la informacion disponible.
- Idiomas soportados no declarados: se desconoce la cobertura multilingue real y su calidad fuera de los idiomas principales.
- El repositorio es una publicacion de un tercero (Sevenking661) con 0 descargas y 0 likes en el momento de la consulta; conviene verificar la integridad de los pesos frente a la publicacion oficial de Qwen.
- La licencia Apache 2.0 permite uso comercial, pero la model card no detalla terminos adicionales de la API de Qwen Cloud ni de las herramientas integradas.
- El soporte nativo de tool calling en los pesos abiertos no esta confirmado; la model card lo atribuye a la API gestionada.
- El contexto de 1M tokens implica costes de memoria y latencia elevados en configuraciones sin atencion lineal; el rendimiento depende fuertemente del framework de servicio.
- El modulo MTP se actualizo por separado de los pesos principales; mezclar versiones puede afectar a la velocidad de generacion.

## Enlaces

- Hugging Face: https://huggingface.co/Sevenking661/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud,vision general del modelo: https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
