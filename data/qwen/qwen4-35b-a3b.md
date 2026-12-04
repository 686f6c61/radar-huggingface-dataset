# Qwen/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión desarrollado por Qwen (Alibaba), perteneciente a la nueva generación de arquitectura Qwen4. Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parámetros totales de los cuales solo 3.000 millones se activan por token, lo que lo posiciona como una opción eficiente para inferencia en produccion. Ademas incorpora 20.000 millones de parametros en embeddings n-gram y 2.000 millones en un modulo MTP (multi-token prediction), lo que eleva el total real del repositorio a 56.823.261.843 parametros segun los safetensors.

La innovacion principal de la arquitectura Qwen4 radica en la combinacion de atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention), lo que reduce drasticamente la huella de cache KV y permite una ventana de contexto nativa de 1.048.576 tokens. Esto lo hace especialmente adecuado para aplicaciones agénticas de largo horizonte, procesamiento de documentos extensos y tareas multimodales que requieren mantener contexto durante muchas interacciones.

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y es compatible con los principales frameworks de inferencia del ecosistema (Transformers, vLLM, SGLang, TokenSpeed). Su pipeline es image-text-to-text, por lo que combina capacidades de vision y lenguaje en un unico modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; hibrido de Gated DeltaNet (atencion lineal) y Qwen Sparse Attention, con MoE y n-gram embeddings |
| Parametros totales | 35B en el LM (mas 20B de n-gram embedding y 2B de MTP; 56,8B en safetensors) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | no disponible (no especificado en la model card) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers); compatible con vLLM, SGLang y TokenSpeed |

## Arquitectura y entrenamiento

La arquitectura Qwen4 combina dos mecanismos de atencion en un layout hibrido: por cada bloque de 4 capas, 3 usan Gated DeltaNet (atencion lineal con 32 cabezas para V y 16 para QK, dimension de cabeza 128) y 1 usa Qwen Sparse Attention (16 cabezas para Q, 2 para KV, dimension de cabeza 256, RoPE de 64 dimensiones y un indexer MQA con 4 cabezas de query y 1 compartida). El modelo tiene 40 capas en total, dimension oculta de 2048 y un vocabulario de 248.320 tokens. La componente MoE cuenta con 256 expertos de dimension intermedia 512, de los que se activan 8 enrutados mas 1 compartido por token. Ademas incorpora un mecanismo de residual con compuerta de 4 ramas y rango de cuello de botella 256, y embeddings n-gram de bigramas y trigramas en la capa 2 con 10 millones de entradas.

El entrenamiento incluye fases de pre-entrenamiento y post-entrenamiento. La model card menciona que el modelo ha sido disenado para eficiencia en tokens (menos rondas de interaccion y razonamiento mas conciso en todos los niveles de esfuerzo) y para capacidades agénticas de largo horizonte. No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO, aunque la referencia a "post-trained model" sugiere un proceso de alineamiento posterior. El modulo MTP de 1 capa entrenado con multiples pasos habilita tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento multi-paso con niveles de esfuerzo de razonamiento diferenciados.
- Procesamiento multimodal image-text-to-text: el modelo incluye un codificador de vision que le permite comprender imagenes ademas de texto.
- Codigo y desarrollo de software, con enfasis declarado en desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecucion sostenida de tareas que requieren multiples pasos e interacciones.
- Soporte de tool calling y function calling (la model card menciona herramientas integradas en la API oficial de Qwen Cloud).
- Capacidades multilingues: no se detallan los idiomas concretos en la informacion disponible.
- Modo de razonamiento con etiquetas think y niveles de esfuerzo configurables.
- Eficiencia mejorada de tokens: razonamiento mas conciso y menos rondas de interaccion por tarea.

## Casos de uso

- Atencion al cliente automatizada: con una ventana de 1.048.576 tokens, el modelo puede mantener conversaciones multi-turno con historial extenso y documentos de referencia sin truncar contexto, reduciendo la perdida de informacion en soporte tecnico prolongado.
- Agentes autonomos de larga duracion: su capacidad agéntica de largo horizonte y su eficiencia de tokens lo hacen adecuado para tareas que requieren decenas de pasos de razonamiento y uso de herramientas, como automatizacion de flujos de trabajo administrativos.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para generacion de tests, revision de codigo y desarrollo frontend, con soporte declarado para herramientas profesionales de desarrollo.
- Analisis de documentos extensos con imagenes: al combinar vision y contexto de un millon de tokens, puede procesar informes, contratos o expedientes completos que incluyan tablas, graficos y figuras.
- Desarrollo de videojuegos y modelado 3D: la model card destaca mejoras especificas en entregables creativos, lo que permite usar el modelo para generar logica de juego, scripts de herramientas 3D y documentacion tecnica.
- Asistente de conocimiento profesional: con el benchmark propio Work360 orientado a flujos industriales y profesionales, el modelo esta disenado para asistir en tareas de conocimiento especializado dentro de empresas.
- Procesamiento batch de imagenes y texto: su eficiencia de cache KV derivada de la atencion lineal reduce costes en cargas de trabajo de alto volumen con entradas multimodales.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks, pero los valores numericos no estan disponibles en formato texto en la informacion proporcionada. Los benchmarks mencionados son:

| Benchmark | Fuente | Resultado |
|---|---|---|
| Terminal Bench 4.1 | Artificial Analysis | no disponible (solo imagen) |
| FrontierCode-AA 2.0 | Artificial Analysis | no disponible (solo imagen) |
| AA-Briefcase v1.1 | Artificial Analysis | no disponible (solo imagen) |
| AutomationBench-AA | Artificial Analysis | no disponible (solo imagen) |
| APEX-Agents v1.1 | Mercor leaderboard | no disponible (solo imagen) |
| Work360 | Benchmark propio de Qwen | no disponible (solo imagen) |
| ChartoGraphy | Benchmark propio (min_pixels 4096x32x32) | no disponible (solo imagen) |

No se han publicado resultados numericos de benchmarks en formato accesible dentro de la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en safetensors ocupa 113,7 GB en el repositorio, pero al ser MoE con 3B parametros activos, la VRAM necesaria para pesos en precision completa ronda los 70-80 GB (35B del LM mas modulos auxiliares). En cuantizacion de 8 bits podria situarse en torno a 40-50 GB, y en 4 bits alrededor de 20-25 GB, aunque estas estimaciones no estan confirmadas en la model card.
- GPU recomendadas: para despliegue en precision completa se requieren GPUs de centro de datos como A100 80GB, H100 80GB o multiples GPUs. Para cuantizaciones agresivas podria caber en una RTX 4090 de 24 GB, si bien no hay confirmacion oficial.
- Cabe en consumer GPU: probablemente en RTX 4090 o GPUs con 24 GB o mas usando cuantizacion de 4 bits, aunque no esta confirmado en la informacion disponible.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed son los frameworks recomendados oficialmente. No se menciona soporte explicito de llama.cpp u Ollama en la model card.
- Latencia y throughput: no disponibles. La model card indica que la eficiencia varia significativamente entre frameworks y recomienda usar las versiones mas recientes para un rendimiento optimo.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B / 3B (mas 20B n-gram y 2B MTP) | 1.048.576 | Apache 2.0 | Hugging Face, Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | Blog oficial de Qwen |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Mencionado en la model card |

La informacion disponible solo permite comparar con otros modelos de la familia Qwen4. Qwen4-Max es el modelo insignia de la serie, descrito como ultra-disperso y orientado a aplicaciones agénticas de largo horizonte, pero no se detallan sus parametros ni contexto. Qwen3.8-Flash-Next se menciona como predecesor de la arquitectura Qwen4 adoptada por la comunidad. No se dispone de datos de benchmarks comparativos numericos ni de especificaciones de modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; como todo modelo entrenado con datos web, es probable que herede sesgos de esos datos, pero no hay informacion especifica.
- Riesgo de alucinacion: no se cuantifica en la informacion disponible; los modelos de lenguaje generativo pueden producir contenido factualmente incorrecto, especialmente en tareas de conocimiento especializado.
- Limitaciones de contexto o idioma: aunque el contexto es de 1.048.576 tokens, no se especifica el rendimiento en contextos muy largos ni los idiomas soportados oficialmente.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar los terminos completos del repositorio.
- Caveat para produccion: la model card advierte que la eficiencia de inferencia y el throughput varian significativamente entre frameworks, por lo que se recomienda usar las versiones mas recientes de vLLM, SGLang o TokenSpeed para cargas de produccion.
- La API oficial en Qwen Cloud se anuncia como "proximamente", por lo que el servicio gestionado podria no estar disponible en el momento de la consulta.
- El modelo es reciente (creado el 3 de diciembre de 2026) y cuenta con muy pocas descargas (12) y likes (4), lo que limita la validacion de la comunidad sobre su comportamiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud: https://www.qwencloud.com
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- Recipe de vLLM para Qwen4-35B-A3B: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- SGLang: https://www.sglang.io/
- vLLM: https://vllm.ai/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Perfil de Qwen en Hugging Face: https://huggingface.co/Qwen
- Chat de Qwen: https://chat.qwen.ai/
- Web oficial de Qwen: https://qwen.ai/home
