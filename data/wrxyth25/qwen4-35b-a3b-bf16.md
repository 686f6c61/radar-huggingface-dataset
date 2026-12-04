# wrxyth25/Qwen4-35B-A3B-BF16

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de vision publicado bajo licencia Apache 2.0, distribuido en el repositorio de Hugging Face `wrxyth25/Qwen4-35B-A3B-BF16`. Segun la model card, pertenece a la serie abierta Qwen4 de Alibaba (familia Qwen), construida sobre la misma arquitectura y tecnicas de entrenamiento que el modelo insignia Qwen4-Max. El nombre indica un modelo de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, aunque los pesos reales en safetensors suman 56.823.261.843 parametros, coherente con la inclusion de 20.000 millones de parametros de embeddings n-gram y 2.000 millones de MTP.

La innovacion central es una arquitectura hibrida que combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention), lo que reduce drasticamente la huella de cache KV y permite una ventana de contexto nativa de 1.048.576 tokens. Ademas incorpora embeddings n-gram de hasta 10 millones de entradas para mejorar la calidad sin coste adicional de computo, y una cabeza MTP (multi-token prediction) para decodificacion especulativa.

El modelo esta orientado a cargas de trabajo agenticas de horizonte largo, generacion de codigo (incluido codigo visual, modelado 3D y desarrollo de videojuegos) y tareas multimodales de imagen-texto. Su relevancia actual radica en que ofrece capacidades de frontera en un formato abierto y autoalojable, con compatibilidad declarada con Transformers, vLLM, SGLang y TokenSpeed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention + MoE, con embeddings n-gram y MTP; codificador de vision |
| Parametros totales | 35B (MoE) + 20B embeddings n-gram + 2B MTP; 56.823.261.843 parametros reales en safetensors |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | No disponible (el repositorio distribuido es BF16; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), compatible con Transformers |

Otros datos tecnicos declarados: dimension oculta 2048, 40 capas, layout 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)), vocabulario de 248.320 tokens (con padding), 256 expertos con dimension intermedia 512, Gated Residual con 4 ramas y rango de cuello de botella 256, y cabeza MTP de 1 capa entrenada con multiples pasos.

## Arquitectura y entrenamiento

La arquitectura combina dos mecanismos de atencion en un patron repetido: por cada bloque de cuatro capas, tres usan Gated DeltaNet (atencion lineal con 32 cabezas para V y 16 para QK, dimension de cabeza 128) y una usa Qwen Sparse Attention (16 cabezas para Q, 2 para KV, dimension de cabeza 256, RoPE de dimension 64, indexador MQA con 4 cabezas de consulta y 1 compartida, presupuesto de 512 bloques o 2048 tokens). Esta hibridacion reduce el coste de atencion en secuencias largas y disminuye el tamano de la cache KV, lo que hace viable el contexto de un millon de tokens. Cada capa de atencion va seguida de una capa MoE con 256 expertos (8 enrutados + 1 compartido activos) de dimension intermedia 512, lo que explica que solo se activen 3.000 millones de parametros por token pese a los 35.000 millones totales.

Sobre el entrenamiento, la model card indica que el modelo ha pasado por pre-entrenamiento y post-entrenamiento, y menciona embeddings n-gram de bigramas y trigramas en la capa 2 (10 millones de entradas) para mejorar la calidad sin coste adicional de computo ni memoria. Tambien declara una cabeza MTP entrenada con multiples pasos, util para decodificacion especulativa. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas concretas de RLHF o DPO, aunque la referencia a "post-trained model" y a niveles de esfuerzo de razonamiento sugiere un ajuste por preferencias y un modo de pensamiento configurable.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo de pensamiento (thinking) claramente separados y mas concisos que en iteraciones anteriores.
- Generacion de codigo, incluido codigo para entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades multimodales de imagen-texto (pipeline `image-text-to-text`) gracias al codificador de vision.
- Razonamiento agentico de horizonte largo y ejecucion de tareas de multiples pasos.
- Mayor eficiencia de tokens: menos rondas de interaccion y razonamiento mas breve por ronda.
- Compatibilidad declarada con motores de inferencia de produccion (Transformers, vLLM, SGLang, TokenSpeed).
- Soporte de tool calling y function calling: la model card menciona herramientas integradas oficiales en el servicio Qwen Cloud, aunque no detalla el esquema en el repositorio abierto.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de codigo de horizonte largo: el modelo puede mantener tareas de refactorizacion o desarrollo durante muchas interacciones gracias al contexto de 1.048.576 tokens y a su capacidad agentica, reduciendo el numero de rondas necesarias.
- Desarrollo frontend y prototipado visual: al combinar vision y generacion de codigo, puede interpretar capturas o maquetas y producir componentes de interfaz, lo que encaja en flujos de diseno a codigo.
- Asistencia en modelado 3D y videojuegos: la model card destaca explicitamente el rendimiento en software profesional de creacion, por lo que puede usarse como copiloto en pipelines de assets y scripting.
- Analisis de documentos extensos: con un millon de tokens de contexto puede procesar libros, expedientes o bases de codigo completas en una sola pasada sin fragmentacion agresiva.
- Automatizacion de flujos de trabajo profesionales (Work360): tareas de conocimiento sostenidas que requieren planificacion y entrega a largo plazo, segun el benchmark propio del autor.
- Atencion al cliente multimodal: al aceptar entradas de imagen y texto, puede gestionar conversaciones donde el usuario adjunta capturas o documentos, manteniendo contexto largo entre turnos.
- Despliegue autoalojado en produccion: con 3.000 millones de parametros activos y soporte para vLLM, SGLang y TokenSpeed, es apto para servir cargas concurrentes en infraestructura propia con coste controlado.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados (`score.png`) y referencias a benchmarks como Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy, pero no proporciona los valores numericos en texto. Por tanto:

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: los pesos safetensors ocupan aproximadamente 113,7 GB (tamano del repo), por lo que se necesita al menos esa cantidad de memoria, repartida entre varias GPU o en una GPU de gran capacidad.
- GPU recomendadas: para BF16, configuraciones multi-GPU como 2× H100 80 GB, 2× A100 80 GB o 4× A100 40 GB. El repositorio no incluye variantes cuantizadas, de modo que no se puede confirmar el encaje en GPU de consumo (RTX 4090 de 24 GB) sin cuantizacion adicional no disponible.
- Despliegue: la model card recomienda SGLang, vLLM y TokenSpeed para produccion y alta concurrencia, con guias propias (cookbook de SGLang y recipe de vLLM). Transformers es compatible para uso basico.
- Latencia y throughput: no disponibles en la informacion proporcionada. La arquitectura hibrida y los 3.000 millones de parametros activos sugieren ventajas de throughput frente a modelos densos de tamano comparable, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B / 3B (+20B n-gram, +2B MTP) | 1.048.576 | Apache 2.0 | Pesos abiertos en Hugging Face |
| Qwen4-Max | No disponible | No disponible | No disponible | Solo referencia en blog y API |
| Alternativas de misma categoria | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones de modelos comparables de la competencia, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- El repositorio pertenece a un autor de terceros (`wrxyth25`) con 0 descargas y 0 likes; no se confirma que sea una publicacion oficial de Alibaba, por lo que conviene verificar la procedencia de los pesos antes de usarlos en produccion.
- No se documentan sesgos conocidos, datos de entrenamiento ni evaluaciones de seguridad en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos generativos; no se aportan tasas de error ni evaluaciones de fidelidad.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento multilingue fuera de los idiomas no especificados.
- El contexto de un millon de tokens es nativo, pero el coste real de atencion y la calidad en el extremo de la ventana no se cuantifican en la model card.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni responsabilidad sobre los pesos redistribuidos.
- El tamano del repo (113,7 GB) y la ausencia de variantes cuantizadas dificultan el despliegue en hardware de consumo.
- El servicio gestionado Qwen Cloud y las herramientas integradas oficiales no forman parte del repositorio abierto; su disponibilidad puede diferir.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wrxyth25/Qwen4-35B-A3B-BF16
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Pagina del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- vLLM: https://vllm.ai/
- SGLang: https://www.sglang.io/
- Artificial Analysis (fuente de benchmarks citados): https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de resultados de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
