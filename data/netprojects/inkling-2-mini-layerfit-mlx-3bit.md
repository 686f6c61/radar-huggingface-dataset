# netprojects/Inkling-2-Mini-LayerFit-MLX-3bit

## Resumen

Inkling-2-Mini-LayerFit-MLX-3bit es una cuantización de precisión mixta de Inkling-2-Mini, el modelo mixto de expertos (MoE) con arquitectura en bucle de Thinking Machines, publicada por netprojects para Apple Silicon mediante la librería MLX. El modelo original tiene 26,4B parámetros con unos 3,4B activos por token, 24 capas (las doce centrales se ejecutan tres veces, lo que da 48 pasos de capa por token) y una ventana de contexto de hasta 1M de tokens con entrada de texto e imagen.

La relevancia de esta ficha radica en que permite ejecutar un MoE multimodal de 26,4B en Macs de 32 GB, algo imposible con una cuantización uniforme sin degradar gravemente la calidad. Para ello aplica LayerFit, una búsqueda de receta por capa y grupo que asigna bits y formato según el impacto medido de cada decisión sobre la salida del modelo. El resultado ocupa 14,1 GB (más 0,64 GB del borrador de decodificación especulativa DSpark) y conserva el 95,9% de coincidencia en el siguiente token con la implementación de referencia en Transformers, con una KL media de 0,0157 frente a 0,0424 de una cuantización 3-bit estándar del mismo tamaño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE en bucle (looped): 24 capas, las 12 centrales se ejecutan 3 veces (48 pasos de capa por token) |
| Parámetros totales | 26,4B (modelo base Inkling-2-Mini) |
| Parámetros activos | ~3,4B por token |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantización | 3-bit mixto con receta LayerFit; expertos enrutados de capas 0-17 en NVFP4 nativo (salvo gate/down de capa 14 y up de capa 15 en 3-bit afín, grupo 64); expertos de capas 18-23 en 3-bit afín (grupo 128); atención 8-bit (grupo 64) en capas 6, 8 y 12, 5-bit en capas 19-22, 6-bit en el resto; embeddings y capa de salida 5-bit; codificador de visión 4-bit (afín, grupo 64) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con borrador DSpark `mtp.safetensors` incluido |

## Arquitectura y entrenamiento

El modelo base es un MoE con arquitectura en bucle: 24 capas de las cuales las doce centrales se recorren tres veces, sumando 48 pasos de capa por token. Tiene 26,4B parámetros totales y unos 3,4B activos por token, e incluye entrada multimodal de texto e imagen con un codificador de visión separado. La cuantización de netprojects preserva los expertos enrutados de las capas 0 a 17 en formato NVFP4 nativo de MLX, byte a byte idénticos a los pesos publicados por Thinking Machines, excepto gate y down de la capa 14 y up de la capa 15, que pasan a 3-bit afín con grupo 64. Las capas 18 a 23 usan 3-bit afín con grupo 128.

La innovación destacable es LayerFit: en lugar de cuantizar todas las capas por igual, mide el impacto de cada elección de formato y bits en cada grupo de capas y busca la receta que minimiza la divergencia respecto al modelo original a tamaño fijo. El repositorio incluye `quant-recipe.json` con la receta completa. Además, el build incorpora el borrador de decodificación especulativa DSpark de Thinking Machines (`mtp.safetensors`, 0,64 GB) para acelerar la generación. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Entrada de imagen junto con texto (pipeline image-text-to-text) mediante el codificador de visión incluido.
- Razonamiento y matemáticas: el modelo base reporta 48/50 en GSM8K (50 preguntas) en este build, frente a 47/50 en el build 4/8-bit de menor error.
- Soporte de tool calling / function calling, verificado con MLX-VLM 0.8.1+ estándar de PyPI.
- Decodificación especulativa mediante el borrador DSpark incluido, con el runtime opcional `inkling2-mlx` v0.2.9 para decodificación más rápida.
- Integración con LM Studio y MLX-VLM sin runtime personalizado.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo gestiona conversaciones multi-turno con contexto largo (hasta 1M tokens) y tool calling usando MLX-VLM estándar, sin necesidad de servidores externos ni runtime personalizado.
- Análisis de documentos e imágenes en escritorio: al aceptar entrada image-text-to-text, puede extraer información de capturas, diagramas o documentos escaneados combinados con preguntas en texto, todo dentro de una Mac de 32 GB.
- Automatización de tareas de razonamiento matemático: con 48/50 en GSM8K en este build, es adecuado para resolver problemas aritméticos y de varios pasos en flujos de trabajo offline donde no se quiere enviar datos a la nube.
- Generación de código asistida con herramientas: el soporte de tool calling permite integrarlo en asistentes de edición que invocan funciones locales (lectura de ficheros, ejecución de comandos) mediante el protocolo de herramientas de MLX-VLM.
- Prototipado de agentes multi-paso en Apple Silicon: la combinación de contexto de 1M tokens, decodificación especulativa DSpark y tool calling permite construir agentes que mantienen estado extenso y encadenan llamadas a herramientas con latencia reducida.
- Evaluación e investigación de cuantización: el repositorio publica la receta LayerFit (`quant-recipe.json`) y métricas de KL frente a la implementación de referencia, lo que lo convierte en un caso de estudio reproducible para investigar cuantización de precisión mixta en MoE.
- Despliegue en LM Studio para uso personal o interno: al cargarse en LM Studio y MLX-VLM estándar, se puede ofrecer como modelo local de chat multimodal sin infraestructura adicional.

## Benchmarks y rendimiento

| Build | Tamaño | Mismo siguiente token que el código de Thinking Machines | KL vs su código | GSM8K (50 preguntas) | Memoria pico, prompt de 8K tokens |
|---|---|---|---|---|---|
| Inkling-2-Mini-MLX-4-8bit (menor error, 64 GB+) | 19,5 GB + 0,64 GB borrador | 98,4% | 0,0018 | 47/50 | 27,8 GB |
| **Inkling-2-Mini-LayerFit-MLX-3bit (este build)** | 14,1 GB + 0,64 GB borrador | 95,9% | 0,0157 | 48/50 | 21,4 GB |
| Inkling-2-Mini-LayerFit-MLX-2.5bit | 10,8 GB + 0,64 GB borrador | 91,0% | 0,0656 | 46/50 | 18,25 GB |
| Inkling-2-Mini-LayerFit-MLX-2bit | 9,5 GB + 0,64 GB borrador | 90,2% | 0,1066 | 47/50 | 17,05 GB |
| Inkling-2-Mini-LayerFit-MLX-4bit (recomendado) | 16,5 GB + 0,64 GB borrador | 98,6% | 0,0023 | 48/50 | 23,6 GB |

Comparación a igual tamaño (14,1 GB) frente a una cuantización 3-bit estándar:

| Build | Mismo siguiente token | KL vs código de referencia |
|---|---|---|
| 3-bit estándar, 14,1 GB | 95,5% | 0,0424 |
| LayerFit 3-bit, 14,1 GB (este build) | 95,9% | 0,0157 (63% menor) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: 14,1 GB de pesos más 0,64 GB de borrador DSpark; memoria pico medida de 21,4 GB con un prompt de 8K tokens.
- Equipo objetivo: Macs con Apple Silicon de 32 GB de memoria unificada (la descarga ocupa como máximo ~60% de la memoria del sistema, dejando margen para macOS y prompts largos).
- Cabe en GPU de consumo: sí, en Macs de 32 GB; no está pensado para GPU NVIDIA, ya que usa MLX y formatos NVFP4/afines nativos de MLX.
- Opciones de despliegue: MLX-VLM 0.8.1+ desde PyPI (tool calls incluidos), runtime opcional `inkling2-mlx` v0.2.9 para decodificación más rápida con DSpark, y LM Studio.
- Latencia y throughput: no disponibles en la información proporcionada; se menciona que la decodificación especulativa con el borrador DSpark y `inkling2-mlx` acelera la generación.
- Alternativas de menor huella: builds LayerFit de 2-bit (9,5 GB, para Macs de 16 GB) y 2,5-bit (10,8 GB, para 24 GB); para 32/48 GB con más velocidad, el build 4-bit (16,5 GB).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-LayerFit-MLX-3bit (este) | 26,4B totales / ~3,4B activos | Hasta 1M tokens | Apache 2.0 | Hugging Face, MLX-VLM, LM Studio | 14,1 GB, 95,9% de coincidencia de token, KL 0,0157, GSM8K 48/50 |
| Inkling-2-Mini-LayerFit-MLX-4bit | 26,4B totales / ~3,4B activos | Hasta 1M tokens | Apache 2.0 | Hugging Face, MLX-VLM, LM Studio | 16,5 GB, 98,6% de coincidencia, KL 0,0023, GSM8K 48/50; recomendado para 32/48 GB |
| Inkling-2-Mini-MLX-4-8bit | 26,4B totales / ~3,4B activos | Hasta 1M tokens | Apache 2.0 | Hugging Face, MLX-VLM, LM Studio | 19,5 GB, 98,4% de coincidencia, KL 0,0018, GSM8K 47/50; requiere 64 GB+ |
| Inkling-2-Mini (original, Thinking Machines) | 26,4B totales / ~3,4B activos | Hasta 1M tokens | Apache 2.0 | Hugging Face (revisión 6e7c824) | Pesos de referencia en Transformers; no es un build MLX |

No se dispone de comparativas con modelos de otras familias (por ejemplo, Qwen o Llama) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce divergencia respecto al modelo original: 95,9% de coincidencia en el siguiente token y KL media de 0,0157; no es equivalente bit a bit a los pesos de Thinking Machines.
- Los expertos enrutados de las capas 18-23 y parte de las capas 14-15 se degradan a 3-bit afín, lo que puede afectar más a tareas sensibles a esos bloques.
- El modelo está diseñado para Apple Silicon y MLX; no hay soporte documentado para CUDA, vLLM, llama.cpp ni TGI en esta información.
- El contexto de 1M tokens es teórico: con 32 GB de memoria, la memoria pico medida con 8K tokens ya es de 21,4 GB, por lo que prompts muy largos pueden no caber sin reducir el contexto efectivo.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y de los pesos NVFP4 originales.
- Riesgo de alucinación y sesgos: no hay información específica sobre sesgos conocidos ni evaluaciones de seguridad en la documentación disponible.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento multilingüe más allá de lo que reporte el modelo base.
- El repositorio fue actualizado el 29 de noviembre de 2026 con una nueva receta LayerFit v0.7 al mismo tamaño; conviene fijar la revisión para reproducibilidad.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build 4-bit LayerFit: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-4bit
- Build 2,5-bit LayerFit: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2.5bit
- Build 2-bit LayerFit: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2bit
- Build 4/8-bit: https://huggingface.co/netprojects/Inkling-2-Mini-MLX-4-8bit
- Runtime opcional inkling2-mlx: https://github.com/internet-projects/inkling2-mlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Perfil del autor (selector de builds por Mac): https://huggingface.co/netprojects
- Ejemplo de LayerFit en otro modelo: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-MLX-4bit
