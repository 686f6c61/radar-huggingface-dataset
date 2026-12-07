# TheGraphics/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado por el usuario TheGraphics en Hugging Face, basado en la arquitectura Qwen4 de Alibaba. Se trata de un modelo Mixture of Experts (MoE) de 35.000 millones de parametros totales con solo 3.000 millones activos por token, lo que lo situa en la categoria de modelos "sparse" disenados para inferencia eficiente. Incorpora ademas 20.000 millones de parametros en embeddings n-gram y 2.000 millones en un modulo MTP (multi-token prediction), lo que eleva el recuento real de pesos a 56.823.261.843 parametros segun los safetensors del repositorio.

La innovacion principal reside en su arquitectura hibrida que combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention), disenada para secuencias largas. Esto le permite ofrecer una ventana de contexto nativa de 1.048.576 tokens con una huella de cache reducida y una inferencia mas rapida que los transformers densos equivalentes. El modelo esta orientado a tareas agenticas de largo horizonte, generacion de codigo y flujos de trabajo profesionales que requieren multiples pasos de razonamiento.

El modelo se distribuye bajo licencia Apache 2.0 y es compatible con los principales motores de inferencia del ecosistema (Transformers, vLLM, SGLang, TokenSpeed). Su relevancia actual radica en que traslada las tecnicas de la arquitectura Qwen4 (originalmente reservadas a modelos frontier como Qwen4-Max) a un tamano desplegable en infraestructura propia, con un enfoque explicito en eficiencia de tokens y reduccion de coste por tarea completada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention (atencion dispersa) + MoE, con encoder de vision |
| Parametros totales | 56.823.261.843 (35B LM + 20B n-gram embeddings + 2B MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

El modelo sigue un layout de 40 capas organizado en 10 bloques, cada uno compuesto por 3 sub-bloques de Gated DeltaNet seguidos de 1 sub-bloque de Qwen Sparse Attention, todos ellos combinados con capas MoE. La atencion lineal Gated DeltaNet emplea 32 cabezas para V y 16 para QK con dimension de cabeza 128, mientras que la atencion dispersa usa 16 cabezas Q y 2 KV con dimension 256 y un indexador MQA (4 cabezas de query y 1 de clave compartida) que selecciona un presupuesto de 512 bloques o 2048 tokens. La capa MoE cuenta con 256 expertos, de los cuales se activan 8 enrutados mas 1 compartido, con dimension intermedia de 512. Ademas incorpora un mecanismo de residual con compuertas de 4 ramas y rango de cuello de botella 256, y una capa MTP entrenada con multiples pasos para decodificacion especulativa.

La dimension oculta es de 2048, con un vocabulario de 248.320 tokens (padded) y un embedding n-gram de 10.000.000 de bigramas/trigramas en la capa 2, que mejora la calidad sin coste adicional de computo ni memoria de acelerador. La model card indica que el modelo ha pasado por fases de pre-entrenamiento y post-entrenamiento, aunque no se detalla el volumen de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se especifican los datos de entrenamiento del encoder de vision.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think) y niveles de esfuerzo configurables.
- Comprension de imagenes y texto (pipeline image-text-to-text) mediante encoder de vision integrado.
- Generacion de codigo, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas de largo horizonte: ejecucion sostenida de tareas con multiples rondas de interaccion y menor numero de turnos por tarea.
- Soporte de tool calling y function calling para integracion con APIs y entornos externos.
- Razonamiento sobre documentos y contexto muy largo gracias a la ventana de 1M tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Decodificacion especulativa mediante capa MTP entrenada con multiples pasos.

## Casos de uso

- Agentes autonomos de larga duracion: el modelo puede mantener el estado de una tarea a lo largo de cientos de miles de tokens de contexto, lo que permite flujos de trabajo con decenas de pasos sin perder coherencia, apoyandose en la ventana nativa de 1M tokens y en la cache reducida de la atencion hibrida.
- Generacion de codigo en produccion: su soporte de tool calling y su entrenamiento orientado a desarrollo frontend y videojuegos lo hacen adecuado para pipelines de CI/CD donde el modelo propone parches, ejecuta tests y corrige errores en iteraciones sucesivas.
- Analisis de documentos extensos con imagenes: al combinar vision y contexto de 1M tokens, puede procesar informes, contratos o manuales tecnicos completos con figuras y tablas en una sola pasada.
- Automatizacion de flujos de trabajo profesionales: la model card menciona el benchmark interno Work360, orientado a tareas industriales y profesionales, lo que sugiere uso en asistentes de productividad que requieren conocimiento sectorial y ejecucion sostenida.
- Atencion al cliente automatizada: conversaciones multi-turno con historial largo y acceso a herramientas internas mediante function calling, con coste por token reducido gracias a los 3B parametros activos.
- Despliegue self-hosted en infraestructura propia: la licencia Apache 2.0 y la compatibilidad con vLLM, SGLang y TokenSpeed permiten servirlo en clusters propios sin dependencia de APIs externas.
- Evaluacion de modelos y experimentacion: util como base para investigacion en arquitecturas hibridas de atencion y MoE, dado que el repositorio expone la configuracion completa de capas y expertos.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks, pero no presenta los valores numericos en texto. Las metricas citadas incluyen Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA (fuente: Artificial Analysis), APEX-Agents v1.1 (fuente: leaderboard de Mercor), Work360 (benchmark interno) y ChartoGraphy. No se han publicado los valores numericos de estos benchmarks en la informacion disponible, por lo que no se presenta tabla comparativa.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 113,7 GB en safetensors, lo que corresponde a precision BF16/FP16. En cuantizacion de 8 bits se estimarian unos 57 GB, y en 4 bits unos 29 GB, aunque no se han publicado cuantizaciones oficiales.
- GPU recomendadas: para BF16 se requiere un nodo multi-GPU (por ejemplo, 2x H100 80GB o 4x A100 80GB). Para cuantizacion de 4 bits podria caber en una unica GPU de 48 GB o en configuraciones de 2x RTX 4090 de 24 GB.
- Cabe en GPU consumer: en cuantizacion agresiva (4 bits) es plausible en una RTX 4090 o RTX 5090, aunque no hay confirmacion oficial ni ficheros GGUF publicados.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, segun la model card. No se menciona soporte de llama.cpp u Ollama.
- Latencia y throughput: no disponibles. La arquitectura hibrida y los 3B parametros activos sugieren una inferencia notablemente mas rapida que un modelo denso de 35B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 56,8B / 3B | 1.048.576 | Apache 2.0 | Hugging Face, vLLM, SGLang |
| Qwen4-Max | no disponible | no disponible | no disponible | API Qwen Cloud |
| Modelos MoE comparables de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y solo 2 likes, y fue creado y actualizado el mismo dia (2026-12-07), lo que sugiere que no ha sido validado por la comunidad. Conviene verificar la integridad de los pesos antes de usarlo en produccion.
- El autor del repositorio es TheGraphics, no Alibaba/Qwen; se desconoce si se trata de una publicacion oficial o de una re-subida. La model card referencia la infraestructura de Qwen, pero la procedencia de los pesos no esta confirmada.
- No se detallan sesgos conocidos, composicion del dataset ni procesos de alineacion (RLHF/DPO), lo que impide evaluar riesgos de sesgo de forma rigurosa.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se aportan tasas de error ni evaluaciones de fidelidad.
- Los idiomas soportados no estan declarados, por lo que el rendimiento en castellano no esta garantizado.
- Aunque la licencia es Apache 2.0, deben revisarse las condiciones de los pesos base y de los datos de entrenamiento antes de un uso comercial.
- El contexto de 1M tokens puede degradar la calidad en el extremo de la ventana; no se aportan resultados de evaluacion en long-context.
- No hay cuantizaciones oficiales publicadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware consumer.
- La ausencia de valores numericos en los benchmarks impide comparar objetivamente con alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/TheGraphics/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio API): https://www.qwencloud.com
- Overview del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Cookbook de SGLang: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- vLLM: https://vllm.ai/
- SGLang: https://www.sglang.io/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
