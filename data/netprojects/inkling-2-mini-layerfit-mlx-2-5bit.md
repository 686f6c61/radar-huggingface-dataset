# netprojects/Inkling-2-Mini-LayerFit-MLX-2.5bit

## Resumen

Inkling 2 Mini LayerFit MLX 2.5-bit es una cuantización mixta de precisión del modelo Thinking Machines Inkling-2-Mini, publicada por NetProjects para ejecutarse en Apple Silicon mediante MLX. El modelo original es un mixture-of-experts (MoE) en bucle de 26,4B parámetros totales y aproximadamente 3,4B activos por token, con 24 capas de las cuales las doce centrales se ejecutan tres veces (48 pasadas de capa por token), entrada de texto e imagen y hasta 1M tokens de contexto. Esta versión reduce el peso a 10,8 GB (más 0,64 GB del borrador de decodificación especulativa DSpark) mediante una receta de cuantización afín por capas denominada LayerFit.

La relevancia de esta ficha reside en que permite ejecutar un MoE multimodal de 26,4B con contexto de 1M tokens en Macs de 24 GB de memoria unificada, algo imposible con las versiones de mayor precisión del mismo modelo. La receta LayerFit asigna bits y tamaños de grupo de forma diferenciada por capa, buscando minimizar la divergencia respecto al modelo original a un tamaño fijo; el autor reporta una KL media de 0,0656 frente a 0,1899 de una cuantización 2,5-bit uniforme del mismo tamaño.

El paquete incluye el codificador de visión del modelo base, el borrador DSpark para decodificación especulativa y compatibilidad con MLX-VLM 0.8.1+ estándar, incluyendo tool calling. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de capas (inkling2_loop), multimodal texto-imagen |
| Parámetros totales | 26,4B (modelo base); tamaño de repo 11,4 GB |
| Parámetros activos | ~3,4B por token |
| Longitud de contexto | Hasta 1M tokens (según model card del base) |
| Tipos de cuantización | MLX affine mixta por capas (LayerFit): expertos enrutados 3-bit (grupo 128), expertos 2-bit en capas 18-19, atención 6/5/4-bit según capa, embeddings 3-bit, capa de salida 4-bit, codificador de visión 2-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), más `mtp.safetensors` (borrador DSpark) |
| Librería | mlx (MLX-VLM 0.8.1+), compatible con LM Studio |
| Pipeline | image-text-to-text |
| Tamaño de pesos | 10,8 GB + 0,64 GB borrador |
| Decodificación especulativa | Sí, borrador DSpark incluido |

## Arquitectura y entrenamiento

El modelo base es un mixture-of-experts con 24 capas, de las cuales las doce centrales se ejecutan tres veces por token, resultando en 48 pasadas de capa. Tiene 26,4B parámetros totales y unos 3,4B activos por token. Es multimodal: acepta texto e imagen y produce texto. El autor del base no detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La cuantización LayerFit es la innovación técnica de esta ficha. En lugar de aplicar la misma precisión a todas las capas, mide el impacto de cada elección de bits y tamaño de grupo sobre la salida del modelo y busca la receta que minimiza la divergencia a un tamaño fijo. Los expertos enrutados se recuantizan desde sus valores NVFP4/MXFP8 originales: 3-bit (grupo 128) en capas 0-17 y 20-23, con las proyecciones gate de la capa 14 en 2-bit; en capas 18-19 los expertos son 2-bit (grupo 128) con proyecciones down en 3-bit. La atención usa 6-bit (grupo 64) en capas 6-8 y 12, 5-bit (grupo 64) en el resto de capas 0-17, y 4-bit (grupo 128) en capas 18-23. Los embeddings son 3-bit (grupo 128), la capa de salida 4-bit (grupo 64) y el codificador de visión 2-bit (grupo 128). La receta completa está en `quant-recipe.json` del repositorio.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso.
- Entrada de imagen y texto (image-text-to-text) mediante codificador de visión incluido, aunque cuantizado a 2-bit.
- Soporte de tool calling / function calling con MLX-VLM 0.8.1+ estándar.
- Decodificación especulativa mediante el borrador DSpark incluido (`mtp.safetensors`).
- Contexto de hasta 1M tokens en el modelo base, útil para documentos largos y conversaciones extensas.
- Capacidades de matemáticas y código evidenciadas por la evaluación GSM8K (46/50 en esta build).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac de 24 GB: el modelo cabe con 10,8 GB de pesos y deja margen para macOS y prompts de varios miles de tokens, permitiendo conversaciones multi-turno sin conexión a la nube.
- Análisis de documentos largos: con hasta 1M tokens de contexto en el base, se pueden ingerir contratos, informes o codebases completos y hacer preguntas sobre ellos en una sola pasada.
- Preguntas y respuestas sobre imágenes: el codificador de visión incluido permite describir capturas, diagramas o fotos; conviene validar la exactitud por la cuantización 2-bit del encoder.
- Automatización con tool calling: integrable en flujos que llamen a APIs o funciones mediante function calling en MLX-VLM, útil para agentes locales que consultan calendarios, bases de datos o servicios web.
- Generación asistida de código en entornos de desarrollo: con 3,4B parámetros activos por token, la latencia es contenida y el modelo puede usarse como autocompletado o explicación de código en un IDE local.
- Razonamiento matemático y resolución de problemas: el rendimiento en GSM8K (46/50) lo hace adecuado para asistencia en ejercicios y comprobaciones aritméticas, con verificación humana en producción.
- Prototipado de agentes multi-paso: la combinación de contexto largo, tool calling y decodificación especulativa permite construir agentes que planifiquen y ejecuten tareas en local antes de migrar a infraestructura mayor.
- Evaluación de cuantizaciones: investigadores pueden comparar esta build LayerFit 2.5-bit con las versiones 2-bit, 3-bit, 4-bit y 4/8-bit del mismo autor para estudiar el compromiso precisión-tamaño.

## Benchmarks y rendimiento

Datos reportados por el autor de la cuantización (no del modelo base):

| Build | Tamaño | Mismo siguiente token que el código de Thinking Machines | KL vs su código | GSM8K (50 preguntas) | Memoria pico, prompt de 8K tokens |
|---|---|---|---|---|---|
| MLX-4-8bit | 19,5 GB + 0,64 GB | 98,4% | 0,0018 | 47/50 | 27,8 GB |
| LayerFit 3-bit | 14,1 GB + 0,64 GB | 95,9% | 0,0157 | 48/50 | 21,4 GB |
| **LayerFit 2.5-bit (esta build)** | **10,8 GB + 0,64 GB** | **91,0%** | **0,0656** | **46/50** | **18,25 GB** |
| LayerFit 2-bit | 9,5 GB + 0,64 GB | 90,2% | 0,1066 | 47/50 | 17,05 GB |
| LayerFit 4-bit | 16,5 GB + 0,64 GB | 98,6% | 0,0023 | 48/50 | 23,6 GB |

Comparación a igual tamaño (10,8 GB):

| Build | Mismo siguiente token | KL vs código original |
|---|---|---|
| 2,5-bit uniforme (10,8 GB) | 87,5% | 0,1899 |
| LayerFit 2,5-bit (esta build) | 91,0% | 0,0656 (65% menor) |

No se han publicado en la información disponible resultados de benchmarks del modelo base frente a otros modelos (MMLU, HumanEval, etc.).

## Requisitos de hardware

- VRAM/memoria unificada estimada: 10,8 GB de pesos + 0,64 GB de borrador; memoria pico de 18,25 GB con prompt de 8K tokens según el autor.
- Mac recomendado: 24 GB de memoria unificada para esta build 2,5-bit.
- Otras builds del mismo autor: 2-bit (9,5 GB) para Mac de 16 GB con ajustes; 3-bit (14,1 GB) para 32 GB; 4-bit (16,5 GB) para 32 y 48 GB; 4/8-bit (19,5 GB) para 64 GB o más.
- GPU: Apple Silicon exclusivamente (MLX). No aplica a A100, H100 ni RTX.
- Ajuste en Mac de 16 GB: posible con la build 2-bit y `sudo sysctl iogpu.wired_limit_mb=12800`, cerrando otras aplicaciones y manteniendo prompts de pocos miles de tokens.
- Despliegue: MLX-VLM 0.8.1+ desde PyPI, LM Studio, y opcionalmente `inkling2-mlx` v0.2.9 para decodificación más rápida.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini LayerFit MLX 2.5-bit (esta build) | 26,4B totales, ~3,4B activos | Hasta 1M tokens | Apache 2.0 | Hugging Face, MLX |
| Inkling 2 Mini LayerFit MLX 4-bit | 26,4B totales, ~3,4B activos | Hasta 1M tokens | Apache 2.0 | Hugging Face, MLX |
| Inkling 2 Mini LayerFit MLX 2-bit | 26,4B totales, ~3,4B activos | Hasta 1M tokens | Apache 2.0 | Hugging Face, MLX |
| thinkingmachines/Inkling-2-Mini (original) | 26,4B totales, ~3,4B activos | Hasta 1M tokens | No disponible en la información | Hugging Face |

Las builds del mismo autor comparten arquitectura y licencia; difieren en tamaño, fidelidad respecto al original (KL y coincidencia del siguiente token) y memoria pico. La build 2.5-bit ocupa un punto intermedio: más fiel que la 2-bit (KL 0,0656 frente a 0,1066) y más pequeña que la 3-bit (10,8 GB frente a 14,1 GB). No se dispone de comparativas con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización 2-bit del codificador de visión reduce la exactitud en respuestas sobre imágenes: en la comprobación del autor, el modelo nombró colores y posiciones correctamente pero confundió un círculo con un óvalo.
- La coincidencia del siguiente token con el código original es del 91,0%, inferior al 98,6% de la build 4-bit; para tareas sensibles a la precisión conviene usar builds de mayor bit.
- La cuantización mixta introduce divergencia acumulada (KL 0,0656), que puede manifestarse en errores en razonamiento largo o generación de código complejo.
- Riesgo de alucinación inherente a modelos de lenguaje; no se dispone de datos específicos de sesgos del modelo base en la información proporcionada.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingüe más allá del inglés sin evaluación.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los pesos cuantizados deben verificarse contra las condiciones de Thinking Machines si se redistribuyen.
- Requiere Apple Silicon y MLX; no es portable a CUDA sin reconversión.
- En Mac de 16 GB la build 2-bit es un ajuste forzado que exige cerrar aplicaciones y limitar el prompt.
- El repositorio fue actualizado el 22 de noviembre de 2026 reemplazando los archivos por una nueva versión 2.5-bit; conviene fijar la revisión en producción.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2.5bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build 4-bit (recomendada): https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-4bit
- Build 3-bit: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-3bit
- Build 2-bit (16 GB): https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2bit
- Build 4/8-bit: https://huggingface.co/netprojects/Inkling-2-Mini-MLX-4-8bit
- Runtime opcional inkling2-mlx: https://github.com/internet-projects/inkling2-mlx
- Perfil del autor: https://huggingface.co/netprojects
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
