# Xylolabs/GLM-4.7-Flash-GGUF

## Resumen

GLM-4.7-Flash es un modelo de lenguaje de ~30 000 millones de parámetros (29 943 393 920 exactos según los pesos en safetensors) desarrollado por Z.ai (organización `zai-org`). Esta ficha concreta, publicada por Xylolabs, no es el modelo original sino una conversión a formato GGUF y su cuantización a IQ4_XS, pensada para ejecutarse con llama.cpp sobre CUDA, Metal o CPU. Es, por tanto, una distribución de pesos optimizada para inferencia local y en hardware de gama alta de consumo, no un modelo nuevo.

La relevancia de esta publicación es doble. Por un lado, permite ejecutar un modelo de casi 30B en una única GPU de 24 GB (RTX 4090 o RTX 3090) con 32K de contexto, o en una RTX 5090 de 32 GB con 128K, algo que con pesos BF16 sería inviable. Por otro, el autor documenta con detalle la pérdida de calidad de cada cuantización frente a BF16 mediante divergencia KL y acuerdo top-1, lo que facilita decidir qué fichero usar en producción.

La licencia es MIT tanto en el modelo base como en la conversión, y los idiomas declarados son inglés y coreano. No se dispone en la información proporcionada de detalles sobre la arquitectura interna del modelo base (más allá de la etiqueta `glm4`), su composición de datos de entrenamiento ni sus resultados de benchmarks de capacidades.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `glm4`; familia GLM de Z.ai) |
| Parámetros totales | 29 943 393 920 (~30B) |
| Parámetros activos | no disponible |
| Longitud de contexto | hasta 128K según hardware (32K en GPU de 24 GB) |
| Tipos de cuantización | IQ4_XS e IQ4_XS-imat (con importance matrix) |
| Idiomas soportados | inglés (en), coreano (ko) |
| Licencia | MIT |
| Formato de pesos | GGUF (para llama.cpp); modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base en la documentación proporcionada. La etiqueta `glm4` y el nombre del modelo lo sitúan en la familia GLM de Z.ai, pero no se confirma si emplea un transformer denso, una mezcla de expertos (MoE) u otra variante, ni el número de tokens de entrenamiento, la composición del dataset o si hubo fases de RLHF o DPO. La model card remite al informe técnico de GLM enlazado desde la ficha del modelo original para esos detalles.

Lo que sí está documentado es el proceso de cuantización de esta distribución. Se generaron dos variantes IQ4_XS: una estándar (16,864 GB) y otra con importance matrix (16,271 GB), usando un fichero `.imatrix` de 144,88 MB. La versión estándar se actualizó el 2026-12-07 con calibración por imatrix y mejoras de precisión mixta en proyecciones y expertos para mantener monotonicidad estricta entre tamaño y precisión. La variante `-imat` se refinó con Full-Hessian Block-OBS e Intra-Block GPTQ. Se requiere llama.cpp en el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior, con soporte de plantilla Jinja (`--jinja`).

## Capacidades

- Generación de texto conversacional en inglés y coreano, según los idiomas declarados.
- Conversación multi-turno con contexto largo: hasta 128K tokens en GPUs de 32 GB o más, y 32K en GPUs de 24 GB.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que sugiere integración con APIs de inferencia estándar.
- Ejecución en llama.cpp con `llama-cli` y `llama-server`, incluyendo soporte de plantillas Jinja para formateo de chat.
- Capacidades de razonamiento, código, matemáticas, tool calling o modo thinking: no disponibles en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en estación de trabajo: con una RTX 4090 (24 GB) y el fichero IQ4_XS de 16,9 GB se puede servir un chat multi-turno con 32K de contexto sin depender de la nube, útil para entornos con requisitos de privacidad.
- Procesamiento de documentos largos en inglés o coreano: los 128K de contexto en GPUs de 32 GB o más permiten resumir o extraer información de contratos, informes o transcripciones extensas en una sola pasada.
- Despliegue en servidor con `llama-server`: la compatibilidad con endpoints permite exponer el modelo como API HTTP interna y conectarlo a aplicaciones existentes sin reescribir la capa de integración.
- Inferencia en Apple Silicon: la tabla de hardware incluye Mac Studio M5 Max y M5 Ultra con memoria unificada de 128 a 512 GB, lo que permite ejecutar el modelo con 128K de contexto en equipos de escritorio de gama alta.
- Prototipado e investigación en local: el formato GGUF y la licencia MIT facilitan experimentar con un modelo de ~30B en hardware asequible, comparando las dos variantes IQ4_XS para medir el impacto de la cuantización en tareas concretas.
- Evaluación de calidad de cuantización: los datos de KL y acuerdo top-1 publicados permiten a un equipo decidir entre el fichero estándar (mayor tamaño, menor divergencia) y el `-imat` (menor tamaño, mayor divergencia) según su presupuesto de memoria y tolerancia a errores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se documentan métricas de fidelidad de la cuantización frente a BF16:

| Cuantización | Tamaño | WikiText-2 KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|
| IQ4_XS | 16,864 GB | 0,072493 | 90,907% | 0,065111 | 90,912% |
| IQ4_XS-imat | 16,271 GB | 0,100028 | 89,593% | 0,071899 | 90,020% |

La variante estándar presenta menor divergencia KL y mayor acuerdo top-1 que la variante con importance matrix, a costa de 0,593 GB adicionales. El autor indica que la versión estándar superó 6 de 7 comprobaciones de respuesta en su evaluación interna.

## Requisitos de hardware

- VRAM estimada: 16,9 GB para el fichero IQ4_XS; 16,3 GB para el IQ4_XS-imat. A esto hay que sumar el espacio de caché KV, que crece con el contexto.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 (24 GB) con 32K de contexto; en RTX 5090 (32 GB) con 128K.
- GPU profesionales y de centro de datos: RTX 6000 Ada o 2×24 GB (48 GB) con 128K; H100 (80 GB) con 128K; RTX PRO 6000 Blackwell (96 GB) con 128K; B200 (192 GB) y B300 (288 GB) con 128K.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y M5 Ultra (256 y 512 GB) con 128K de contexto.
- Opciones de despliegue: llama.cpp (`llama-cli` y `llama-server`) en el commit indicado o posterior, con `-ngl 99` para descargar todas las capas en GPU y `--jinja` para plantillas de chat. No se mencionan vLLM, TGI ni Ollama en la documentación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la información proporcionada, por lo que no es posible establecer una comparativa de capacidades. A modo de referencia estructural:

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.7-Flash (esta ficha, GGUF) | ~30B | 32K–128K según hardware | IQ4_XS, IQ4_XS-imat | MIT | Hugging Face (Xylolabs) |
| GLM-4.7-Flash (base) | ~30B | no disponible | safetensors (BF16) | MIT | Hugging Face (zai-org) |
| Alternativas de ~30B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo se declaran inglés y coreano; el rendimiento en castellano no está documentado y probablemente sea inferior.
- La cuantización IQ4_XS introduce pérdida de calidad medible: KL de 0,065–0,072 y acuerdo top-1 en torno al 90% frente a BF16, lo que puede afectar a tareas sensibles a la precisión.
- La variante `-imat` es un 0,6 GB más pequeña pero presenta peor KL y top-1 que la estándar según los datos del autor, un resultado contraintuitivo que conviene verificar en el caso de uso concreto.
- Riesgo de alucinación: no cuantificado en la documentación; aplicable el riesgo habitual de los modelos generativos.
- Sesgos conocidos: no documentados en la información proporcionada.
- La licencia MIT permite uso comercial, pero se recomienda revisar la ficha del modelo base por si el autor original añade condiciones adicionales.
- El contexto máximo práctico depende de la VRAM disponible: en 24 GB se limita a 32K, no a los 128K máximos.
- Requiere una versión concreta de llama.cpp (commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior); versiones anteriores pueden no cargar el modelo correctamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/GLM-4.7-Flash-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Licencia: https://huggingface.co/Xylolabs/GLM-4.7-Flash-GGUF/blob/main/LICENSE
- Benchmarks de cuantización: https://huggingface.co/Xylolabs/GLM-4.7-Flash-GGUF/blob/main/BENCHMARKS.md
- llama.cpp (commit de referencia): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Informe técnico de GLM: enlazado desde la ficha del modelo base (no se proporciona URL directa)
