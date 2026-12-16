# nonsonpratico/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-stratametal-OMK

## Resumen

Kit de ejecución "Open Model Kit" (OMK) publicado por el usuario nonsonpratico que empaqueta una cuantización GGUF IQ3_XXS (GSQ-RCO) del modelo Qwen4-35B-A3B, junto con el motor de inferencia strata-metal `0.2.32-metal.1` y la receta de ejecución empleada para medirlo. El modelo subyacente es un MoE de Qwen con 35B de parámetros nominales y 3B activos por token (según la nomenclatura A3B), cuantizado por ISTA-DASLab / alesha-pro y orientado a ejecución local en Apple Silicon con 24 GB o más de memoria unificada y macOS 26+.

El interés del repositorio no reside en pesos nuevos, sino en la reproducibilidad: incluye los pesos cuantizados (26,6 GB), un modelo draft de 222,7 MB para decodificación especulativa, la configuración exacta de muestreo y los parámetros del motor, y mediciones de rendimiento sobre un Apple M4 Pro de 24 GB (hasta 125,4 tok/s de prompt y 73,4 tok/s de generación en el prompt corto). La licencia declarada es Apache 2.0 para el modelo; la del motor se distribuye aparte dentro de los ficheros de su release.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4, variante A3B); detalles finos no disponibles |
| Parámetros totales | 35B nominales (el repo declara 20.480.395.008 parámetros en los pesos) |
| Parámetros activos | 3B (según la nomenclatura A3B) |
| Longitud de contexto | 524.288 tokens (configurada en la receta) |
| Tipos de cuantización | GGUF IQ3_XXS (GSQ-RCO), con pesos a f16 en el motor (`--f16`, `--moe-f16`) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (modelo); licencia del motor en sus ficheros de release |
| Formato de pesos | GGUF (pesos de 26,6 GB) + modelo draft de 222,7 MB; kit completo de 40,8 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen4 con 35B de parámetros totales y 3B activos por token, lo que permite un coste de cómputo por token propio de un modelo de ~3B manteniendo la capacidad de uno de 35B. La cuantización aplicada es IQ3_XXS con el esquema GSQ-RCO de ISTA-DASLab / alesha-pro, que comprime los pesos a 26,6 GB. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

El kit añade decodificación especulativa mediante un modelo draft de 222,7 MB (`--spec 8 --draft-conf 0.35`), además de optimizaciones del motor strata-metal: `--kv-k4` (caché KV en 4 bits), `--idx-fp16`, `--kv-ssd` con `--kv-hot-k 64` y `--kv-hot-nocut` para descargar parte de la caché KV a SSD manteniendo una ventana caliente en memoria, `--hc-mma 2`, `--dense-mma 1`, `--prompt-chunk 1024` y `--arena-gb 12.7`. La receta de muestreo es min_p 0, temperature 1, top_k 20, top_p 0.95, con niveles de razonamiento high, low, none y xhigh (por defecto low).

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (none, low, high, xhigh), con etiquetas think en los modos de razonamiento.
- Soporte de tool calling y function calling, según la model card del kit ("Capabilities: tools, reasoning").
- Razonamiento multi-paso y uso en agentes, habilitado por el modo de razonamiento y el contexto de 524.288 tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Decodificación especulativa integrada en el motor para acelerar la generación.
- Ejecución local en Apple Silicon mediante Metal, con gestión de caché KV en SSD para contextos largos.
- No se declaran capacidades de visión ni de audio.

## Casos de uso

- Asistente de código local en un Mac con 24 GB: el modelo cabe en memoria unificada (17 GB de pico medidos) y genera a 59,5-73,4 tok/s, suficiente para autocompletado y refactorización interactiva sin enviar código a la nube.
- Análisis de repositorios completos: con 524.288 tokens de contexto y caché KV en SSD, se pueden cargar árboles de proyecto y ficheros extensos en una sola ventana para tareas de revisión y documentación.
- Agentes con tool calling en local: el soporte de herramientas y el modo de razonamiento permiten construir agentes que invocan APIs o scripts en máquinas sin GPU dedicada, usando Apple Silicon como plataforma de despliegue.
- Procesamiento de documentos largos (contratos, informes, expedientes): el contexto de 512K tokens evita trocear el documento y perder dependencias entre secciones.
- Chat de atención al cliente con contexto persistente: la ventana larga permite mantener historiales multi-turno extensos y el motor admite reinicios rápidos con la receta fijada.
- Evaluación y benchmarking reproducible de cuantizaciones: el kit incluye `omk test` con tres prompts y 512 tokens de salida, útil para comparar motores o cuantizaciones en el mismo hardware.
- Prototipado de investigación sin infraestructura: un M4 Pro de 24 GB ofrece 18,3-125,4 tok/s de prompt según longitud, lo que permite iterar sobre prompts y modos de razonamiento en local.

## Benchmarks y rendimiento

Mediciones publicadas en la model card del kit (Apple M4 Pro, 24 GB, motor strata-metal `0.2.32-metal.1`, 512 tokens de salida):

| Prompt (tokens) | Prompt (tok/s) | Generación (tok/s) | Memoria pico |
|---|---|---|---|
| 130 | 125,4 | 73,4 | 17 GB |
| 4K | 18,3 | 59,5 | 17 GB |
| 14K | 100,3 | 71,7 | 17 GB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 17 GB de pico medidos en Apple M4 Pro de 24 GB; el kit ocupa 40,8 GB en disco (pesos de 26,6 GB + draft de 222,7 MB + motor y ficheros auxiliares).
- Plataforma declarada: Apple Silicon con 24 GB o más y macOS 26+.
- GPU recomendadas: Apple M4 Pro de 24 GB (medido); no hay datos para otras GPU ni para CUDA.
- Cabe en GPU de consumo: sí, en Apple Silicon de 24 GB; no hay información sobre RTX 4090 u otras GPU consumer.
- Despliegue: motor strata-metal `0.2.32-metal.1` mediante el CLI `omk run`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 73,4 tok/s de generación con prompt de 130 tokens, 59,5 tok/s con 4K y 71,7 tok/s con 14K; prompt a 125,4 / 18,3 / 100,3 tok/s respectivamente.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de calidad del modelo base Qwen4-35B-A3B ni de alternativas MoE comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B GSQ-RCO-IQ3_XXS (este kit) | 35B totales / 3B activos | 524.288 | apache-2.0 (modelo) | GGUF vía OMK, Apple Silicon |
| Alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Cuantización IQ3_XXS: es una cuantización agresiva de 3 bits por peso; cabe esperar degradación de calidad frente a los pesos originales en tareas de razonamiento y código, aunque no se publican mediciones al respecto.
- Sin benchmarks de calidad: el kit solo reporta velocidad y memoria, no precisión en tareas estándar.
- Plataforma restringida: el motor strata-metal es específico de Apple Silicon y macOS 26+; no hay soporte documentado para CUDA, ROCm ni CPU x86.
- Dependencia del motor: la receta y las mediciones están atadas a la versión `0.2.32-metal.1`; cambios de versión pueden alterar el rendimiento.
- Riesgo de alucinación: no se documenta ningún ajuste de alineación ni evaluación de seguridad del modelo base.
- Idiomas soportados no declarados: no se puede garantizar calidad multilingüe fuera de los idiomas del modelo base.
- Licencia: el modelo es Apache 2.0, pero la licencia del motor se distribuye aparte en sus ficheros de release y debe revisarse antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria de las mediciones.
- El modelo base declarado es otro repositorio del mismo autor, no el modelo oficial de Qwen, por lo que la trazabilidad de la cuantización depende de ese eslabón intermedio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nonsonpratico/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-stratametal-OMK
- Modelo base en Hugging Face: https://huggingface.co/nonsonpratico/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Strata-Metal (revisión `0decd566f781`)
- Open Model Kit: https://github.com/openmodelkit/openmodelkit
- Release del motor strata-metal: https://github.com/RiccardoTOTI/strata-metal/releases/tag/v0.2.32-metal.1
- Licencia del modelo (dentro del repo): `model/LICENSE`
