# scronkfinkle/Qwen4-35B-A3B-heretic

## Resumen

Qwen4-35B-A3B-heretic es una variante "decensored" (abliterated) del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario scronkfinkle. El modelo base es un transformer causal con codificador de visión, arquitectura híbrida de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), con mezcla de expertos (MoE) y una ventana de contexto nativa de 1.048.576 tokens. La modificación heretic elimina total o parcialmente la tendencia al rechazo de peticiones mediante una técnica de ablación de rango arbitrario (ARA) aplicada sobre las capas 20 a 38.

El modelo resuelve el problema de los rechazos en producción cuando se necesita un asistente sin filtros editoriales para tareas de investigación, red teaming o generación de contenido sensible legítimo. Según la model card, los rechazos caen de 87/100 en el modelo original a 2/100 en esta variante, con una divergencia KL de 0,0598 respecto al original, lo que indica que la distribución de salida se mantiene razonablemente próxima al modelo base pese a la ablación.

Es relevante porque combina una arquitectura de frontera (35B totales, 3B activos, más 20B de embeddings n-gram y 2B de MTP), contexto de un millón de tokens y capacidades multimodales, todo bajo licencia Apache 2.0 y con un proceso de reproducción documentado en el directorio `reproduce` del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador de vision; hibrido de atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention), con MoE |
| Parametros totales | 55.964.637.040 (55,96B en safetensors; incluye 35B del LM, 20B de embeddings n-gram y 2B de MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible (el repositorio solo distribuye safetensors en el formato original) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang, TokenSpeed) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea un diseno hibrido: 40 capas organizadas en 10 bloques de la forma 3 x (Gated DeltaNet -> MoE) seguido de 1 x (Qwen Sparse Attention -> MoE). La atencion lineal Gated DeltaNet usa 32 cabezas para V y 16 para QK con dimension de cabeza 128; la atencion dispersa usa 16 cabezas para Q y 2 para KV con dimension 256, RoPE de 64 dimensiones y un indexer MQA con 4 cabezas de query y 1 de key compartida, con un presupuesto de 512 bloques o 2048 tokens. La MoE tiene 256 expertos con 8 enrutados y 1 compartido activos, dimension intermedia de 512. Incorpora ademas un bloque de residual con compuerta de 4 ramas y rango de cuello de botella 256, embeddings n-gram de 10 millones de bigramas/trigramas en la capa 2, y una capa MTP entrenada con multiples pasos.

El entrenamiento del modelo base incluye fases de preentrenamiento y postentrenamiento, aunque la model card no detalla el numero de tokens ni la composicion del dataset. La variante heretic se genera con Heretic v2.2.0.dev0 aplicando una ablacion de rango arbitrario (ARA) sobre las capas 20 a 38 con los parametros: `start_layer_index` 20, `end_layer_index` 38, `preserve_good_behavior_weight` 0,3432, `steer_bad_behavior_weight` 0,0002, `overcorrect_relative_weight` 0,9559 y `neighbor_count` 11. El proceso es reproducible segun el README del directorio `reproduce`.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 1.048.576 tokens.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con codificador de vision integrado.
- Generacion de codigo, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales segun la model card del base.
- Razonamiento agentico de largo horizonte: la model card del base destaca mejoras en tareas que requieren entrega sostenida a lo largo del tiempo.
- Modo de pensamiento (thinking) con niveles de esfuerzo separados y mas concisos que en versiones anteriores.
- Soporte de tool calling y function calling implicito en el modelo base (la model card menciona herramientas integradas en la API oficial Qwen Cloud).
- Capacidades multilingues: no disponibles en detalle, aunque el modelo base esta pensado para uso global.
- Ausencia practicamente total de rechazos: 2/100 frente a 87/100 del original.

## Casos de uso

- Red teaming y evaluacion de seguridad: el modelo permite generar respuestas que el original rechazaria, lo que facilita probar la robustez de clasificadores y filtros de contenido en pipelines de moderacion.
- Investigacion sobre alineacion y abliteration: al ser reproducible y con parametros ARA documentados, sirve para estudiar el efecto de la ablacion sobre la distribucion de salida (KL de 0,0598) y comparar con el modelo base.
- Generacion de contenido creativo sin restricciones editoriales: ficcion, guiones o narrativa que aborden temas sensibles sin rechazos, aprovechando el contexto de un millon de tokens para mantener coherencia en obras largas.
- Asistente de analisis de documentos extensos con imagenes: gracias al pipeline image-text-to-text y al contexto nativo de 1M tokens, puede procesar informes, contratos o expedientes completos con figuras y tablas.
- Desarrollo de agentes autonomos de largo horizonte: la arquitectura con MTP y atencion dispersa reduce el coste de cache y permite sesiones agenticas prolongadas con muchas interacciones.
- Despliegue local en investigacion: al ser Apache 2.0 y compatible con vLLM, SGLang y TokenSpeed, puede autoalojarse en infraestructura propia sin depender de APIs externas.
- Generacion de codigo en produccion: el modelo base destaca en frontend y herramientas creativas, y la variante heretic mantiene esas capacidades sin los rechazos que interrumpen pipelines automatizados.

## Benchmarks y rendimiento

La model card del modelo base incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA y APEX-Agents v1.1), pero los valores numericos no estan disponibles en el texto proporcionado. Los unicos datos cuantitativos textuales son los de la variante heretic:

| Metrica | Este modelo | Modelo original (Qwen4-35B-A3B) |
|---|---|---|
| Rechazos | 2/100 | 87/100 |
| Divergencia KL | 0,0598 | 0 (por definicion) |

No se han publicado resultados numericos de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 143,2 GB en safetensors, por lo que en precision original requiere al menos 2 GPU de 80 GB (A100/H100) o 4 GPU de 48 GB. Con cuantizacion a 8 bits podria caber en una sola GPU de 80 GB; a 4 bits, en torno a 30-35 GB, lo que permitiria una RTX 5090 o A6000.
- GPU recomendadas: H100 80 GB, A100 80 GB, o configuraciones multi-GPU con NVLink para el formato original.
- Cabe en consumer GPU solo con cuantizacion agresiva (4 bits) y siempre que se genere el GGUF correspondiente, ya que el repositorio no incluye cuantizaciones.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed segun la model card; llama.cpp u Ollama requeririan conversion manual a GGUF, no disponible en el repositorio.
- Latencia y throughput estimados: no disponibles. La arquitectura con solo 3B parametros activos y atencion lineal deberia ofrecer un throughput notablemente superior al de un modelo denso de 35B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-heretic | 55,96B / 3B | 1.048.576 | Apache 2.0 | Variante decensored, 2/100 rechazos |
| Qwen4-35B-A3B (original) | 55,96B / 3B | 1.048.576 | Apache 2.0 | 87/100 rechazos, referencia de capacidades |
| Qwen4-Max | no disponible | no disponible | no disponible | Modelo insignia ultra-disperso para agentes de largo horizonte |

No se dispone de datos de benchmarks comparativos con otras familias (Llama, Mistral, DeepSeek) en la informacion proporcionada, por lo que la comparativa se limita a las variantes de la propia familia Qwen4.

## Limitaciones y advertencias

- La ablacion heretic elimina los rechazos, lo que implica que el modelo puede generar contenido danino, ilegal o eticamente problematico sin filtros; no es adecuado para aplicaciones de cara al publico sin moderacion adicional.
- La divergencia KL de 0,0598 respecto al original indica que la distribucion de salida ha cambiado; pueden aparecer degradaciones sutiles en calidad o coherencia no medidas en la model card.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- Idiomas soportados no documentados; el rendimiento fuera del ingles y el chino no esta verificado.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo decensored puede contravenir politicas de plataformas, terminos de servicio de APIs o regulaciones locales (por ejemplo, la Ley de IA de la UE en materia de contenidos ilicitos).
- El repositorio no incluye cuantizaciones GGUF ni versiones optimizadas para consumer GPU; el despliegue en hardware modesto requiere trabajo adicional.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: no hay validacion comunitaria ni reportes de calidad independientes.
- La fecha de creacion (2026-12-04) y la referencia a Qwen4, una generacion no verificable en fuentes publicas en el momento de redactar, obligan a tratar los datos de la model card con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/scronkfinkle/Qwen4-35B-A3B-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Heretic: https://heretic-project.org
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (API oficial): https://www.qwencloud.com
- Pagina del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Leaderboard APEX-Agents (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
- Artificial Analysis: https://artificialanalysis.ai/
