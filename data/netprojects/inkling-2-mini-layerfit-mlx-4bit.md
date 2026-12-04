# netprojects/Inkling-2-Mini-LayerFit-MLX-4bit

## Resumen

Inkling-2-Mini-LayerFit-MLX-4bit es una cuantización de 4 bits del modelo Inkling-2-Mini de Thinking Machines, adaptada específicamente para ejecutarse en Apple Silicon mediante la librería MLX. El modelo original es un mixture-of-experts (MoE) con 26.400 millones de parámetros totales y aproximadamente 3.400 millones activos por token, con capacidad de entrada de texto e imagen y una ventana de contexto de hasta 1 millón de tokens. Esta versión, publicada por netprojects, emplea una receta de cuantización por capas denominada LayerFit, que asigna distintos formatos y precisiones a cada grupo de capas según su sensibilidad medida.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de gran tamaño en hardware de consumo de Apple, concretamente en Macs con 32 o 48 GB de memoria unificada, manteniendo una fidelidad alta respecto a los pesos originales. El build ocupa 16,5 GB más 0,64 GB del borrador de decodificación especulativa DSpark, y conserva intactos los expertos enrutados de las capas 0 a 19 en formato NVFP4 original, sin error adicional de cuantización.

La arquitectura subyacente es un MoE con bucles (looped MoE): 24 capas, de las cuales las doce centrales se ejecutan tres veces, resultando en 48 pasadas de capa por token. Esta versión integra el codificador de visión y el borrador de decodificación especulativa, y funciona con mlx-vlm estándar sin necesidad de un runtime personalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) con bucles, transformer multimodal (texto e imagen) |
| Parametros totales | 26.388.641.280 (26,4B) |
| Parametros activos | Aproximadamente 3,4B por token |
| Longitud de contexto | Hasta 1.000.000 de tokens |
| Tipos de cuantizacion | 4 bits por capa con receta mixta: expertos NVFP4 nativos (capas 0-19), expertos afines de 5 o 6 bits (capas 20-23), atención, embeddings y capa de salida en 8 bits, codificador de visión en 4 bits (grupo 64) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), más `mtp.safetensors` para el borrador DSpark |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un mixture-of-experts con 24 capas, de las cuales las doce intermedias se reutilizan tres veces, dando lugar a 48 pasadas de capa por token. Cuenta con 26,4B de parámetros totales y unos 3,4B activos por token, e incorpora un codificador de visión para entrada image-text-to-text. La ventana de contexto alcanza 1 millón de tokens. El modelo incluye un mecanismo de decodificación especulativa denominado DSpark, cuyo borrador se distribuye como archivo separado (`mtp.safetensors`).

Esta cuantización concreta aplica la receta LayerFit, que mide la sensibilidad de cada parte de cada capa y busca la combinación de formatos y bits que minimiza la divergencia respecto al modelo original a un tamaño fijo. Los expertos enrutados de las capas 0 a 19 se mantienen byte a byte en su formato NVFP4 original, sin recuantizar. Los expertos de las capas 20 a 23, publicados originalmente en MXFP8 de 8 bits, se convierten a 5 o 6 bits afines con grupo 64. La atención, los embeddings y la capa de salida se cuantizan a 8 bits, y el codificador de visión a 4 bits. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las técnicas de alineación empleadas (RLHF, DPO) en la información proporcionada.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno con contexto de hasta 1 millón de tokens.
- Entrada multimodal de texto e imagen gracias al codificador de visión incluido.
- Soporte de tool calling y function calling mediante la integración con inkling2-mlx, compatible con el formato OpenAI de llamadas a herramientas.
- Decodificación especulativa con el borrador DSpark incluido, orientada a reducir la latencia de generación.
- Capacidades multilingües: no disponible en la información proporcionada.
- Razonamiento en varios pasos y uso como agente: no confirmado explícitamente en la información disponible, aunque el contexto largo y el soporte de herramientas lo hacen viable.

## Casos de uso

- Asistente conversacional local en Mac: el modelo gestiona diálogos multi-turno con contexto muy largo (hasta 1M de tokens) en hardware Apple Silicon, adecuado para sesiones prolongadas con historial extenso sin truncamiento.
- Análisis de documentos e imágenes: al aceptar entrada image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con instrucciones textuales, útil para tareas de extracción y descripción.
- Automatización con herramientas en flujos locales: el soporte de tool calling vía inkling2-mlx permite integrarlo en asistentes que invocan funciones externas, como consultas a APIs o ejecución de comandos, sin salir del entorno local.
- Desarrollo y prototipado en Mac: al funcionar con mlx-vlm estándar y LM Studio, sirve para probar pipelines multimodales y de agentes en equipos de desarrollo antes de desplegar en infraestructura mayor.
- Investigación sobre cuantización: la receta LayerFit y el archivo `quant-recipe.json` permiten estudiar el impacto de distintas precisiones por capa comparando con el modelo original, con métricas de KL y coincidencia de siguiente token publicadas.
- Generación de código y matemáticas asistida: los resultados de GSM8K (48/50 en este build) indican un rendimiento sólido en razonamiento aritmético, aprovechable en asistentes de resolución de problemas dentro de entornos locales.
- Procesamiento de contextos extensos en local: tareas como resumen de documentación técnica extensa o análisis de repositorios completos se benefician de la ventana de 1M de tokens sin depender de servicios en la nube.

## Benchmarks y rendimiento

| Build | Tamano | Mismo siguiente token que el codigo de Thinking Machines | KL vs su codigo | GSM8K (50 preguntas) | Memoria pico, prompt de 8K tokens |
|---|---|---|---|---|---|
| 4/8-bit (menor error, 64 GB+) | 19,5 GB + 0,64 GB | 98,4% | 0,0018 | 47/50 | 27,8 GB |
| 3-bit | 14,1 GB + 0,64 GB | 95,9% | 0,0157 | 48/50 | 21,4 GB |
| 2,5-bit | 10,8 GB + 0,64 GB | 91,0% | 0,0656 | 46/50 | 18,25 GB |
| 2-bit (para 16 GB) | 9,5 GB + 0,64 GB | 90,2% | 0,1066 | 47/50 | 17,05 GB |
| **4-bit (este build)** | **16,5 GB + 0,64 GB** | **98,6%** | **0,0023** | **48/50** | **23,6 GB** |

Comparación a igual tamaño (16,5 GB) frente a una cuantización de 4 bits convencional:

| Inkling 2 Mini, mismo tamano | Mismo siguiente token | KL vs su codigo |
|---|---|---|
| 4-bit plano, 16,5 GB | 95,9% | 0,0291 |
| LayerFit 4-bit, 16,5 GB (este build) | 98,6% | 0,0023 (92% menor) |

## Requisitos de hardware

- VRAM equivalente: 16,5 GB de pesos más 0,64 GB del borrador DSpark; memoria pico de 23,6 GB con un prompt de 8K tokens.
- Mac recomendados: 32 GB y 48 GB de memoria unificada (build más rápido); 64 GB o más para el build 4/8-bit de menor error.
- Cabe en GPU de consumo Apple Silicon con 32 GB o más; para Macs de 16 GB existe el build de 2 bits (9,5 GB) como opción ajustada.
- Opciones de despliegue: mlx-vlm estándar (rama main y próxima release), LM Studio, e integración con inkling2-mlx para tool calls en formato OpenAI.
- No se dispone de datos de latencia ni throughput en la información proporcionada, más allá de la decodificación especulativa con DSpark orientada a reducir la latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-LayerFit-MLX-4bit (este) | 26,4B totales, ~3,4B activos | 1M tokens | Apache 2.0 | Hugging Face, formato MLX | Cuantización LayerFit 4-bit, multimodal, para Apple Silicon |
| Inkling-2-Mini-MLX-4-8bit | 26,4B totales, ~3,4B activos | 1M tokens | Apache 2.0 | Hugging Face, formato MLX | Mismo modelo base, menor error (KL 0,0018), requiere 64 GB+ |
| Inkling-2-Mini-LayerFit-MLX-3bit | 26,4B totales, ~3,4B activos | 1M tokens | Apache 2.0 | Hugging Face, formato MLX | Mismo modelo base, 14,1 GB, mayor divergencia (KL 0,0157) |

No se dispone de información sobre modelos de otros fabricantes comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La receta LayerFit introduce una divergencia respecto al modelo original (KL medio de 0,0023 y 98,6% de coincidencia en el siguiente token), por lo que no es una copia exacta de los pesos de Thinking Machines.
- Los expertos de las capas 20 a 23 se recuantizan de MXFP8 a 5 o 6 bits, lo que añade error en esas capas concretas.
- Los sesgos conocidos del modelo base no se detallan en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas en esta build.
- Idiomas soportados no disponibles: conviene validar el comportamiento en castellano antes de usarlo en producción.
- El uso comercial está permitido por la licencia Apache 2.0, pero debe verificarse que el modelo base mantiene la misma licencia en su versión original.
- El rendimiento depende del hardware: en Macs de 16 GB solo es viable el build de 2 bits, con mayor pérdida de fidelidad.
- La memoria pico con prompts largos (23,6 GB con 8K tokens) puede requerir ajustar el límite de memoria del GPU (`iogpu.wired_limit_mb`) en equipos de 32 GB.

## Enlaces

- Hugging Face (este build): https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build 4/8-bit: https://huggingface.co/netprojects/Inkling-2-Mini-MLX-4-8bit
- Build 3-bit: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-3bit
- Build 2,5-bit: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2.5bit
- Build 2-bit: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2bit
- Repositorio inkling2-mlx: https://github.com/internet-projects/inkling2-mlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Perfil del autor: https://huggingface.co/netprojects
