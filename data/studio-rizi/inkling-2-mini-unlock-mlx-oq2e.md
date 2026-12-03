# studio-rizi/Inkling-2-Mini-Unlock-MLX-oQ2e

## Resumen

Inkling-2-Mini-Unlock-MLX-oQ2e es una conversión a formato MLX del modelo comunitario Inkling 2 Mini "Unlock", una variante abliterated (sin censura) del Inkling-2-Mini original desarrollado por Thinking Machines Lab. La conversión la firma el usuario studio-rizi y emplea la cuantización mixta oQ2e de oMLX, pensada específicamente para ejecución en Apple Silicon. El resultado es un checkpoint multimodal de tipo imagen-texto con 26.388.641.280 parámetros totales (26,4B) y 3,4B activos, empaquetado en 10,8 GB repartidos en tres shards más un draft DSpark de 0,64 GB.

La arquitectura subyacente es `inkling2_loop`, un MoE multimodal con bucles (looped) y una ventana de contexto declarada de 1M tokens. La cuantización oQ2e aplica precisión base de 2 bits afín con grupo 64 y protege tensores sensibles con mayor precisión, manteniendo los expertos enrutados de las capas 0-19 en su formato NVFP4 original. Esto permite desplegar un modelo de 26B parámetros en equipos con memoria unificada moderada, a costa de una pérdida de calidad respecto al original de 16 bits.

El interés actual del modelo reside en dos factores: por un lado, ofrece capacidades de visión y contexto muy largo en un formato optimizado para Mac; por otro, al ser una versión abliterated, sigue instrucciones que el modelo original rechaza, lo que lo hace relevante para investigación en alineación, red-teaming y desarrollos con políticas propias. La licencia es Apache 2.0, aunque se heredan las restricciones de uso aceptable del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | inkling2_loop (MoE multimodal con bucles) |
| Parametros totales | 26.388.641.280 (26,4B) |
| Parametros activos | 3,4B |
| Longitud de contexto | 1M tokens (según model card) |
| Tipos de cuantizacion | oQ2e (2 bits afín, grupo 64, mixta con protección de tensores sensibles); expertos enrutados capas 0-19 en NVFP4 |
| Idiomas soportados | en, ja |
| Licencia | Apache 2.0 (con Acceptable Use Policy del modelo base) |
| Formato de pesos | safetensors (layout oQ de oMLX; no cargable por mlx-lm estándar) |

## Arquitectura y entrenamiento

El modelo parte de `thinkingmachines/Inkling-2-Mini`, un transformer MoE multimodal con mecanismo de bucles (`inkling2_loop`) que activa 3,4B de sus 26,4B parámetros por token. La variante Unlock aplica abliteration sobre parte de los pesos de salida de atención, lo que elimina la tendencia del modelo a rechazar ciertas instrucciones. Sobre esa versión, studio-rizi realiza una recuantización a oQ2e mediante la herramienta oMLX 0.8.4: cuantización afín de 2 bits con grupo 64, ponderada por matriz de importancia (imatrix) y con protección selectiva de tensores sensibles. La calibración emplea el dataset `oqe_code_multilingual` con 577 muestras de 512 tokens en modo adaptativo.

La reconstrucción de referencia en 16 bits se verificó tensor a tensor contra el GGUF de origen: todos los tensores no-expertos son bit-idénticos y los expertos enrutados conservan el almacenamiento NVFP4/MXFP8 original. Se preserva además el draft DSpark (`mtp.safetensors`) para decodificación especulativa MTP (Lightning) en oMLX. El checkpoint incluye plantilla de chat (`chat_template.jinja`) con soporte de esfuerzo de razonamiento (thinking-effort). No se dispone de información sobre el número de tokens de entrenamiento ni la composición exacta del dataset del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto declarada de hasta 1M tokens.
- Comprensión de imágenes (VLM): 422 tensores de visión incluidos, utilizable vía oMLX o mlx-vlm.
- Razonamiento con modo de esfuerzo configurable (thinking-effort) a través de la plantilla de chat incluida.
- Decodificación especulativa MTP mediante el draft DSpark preservado, que acelera la generación en oMLX.
- Soporte bilingüe inglés y japonés.
- Comportamiento abliterated: responde a instrucciones que el modelo original rechaza.
- No hay información disponible sobre tool calling, function calling ni capacidades de agente multi-paso.

## Casos de uso

- Investigación en alineación y red-teaming: el modelo permite estudiar cómo responde un sistema sin rechazos ante prompts que el original bloquea, en entornos controlados y con políticas propias.
- Análisis de documentos largos en Mac: con contexto de hasta 1M tokens y formato MLX, se puede procesar corpus extensos o conversaciones de muchas vueltas en un portátil con memoria unificada.
- Procesamiento de imágenes con texto en local: la inclusión de tensores de visión permite describir, resumir o extraer información de capturas, diagramas o documentos escaneados sin enviar datos a la nube.
- Prototipado de asistentes privados en Apple Silicon: el checkpoint oQ2e (10,8 GB) cabe en equipos con 16-24 GB de memoria unificada, lo que facilita desplegar un asistente personal sin conexión.
- Evaluación de cuantización extrema: sirve como caso de estudio de cómo afecta la cuantización a 2 bits mixta al rendimiento de un MoE de 26B frente al original de 16 bits.
- Generación de texto en inglés y japonés para prototipos de contenido, con la advertencia de que la escritura larga tiende a cerrarse en torno a 1.000-1.500 caracteres.
- Servicio local compatible con API OpenAI: mediante `omlx serve` se expone un endpoint `/v1/chat/completions` que permite integrar el modelo en herramientas existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el repo ocupa 10,8 GB (10,1 GB en tres shards más 0,64 GB del draft DSpark); se recomienda al menos 16 GB de memoria unificada para margen de trabajo.
- Plataforma: exclusivamente Apple Silicon; el checkpoint es nativo de oMLX y no se carga con `mlx-lm` estándar.
- GPU: no aplica a GPU dedicadas (A100, H100, RTX 4090) en este formato; requiere chips Apple M-series.
- Cabe en equipos consumer Apple: Mac con M1/M2/M3/M4 y 16 GB o más de memoria unificada.
- Despliegue: oMLX 0.8.4 o superior (`omlx serve --model-dir ...`), con endpoint compatible con la API de OpenAI; también puede usarse vía mlx-vlm para la parte de visión.
- Latencia y throughput: no disponibles en la información proporcionada; la decodificación especulativa MTP con el draft DSpark está pensada para mejorar la velocidad de generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unlock-MLX-oQ2e | 26,4B totales / 3,4B activos | 1M | oQ2e (2 bits mixta) | Apache 2.0 | MLX (oMLX), Apple Silicon |
| isichan-ai/Inkling-2-Mini-Unlock-GGUF | 26,4B totales / 3,4B activos | 1M (heredado) | GGUF (varias) | Apache 2.0 | llama.cpp y derivados |
| thinkingmachines/Inkling-2-Mini | 26,4B totales / 3,4B activos | 1M | 16 bits / NVFP4 | Apache 2.0 | Original con censura |
| Modelos comparables de 2 bits en MLX | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo abliterated: elimina rechazos de seguridad del original; no debe desplegarse en servicios públicos sin mecanismos de seguridad propios.
- Se aplica la Acceptable Use Policy del modelo base; prohibido para contenido violento, armas, ataques a sistemas, abuso infantil o usos ilegales.
- Cuantización a 2 bits: pérdida de calidad esperable frente al original de 16 bits, especialmente en tareas sensibles a precisión numérica o razonamiento complejo.
- Comprensión de imágenes ligeramente reducida respecto al modelo oficial, según la propia model card.
- La escritura larga tiende a cerrarse en torno a 1.000-1.500 caracteres en lugar de continuar.
- Solo inglés y japonés declarados; el rendimiento en castellano no está garantizado.
- Requiere oMLX 0.8.4 o superior; no es compatible con `mlx-lm` estándar, lo que limita la portabilidad.
- Riesgo de alucinación inherente a los modelos generativos, agravado por la cuantización agresiva.
- Conversión no oficial de la comunidad; no afiliada a Thinking Machines Lab, isichan-ai ni Unsloth.
- Sesgos específicos: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/studio-rizi/Inkling-2-Mini-Unlock-MLX-oQ2e
- Modelo base GGUF: https://huggingface.co/isichan-ai/Inkling-2-Mini-Unlock-GGUF
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio oMLX: https://github.com/jundot/omlx
- Perfil del autor de la abliteration: https://huggingface.co/isichan-ai
- Perfil de Thinking Machines Lab: https://huggingface.co/thinkingmachines
- Perfil de Unsloth: https://huggingface.co/unsloth
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
