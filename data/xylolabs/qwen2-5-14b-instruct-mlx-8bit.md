# Xylolabs/Qwen2.5-14B-Instruct-MLX-8bit

## Resumen

Qwen2.5-14B-Instruct-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo Qwen2.5-14B-Instruct de Alibaba Qwen, publicada por Xylolabs. El modelo base es un transformer decoder-only denso de 14.770.033.664 parámetros (14,77 mil millones) entrenado por Qwen para instrucciones y conversación, con licencia Apache 2.0. Esta versión concreta no es un modelo nuevo: es un artefacto de pesos cuantizados pensado para ejecutarse de forma nativa en Apple Silicon mediante la librería MLX de Apple.

El problema que resuelve es el de hacer viable un modelo de 14B en hardware de consumo con memoria unificada. Los pesos BF16 originales ocuparían unos 29,5 GB; esta cuantización de 8 bits reduce el repositorio a 15,69 GB, lo que permite cargarlo en equipos con 24 GB de memoria unificada (con contexto limitado a 8K) o con 36 GB o más (hasta 32K de contexto). Frente a la alternativa de 4 bits del mismo autor, esta versión de 8 bits preserva mucho mejor la distribución de salida del modelo original.

La relevancia es doble: por un lado, demuestra una cuantización afinada con calibración Hessiana (OBS) y evaluación de divergencia KL contra la referencia BF16, con métricas publicadas; por otro, ofrece una ruta de despliegue local en macOS sin GPU dedicada. El modelo base Qwen2.5-14B-Instruct es conocido por su soporte de contexto largo (hasta 131.072 tokens en la versión original), generación de JSON estructurado y tool calling, capacidades que esta ficha detalla a partir de la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2), cuantizado en MLX |
| Parámetros totales | 14.770.033.664 (14,77 mil millones) |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en configuraciones de 36 GB o más; 8.192 tokens en equipos de 24 GB (según model card). El modelo base soporta hasta 131.072 tokens, pero esta cuantización documenta 32K |
| Tipos de cuantización | 8 bits afín con grupo de tamaño 64 (g=64), normas, escalas y sesgos en BF16. Existe una variante del mismo autor en 4 bits (OBS) |
| Idiomas soportados | no disponible en la información proporcionada (el modelo base Qwen2.5 es multilingüe, pero la model card no lo detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`), no GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-14B-Instruct original: un transformer decoder-only denso con atención por ventanas deslizantes combinada con atención completa según la configuración de Qwen2, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El modelo base fue entrenado por Qwen con un corpus multilingüe de gran escala (se reportan 18 billones de tokens para la familia Qwen2.5) y posteriormente ajustado por instrucciones y preferencias; la model card de esta cuantización no reproduce esos detalles.

La contribución de Xylolabs es exclusivamente de cuantización. Los pesos se comprimen a 8 bits con cuantización afín por grupos de 64 elementos, manteniendo normas, escalas y sesgos en BF16 para no degradar la estabilidad numérica. La calibración emplea una aproximación Hessiana tipo OBS (Optimal Brain Surgeon), según se indica en las notas de actualización, y la evaluación se realiza midiendo divergencia KL media y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y un corpus de prosa reservado. No hay entrenamiento adicional, RLHF ni modificación arquitectónica respecto al modelo base.

## Capacidades

- Generación de texto y conversación multi-turno en formato instructivo (chat template de Qwen2.5).
- Razonamiento y resolución de problemas de matemáticas y lógica, heredados del modelo base.
- Generación y explicación de código en múltiples lenguajes, con soporte de rellenado y completado.
- Generación de JSON estructurado y salidas con formato controlado.
- Tool calling y function calling, con soporte de agentes y razonamiento multi-paso en el modelo base.
- Capacidades multilingües (el modelo base Qwen2.5 cubre decenas de idiomas, aunque esta model card no las enumera).
- Ejecución local en Apple Silicon mediante MLX, sin dependencia de CUDA ni de servicios en la nube.
- No se documenta visión, audio ni modo de razonamiento extendido (thinking) en esta cuantización.

## Casos de uso

- Asistente de desarrollo en local para macOS: un desarrollador puede cargar el modelo con `mlx_lm.generate` o `mlx_lm.server` en un MacBook Pro de 36 GB o más y usarlo como copiloto de código sin enviar datos a terceros, aprovechando los 32K de contexto para incluir varios ficheros de un repositorio.
- Automatización de atención al cliente con datos sensibles: al ejecutarse íntegramente en el equipo, permite procesar conversaciones multi-turno con contexto de hasta 32K tokens sin salir del perímetro de la organización, útil en sectores regulados.
- Extracción de información estructurada: la capacidad del modelo base para generar JSON válido permite construir pipelines de parsing de documentos, clasificación y normalización de entidades ejecutados localmente en un Mac mini de 24 GB con contexto de 8K.
- Prototipado rápido de agentes con tool calling: el modelo puede orquestar llamadas a funciones en flujos multi-paso, lo que facilita validar diseños de agentes en un portátil antes de migrar a infraestructura con GPU.
- Análisis y resumen de documentación técnica larga: con 32K de contexto y buena fidelidad de cuantización (98,16% de acuerdo top-1 en el corpus reservado), es adecuado para resumir manuales, actas o informes de decenas de páginas.
- Educación y experimentación en investigación: al ser una cuantización con métricas de divergencia KL publicadas, sirve como caso de estudio reproducible de cómo afecta la cuantización de 8 bits a un modelo de 14B, comparándola con la variante de 4 bits del mismo autor.
- Despliegue de un servidor de inferencia local para equipos pequeños: mediante `mlx_lm.server` se puede exponer una API compatible con OpenAI en la red local, suficiente para uso interno de un equipo de pocas personas.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización (no benchmarks de tareas como MMLU o HumanEval) frente a la referencia BF16:

| Cuantización | Tamaño | KL WikiText-2 | Top-1 WikiText-2 | KL corpus reservado | Top-1 corpus reservado |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 15,69 GB | 0,001753 | 97,45% | 0,000887 | 98,16% |
| Xylolabs MLX 4-bit (OBS) | 8,54 GB | 0,070046 | 90,07% | 0,020581 | 94,17% |

La lectura principal es que la versión de 8 bits reduce la divergencia KL en más de un orden de magnitud respecto a la de 4 bits y eleva el acuerdo top-1 del 90,07% al 97,45% en WikiText-2. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible; los valores del modelo base Qwen2.5-14B-Instruct no se reproducen aquí para no atribuir cifras no verificadas a esta cuantización.

## Requisitos de hardware

- VRAM/memoria unificada: 15,69 GB de pesos; con 24 GB de memoria unificada cabe con contexto de 8K; con 36 GB o más se alcanzan 32K de contexto.
- Equipos recomendados según la model card: MacBook Pro o Mac mini con 24 GB (8K), MacBook Pro con 36 GB (32K), MacBook Pro o Mac mini con 48 GB (32K), MacBook Pro o Mac Studio con 64 GB (32K), Mac Studio con 128 GB (32K) y Mac Studio Ultra con 256 GB (32K).
- GPU: el modelo está empaquetado para MLX y Apple Silicon; no se documenta soporte para GPU NVIDIA (A100, H100, RTX 4090) en esta distribución concreta.
- Cabe en GPU de consumo con memoria unificada de 24 GB o más (Mac mini M4 Pro, MacBook Pro M4 Pro y superiores). No cabe en equipos Apple Silicon de 16 GB.
- Despliegue: `mlx_lm` (comandos `mlx_lm.generate` y `mlx_lm.server`). No se distribuye en GGUF, por lo que no es compatible directamente con llama.cpp ni Ollama sin conversión previa.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tamaño de pesos | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-MLX-8bit | 14,77B | 32K (8K en 24 GB) | 15,69 GB | Apache 2.0 | Hugging Face, librería MLX |
| Xylolabs/Qwen2.5-14B-Instruct-MLX-4bit | 14,77B | no disponible | 8,54 GB | Apache 2.0 | Hugging Face, librería MLX |
| Qwen/Qwen2.5-14B-Instruct (BF16) | 14,77B | 131.072 tokens (modelo base) | ~29,5 GB | Apache 2.0 | Hugging Face, transformers |

La comparación más directa es con la variante de 4 bits del mismo autor: ocupa casi la mitad de memoria (8,54 GB frente a 15,69 GB) pero degrada notablemente la fidelidad (top-1 del 90,07% frente al 97,45% en WikiText-2), por lo que la de 8 bits es preferible cuando la memoria lo permite. Frente al BF16 original, esta versión sacrifica una fracción pequeña de fidelidad a cambio de reducir el peso a la mitad y habilitar equipos de 24 GB. No se dispone de datos comparativos con otras cuantizaciones de terceros en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon a través de MLX; no es utilizable directamente en GPU NVIDIA ni en CPU x86 sin conversión, lo que limita su portabilidad en producción.
- La cuantización introduce una degradación medible: 97,45% de acuerdo top-1 en WikiText-2 implica que aproximadamente 1 de cada 40 tokens difiere del modelo BF16, con impacto potencial en tareas de alta precisión.
- El contexto documentado para esta cuantización es de 32K, inferior a los 131.072 tokens del modelo base; en equipos de 24 GB se reduce a 8K.
- Riesgo de alucinación inherente a los modelos de lenguaje de 14B, especialmente en dominios especializados y con contextos largos; no se han publicado evaluaciones de veracidad para esta cuantización.
- Sesgos: no se documentan evaluaciones de sesgo en la model card; se heredan los del modelo base Qwen2.5, entrenado con datos web multilingües.
- La model card no enumera los idiomas soportados, aunque el modelo base es multilingüe; conviene validar el rendimiento en castellano antes de usarlo en producción.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen2.5-14B-Instruct y las licencias de las dependencias de MLX.
- El repositorio tiene muy poca tracción (61 descargas, 0 likes) y fue publicado en diciembre de 2026; no hay evidencia de mantenimiento a largo plazo ni de comunidad que reporte problemas.
- No se ofrecen garantías de latencia ni throughput; el rendimiento depende del chip Apple concreto y del contexto utilizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-MLX-8bit
- Variante de 4 bits del mismo autor: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de MLX: https://github.com/ml-explore/mlx
- Documentación de MLX-LM: https://github.com/ml-explore/mlx-lm
