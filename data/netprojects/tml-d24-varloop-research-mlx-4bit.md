# netprojects/TML-d24-varloop-research-MLX-4bit

## Resumen

TML-d24-varloop-research-MLX-4bit es una cuantización a 4 bits en formato MLX del modelo de investigación TML-d24-varloop-research de Thinking Machines, publicada por el usuario netprojects para su ejecución en Apple Silicon. Se trata de la variante de investigación con bucle variable (variable-loop) del modelo Inkling 2 Mini: un modelo de mezcla de expertos (MoE) de 26.400 millones de parámetros en el que las doce capas centrales pueden ejecutarse entre 1 y 5 pasadas en inferencia (3 por defecto).

El modelo resuelve el compromiso entre coste computacional y capacidad de recuperación en contextos largos: reducir el número de pasadas acelera la generación, mientras que aumentarlas mejora el rendimiento en tareas de recall sobre ventanas de hasta 1 millón de tokens. Incluye codificador de visión y un borrador MTP (multi-token prediction) para decodificación especulativa.

Es relevante porque permite ejecutar un MoE de 26,4B con capacidades multimodales y de razonamiento en un Mac con memoria unificada, ajustando dinámicamente el coste por token según la tarea. Thinking Machines lo publica como artefacto de investigación y recomienda Inkling 2 Mini para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle variable (variable-loop), 12 capas centrales repetibles 1-5 veces |
| Parámetros totales | 26,4B (según model card del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | hasta 1M tokens (evaluado en MRCR v2 y GraphWalks hasta 1M) |
| Tipos de cuantización | 4-bit afín con grupo de 64 (expertos enrutados re-cuantizados desde NVFP4/MXFP8); existe variante 4/8-bit sin pérdida |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 16,5 GB + 0,64 GB de borrador MTP |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con un mecanismo de bucle variable: las doce capas intermedias se ejecutan un número configurable de pasadas (1 a 5, por defecto 3) por token generado. El número de pasadas se controla mediante la variable de entorno `INKLING2_LOOP_PASSES` o el campo `loop_num_passes` de `text_config` en `config.json`. Incluye un codificador de visión (pipeline image-text-to-text) y un borrador MTP/DSpark entrenado con 3 pasadas para decodificación especulativa.

Los expertos enrutados se publicaron originalmente en NVFP4/MXFP8; esta build los re-cuantiza a 4 bits afín (grupo 64), junto con atención, embeddings, capa de salida y proyecciones de atención de visión. Según la model card, el resultado mantiene el mismo siguiente token que la build 4/8-bit en el 93,2% de las posiciones (KL medio 0,014 a 3 pasadas). No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (`reasoning_effort`: none, minimal, low, medium, high, xhigh, max o valor numérico 0.0-0.99).
- Comprensión de imágenes (image-text-to-text) mediante codificador de visión integrado.
- Razonamiento matemático y resolución de problemas (evaluado en GSM8K y GPQA Diamond).
- Generación y edición de código con capacidades de agente (SWE-bench Verified y SWE-bench Pro v2 Hard).
- Recuperación en contexto largo: evaluado en MRCR v2 8-needle hasta 1M tokens y GraphWalks BFS 1M.
- Procesamiento de documentos (OmniDocBench v1.6).
- Tool calling y function calling (verificado en la build según la model card).
- Decodificación especulativa mediante borrador MTP (solo a 3 pasadas).
- Capacidades multilingües: no disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener historiales extensos y documentación de producto sin truncar.
- Generación de código en producción: con soporte de tool calling y rendimiento del 78,7% en SWE-bench Verified (3 pasadas), puede integrarse en pipelines de CI/CD para corrección automática de errores y revisión de parches.
- Análisis de documentos largos con visión: el pipeline image-text-to-text y el rendimiento del 92,1% en OmniDocBench permiten extraer información estructurada de PDFs, facturas y formularios escaneados.
- Asistentes de investigación sobre corpus extensos: la recuperación de 8 agujas en ventanas de 256K-512K (89,2% a 3 pasadas) lo hace adecuado para consultas sobre bases documentales grandes.
- Razonamiento matemático y científico: GPQA Diamond del 84,2% a 3 pasadas para asistencia en problemas técnicos y verificación de cálculos.
- Agentes autónomos multi-paso: el soporte de tool calling y el ajuste de pasadas permiten equilibrar latencia y precisión según la complejidad de la tarea.
- Despliegue local en Apple Silicon: con 16,5 GB de pesos, cabe en Macs con 32 GB o más de memoria unificada, útil para prototipado y entornos con requisitos de privacidad.

## Benchmarks y rendimiento

Resultados publicados por Thinking Machines (selección de su tabla; harnesses y ajustes propios):

| Benchmark | Inkling 2 Mini | 1 pasada | 2 pasadas | 3 pasadas | 4 pasadas | 5 pasadas |
|---|---|---|---|---|---|---|
| SWE-bench Verified (bash only) | 79,2% | 56,3% | 76,5% | 78,7% | 79,3% | 79,6% |
| SWE-bench Pro v2 Hard | 77,9% | 39,7% | 69,1% | 78,9% | 76,0% | 78,4% |
| GPQA Diamond | 86,6% | 69,6% | 79,2% | 84,2% | 81,9% | 83,1% |
| MMMU Pro | 74,9% | 63,6% | 69,8% | 71,4% | 72,1% | 73,2% |
| OmniDocBench v1.6 | 92,8% | 86,6% | 90,5% | 92,1% | 91,8% | 92,5% |
| MRCR v2 8-needle, 256K-512K | 46,4% | 26,2% | 65,2% | 89,2% | 93,4% | 92,1% |
| MRCR v2 8-needle, 512K-1M | 37,7% | 20,6% | 49,7% | 72,3% | 81,4% | 79,9% |
| GraphWalks BFS 1M | 50,0% | 5,7% | 39,4% | 52,1% | 56,2% | 57,8% |

Rendimiento de la cuantización 4-bit frente a la 4/8-bit (3 pasadas): mismo siguiente token en el 93,2% de posiciones, KL medio 0,014. GSM8K con 20 preguntas fijas (reasoning none, greedy): 4/8-bit 16/20 a 3 pasadas; 4-bit 14/20 a 3 pasadas.

Velocidad en MacBook Pro M5 Max (128 GB), 26 de noviembre de 2026, ejecución corta indicativa:

| Pasadas | Pasadas de capa por token | 4/8-bit (tok/s) | 4-bit (tok/s) |
|---|---|---|---|
| 1 | 24 | 97,7 | no disponible |
| 2 | 36 | 69,3 | 117,3 |
| 3 (por defecto) | 48 | 51,6 | 85,5 |
| 4 | 60 | 42,2 | no disponible |
| 5 | 72 | 35,3 | 54,2 |

## Requisitos de hardware

- Memoria: 16,5 GB de pesos en 4-bit más 0,64 GB de borrador MTP; se recomienda al menos 32 GB de memoria unificada en Apple Silicon.
- GPU: exclusivamente Apple Silicon (MLX); no está pensado para GPUs NVIDIA. La model card cita MacBook Pro M5 Max con 128 GB.
- Cabe en GPUs de consumo Apple: sí, en Macs con 32 GB o más de memoria unificada.
- Despliegue: requiere `inkling2-mlx` v0.2.9 o superior (MLX-VLM con soporte de Inkling; el MLX-VLM estándar rechaza checkpoints de bucle variable). Instalación: `pip install "git+https://github.com/internet-projects/inkling2-mlx@v0.2.9" torch torchvision`. Servidor mediante `mlx_vlm.server`.
- Throughput estimado: 85,5 tok/s a 3 pasadas en M5 Max con 4-bit; 117,3 tok/s a 2 pasadas; 54,2 tok/s a 5 pasadas.
- Decodificación especulativa: el borrador MTP solo carga a 3 pasadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| TML-d24-varloop-research-MLX-4bit | 26,4B (MoE) | hasta 1M | Apache 2.0 | MLX, Apple Silicon | 4-bit, 16,5 GB, bucle variable 1-5 pasadas |
| TML-d24-varloop-research-MLX-4-8bit | 26,4B (MoE) | hasta 1M | Apache 2.0 | MLX, Apple Silicon | 19,5 GB, repack sin pérdida, recomendado por el autor |
| Inkling 2 Mini | 26,4B (MoE) | no disponible | no disponible | no disponible | Recomendado por Thinking Machines para producción; SWE-bench Verified 79,2%, GPQA Diamond 86,6% |

## Limitaciones y advertencias

- Es un artefacto de investigación: Thinking Machines recomienda Inkling 2 Mini para uso en producción.
- El número de pasadas introduce un compromiso: con 1 pasada el rendimiento cae drásticamente en tareas de agente y contexto largo (SWE-bench Verified 56,3%, GraphWalks BFS 1M 5,7%).
- La cuantización 4-bit introduce degradación medible: 93,2% de coincidencia de siguiente token con la build 4/8-bit y GSM8K 14/20 frente a 16/20.
- El borrador MTP solo funciona a 3 pasadas; cambiar el número de pasadas desactiva la decodificación especulativa.
- Requiere `inkling2-mlx` v0.2.9 o superior; el MLX-VLM estándar no carga checkpoints de bucle variable.
- Exclusivo de Apple Silicon (MLX); no hay soporte para CUDA, vLLM ni llama.cpp.
- Riesgo de alucinación no cuantificado en la información disponible.
- Sesgos conocidos e idiomas soportados: no disponible.
- Licencia Apache 2.0 permite uso comercial, pero el estado de investigación del modelo desaconseja su despliegue en producción sin validación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/TML-d24-varloop-research-MLX-4bit
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Build 4/8-bit: https://huggingface.co/netprojects/TML-d24-varloop-research-MLX-4-8bit
- Inkling 2 Mini MLX 4-8bit: https://huggingface.co/netprojects/Inkling-2-Mini-MLX-4-8bit
- Inkling 2 Mini LayerFit MLX 4bit: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-4bit
- Repositorio inkling2-mlx: https://github.com/internet-projects/inkling2-mlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
