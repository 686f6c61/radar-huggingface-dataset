# Xylolabs/Hy4.1-flash-GGUF

## Resumen

Hy4.1-flash-GGUF es la versión cuantizada en formato GGUF del modelo multimodal Hy4.1-flash de Tencent, preparada por Xylolabs para su ejecución con llama.cpp. El modelo original es un transformer MoE de 220.000 millones de parámetros totales (incluidos 64.000 millones correspondientes a la tabla Engram) con solo 12.000 millones de parámetros activos por token, lo que lo sitúa en la categoría de modelos de razonamiento y visión de gran escala pero con coste de inferencia reducido.

Acepta entradas de texto e imagen y genera texto, con una ventana de contexto de hasta 1 millón de tokens. Su relevancia actual radica en que permite desplegar un modelo de 220B en hardware limitado mediante cuantización agresiva (Q4_K_M e IQ2_M) y descarga parcial de la tabla Engram a disco, manteniendo una fidelidad cercana al modelo BF16 original según las métricas de divergencia KL publicadas.

La ficha se centra en la versión GGUF de Xylolabs, aunque incluye información del modelo base de Tencent cuando está disponible en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (42 capas: 1 capa densa feed-forward y 41 capas MoE) con Hyper-Connections de identidad (iHC) y encoder de visión SigLIP2-So400m-Patch16-Res512 conectado mediante MLP |
| Parametros totales | 218.938.353.741 (220B, incluidos 64B de la tabla Engram) |
| Parametros activos | 12B por token |
| Longitud de contexto | Hasta 1.000.000 tokens (1M) |
| Tipos de cuantizacion | GGUF: Q4_K_M (133,5 GB) e IQ2_M (91,9 GB); otras variantes disponibles en el repo |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Tencent Hy License, Version 1.0 (licencia "other") |
| Formato de pesos | GGUF (llama.cpp); el modelo base en BF16 |

## Arquitectura y entrenamiento

El backbone lingüístico de Hy4.1-flash consta de 42 capas: una capa densa feed-forward y 41 capas MoE, con Hyper-Connections de identidad (iHC) para el flujo de información entre capas. El modelo incorpora una tabla Engram de 64.000 millones de parámetros (35,6 GB en la cuantización Q4_K_M, almacenada como "part 2") que en la versión GGUF permanece en disco y se lee fila por fila, por lo que se recomienda SSD. La entrada multimodal se gestiona con un encoder de visión adaptado de SigLIP2-So400m-Patch16-Res512, conectado al backbone mediante un MLP.

La cuantización de Xylolabs se realizó a partir de los pesos BF16 del modelo base (revisión `0db369642c`) usando imatrix. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo soporta un modo de razonamiento ("thinking") que puede desactivarse mediante el parámetro `reasoning_effort: "no_think"` en la plantilla de chat.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo "thinking" activable o desactivable.
- Comprensión de imágenes (image-text-to-text) mediante el proyector de visión incluido en el servidor llama.cpp.
- Generación de código: las comprobaciones del autor incluyen una función Python y una llamada a herramienta.
- Soporte de tool calling / function calling (verificado en las comprobaciones del autor).
- Capacidades multilingües limitadas a inglés y chino.
- Uso como agente conversacional multi-turno con contexto de hasta 1M tokens.
- Compatible con endpoints OpenAI a través de llama-server con `--jinja`.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 1M tokens) gracias a su ventana extendida, lo que permite mantener historiales extensos y documentación de referencia sin truncar.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para generar, revisar o completar código, con la opción de desactivar el modo razonamiento para reducir latencia en tareas simples.
- Análisis de documentos con imágenes: al aceptar entradas de imagen y texto, es adecuado para extraer información de capturas, diagramas o documentos escaneados en flujos de trabajo empresariales.
- Agentes de computer use: el modelo base está orientado a tareas de uso de ordenador y desarrollo frontend, por lo que puede emplearse como motor de agentes que interpretan pantallas y ejecutan acciones.
- Asistente de investigación bilingüe (inglés/chino): útil en entornos que requieren alternar entre ambos idiomas con razonamiento profundo.
- Despliegue en hardware limitado: con la cuantización IQ2_M (91,9 GB) y la tabla Engram en disco, puede ejecutarse en configuraciones con ~59 GB de memoria, lo que permite servir el modelo en estaciones de trabajo con varias GPU consumer o una GPU profesional.
- Razonamiento con presupuesto de cómputo ajustable: el modo "no_think" permite alternar entre respuestas rápidas y razonamiento extendido según la tarea.

## Benchmarks y rendimiento

Los datos disponibles corresponden a métricas de fidelidad de la cuantización frente al modelo BF16 (divergencia KL, menor es mejor; Top-1, mayor es mejor), no a benchmarks de tareas estándar como MMLU o HumanEval:

| Cuantizacion | Tamano | KL, respuestas propias | KL, WikiText-2 | KL, held-out | Top-1 | Memoria | Checks |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs Q4_K_M | 133,5 GB | 0,0195 | 0,0313 | 0,0323 | 97,1% | 100 GB | 9/9 |
| Xylolabs IQ2_M | 91,9 GB | 0,1815 | 0,2638 | 0,2144 | 91,0% | 59 GB | 9/9 |

Las métricas KL se calcularon sobre las respuestas del propio modelo a 120 preguntas, sobre WikiText-2 y sobre texto held-out. Los "checks" son nueve tareas cortas ejecutadas en un servidor en marcha (entre ellas una función Python, una llamada a herramienta y dos imágenes). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: Q4_K_M requiere ~100 GB de memoria (excluyendo la tabla Engram, que permanece en disco); IQ2_M requiere ~59 GB. La tabla Engram ocupa 35,6 GB en disco y se lee fila por fila, por lo que se recomienda SSD.
- GPU recomendadas: no se especifican modelos concretos en la documentación; el comando de ejemplo usa `-fitt 4096` para reservar 4 GB libres por GPU y reparte el modelo entre GPU y memoria principal.
- Cabe en GPU consumer: no de forma completa en una sola GPU consumer; con IQ2_M (~59 GB) podría ejecutarse repartido entre varias GPU de 24 GB (p. ej., 3x RTX 4090) más memoria principal, aunque no hay datos oficiales de rendimiento en esa configuración.
- Opciones de despliegue: llama.cpp (versión b13681 o posterior) con `llama-server`; el modelo base soporta además vLLM, SGLang y Transformers, y decodificación especulativa con DFly2.1.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables de la misma categoría (MoE multimodal de ~200B con ~12B activos). La comparativa con alternativas como otros MoE de gran escala o modelos multimodales de contexto largo no está disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy4.1-flash-GGUF (Xylolabs) | 220B totales / 12B activos | 1M | Tencent Hy License 1.0 | GGUF en Hugging Face |
| Hy4.1-flash (Tencent, base) | 220B totales / 12B activos | 1M | Tencent Hy License 1.0 | Hugging Face, ModelScope, AtomGit |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- La cuantización IQ2_M presenta una divergencia KL notablemente mayor (0,1815 en respuestas propias frente a 0,0195 de Q4_K_M), lo que puede degradar la calidad en tareas sensibles.
- La tabla Engram debe residir en SSD y leerse fila por fila; un disco lento o HDD penalizará gravemente la latencia.
- La licencia Tencent Hy License 1.0 es una licencia "other" con condiciones específicas; es necesario revisar el archivo LICENSE antes de cualquier uso comercial.
- Riesgo de alucinación no cuantificado en la documentación disponible; el modo de razonamiento activado por defecto aumenta el consumo de tokens.
- El modelo base está orientado a tareas de conocimiento cotidiano, desarrollo frontend y computer use; no hay datos sobre su comportamiento en dominios especializados.
- El repositorio GGUF tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria extensa de la cuantización.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- README en chino del modelo base: https://huggingface.co/tencent/Hy4.1-flash/blob/main/README_CN.md
- Web oficial: https://hy.tencent.ai/research/hy4-flash
- GitHub del modelo: https://github.com/Tencent-Hunyuan/Hy4.1-flash
- ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash
- AtomGit: https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash
- llama.cpp (release b13681): https://github.com/ggml-org/llama.cpp/releases/tag/b13681
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF/blob/main/BENCHMARKS.md
- Tabla de precisión por tamaño: https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF/blob/main/LICENSE
- Aviso legal: https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF/blob/main/NOTICE
