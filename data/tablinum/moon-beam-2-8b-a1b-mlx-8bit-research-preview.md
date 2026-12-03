# tablinum/Moon-Beam-2-8B-A1B-MLX-8bit-Research-Preview

## Resumen

Moon-Beam-2-8B-A1B-MLX-8bit-Research-Preview es una build cuantizada en 8 bits (MLX affine g64) del modelo Moon-beam 2 Research Preview, desarrollado por el usuario tablinum. Se trata de la "Round 2 loop retrofit" de Moon-Beam 1: un adaptador LoRA de pequeño tamaño (entrenado sobre 14M de tokens y con 131K de contexto) fusionado sobre el tronco del modelo base de 8B parámetros totales con arquitectura MoE (8B-A1B, es decir, aproximadamente 8B totales y 1B activos por token).

El interés de esta ficha reside en que es una build específica para Apple Silicon (Metal, librería MLX), pensada para ejecutarse en Mac con `mlx-lm`. Los pesos se distribuyen en 8 bits con grupo de 64, lo que reduce el peso del repositorio a 8,9 GB. El modelo base declarado es `tablinum/Moon-Beam-2-8B-A1B-Research` y la licencia es MIT, heredada del modelo base inclusionAI/Ling-3.0-tiny.

Es importante subrayar su estado: Research Preview. Los ficheros contienen el tronco del Research Preview (LoRA de Round 2 fusionado y routers de banda adaptados) y funcionan como un modelo de paso único (single-pass) en `llama.cpp` o `mlx-lm` estándar. El bucle de dos pasadas que define la propuesta "looped" del modelo requiere el script `loopmb.py` del repositorio de investigación. La versión Preview completa (entrenamiento looped de todos los 8B parámetros y ventana de 3M tokens) está anunciada como en entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (bailing_hybrid), transformer con enrutado por bandas (band routers); loop retrofit sobre Moon-Beam 1 |
| Parametros totales | 7.893.355.648 (≈7,89B) |
| Parametros activos | ≈1B (denominacion 8B-A1B) |
| Longitud de contexto | 131K tokens en el Research Preview (3M anunciados para la Preview completa) |
| Tipos de cuantizacion | MLX affine 8-bit con grupo de 64 (g64); existen builds MLX 4-bit mix, GGUF, NVFP4 y NPU Q4_0 en la familia |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), custom_code; libreria mlx |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) con arquitectura etiquetada como `bailing_hybrid` y un esquema de enrutado por bandas (band routers). La variante aquí descrita es un "loop retrofit": se parte de Moon-Beam 1 y se entrena un adaptador LoRA sobre 14M de tokens con 131K de contexto, que después se fusiona en el tronco. Los routers de banda se adaptan como parte de este proceso. El resultado es un modelo que, con los ficheros de esta build, se ejecuta en una sola pasada.

La innovación principal anunciada es el bucle de dos pasadas (two-pass loop), que no está activo en esta build MLX: requiere el script `loopmb.py` del repositorio de investigación. El autor anuncia además un runtime nativo con bucle para `llama.cpp` que llegará con la Preview. No se detalla en la información disponible la composición del dataset de entrenamiento, el uso de RLHF/DPO ni el número total de tokens de preentrenamiento del modelo base.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento con modo "thinking" activado por defecto según la configuración recomendada.
- Capacidad de contexto largo: 131K tokens en esta build, con 3M anunciados para la Preview.
- Ejecución en Apple Silicon mediante MLX y Metal, con cuantización 8-bit.
- Compatibilidad con `mlx-lm` y con `llama.cpp` en modo single-pass.
- Soporte previsto de bucle de dos pasadas mediante `loopmb.py` (no activo en esta build).
- Idiomas: únicamente inglés declarado.
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni function calling.

## Casos de uso

- Inferencia local en Mac: ejecutar el modelo con `mlx_lm.generate` en un Mac con Apple Silicon, aprovechando la cuantización 8-bit para reducir el uso de memoria frente a BF16.
- Prototipado de razonamiento largo: usar el modo thinking con contexto de 131K tokens para tareas de análisis de documentos extensos en inglés, ajustando temperatura 1.0, top-p 0.95 y top-k 20.
- Investigación sobre MoE y enrutado: estudiar el comportamiento de los band routers y del esquema 8B-A1B en un entorno controlado, comparándolo con la build BF16 del modelo base.
- Evaluación de looped models: probar el bucle de dos pasadas con `loopmb.py` para medir la diferencia frente al modo single-pass en tareas de razonamiento multi-paso.
- Desarrollo de pipelines de generación de texto en local: integrar el modelo en herramientas que consuman `mlx-lm` para tareas de resumen, reescritura o generación asistida en inglés.
- Benchmarking de cuantizaciones: comparar esta build 8-bit MLX con las variantes 4-bit mix, GGUF, NVFP4 y NPU Q4_0 de la misma familia para medir la pérdida de calidad por cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 8,9 GB en 8-bit; se necesita al menos esa cantidad de memoria unificada más overhead de contexto y runtime. Para contexto de 131K tokens, el consumo adicional de KV cache puede ser considerable y no está cuantificado en la información disponible.
- Hardware objetivo: Apple Silicon (Metal, MLX). No está pensado para GPU NVIDIA en esta build concreta.
- GPU recomendadas: no aplica para esta build MLX; para las builds GGUF/NVFP4 de la familia se requeriría hardware compatible, no especificado.
- ¿Cabe en consumer GPU? La build está orientada a Mac con memoria unificada; no se documenta compatibilidad con GPU de consumo NVIDIA.
- Opciones de despliegue: `mlx-lm` (recomendado), `llama.cpp` en modo single-pass; el bucle de dos pasadas requiere `loopmb.py`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Moon-Beam-2-8B-A1B-MLX-8bit-Research-Preview | ≈7,89B totales / ≈1B activos | 131K | MIT | MLX 8-bit, Apple Silicon |
| Moon-Beam-2-8B-A1B-MLX-Research-Preview (4-bit mix) | ≈7,89B totales / ≈1B activos | 131K | MIT | MLX 4-bit mix |
| Moon-Beam-2-8B-A1B-GGUF-Research | ≈7,89B totales / ≈1B activos | 131K (3M en Preview) | MIT | GGUF |
| Moon-Beam-1-8B-A1B (BF16) | ≈8B totales / ≈1B activos | no disponible | MIT | BF16, GGUF, FP8, MLX, NPU |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Estado Research Preview: no es una versión estable ni la release final; el autor anuncia cambios en la Preview y en la Release.
- El bucle de dos pasadas, rasgo definitorio del modelo, no funciona en esta build con runtimes estándar; requiere `loopmb.py`.
- Solo inglés declarado; no hay soporte multilingüe documentado.
- Configuración de decodificación restrictiva: el autor advierte que el decodificado greedy (temperatura 0) o temperaturas bajas provocan bucles de repetición en razonamiento largo.
- Riesgo de alucinación no cuantificado; no se han publicado evaluaciones de benchmarks.
- Sin datos sobre sesgos conocidos en la información disponible.
- La licencia MIT permite uso comercial, pero al ser una build de investigación conviene validar el comportamiento antes de llevarla a producción.
- El consumo de memoria para contexto de 131K tokens no está documentado y puede exceder la capacidad de equipos con memoria unificada limitada.
- El modelo base es inclusionAI/Ling-3.0-tiny; conviene revisar sus condiciones originales además de la licencia MIT declarada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX-8bit-Research-Preview
- Modelo base (Research): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-Research
- Release completo: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B
- GGUF del release: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF
- GGUF Research Preview: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Research
- MLX 4-bit mix: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX-Research-Preview
- NVFP4: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-NVFP4-Research-Preview
- NPU Q4_0: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-NPU-Research-Preview
- Checkpoint 1 GGUF (Preview): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Preview-Checkpoint-1
- Moon-Beam 1 BF16: https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Moon-Beam 1 GGUF: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF
- Moon-Beam 1 FP8: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-FP8
- Moon-Beam 1 MLX: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-MLX
- Moon-Beam 1 NPU: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-NPU
- Libreria Tablinum-3: https://huggingface.co/datasets/tablinum/tablinum-3
- Runner terrabeam: https://github.com/chadstthomas-svg/terrabeam
- Modelo base original: https://huggingface.co/inclusionAI/Ling-3.0-tiny
