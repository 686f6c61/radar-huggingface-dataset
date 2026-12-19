# SweetBot/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (imagen-texto a texto) publicado por SweetBot en el Hub de Hugging Face, con licencia Apache 2.0. Según la model card, se basa en la arquitectura Qwen4, un diseno hibrido que combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention) y una capa de mezcla de expertos (MoE) de 256 expertos con 8 enrutados mas 1 compartido. El modelo declara 35.000 millones de parametros totales con 3.000 millones activos, mas 20.000 millones de parametros de embeddings n-gram y 2.000 millones del modulo MTP (Multi-Token Prediction).

La propuesta principal es la eficiencia en secuencias largas: la model card anuncia una ventana de contexto nativa de 1.048.576 tokens con una huella de cache reducida, y orienta el modelo a cargas de trabajo agenticas de largo horizonte, codigo, desarrollo frontend, modelado 3D y flujos de trabajo profesionales. El repositorio ocupa 113,7 GB y los metadatos del Hub informan de 56.823.261.843 parametros totales en los pesos, una cifra que no coincide con los 35B que indica la model card y que conviene verificar antes de planificar el despliegue.

Es relevante ahora porque la serie Qwen4 se presenta como una generacion orientada a la eficiencia de tokens y a agentes de larga duracion, y este checkpoint esta pensado para despliegue autoalojado con Transformers, vLLM, SGLang y TokenSpeed. No obstante, la ficha del Hub tiene 0 descargas y 0 likes en el momento de la consulta, y no se publican idiomas soportados en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention + MoE, con encoder de vision y modulo MTP |
| Parametros totales | 35B segun la model card (3B activos); 56.823.261.843 en los metadatos del Hub |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang y TokenSpeed) |

Datos adicionales de arquitectura: dimension oculta 2048, 40 capas con layout 10 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Qwen Sparse Attention -> MoE)), embedding de tokens de 248.320 (padded), embedding n-gram de 10.000.000 (bigramas/trigramas en la capa 2), Gated DeltaNet con 32 cabezas lineales para V y 16 para QK con dimension 128, Qwen Sparse Attention con 16 cabezas Q y 2 KV de dimension 256 y RoPE de 64, indexador MQA con 4 cabezas de consulta y 1 clave compartida de dimension 128 con presupuesto de 512 bloques o 2048 tokens, y Gated Residual de 4 ramas con rango de cuello de botella 256.

## Arquitectura y entrenamiento

El modelo es un transformer causal con encoder de vision, entrenado en dos fases: preentrenamiento y postentrenamiento. Su innovacion central es el diseno hibrido de atencion: las capas alternan Gated DeltaNet, una atencion lineal de estado recurrente que reduce el coste de cache, con Qwen Sparse Attention, una atencion dispersa con indexador propio que selecciona un presupuesto fijo de 512 bloques (2048 tokens). Este esquema permite escalar a un millon de tokens de contexto sin el crecimiento cuadratico de la atencion densa.

Sobre esa base se anade una capa MoE de 256 expertos (8 enrutados y 1 compartido, con dimension intermedia de 512), un modulo de embeddings n-gram de 10 millones de entradas en la capa 2 que mejora la calidad sin coste adicional de computo ni memoria, un Gated Residual de 4 ramas y un modulo MTP de 1 capa entrenado con multiples pasos para acelerar la decodificacion especulativa. Segun la model card, el modulo MTP se actualizo el 7 de diciembre de 2026 para mejorar la velocidad de generacion sin cambiar los pesos principales. No se informa del numero de tokens de entrenamiento, de la composicion del dataset ni de si se aplicaron RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline declarado es image-text-to-text, con encoder de vision integrado.
- Codigo y desarrollo de software, incluida la generacion de entregables visuales y creativos como frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas de largo horizonte: la model card destaca el rendimiento en tareas de entrega sostenida y flujos de trabajo de conocimiento profesional.
- Eficiencia de tokens: la model card afirma que las tareas requieren menos rondas de interaccion y que el razonamiento es mas conciso en todos los niveles de esfuerzo, con niveles de esfuerzo mejor separados.
- Modo de razonamiento con etiquetas think, segun la referencia a la concision del pensamiento por niveles de esfuerzo.
- Decodificacion especulativa mediante el modulo MTP de 1 capa.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no se detalla en la model card, aunque menciona herramientas integradas en el servicio Qwen Cloud.
- Capacidades de audio: no disponibles.

## Casos de uso

- Atencion al cliente automatizada: con 1.048.576 tokens de contexto nativo y atencion lineal que reduce la cache, el modelo puede mantener conversaciones multi-turno con historial extenso y documentacion adjunta sin truncar el contexto.
- Agentes de codigo en pipelines de CI/CD: el modelo esta orientado a tareas agenticas de largo horizonte y a desarrollo frontend, por lo que puede encadenar lectura de repositorio, edicion y verificacion dentro de un flujo automatizado.
- Analisis de repositorios completos: la ventana de un millon de tokens permite ingerir bases de codigo grandes y responder preguntas de arquitectura o generar parches con contexto global.
- Procesamiento de documentos extensos con imagenes: al ser image-text-to-text, puede extraer informacion de informes, capturas y diagramas junto con texto largo en una sola pasada.
- Asistentes de productividad profesional: la model card menciona Work360 y flujos industriales y profesionales, de modo que el modelo encaja en asistentes que ejecutan tareas de conocimiento de varias horas.
- Generacion de activos creativos y 3D: la model card cita modelado 3D y desarrollo de videojuegos con software profesional, lo que permite usarlo como copiloto en herramientas de autoria.
- Despliegue autoalojado en local: con 3B parametros activos y soporte en vLLM, SGLang y TokenSpeed, es adecuado para entornos con GPU unica donde el coste por token importa.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks, pero los valores numericos no estan disponibles en la informacion proporcionada. Los benchmarks citados en las notas al pie son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA (fuente: Artificial Analysis), APEX-Agents v1.1 (leaderboard de Mercor), Work360 (benchmark interno) y ChartoGraphy (con min_pixels de 4096x32x32).

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, con 35B parametros totales y 3B activos, una cuantizacion de 4 bits rondaria los 20-25 GB de pesos, mientras que en BF16 los pesos ocuparian unos 70 GB; estas cifras son estimaciones, no datos del autor.
- El repositorio ocupa 113,7 GB, por lo que el almacenamiento necesario para el checkpoint completo en BF16 es de ese orden.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano de pesos, el despliegue en BF16 requiere GPUs de 80 GB (A100, H100) o multiples GPU; las versiones cuantizadas podrian caber en GPUs de consumo de 24 GB o mas, sin confirmacion oficial.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed, segun la model card. No se menciona soporte de llama.cpp ni Ollama.
- Latencia y throughput: no disponibles. La model card indica que la eficiencia varia significativamente entre frameworks y recomienda usar las versiones mas recientes.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones verificadas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, el propio autor cita Qwen4-Max como el modelo insignia de la serie Qwen4, de diseno ultra-disperso para aplicaciones agenticas de largo horizonte, y Qwen3.8-Flash-Next como la generacion anterior de la arquitectura Qwen4.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face (SweetBot) |
| Qwen4-Max | no disponible | no disponible | no disponible | Blog de Qwen |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Discrepancia en el recuento de parametros: la model card indica 35B totales y 3B activos, mientras que los metadatos del Hub informan de 56.823.261.843 parametros en los pesos. Hay que verificar la configuracion real antes de dimensionar hardware.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el autor es SweetBot, no el equipo de Qwen; conviene validar la procedencia y la integridad de los pesos antes de usarlos en produccion.
- No se publican idiomas soportados, por lo que no hay garantia de calidad multilingue fuera del ingles.
- No se informa de sesgos conocidos, datos de entrenamiento ni proceso de alineacion (RLHF/DPO), lo que dificulta evaluar riesgos de sesgo y de alucinacion.
- El riesgo de alucinacion no esta cuantificado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo puede estar sujeto a requisitos adicionales del servicio Qwen Cloud si se usa la API oficial.
- El modulo MTP se actualizo el 7 de diciembre de 2026; la model card afirma que los pesos principales no cambiaron, pero conviene fijar la revision del repositorio para reproducibilidad.
- El rendimiento de inferencia depende fuertemente del framework; la model card recomienda SGLang, vLLM y TokenSpeed para produccion y advierte de variaciones significativas entre ellos.
- Los benchmarks publicados solo aparecen como imagen, sin valores numericos verificables en texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SweetBot/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Pagina del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de Qwen4-35B-A3B en SGLang: https://docs.sglang.io/cookb (enlace truncado en la model card)
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
