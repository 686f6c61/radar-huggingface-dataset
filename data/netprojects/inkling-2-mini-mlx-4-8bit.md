# netprojects/Inkling-2-Mini-MLX-4-8bit

## Resumen
Inkling-2-Mini-MLX-4-8bit es una conversión a MLX del modelo Thinking Machines Inkling-2-Mini, un transformador de mezcla de expertos (MoE) con arquitectura de capas en bucle ("looped"), diseñada para ejecutarse en Apple Silicon. El modelo original tiene 26,4B de parámetros totales con aproximadamente 3,4B activos por token, 24 capas (de las cuales las doce centrales se ejecutan tres veces, resultando en 48 pasadas de capa por token) y una ventana de contexto de hasta 1M de tokens. Recibe entrada de texto e imagen.

Esta versión concreta, producida por netprojects, mantiene los expertos enrutados exactamente como los publicó Thinking Machines: 4-bit NVFP4 en las capas 0-19 y 8-bit MXFP8 en las capas 20-23, reempaquetados a los formatos nativos nvfp4/mxfp8 de MLX sin modificar los valores. La atención, los embeddings, la capa de salida y el codificador de visión permanecen en bf16 original. El repositorio ocupa 20,2 GB (19,5 GB de pesos más 0,64 GB del borrador de decodificación especulativa DSpark).

Es relevante porque ofrece una cuantización prácticamente sin pérdida (98,4% de coincidencia en el siguiente token respecto a la implementación de referencia en Transformers, KL de 0,0018) y soporta tool calling y entrada multimodal en equipos Mac con 64 GB de memoria unificada o más, usando MLX-VLM estándar desde PyPI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas en bucle (looped MoE); 24 capas, las 12 centrales repetidas 3 veces (48 pasadas por token) |
| Parametros totales | 26,4B |
| Parametros activos | ~3,4B por token |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | 4-bit NVFP4 (capas 0-19) y 8-bit MXFP8 (capas 20-23) en expertos enrutados; bf16 en atención, embeddings, capa de salida y codificador de visión |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), más borrador DSpark en `mtp.safetensors` |

## Arquitectura y entrenamiento
Inkling 2 Mini es un modelo de mezcla de expertos con una innovación estructural clave: las doce capas centrales de las 24 totales se ejecutan tres veces por token, lo que da lugar a 48 pasadas de capa por token. Esto aumenta la profundidad efectiva de cómputo sin incrementar el número de parámetros almacenados. El modelo combina entrada de texto e imagen mediante un codificador de visión que, en esta conversión MLX, se mantiene en bf16.

La cuantización de esta versión es de tipo "lossless" en la práctica: los expertos enrutados conservan la precisión original de publicación (4-bit NVFP4 en capas 0-19, 8-bit MXFP8 en capas 20-23) reempaquetados a formatos nativos de MLX sin alterar valores. Incluye el borrador de decodificación especulativa DSpark (`mtp.safetensors`, 0,64 GB), que acelera la generación manteniendo la salida greedy del modelo (salvo empates cercanos). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades
- Generación de texto y razonamiento con control explícito del esfuerzo de razonamiento mediante el parámetro `reasoning_effort` del chat template: `none`, `minimal`, `low`, `medium`, `high` (por defecto), `xhigh`, `max`, o un valor numérico entre 0.0 y 0.99. El modelo utiliza etiquetas think internas.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`): puede analizar capturas de pantalla, imágenes y preguntas sobre ellas.
- Soporte de tool calling / function calling, según la model card ("tool calls included").
- Decodificación especulativa mediante el borrador DSpark incluido (`mtp.safetensors`), con soporte en MLX-VLM estándar o en la librería `inkling2-mlx`.
- Contexto extendido de hasta 1M tokens, adecuado para documentos largos y conversaciones multi-turno extensas.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso
- **Atención al cliente automatizada**: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, manteniendo el historial completo de la interacción sin truncar. El control de `reasoning_effort` permite ajustar latencia y profundidad según la complejidad de la consulta.
- **Análisis de capturas de pantalla y documentación técnica**: con entrada de imagen, puede interpretar capturas de terminal, interfaces de usuario o diagramas y responder preguntas concretas ("¿qué error muestra esta terminal?"). Útil en soporte técnico y documentación.
- **Agentes con tool calling**: el soporte de function calling permite integrar el modelo en flujos de agentes que invocan APIs, consultan bases de datos o ejecutan acciones encadenadas en varios pasos.
- **Razonamiento matemático y resolución de problemas**: en la evaluación GSM8K (50 preguntas) de esta build obtiene 47/50 aciertos, lo que lo hace adecuado para tareas de cálculo y razonamiento estructurado en local.
- **Asistente de desarrollo en Mac**: con MLX-VLM y el borrador DSpark, alcanza 64 tok/s en decodificación plana con prompt de 1K tokens en un M5 Max (frente a 36 tok/s con MLX-VLM estándar), lo que permite usarlo como asistente de código interactivo en local sin depender de la nube.
- **Procesamiento de documentos extensos**: la ventana de 1M tokens permite resumir, extraer información o responder preguntas sobre libros, informes o bases de código completas en una sola pasada.
- **Despliegue privado en Apple Silicon**: al ejecutarse íntegramente en local con MLX, es adecuado para entornos donde los datos no pueden salir del dispositivo (sanidad, legal, finanzas) en equipos Mac con 64 GB o más.

## Benchmarks y rendimiento

| Build | Tamano | Coincidencia siguiente token vs código de Thinking Machines | KL vs su código | GSM8K (50 preguntas) | Memoria pico, prompt 8K |
|---|---|---|---|---|---|
| Inkling-2-Mini-MLX-4-8bit (esta build) | 19,5 GB + 0,64 GB draft | 98,4% | 0,0018 | 47/50 | 27,8 GB |
| Inkling-2-Mini-LayerFit-MLX-3bit | 14,1 GB + 0,64 GB draft | 95,9% | 0,0157 | 48/50 | 21,4 GB |
| Inkling-2-Mini-LayerFit-MLX-2.5bit | 10,8 GB + 0,64 GB draft | 91,0% | 0,0656 | 46/50 | 18,25 GB |
| Inkling-2-Mini-LayerFit-MLX-2bit | 9,5 GB + 0,64 GB draft | 90,2% | 0,1066 | 47/50 | 17,05 GB |
| Inkling-2-Mini-LayerFit-MLX-4bit | 16,5 GB + 0,64 GB draft | 98,6% | 0,0023 | 48/50 | 23,6 GB |

Rendimiento de decodificación medido en un M5 Max (17 de diciembre de 2026): 64 tok/s con `inkling2-mlx` v0.2.9 frente a 36 tok/s con MLX-VLM 0.8.5 estándar con prompt de 1K tokens; 58 frente a 40 tok/s con prompt de 16K tokens.

## Requisitos de hardware
- **VRAM/memoria unificada estimada**: esta build requiere 64 GB o más de memoria unificada en Mac. Memoria pico medida con prompt de 8K tokens: 27,8 GB. El tamaño en disco es de 19,5 GB más 0,64 GB del borrador.
- **GPU recomendadas**: Apple Silicon con 64 GB o más (M-series Pro/Max/Ultra). Para equipos con menos memoria existen builds alternativas: 4-bit (32-48 GB, 16,5 GB), 3-bit (32 GB, 14,1 GB), 2.5-bit (24 GB, 10,8 GB) y 2-bit (16 GB, 9,5 GB).
- **Cabe en GPU consumer**: sí, en Mac con Apple Silicon; no está orientado a GPUs NVIDIA/AMD (formato MLX). Para 16 GB se recomienda la build 2-bit con `sudo sysctl iogpu.wired_limit_mb=12800` y prompts cortos.
- **Opciones de despliegue**: MLX-VLM 0.8.1 o superior desde PyPI (Python 3.10+), o `inkling2-mlx` v0.2.9 (MLX-VLM con kernels específicos de Inkling y DFlash2). Compatible con LM Studio según las etiquetas del repositorio.
- **Latencia y throughput**: 64 tok/s en decodificación plana con `inkling2-mlx` en M5 Max (prompt 1K), 58 tok/s con prompt 16K; con MLX-VLM estándar, 36 y 40 tok/s respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-MLX-4-8bit (esta build) | 26,4B totales / ~3,4B activos | Hasta 1M tokens | Apache 2.0 | Hugging Face, MLX para Apple Silicon |
| Inkling-2-Mini-LayerFit-MLX-4bit | 26,4B totales / ~3,4B activos | Hasta 1M tokens | Apache 2.0 | Hugging Face, MLX (16,5 GB, recomendada para 32-48 GB) |
| Inkling-2-Mini-LayerFit-MLX-3bit | 26,4B totales / ~3,4B activos | Hasta 1M tokens | Apache 2.0 | Hugging Face, MLX (14,1 GB) |
| thinkingmachines/Inkling-2-Mini (original) | 26,4B totales / ~3,4B activos | Hasta 1M tokens | Apache 2.0 | Hugging Face, Transformers |

No se dispone de datos de benchmarks comparativos frente a modelos de otras familias (por ejemplo, Llama, Qwen o Mistral) en la información proporcionada.

## Limitaciones y advertencias
- **Bucles de razonamiento**: Thinking Machines advierte de que el modelo puede razonar en exceso incluso con `reasoning_effort="none"` y quedarse atrapado en bucles largos de razonamiento; es necesario fijar `max_tokens`.
- **Riesgo de alucinación**: no se han publicado tasas de alucinación; como todo modelo generativo, puede producir contenido incorrecto, especialmente en tareas factuales.
- **Idiomas**: no se dispone de información sobre los idiomas soportados; la evaluación y el uso documentado están en inglés.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base original.
- **Compatibilidad de pesos**: los archivos de pesos se actualizaron el 21 de noviembre de 2026 para renombrar los tensores de las puertas del bucle (los valores no cambian); si se descargó la build antes de esa fecha, hay que volver a descargarla.
- **Dependencia de Apple Silicon**: esta build usa formato MLX y no es ejecutable en GPUs NVIDIA/AMD sin reconversión.
- **Memoria**: en Mac de 64 GB, la memoria pico con prompt de 8K es de 27,8 GB, lo que deja margen limitado para prompts muy largos o aplicaciones concurrentes.
- **Decodificación especulativa**: el borrador DSpark mantiene la salida greedy del modelo salvo en empates cercanos, por lo que en casos límite la salida puede diferir ligeramente de la generación sin borrador.
- **Cuantización**: aunque esta build es prácticamente sin pérdida (98,4% de coincidencia de siguiente token), no es idéntica al modelo original en bf16.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-MLX-4-8bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Librería `inkling2-mlx`: https://github.com/internet-projects/inkling2-mlx
- Build 4-bit recomendada: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-4bit
- Build 3-bit: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-3bit
- Build 2.5-bit: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2.5bit
- Build 2-bit: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2bit
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
