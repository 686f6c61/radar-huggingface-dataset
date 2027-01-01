# shutupmilo/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) con arquitectura de mezcla de expertos (MoE) dispersa, publicado por el usuario shutupmilo en Hugging Face bajo licencia Apache 2.0. Segun los metadatos del Hub, el checkpoint declara 56.823.261.843 parametros de pesos totales y un tamano de repositorio de 113,7 GB, mientras que la model card describe el modelo como 35B con 3B activados, mas 20B de embedding de n-gramas y 2B de MTP.

El modelo pertenece a la generacion Qwen4, cuya arquitectura combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention) sobre 40 capas, con una ventana de contexto nativa de 1.048.576 tokens. Su propuesta principal es la eficiencia en secuencias largas y en tareas agenticas de largo horizonte: menor huella de cache KV, menor coste por tarea y un modo de razonamiento (etiquetas think) mas conciso, con niveles de esfuerzo diferenciados.

La relevancia practica ahora mismo es que se trata de un checkpoint abierto de un modelo MoE de ~35B activando ~3B, desplegable en infraestructura propia con frameworks como vLLM, SGLang o TokenSpeed, y con capacidad de vision integrada (pipeline image-text-to-text). No obstante, la ficha publica no esta verificada por el autor del modelo original y no incluye datos de benchmark en formato legible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention, con MoE y embedding de n-gramas; incluye codificador de vision |
| Parametros totales | 35B en el LM segun la model card; 56.823.261.843 pesos segun los metadatos del Hub (incluye 20B de embedding de n-gramas y 2B de MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | No disponible (no se enumeran en la informacion proporcionada) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Dimensiones adicionales declaradas: hidden dimension 2048; embedding de tokens 248320 (padded); 10.000.000 n-gramas (bigramas/trigramas en la capa 2); 40 capas con layout 10 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Qwen Sparse Attention -> MoE)); Gated DeltaNet con 32 cabezas lineales de V y 16 de QK, dimension de cabeza 128; Qwen Sparse Attention con 16 cabezas Q y 2 KV, dimension 256, RoPE dim 64, indexer MQA con 4 cabezas de consulta y 1 de clave compartida, dimension 128, presupuesto de 512 bloques o 2048 tokens; MoE con 256 expertos, 8 enrutados + 1 compartido y dimension intermedia de experto 512; Gated Residual con 4 ramas y rango de cuello de botella 256; MTP de 1 capa entrenado en varios pasos.

## Arquitectura y entrenamiento

El bloque de atencion no es un transformer denso convencional: cada grupo de capas alterna tres bloques de Gated DeltaNet (atencion lineal recurrente) con un bloque de Qwen Sparse Attention, y cada bloque va seguido de una capa MoE. Esto reduce de forma marcada el crecimiento de la cache KV frente a la atencion completa y sostiene la ventana nativa de 1M tokens con un presupuesto de atencion dispersa de 512 bloques (2048 tokens). Sobre esa base se anaden dos mecanismos auxiliares: un embedding de n-gramas (bigramas y trigramas en la capa 2, con 10 millones de entradas) que mejora la calidad sin coste adicional de computo ni de memoria de acelerador, y un modulo de Multi-Token Prediction (MTP) de una capa, entrenado con multiples pasos, que se actualizo el 7 de diciembre de 2026 para improving la velocidad de generacion sin modificar los pesos principales.

La model card indica que el modelo pasa por pre-entrenamiento y post-entrenamiento, y que se han trabajado flujos de trabajo reales de trabajo de conocimiento y agentes de largo horizonte, incluida la generacion de entregables visuales y creativos (desarrollo frontend, modelado 3D, desarrollo de videojuegos). No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni la presencia concreta de RLHF, DPO u otros metodos de alineamiento. El modelo es multimodal: incluye codificador de vision y se publica con pipeline image-text-to-text.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento controlado por etiquetas think y niveles de esfuerzo diferenciados.
- Procesamiento de imagen y texto (multimodalidad de entrada), con capacidad de describir e interpretar imagenes.
- Capacidades de programacion orientadas a entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas de software profesional.
- Uso de herramientas y llamadas a funciones, orientado a flujos de agentes y tareas de multiples pasos.
- Razonamiento de largo horizonte y ejecucion sostenida de tareas, segun los destacados de la familia Qwen4.
- Capacidades multilingues: no disponible (no se enumeran idiomas soportados).
- Decodificacion especulativa mediante el modulo MTP incluido en los pesos.
- Compatibilidad declarada con Hugging Face Transformers, vLLM, SGLang y TokenSpeed.

## Casos de uso

- Asistente de trabajo de conocimiento con contexto extendido: la ventana nativa de 1M tokens permite cargar documentacion extensa, expedientes o historiales completos y mantener conversaciones multi-turno sin troceados agresivos, con una cache KV reducida gracias a la atencion lineal hibrida.
- Desarrollo frontend automatizado: el modelo puede generar y modificar componentes de interfaz usando llamadas a herramientas, integrarse en un pipeline de CI que ejecuta el build, captura resultados y solicita correcciones iterativas al modelo.
- Agentes de largo horizonte para automatizacion de oficina: con soporte de llamadas a funciones y mejora en eficiencia de tokens, es adecuado para tareas de varios pasos con pocas rondas de interaccion y menor coste acumulado.
- Analisis de imagenes en produccion: al ser un modelo image-text-to-text, permite extraer texto e informacion de capturas, diagramas o documentos escaneados como primer paso de un flujo de extraccion de datos.
- Generacion y revision de codigo en pipelines de CI/CD: puede actuar como revisador automatico de pull requests, generando comentarios y parches mediante tool calling dentro de un entorno controlado.
- Pipelines de modelado 3D o de contenido para videojuegos: el respaldo declarado en flujos de trabajo profesionales con herramientas de software permite asistir en la generacion de activos y scripts de escena.
- Asistente de analisis de documentos largos en entorno local o autoalojado: gracias a la licencia Apache 2.0 y a la compatibilidad con vLLM y SGLang, puede desplegarse en infraestructura propia con requisitos de memoria moderados al activarse solo 3B parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una imagen con puntuaciones (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy) pero los valores numericos no estan disponibles en texto y no se pueden transcribir con fiabilidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 56,8B de parametros en pesos y activacion de 3B por token, la memoria viene determinada por el almacenamiento de pesos completos; un despliegue en bf16 requiere del orden de 110-120 GB de VRAM, y en cuantizaciones de 8 o 4 bits se reduce proporcionalmente, pero no se publican cifras oficiales.
- GPU recomendadas: no se especifican en la model card. Por volumen de pesos, un nodo con varias GPU de 80 GB (A100, H100) es la configuracion habitual para bf16; el repositorio ocupa 113,7 GB en disco.
- Uso en GPU de consumo: no disponible; conviene evaluar solo variantes cuantizadas, que no se documentan en la informacion proporcionada.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, segun la model card. Se recomienda usar las versiones mas recientes de cada framework.
- Latencia y throughput estimados: no disponible. La model card indica que la eficiencia y el rendimiento de inferencia varian significativamente entre frameworks y recomienda motores dedicados como SGLang, vLLM y TokenSpeed para produccion.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos verificables de modelos comparables de la misma categoria (tamano, arquitectura MoE o capacidad multimodal). La model card menciona Qwen4-Max y Qwen3.8-Flash-Next de forma cualitativa, pero sin parametros, contexto ni puntuaciones que permitan una comparacion numerica.

## Limitaciones y advertencias

- El repositorio pertenece a un autor de comunidad (shutupmilo) con 0 descargas y 0 likes en el momento de la consulta; no consta verificacion por parte del equipo de Qwen. La procedencia de los pesos debe tratarse con cautela antes de cualquier uso en produccion.
- Los datos de parametros no son consistentes entre fuentes: la model card indica 35B en el LM mas 20B de n-gramas y 2B de MTP, mientras que los metadatos del Hub declaran 56.823.261.843 parametros totales.
- Riesgo de alucinacion: no se documenta por parte del autor; se aplica el riesgo habitual en modelos de lenguaje sin garantias de groundedness, especialmente en tareas agenticas con herramientas.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible, por lo que no se puede confirmar la calidad en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con obligaciones de atribucion y conservacion del aviso de licencia; no se incluyen condiciones adicionales en la informacion disponible.
- Contexto: la ventana de 1M tokens es nativa, pero la atencion dispersa trabaja con un presupuesto de 512 bloques (2048 tokens); el comportamiento efectivo en contextos muy largos no esta medido en la informacion proporcionada.
- Modo de razonamiento: el modelo usa etiquetas think; en produccion conviene gestionar su extraccion para evitar filtrarlas al usuario final.
- No se documentan cuantizaciones oficiales, datos de entrenamiento, ni politica de seguridad o mitigaciones de contenido dañino.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/shutupmilo/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (API oficial, modelo `qwen4-35b-a3b`): https://www.qwencloud.com ; ficha: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/ ; cookbook de Qwen4-35B-A3B: https://docs.sglang.io/cookb (enlace truncado en la model card)
- Artificial Analysis (fuente de varias puntuaciones): https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks del modelo: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
