# Xylolabs/Qwen4-35B-A3B-MLX-6bit

## Resumen

Qwen4-35B-A3B-MLX-6bit es una cuantización de 6 bits del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por Xylolabs y optimizada para ejecutarse sobre Apple Silicon mediante el framework MLX. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 55.518 millones de parámetros totales, del cual solo una fracción se activa por token (el sufijo A3B indica aproximadamente 3.000 millones de parámetros activos). Esta versión cuantizada ocupa 46,17 GB en disco y reduce el peso del modelo lo suficiente como para caber en equipos Mac con 64 GB de memoria unificada, algo que la versión en BF16 no permite.

La relevancia de esta ficha radica en que es una de las primeras cuantizaciones MLX publicadas para la familia Qwen4, y en que el autor documenta con detalle la metodología de cuantización (OBS de dos pasadas con Hessiano mixto 6/8 bits) y las métricas de degradación frente a la referencia BF16. Esto permite evaluar con rigor la pérdida de calidad antes de desplegar el modelo en producción sobre hardware Apple.

La licencia Apache 2.0 del modelo base se mantiene en esta cuantización, lo que facilita su uso comercial. No obstante, la información pública disponible es limitada: no se detallan los idiomas soportados, los datos de entrenamiento del modelo base ni resultados de benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), familia Qwen4 (tipo `qwen4_moe`) |
| Parametros totales | 55.518.000.128 (55,52 mil millones) |
| Parametros activos | Aproximadamente 3.000 millones (según la nomenclatura A3B del modelo base; no confirmado en la información disponible) |
| Longitud de contexto | Hasta 128K tokens según hardware (16K en 64 GB, 64K en 96-128 GB, 128K en 256 GB) |
| Tipos de cuantizacion | MLX 6 bits con mezcla affine 6/8 bits (grupo g=64), OBS de dos pasadas con Hessiano; `lm_head` con OBS |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), repo de 46,2 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) de la familia Qwen4. La información proporcionada no detalla la composición exacta de los expertos, el número de capas ni la dimensión oculta. El dato de parámetros totales (55,52 mil millones) procede de los safetensors del repositorio, y el sufijo A3B sugiere unos 3.000 millones de parámetros activos por token, aunque este dato no se confirma explícitamente en la model card.

Esta versión concreta no es un reentrenamiento, sino una cuantización. El autor aplica una receta de cuantización de 6 bits con mezcla affine 6/8 bits (grupo de 64) y optimización OBS (Optimal Brain Surgeon) de dos pasadas con información de Hessiano, además de un "escudo de control" en BF16. La model card compara esta receta con una versión RTN (round-to-nearest) previa a OBS y con una cuantización MLX de 4 bits de Unsloth, mostrando que la mezcla 6/8 bits con OBS reduce la divergencia KL de forma significativa frente a la alternativa de 4 bits. No se dispone de información sobre los datos de entrenamiento del modelo base, el número de tokens ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline `text-generation` y la etiqueta `conversational`.
- Razonamiento y respuesta a instrucciones, heredado del modelo base Qwen4-35B-A3B.
- Ejecución local sobre Apple Silicon mediante MLX, sin necesidad de GPU dedicada.
- Plantilla de chat incluida (`chat_template.jinja`) y tokenizador estándar en la raíz del repositorio, con `trust_remote_code=False`.
- Soporte de contexto largo escalonado según memoria unificada: 16K, 64K o 128K tokens.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling, agentes, visión o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código en local sobre Mac: un desarrollador puede ejecutar el modelo con `mlx_lm.generate` en un MacBook Pro de 64 GB con 16K de contexto para autocompletar, explicar y refactorizar código sin enviar datos a la nube. La cuantización de 6 bits mantiene una divergencia KL baja (0,0297 en WikiText-2), lo que reduce el riesgo de degradación en tareas de generación de código.
- Procesamiento de documentos largos en Mac Studio: con 96-128 GB de memoria unificada el modelo admite 64K tokens de contexto, suficiente para resumir contratos, informes o expedientes completos en una sola pasada sin dividir el texto.
- Prototipado de agentes conversacionales: la plantilla de chat y el pipeline conversacional permiten montar un chatbot multi-turno local para pruebas de producto antes de migrar a infraestructura con GPU, evitando costes de API durante la fase de diseño.
- Análisis de datos sensibles en entornos regulados: al ejecutarse íntegramente en local sobre Apple Silicon, el modelo es adecuado para sectores con requisitos de confidencialidad (salud, legal, finanzas) donde no se permite enviar datos a servicios externos.
- Investigación en cuantización: el repositorio documenta la receta OBS de dos pasadas y las métricas de KL y top-1 frente a BF16, lo que lo convierte en un caso de estudio útil para investigadores que evalúan técnicas de compresión de modelos MoE.
- Generación de contenido y redacción asistida en estaciones de trabajo Mac: con 64 GB de memoria unificada y 16K de contexto, el modelo cubre tareas de redacción, resumen y reescritura en local con latencia aceptable para uso interactivo.
- Despliegue en estudios pequeños sin GPU: un equipo con un Mac Studio Ultra de 256 GB puede servir el modelo con 128K de contexto para cargas internas de generación de texto sin adquirir hardware NVIDIA.

## Benchmarks y rendimiento

La model card solo publica métricas de fidelidad de cuantización (divergencia KL y acuerdo top-1 frente a la referencia BF16 GGUF), no benchmarks de tareas estándar como MMLU, HumanEval o GSM8K.

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8 bits (affine g=64, escudo BF16) | 59,35 GB | 0,025963 | 93,30% | 0,027813 | 93,79% |
| **MLX 6 bits (OBS 6/8 bits mixto, g=64)** | **46,17 GB** | **0,029727** | **93,22%** | **0,032752** | **93,54%** |
| Misma receta RTN (pre-OBS) | 46,17 GB | 0,031055 | 92,94% | 0,035160 | 93,25% |
| Unsloth MLX 4 bits | 34,90 GB | 0,055541 | 90,53% | 0,073415 | 90,74% |

Las métricas se calcularon sobre 80 fragmentos de WikiText-2 y 40 fragmentos held-out, con contexto de 512 tokens y un suelo de BF16 entre runtimes incluido por igual en todas las entradas MLX. La versión de 6 bits pierde aproximadamente 0,004 puntos de KL y 0,08 puntos porcentuales de top-1 frente a la de 8 bits, mientras que la de 4 bits de Unsloth casi duplica la KL de la de 6 bits.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 46,17 GB de pesos, más overhead de contexto y activaciones. Con 64 GB de memoria unificada se recomienda contexto de 16K; con 96-128 GB, 64K; con 256 GB, 128K.
- GPU recomendadas: no aplica GPU dedicada; el modelo está pensado para Apple Silicon (MacBook Pro, Mac Studio, Mac Studio Ultra).
- Cabe en GPU consumer: sí, en equipos Apple con memoria unificada de al menos 64 GB. No se documenta compatibilidad con GPUs NVIDIA o AMD.
- Opciones de despliegue: `mlx-lm` (versión con soporte `qwen4_exp`, PR #2140 o posterior) y `mlx >= 0.32.5`. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen4-35B-A3B-MLX-6bit | 55,52 mil millones (MoE, ~3B activos) | 16K-128K según hardware | MLX 6 bits (46,17 GB) | Apache 2.0 | Hugging Face, requiere mlx-lm con soporte qwen4_exp |
| Qwen/Qwen4-35B-A3B (base) | 55,52 mil millones (MoE, ~3B activos) | No disponible | BF16 (formato original) | Apache 2.0 | Hugging Face |
| Unsloth MLX 4 bits de Qwen4-35B-A3B | 55,52 mil millones (MoE, ~3B activos) | No disponible | MLX 4 bits (34,90 GB) | Apache 2.0 | Hugging Face |
| Xylolabs MLX 8 bits de Qwen4-35B-A3B | 55,52 mil millones (MoE, ~3B activos) | No disponible | MLX 8 bits (59,35 GB) | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que la información proporcionada no incluye otros modelos de la misma categoría con los que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- La cuantización introduce degradación respecto a BF16: KL de 0,0297 en WikiText-2 y 0,0328 en held-out, con un acuerdo top-1 del 93,22% y 93,54% respectivamente. En tareas sensibles a la precisión numérica (matemáticas, código complejo) la pérdida puede ser mayor que en texto general.
- El modelo solo se ha validado sobre Apple Silicon con MLX; no hay garantías de funcionamiento en otras plataformas ni con otros runtimes de inferencia.
- Requiere una versión específica de `mlx-lm` con soporte `qwen4_exp` (PR #2140 o posterior); versiones anteriores no cargarán el modelo.
- El contexto máximo depende de la memoria unificada del equipo: 16K en 64 GB, lo que puede ser insuficiente para casos de uso que requieran ventanas largas.
- No se dispone de información sobre sesgos, riesgo de alucinación ni comportamiento multilingüe del modelo base en la documentación proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente de las métricas publicadas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B antes de desplegarlo en producción.
- No se documentan capacidades de tool calling, agentes o visión; no deben asumirse sin verificación previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio MLX-LM (PR #2140): https://github.com/ml-explore/mlx-lm/pull/2140
- Repositorio de la receta de cuantización Tensix BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
