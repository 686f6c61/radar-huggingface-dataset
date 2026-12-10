# Qwen/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) desarrollado por Qwen (Alibaba). Pertenece a la serie abierta Qwen4, construida sobre la misma arquitectura y tecnicas de entrenamiento que el modelo insignia Qwen4-Max, un modelo ultraesparcido orientado a aplicaciones agente de horizonte largo. El modelo combina un transformer hibrido con atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention), junto con una capa de mezcla de expertos (MoE) de 256 expertos, de los que se activan 8 enrutados mas 1 compartido.

El modelo declara 35B de parametros activos con 3B activados, mas 20B de embeddings n-gram y 2B del modulo MTP (Multi-Token Prediction). El repositorio de safetensors suma 56.823.261.843 parametros reales, coherente con la suma de las tres componentes. Su ventana de contexto nativa es de 1.048.576 tokens, lo que lo posiciona en la categoria de modelos de contexto ultralargo para agentes y flujos de trabajo sostenidos.

La relevancia actual del modelo radica en su combinacion de eficiencia de inferencia (atencion lineal y dispersa, embeddings n-gram sin coste adicional de computo, MTP para acelerar la generacion) con capacidades agente de horizonte largo y soporte multimodal de entrada imagen-texto. Se distribuye bajo licencia Apache 2.0, lo que facilita su adopcion comercial y su despliegue autoalojado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention + MoE, con encoder de vision y modulo MTP |
| Parametros totales | 56.823.261.843 (35B LM + 20B embeddings n-gram + 2B MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang, TokenSpeed) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal hibrido con encoder de vision. El layout de capas es 10 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Qwen Sparse Attention -> MoE)), es decir, 40 capas en total que alternan atencion lineal y atencion dispersa. Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, con dimension de cabeza 256, RoPE de 64 dimensiones y un indexer MQA con 4 cabezas de query y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens.

La capa MoE tiene 256 expertos con 8 enrutados mas 1 compartido activados por token, y dimension intermedia de experto de 512. La dimension oculta es 2048, el embedding de tokens es 248320 (con padding) y el embedding n-gram es de 10.000.000 (bigramas/trigramas en la capa 2). Incorpora un residual con compuerta de 4 ramas y rango de cuello de botella 256. El modulo MTP tiene 1 capa y se entreno con multiples pasos; segun la model card, se actualizo el 2026/12/07 para mejorar la velocidad de generacion sin cambiar los pesos principales.

El modelo pasa por preentrenamiento y postentrenamiento. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La innovacion destacable es la combinacion de atencion lineal y dispersa para reducir la huella de cache en secuencias largas, los embeddings n-gram que mejoran la calidad sin coste extra de computo o memoria, y el MTP para acelerar la generacion.

## Capacidades

- Generacion de texto y razonamiento en conversaciones multi-turno.
- Entrada multimodal imagen-texto (pipeline image-text-to-text) con encoder de vision.
- Codigo, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agente de horizonte largo: ejecucion sostenida de tareas de conocimiento y productividad.
- Razonamiento multi-paso y uso de herramientas (tool calling / function calling), con herramientas oficiales integradas en el servicio Qwen Cloud.
- Modo de pensamiento con niveles de esfuerzo de razonamiento diferenciados (thinking mode), segun la model card.
- Eficiencia de tokens mejorada: menos rondas de interaccion y razonamiento mas conciso por ronda.
- Capacidades multilingues: no disponible el detalle de idiomas.

## Casos de uso

- Agentes de productividad de horizonte largo: el modelo puede mantener tareas de conocimiento durante muchas rondas gracias a su contexto nativo de 1.048.576 tokens y a su entrenamiento orientado a flujos de trabajo profesionales, reduciendo el numero de interacciones necesarias.
- Desarrollo frontend y creativo: genera codigo de interfaz, modelado 3D y logica de videojuegos con herramientas profesionales; su soporte de tool calling permite integrarlo en pipelines de CI/CD y entornos de desarrollo.
- Analisis de documentos e imagenes extensas: con entrada imagen-texto y contexto ultralargo, puede procesar informes, capturas o diagramas junto a grandes volumenes de texto en una sola pasada.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno con contexto largo y razonamiento conciso, lo que reduce coste por tarea y latencia en produccion.
- Automatizacion de flujos de trabajo empresariales: su rendimiento en benchmarks como AutomationBench-AA y Work360 sugiere uso en automatizacion de procesos industriales y profesionales.
- Asistente de investigacion y sintesis: la ventana de 1M tokens permite ingerir corpus completos y realizar sintesis con razonamiento multi-paso.
- Despliegue autoalojado en produccion: compatible con vLLM, SGLang y TokenSpeed, adecuado para equipos que necesitan inferencia gestionada sin depender de la API oficial.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados de benchmarks (Qwen4-35B-A3B Benchmark Results) con referencias a Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA (citados de Artificial Analysis), APEX-Agents v1.1 (Mercor), Work360 (benchmark interno) y ChartoGraphy. Los valores numericos no estan disponibles en el texto proporcionado, por lo que no se presentan cifras.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia de orden de magnitud, el repositorio de safetensors ocupa 123,4 GB; con cuantizacion a 8 bits o 4 bits el requisito se reduce aproximadamente a la mitad o a un cuarto, respectivamente, aunque no se confirman cuantizaciones oficiales.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del repositorio, el despliegue en precision completa requiere GPUs de centro de datos (A100, H100 o superiores) o multiples GPUs.
- Cabe en GPU de consumo: no disponible; con el tamano indicado no es viable en una unica GPU de consumo en precision completa.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed (recomendados para produccion y alto throughput). La model card menciona un cookbook de SGLang para este modelo.
- Latencia y throughput: no disponibles numericamente; la model card indica que la eficiencia varia significativamente entre frameworks y recomienda usar las versiones mas recientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B LM / 3B activos (+20B n-gram, +2B MTP) | 1.048.576 | Apache 2.0 | Pesos abiertos en Hugging Face y API en Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | Blog oficial de Qwen |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Mencionado en la model card como predecesor de la arquitectura Qwen4 |

No se dispone de datos suficientes sobre modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la model card; como en cualquier LLM, existe riesgo en tareas de conocimiento abierto.
- Limitaciones de contexto o idioma: el contexto nativo es de 1.048.576 tokens, pero no se detalla el rendimiento en idiomas distintos del ingles o el chino; los idiomas soportados no estan disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los terminos del servicio Qwen Cloud si se usa la API oficial.
- Caveats para produccion: la eficiencia de inferencia y el throughput varian mucho entre frameworks; se recomienda usar versiones recientes de vLLM, SGLang o TokenSpeed. El modulo MTP se actualizo el 2026/12/07; los pesos principales no cambiaron, pero conviene validar la version desplegada.
- Despliegue: el tamano del repositorio (123,4 GB) exige infraestructura de centro de datos o cuantizacion agresiva; no se confirman cuantizaciones oficiales.

## Enlaces

- Hugging Face: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Qwen Cloud (modelo qwen4-35b-a3b): https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb (enlace truncado en la informacion disponible)
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Chat oficial de Qwen: https://chat.qwen.ai/
- Pagina oficial de Qwen: https://qwen.ai/home
- Organizacion Qwen en Hugging Face: https://huggingface.co/Qwen
- Wikipedia (Qwen): https://en.wikipedia.org/wiki/Qwen
