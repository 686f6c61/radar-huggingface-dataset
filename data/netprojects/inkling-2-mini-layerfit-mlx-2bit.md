# netprojects/Inkling-2-Mini-LayerFit-MLX-2bit

## Resumen
Inkling-2-Mini-LayerFit-MLX-2bit es una cuantización mixta de precisión (receta LayerFit) del modelo thinkingmachines/Inkling-2-Mini, publicada por netprojects para Apple Silicon mediante MLX. El modelo base es un mixture-of-experts en bucle ("looped MoE"): 26,4B parámetros totales, unos 3,4B activos por token y 24 capas de las cuales las doce centrales se ejecutan tres veces (48 pasadas de capa por token). Soporta entrada de texto e imagen y hasta 1M tokens de contexto.

Esta build reduce el modelo base a 9,5 GB de pesos más un borrador de decodificación especulativa DSpark de 0,64 GB, pensada para Macs de 16 GB de memoria unificada. Emplea cuantización afín estándar de MLX con una receta LayerFit por capas: expertos enrutados a 2 o 3 bits, atención a 4, 5 o 6 bits, embeddings y capa de salida a 4 bits y encoder de visión a 2 bits.

Es relevante porque permite ejecutar un MoE de 26,4B con entrada multimodal y contexto de 1M en hardware de consumo (Mac de 16 GB), cargando en MLX-VLM 0.8.1+ de PyPI sin runtime propietario, con soporte de tool calling y decodificación especulativa opcional.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Looped mixture-of-experts (inkling2_loop): 24 capas, las 12 centrales se ejecutan 3 veces (48 pasadas por token); vision encoder incluido; decodificación especulativa DSpark (mtp.safetensors) |
| Parametros totales | 26,4B (modelo base) |
| Parametros activos | ~3,4B por token |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | Cuantización afín MLX con receta mixta LayerFit: expertos enrutados 2-bit (grupo 128) en capas 0-5, 14 y 19 y 3-bit (grupo 128) en 20-23; en 6-13 y 15-17 gate y down a 3-bit y up a 2-bit (capa 9: los tres a 3-bit); capa 18 a 2-bit con down a 3-bit; atención 6-bit (grupo 64) en 6-8 y 12, 5-bit (grupo 64) en 9-11 y 13-17, 4-bit (grupo 128) en 0-5 y 18-23; embeddings 4-bit (grupo 128); capa de salida 4-bit (grupo 64); encoder de visión 2-bit (grupo 128) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), más mtp.safetensors para el borrador especulativo; repositorio de 10,2 GB (9,5 GB de pesos + 0,64 GB de borrador) |

## Arquitectura y entrenamiento
El modelo base es un mixture-of-experts con recurrencia de capas: 24 capas en total, de las que las doce centrales se repiten tres veces, sumando 48 pasadas de capa por token con aproximadamente 3,4B parámetros activos sobre 26,4B totales. El encoder de visión va integrado, con pipeline image-text-to-text. Los expertos enrutados en los pesos originales estaban en NVFP4 / MXFP8 y fueron recuantizados a 2 y 3 bits en esta build.

La cuantización se realizó con LayerFit: en lugar de aplicar la misma precisión a todas las capas, se mide el impacto de cada opción de bits y tamaño de grupo en cada parte de cada capa y se busca la receta que minimiza la divergencia respecto al modelo original a un tamaño fijo. La receta completa está en `quant-recipe.json`. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni sobre si hubo RLHF o DPO en el modelo base.

## Capacidades
- Generación de texto conversacional y razonamiento multi-paso.
- Entrada de imagen junto con texto (image-text-to-text) mediante el encoder de visión integrado, aunque a 2 bits con menor exactitud.
- Soporte de tool calling / function calling (verificado en MLX-VLM 0.8.1+).
- Decodificación especulativa mediante el borrador DSpark incluido (`mtp.safetensors`), usando la herramienta opcional inkling2-mlx v0.2.9.
- Capacidad de contexto de hasta 1M tokens.
- Ejecución en Apple Silicon vía MLX; compatible con MLX-VLM y LM Studio.
- Capacidades multilingües: no disponible.

## Casos de uso
- Asistente local en Mac de 16 GB: el modelo cabe en memoria unificada con prompts de pocos miles de tokens, permitiendo inferencia privada sin conexión en un portátil de consumo.
- Procesamiento de documentos largos: con hasta 1M tokens de contexto, se puede resumir o consultar corpus extensos (manuales, contratos) en una sola pasada.
- Análisis de imágenes en local: el encoder de visión permite describir o extraer información de capturas y fotografías, con la advertencia de menor exactitud por la cuantización a 2 bits.
- Automatización con herramientas: el soporte de tool calling permite construir agentes que invoquen APIs o scripts locales desde MLX-VLM.
- Generación de código asistida en el editor: integrable mediante LM Studio o MLX-VLM para autocompletado y explicación de fragmentos, con decodificación especulativa para acelerar la respuesta.
- Evaluación de razonamiento matemático: en la build se midió 47/50 en GSM8K (50 preguntas), lo que permite usar el modelo para problemas aritméticos de nivel escolar en entornos sin GPU dedicada.
- Prototipado de agentes multi-paso: el bucle de capas y el contexto largo facilitan tareas encadenadas de planificación y ejecución en local antes de escalar a hardware mayor.

## Benchmarks y rendimiento
| Metrica | Esta build (2-bit) | 2.5-bit | 3-bit | 4-bit | 4/8-bit |
|---|---|---|---|---|---|
| Mismo siguiente token que el código de Thinking Machines | 90,2% | 91,0% | 95,9% | 98,6% | 98,4% |
| KL medio frente al código original | 0,1066 | 0,0656 | 0,0157 | 0,0023 | 0,0018 |
| GSM8K (50 preguntas) | 47/50 | 46/50 | 48/50 | 48/50 | 47/50 |
| Memoria pico con prompt de 8K tokens | 17,05 GB | 18,25 GB | 21,4 GB | 23,6 GB | 27,8 GB |
| Tamaño de pesos | 9,5 GB (+0,64 GB borrador) | 10,8 GB | 14,1 GB | 16,5 GB | 19,5 GB |

En la prueba de visión de la model card, el modelo acertó colores y posiciones pero confundió un círculo con un óvalo. No hay otros benchmarks publicados en la información disponible.

## Requisitos de hardware
- VRAM/memoria unificada estimada: 9,5 GB de pesos + 0,64 GB de borrador; memoria pico medida de 17,05 GB con un prompt de 8K tokens. Diseñado como "stretch" para Macs de 16 GB, cerrando otras aplicaciones y con `sudo sysctl iogpu.wired_limit_mb=12800` para ampliar el límite de memoria cableada de la GPU.
- GPU recomendadas: Apple Silicon (MLX). No se especifican GPUs NVIDIA/AMD para esta build.
- Cabe en GPU de consumo: sí, en Macs de 16 GB como configuración límite; para Macs de 24 GB se recomienda la build de 2,5 bits (10,8 GB), para 32 GB la de 3 bits (14,1 GB) o la de 4 bits (16,5 GB), y para 64 GB o más la de 4/8 bits (19,5 GB).
- Opciones de despliegue: MLX-VLM 0.8.1+ de PyPI, LM Studio y la herramienta inkling2-mlx v0.2.9 (opcional, para decodificación especulativa más rápida).
- Latencia y throughput: no disponibles en la información proporcionada; solo se indica que la decodificación especulativa con el borrador DSpark es más rápida.

## Comparativa con modelos similares
| Build | Tamaño | Mismo siguiente token | KL | GSM8K (50) | Memoria pico 8K | Mac recomendado |
|---|---|---|---|---|---|---|
| Esta build (2-bit LayerFit) | 9,5 GB + 0,64 GB | 90,2% | 0,1066 | 47/50 | 17,05 GB | 16 GB (stretch) |
| 2.5-bit LayerFit | 10,8 GB + 0,64 GB | 91,0% | 0,0656 | 46/50 | 18,25 GB | 24 GB |
| 3-bit LayerFit | 14,1 GB + 0,64 GB | 95,9% | 0,0157 | 48/50 | 21,4 GB | 32 GB |
| 4-bit LayerFit | 16,5 GB + 0,64 GB | 98,6% | 0,0023 | 48/50 | 23,6 GB | 32-48 GB |
| 4/8-bit MLX | 19,5 GB + 0,64 GB | 98,4% | 0,0018 | 47/50 | 27,8 GB | 64 GB+ |

No se dispone de comparativas con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias
- La cuantización a 2 bits degrada la fidelidad: solo reproduce el siguiente token del modelo original en el 90,2% de las posiciones, con KL medio de 0,1066; respuestas voraces coincidieron con las originales durante los primeros 6, 10 y 5 de 24 tokens en tres pruebas.
- El encoder de visión está a 2 bits, por lo que las respuestas sobre imágenes son menos exactas (confundió un círculo con un óvalo en la comprobación).
- Configuración "stretch" para 16 GB: requiere cerrar aplicaciones, mantener prompts de pocos miles de tokens y ampliar el límite de memoria cableada; existe riesgo de falta de memoria con contextos largos.
- En Macs con más memoria se recomienda usar las builds de mayor precisión.
- Riesgo de alucinación presente como en cualquier modelo de lenguaje, sin datos específicos de evaluación.
- Licencia Apache-2.0: permite uso comercial, pero se debe revisar la licencia y condiciones del modelo base thinkingmachines/Inkling-2-Mini.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe.
- El tamaño del repo (10,2 GB) y la memoria pico (17,05 GB con 8K de prompt) pueden superar la memoria disponible en máquinas de 16 GB sin ajustes.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build 2,5 bits: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2.5bit
- Build 3 bits: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-3bit
- Build 4 bits: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-4bit
- Build 4/8 bits: https://huggingface.co/netprojects/Inkling-2-Mini-MLX-4-8bit
- Repositorio de herramientas: https://github.com/internet-projects/inkling2-mlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Otros modelos de netprojects: https://huggingface.co/netprojects
