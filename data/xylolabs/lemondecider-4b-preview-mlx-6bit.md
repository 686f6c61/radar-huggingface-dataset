# Xylolabs/LemonDecider-4B-preview-MLX-6bit

## Resumen

LemonDecider-4B-preview-MLX-6bit es una cuantización calibrada en formato MLX de 6 bits del modelo inclusionAI/LemonDecider-4B-preview, publicada por Xylolabs. No se trata de un modelo generativo al uso, sino de un clasificador de decisiones: recibe un estado (texto o JSON estructurado) y una serie de preguntas tipadas, y devuelve en un único pase directo probabilidades calibradas sobre opciones, una probabilidad binaria sí/no (denominada noul) o una puntuación ordinal. El backbone subyacente es Qwen3.5-4B híbrido, con atención lineal combinada con atención completa periódica, y una cabeza de lectura lineal sobre el estado oculto final que admite hasta 255 opciones.

La relevancia de esta ficha concreta reside en su empaquetado para Apple Silicon: el repositorio incluye un runtime nativo en MLX (`lemondecider_mlx.py`) que no requiere PyTorch ni transformers, y unos pesos de 3,42 GB que caben en equipos con 16 GB de memoria unificada. La cuantización se ha calibrado con 128 prompts de decisión en inglés, chino y coreano, aplicando 6 bits a las proyecciones principales y 8 bits a las puertas de recurrencia Gated DeltaNet, mientras que las normas de capa, sesgos y la cabeza de lectura se conservan en BF16/FP32.

El modelo está pensado para toma de decisiones estructurada y determinista, no para diálogo abierto. Esa naturaleza (una sola pasada, sin generación de texto, sin bucle conversacional) lo hace especialmente interesante para pipelines de agentes donde la latencia y la reproducibilidad importan más que la fluidez verbal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5 (atención lineal + atención completa periódica) con cabeza de decisión lineal |
| Parametros totales | 4B (según identificador del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens por pregunta (plantilla incluida) |
| Tipos de cuantizacion | MLX 6-bit (group_size=64, affine) en proyecciones principales y embeddings; 8-bit en puertas de recurrencia Gated DeltaNet; BF16/FP32 en normas, conv1d, A_log, dt_bias y readout |
| Idiomas soportados | no disponible en la información proporcionada (la calibración usó EN/ZH/KO) |
| Licencia | Apache 2.0 (backbone Qwen3.5, Copyright 2026 Alibaba Cloud); componentes del protocolo de decisión bajo MIT (Copyright 2026 Denis Yarats) |
| Formato de pesos | safetensors (MLX), 3,42 GB, 6,51 bits efectivos por peso |

## Arquitectura y entrenamiento

El modelo base LemonDecider-4B-preview emplea un backbone Qwen3.5-4B híbrido que intercala capas de atención lineal con capas de atención completa periódica. Sobre el estado oculto del último token no relleno se aplica una cabeza de lectura lineal que produce directamente logits sobre hasta 255 opciones, una probabilidad binaria o una puntuación ordinal, según el tipo de pregunta. La atención en las capas completas es no causal (SDPA), lo que permite condicionar la decisión sobre el estado completo de entrada. La precisión nativa es BF16 con post-procesado de probabilidades en FP32.

Esta variante MLX-6bit aplica una cuantización GPTQ/OBS calibrada con 128 prompts de decisión en inglés, chino y coreano. La política de precisión es selectiva: 200 proyecciones lingüísticas principales a 6 bits con group_size=64 affine, 48 puertas de recurrencia (`in_proj_a`, `in_proj_b`) a 8 bits, `embed_tokens` a 6 bits, y `readout.weight`, normas de capa, `conv1d`, `A_log` y `dt_bias` en BF16/FP32 sin pérdida. Se han omitido 297 tensores del backbone visual (0,67 GB) porque el modelo es exclusivamente de texto y rechaza entradas de imagen o vídeo. No se dispone de información sobre el número de tokens de entrenamiento ni sobre si hubo RLHF o DPO en el modelo base.

## Capacidades

- Clasificación de decisiones tipadas: preguntas de tipo `choice` (elección entre opciones con criterios), `noul` (probabilidad sí/no) y `score` (puntuación ordinal).
- Procesamiento de estado en texto libre o JSON estructurado.
- Respuesta en un único pase directo, sin generación de texto ni bucle de chat.
- Hasta 255 opciones por pregunta y 262.144 tokens de contexto por solicitud.
- Rechazo explícito de entradas que exceden el contexto (no trunca silenciosamente).
- Soporte de múltiples preguntas independientes sobre un mismo estado en una sola solicitud.
- Capacidades multilingües: la calibración cubre EN/ZH/KO; el resto de idiomas no está documentado.
- No soporta visión, audio ni tool calling (no aplica a su naturaleza de clasificador).

## Casos de uso

- Enrutamiento de intenciones en atención al cliente: dado un mensaje de usuario en texto o JSON, el modelo devuelve la probabilidad de cada categoría (reembolso, logística, cuenta) en una sola pasada, lo que permite clasificar antes de invocar el agente correspondiente.
- Moderación y triaje de tickets: con preguntas de tipo `noul` se obtiene una probabilidad calibrada de que un ticket requiera escalado humano, sin necesidad de generar texto explicativo.
- Decisión en pipelines de agentes: como paso intermedio de un agente multi-paso, el modelo evalúa el estado actual y decide la siguiente acción entre un conjunto acotado de opciones, con latencia de una pasada y resultados reproducibles.
- Puntuación ordinal de calidad o riesgo: con preguntas de tipo `score` se asigna un nivel ordenado (por ejemplo, gravedad de una incidencia) sobre estados estructurados, útil en sistemas de priorización.
- Extracción de señales en documentos largos: gracias a los 262.144 tokens de contexto, puede decidir sobre contratos o informes extensos sin truncar, algo crítico en cumplimiento normativo.
- Inferencia local en Apple Silicon: el runtime MLX nativo permite desplegar el clasificador en un Mac con 16 GB de memoria unificada para prototipado o procesamiento por lotes sin GPU dedicada.
- Evaluación automática de respuestas: dado un par pregunta/respuesta como estado, decide si la respuesta cumple criterios definidos, útil en pipelines de control de calidad.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de la cuantización frente a PyTorch BF16 sobre 75 solicitudes de decisión reservadas (tipos `choice`, `noul`, `score` en EN/ZH/KO más `example.json`):

| Cuantización | Tamaño | KL de decisión | Acuerdo top-1 | PCC de logits válidos | Ejemplo |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,47 GB | 0,000076 | 100,00% (75/75) | 0,999978 | 3/3 |
| Xylolabs MLX 6-bit | 3,42 GB | 0,000278 | 100,00% (75/75) | 0,999905 | 3/3 |
| Xylolabs MLX 4-bit | 2,53 GB | 0,005883 | 100,00% (75/75) | 0,997696 | 3/3 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, dado que el modelo no es generativo y esas métricas no aplican directamente.

## Requisitos de hardware

- Memoria: los pesos ocupan 3,42 GB; con overhead del runtime MLX se recomienda un mínimo de 16 GB de memoria unificada, tal como indica el autor.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4 y superiores) con memoria unificada suficiente. No está pensado para CUDA.
- Cabe en GPU de consumo: sí, en cualquier Mac Apple Silicon con 16 GB o más; no aplica a GPUs NVIDIA/AMD por el formato MLX.
- Despliegue: runtime nativo incluido (`lemondecider_mlx.py`) con dependencias `mlx>=0.24`, `numpy`, `tokenizers`, `jinja2` y `huggingface_hub`. No requiere PyTorch ni transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| LemonDecider-4B-preview-MLX-6bit | 4B | 262.144 | MLX safetensors 6-bit | Apache 2.0 + MIT | Clasificador de decisiones |
| LemonDecider-4B-preview-MLX-8bit | 4B | 262.144 | MLX safetensors 8-bit | Apache 2.0 + MIT | Clasificador de decisiones |
| LemonDecider-4B-preview-MLX-4bit | 4B | 262.144 | MLX safetensors 4-bit | Apache 2.0 + MIT | Clasificador de decisiones |
| inclusionAI/LemonDecider-4B-preview | 4B | 262.144 | safetensors BF16 | Apache 2.0 + MIT | Clasificador de decisiones |

No se dispone de información sobre modelos de terceros comparables en la búsqueda realizada.

## Limitaciones y advertencias

- Modelo exclusivamente de texto: rechaza imágenes y vídeo; los tensores visuales se han eliminado deliberadamente.
- No es generativo: no produce texto libre ni mantiene conversaciones; solo devuelve probabilidades o puntuaciones.
- Idiomas documentados limitados: la calibración cubre EN/ZH/KO; el rendimiento en otros idiomas no está verificado.
- Riesgo de calibración degradada fuera de distribución: las probabilidades son calibradas sobre los prompts de calibración, no sobre dominios arbitrarios.
- No trunca entradas: si una solicitud excede los 262.144 tokens, lanza un error, lo que exige gestión explícita en producción.
- Licencia dual: el backbone es Apache 2.0, pero los componentes del protocolo de decisión son MIT; conviene revisar `NOTICE` para cumplimiento.
- Exclusivo de Apple Silicon: el formato MLX no es portable a CUDA ni a CPU genérica sin conversión.
- Sin datos de sesgos, alucinación o robustez adversarial en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-6bit
- Modelo base: https://huggingface.co/inclusionAI/LemonDecider-4B-preview
- Variante 8-bit: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-4bit
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
