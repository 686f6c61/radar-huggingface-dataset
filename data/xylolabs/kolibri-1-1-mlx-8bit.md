# Xylolabs/Kolibri-1.1-MLX-8bit

## Resumen

Kolibri-1.1-MLX-8bit es una conversión cuantizada a 8 bits en formato MLX del modelo Aleph-Alpha/Kolibri-1.1, realizada por Xylolabs para su ejecución sobre hardware Apple Silicon mediante la librería `mlx-lm`. El modelo base es una arquitectura MoE (mixture of experts) orientada a generación de texto y conversación, con soporte para alemán e inglés y una ventana de contexto de 256K tokens.

La relevancia de esta variante radica en que permite ejecutar el modelo base en equipos con memoria unificada de Apple (Mac Studio M5 Ultra o M5 Max con 96 GB o más) manteniendo una fidelidad alta respecto a los pesos originales en BF16. El autor publica métricas de divergencia KL y acuerdo top-1 frente al modelo original, lo que facilita evaluar el compromiso entre tamaño y precisión. El repositorio ocupa 79,9 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), según etiquetas del modelo; detalles internos no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 256K tokens (según la tabla de requisitos de memoria de la model card) |
| Tipos de cuantización | 8-bit (esta variante); existe también una variante 4-bit de Xylolabs |
| Idiomas soportados | alemán (de), inglés (en) |
| Licencia | Apache 2.0, con los términos de la model card original de Aleph-Alpha |
| Formato de pesos | safetensors (formato MLX) |
| Librería | mlx-lm |
| Tamaño del repositorio | 79,9 GB |
| Modelo base | Aleph-Alpha/Kolibri-1.1 |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base Aleph-Alpha/Kolibri-1.1 emplea una arquitectura de tipo mixture of experts (MoE), tal como reflejan las etiquetas de la model card. No se publican en la información proporcionada detalles sobre el número de parámetros totales o activos, la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifican innovaciones técnicas concretas del modelo base.

La variante aquí descrita es una conversión a MLX con cuantización de 8 bits realizada por Xylolabs. El proceso de cuantización se evalúa frente a los pesos originales en BF16 mediante métricas de divergencia KL y acuerdo top-1 en cuatro conjuntos: WikiText-2, Chat, Held-out y alemán. Los resultados muestran una divergencia KL baja (0,037 en WikiText-2) y un acuerdo top-1 superior al 92 % en todos los conjuntos, lo que indica una degradación moderada respecto al modelo original.

## Capacidades

- Generación de texto y conversación multi-turno, con pipeline `text-generation`.
- Razonamiento y respuesta a instrucciones en alemán e inglés.
- Ejecución nativa en Apple Silicon mediante MLX (`mlx-lm`).
- Contexto largo de hasta 256K tokens, según la tabla de requisitos de memoria.
- No se documentan en la información disponible capacidades de visión, audio, tool calling, function calling ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Asistente conversacional en alemán e inglés sobre Mac Studio: el modelo puede gestionar diálogos multi-turno con contexto de hasta 256K tokens, adecuado para equipos de desarrollo que trabajan en Apple Silicon sin GPU dedicada.
- Procesamiento de documentos largos en alemán: gracias a la ventana de 256K tokens, puede resumir o analizar contratos, informes técnicos o documentación extensa en una sola pasada.
- Prototipado local de aplicaciones de texto: con `mlx-lm` y el comando `mlx_lm.chat`, un desarrollador puede levantar un chat interactivo en local sin infraestructura cloud.
- Evaluación de cuantización en investigación: los datos de divergencia KL y top-1 publicados permiten usar esta variante como referencia para estudiar el impacto de la cuantización 8-bit frente a BF16.
- Generación de texto en entornos con requisitos de privacidad: al ejecutarse localmente en hardware Apple, los datos no salen del equipo, útil para documentación interna sensible.
- Integración en pipelines de generación de contenido en alemán: el modelo puede emplearse para redacción asistida o generación de borradores en alemán con calidad cercana al modelo original (más del 93 % de acuerdo top-1 en el conjunto alemán).

## Benchmarks y rendimiento

La model card publica métricas de fidelidad frente a los pesos originales en BF16 (divergencia KL y acuerdo top-1):

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Alemán KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 79,85 GB | 0,037269 | 92,94 % | 0,030178 | 94,04 % | 0,034909 | 92,49 % | 0,024459 | 93,47 % |
| Xylolabs MLX 4-bit | 43,61 GB | 0,049350 | 91,225 % | 0,041060 | 92,373 % | 0,047258 | 90,353 % | 0,036535 | 91,765 % |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) del modelo base ni de esta variante.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 79,9 GB; según la tabla de la model card, la variante 8-bit requiere al menos 96 GB de memoria unificada para ejecutarse con contexto de 256K.
- Hardware recomendado por el autor: Mac Studio M5 Ultra con 96 GB, 256 GB o 512 GB de memoria unificada; Mac Studio M5 Max con 128 GB. La variante 4-bit (43,6 GB) cabe en Mac Studio M5 Max con 64 GB.
- GPU consumer: no está pensada para GPU NVIDIA; el formato MLX está orientado a Apple Silicon.
- Opciones de despliegue: `mlx-lm` (versión 0.32.2 según la model card), con comandos `mlx_lm.generate` y `mlx_lm.chat` y la opción `--trust-remote-code`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Cuantización | Tamaño | Contexto | Licencia | Plataforma |
|---|---|---:|---:|---|---|
| Xylolabs/Kolibri-1.1-MLX-8bit | 8-bit | 79,85 GB | 256K | Apache 2.0 | Apple Silicon (MLX) |
| Xylolabs/Kolibri-1.1-MLX-4bit | 4-bit | 43,61 GB | 256K | Apache 2.0 | Apple Silicon (MLX) |
| Aleph-Alpha/Kolibri-1.1 (base, BF16) | BF16 | no disponible | 256K | Apache 2.0 | no especificada |

No se dispone de información sobre modelos comparables de otros autores en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización 8-bit introduce una divergencia respecto a BF16 (KL de 0,037 en WikiText-2), por lo que puede haber degradaciones sutiles en tareas sensibles a la precisión.
- El soporte de idiomas se limita a alemán e inglés; no se garantiza rendimiento en castellano u otros idiomas.
- No se documentan capacidades de tool calling, function calling, visión ni audio, lo que limita su uso en pipelines agénticos o multimodales.
- Requiere hardware Apple Silicon con memoria unificada alta (96 GB o más para la variante 8-bit), lo que excluye su despliegue en GPU NVIDIA o equipos convencionales.
- El formato MLX no es portable a otros entornos de inferencia (vLLM, llama.cpp, TGI) sin reconversión.
- Se recomienda usar `--trust-remote-code` al cargar el modelo, lo que implica ejecutar código remoto; conviene revisar el repositorio antes en producción.
- No se han publicado benchmarks estándar de calidad del modelo base, por lo que la evaluación se limita a métricas de fidelidad de cuantización.
- Riesgo de alucinación no cuantificado en la información disponible; debe asumirse el comportamiento típico de un modelo de lenguaje generativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Kolibri-1.1-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Kolibri-1.1-MLX-4bit
- Modelo base: https://huggingface.co/Aleph-Alpha/Kolibri-1.1
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/kolibri-1.1-mlx-8bit/
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Framework MLX: https://github.com/ml-explore/mlx
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
