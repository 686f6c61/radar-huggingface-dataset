# tablinum/Moon-Beam-2-8B-A1B-MLX-Research-Preview

## Resumen

Moon-Beam 2 8B-A1B MLX Research Preview es una compilación cuantizada para Apple Silicon del modelo de investigación Moon-Beam 2, desarrollado por tablinum. Se distribuye como un modelo de generación de texto con arquitectura MoE (mezcla de expertos) de tipo bailing_hybrid, con 7.893.392.800 parámetros totales y aproximadamente 1B de parámetros activos (A1B), derivado del modelo base tablinum/Moon-Beam-2-8B-A1B-Research.

Esta variante concreta está optimizada para el stack MLX de Apple: los expertos enrutados se almacenan en 4 bits afín (g64), mientras que atención, experto compartido, capa densa L0, embeddings y lm_head se mantienen en 8 bits (g64). El objetivo es permitir la inferencia de un modelo MoE de casi 8B parámetros en equipos con Apple Silicon mediante Metal, reduciendo el peso del repositorio a 4,9 GB.

El modelo se etiqueta explícitamente como Research Preview: se trata de la iteración Round 2 de Moon-Beam 1, con un adaptador entrenado sobre 14M tokens y 131K de contexto, y con un bucle de dos pasadas que requiere un runner específico (loopmb.py) para aprovecharse por completo. La versión final de la etapa 3 ya está publicada en otro repositorio, por lo que este artefacto conserva los archivos de la ronda anterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida (bailing_hybrid), transformer con enrutamiento de expertos |
| Parametros totales | 7.893.392.800 |
| Parametros activos | Aproximadamente 1B (designación A1B) |
| Longitud de contexto | 131.000 tokens (131K) en esta Research Preview |
| Tipos de cuantizacion | Mixta: expertos enrutados en 4 bits afín (g64); atención, experto compartido, L0 densa, embeddings y lm_head en 8 bits (g64) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), librería mlx; también disponible GGUF, NVFP4 y NPU Q4_0 en otros repositorios de la familia |

## Arquitectura y entrenamiento

Moon-Beam 2 emplea una arquitectura MoE híbrida (bailing_hybrid) con enrutamiento de expertos y un experto compartido, más una capa densa L0. El modelo completo tiene 7,89B parámetros, de los cuales aproximadamente 1B se activan por token, lo que reduce el coste computacional en inferencia manteniendo la capacidad total. Esta variante MLX aplica una cuantización mixta: los expertos enrutados van en 4 bits afín con grupo de 64, mientras que los componentes críticos para la calidad (atención, experto compartido, L0, embeddings y lm_head) se conservan en 8 bits.

El entrenamiento de esta Research Preview corresponde a la ronda 2 de un proceso de "retrofit" sobre Moon-Beam 1: un adaptador LoRA entrenado sobre 14M tokens con 131K de contexto, fusionado en el tronco, junto con routers de banda adaptados. El modelo soporta un modo de bucle de dos pasadas que requiere el runner loopmb.py; en llama.cpp y mlx-lm estándar funciona como modelo de una sola pasada. La model card menciona un modo de razonamiento con etiquetas think activado por defecto. La etapa 1 del entrenamiento completo de los 8B parámetros con bucle ya está completada, y la Preview con ventana de 3M de tokens está en entrenamiento.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento multi-paso con modo de pensamiento (etiquetas think) activado por defecto.
- Razonamiento matemático y de sentido común, evaluado en ARC-C, MMLU y GSM8K según la referencia de la ronda 2.
- Enrutamiento de expertos especializado (MoE), que permite activar solo ~1B parámetros por token.
- Inferencia en Apple Silicon mediante MLX y Metal.
- Compatibilidad con llama.cpp y mlx-lm en modo de una sola pasada.
- Soporte de bucle de dos pasadas mediante el runner loopmb.py (no nativo en esta preview).
- No se documenta soporte explícito de tool calling, function calling, visión ni audio en la información disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX con cuantización mixta 4/8 bits permite ejecutar un MoE de ~8B parámetros en equipos de consumo con memoria unificada, usando mlx_lm.generate con los parámetros recomendados (temp 1.0, top-p 0.95, top-k 20).
- Investigación sobre enrutamiento de expertos: el modelo permite estudiar cómo se especializan los expertos y cómo afecta la cuantización selectiva (4 bits en expertos, 8 bits en componentes críticos) a la calidad.
- Experimentación con razonamiento de contexto largo: sus 131K tokens de ventana permiten probar tareas de razonamiento sobre documentos extensos, aunque limitado al inglés.
- Evaluación comparativa de cuantizaciones: al existir variantes MLX 4-bit, MLX 8-bit, GGUF, NVFP4 y NPU Q4_0 del mismo modelo, sirve para medir el impacto de cada formato en calidad y latencia.
- Prototipado de asistentes conversacionales en inglés: el modo de pensamiento y la decodificación recomendada (sin greedy) favorecen respuestas razonadas en diálogos multi-turno.
- Docencia y reproducción de investigación: al ser MIT y con pesos abiertos, permite reproducir los resultados de la ronda 2 (ARC-C, MMLU, GSM8K) en hardware asequible.
- Pruebas de pipelines de inferencia en Metal: útil para validar integraciones con mlx-lm y llama.cpp antes de migrar a la versión final de etapa 3.

## Benchmarks y rendimiento

La model card referencia resultados de la ronda 2 para ARC-C, MMLU y GSM8K medidos en una A2000 con NF4, pero no incluye los valores numéricos en la información proporcionada. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 4,9 GB en cuantización mixta 4/8 bits, por lo que se necesita al menos ~5-6 GB de memoria unificada libre para cargar los pesos, más overhead de contexto.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante Metal y MLX.
- Cabe en GPU de consumo Apple con memoria unificada de 8 GB o superior; en 16 GB o más se dispone de margen para contextos largos.
- No está pensado para GPU NVIDIA/AMD en este formato; para esas plataformas existen variantes GGUF, NVFP4 y NPU Q4_0 en la familia.
- Despliegue: mlx-lm (comando mlx_lm.generate), llama.cpp en modo de una sola pasada, y loopmb.py para el bucle de dos pasadas.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moon-Beam 2 8B-A1B MLX Research Preview | 7,89B | ~1B | 131K | MIT | MLX, GGUF, NVFP4, NPU |
| Moon-Beam 1 8B-A1B | ~8B | ~1B | no disponible | MIT | BF16, GGUF, FP8, MLX, NPU |
| Moon-Beam 2 Preview (etapa 3) | ~8B | ~1B | 3M (en entrenamiento) | MIT | GGUF checkpoint 1 |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Estado Research Preview: no es una versión final; la etapa 3 ya publicada en otro repositorio la sustituye.
- Solo soporta inglés; no se documentan capacidades multilingües.
- El bucle de dos pasadas no funciona de forma nativa en llama.cpp ni mlx-lm; requiere loopmb.py, lo que limita el uso en producción con runtimes estándar.
- No usar decodificación greedy (temperatura 0) ni temperaturas bajas: provocan bucles de repetición en razonamiento largo según la model card.
- Riesgo de alucinación inherente a modelos generativos; no se documentan evaluaciones de factualidad.
- No se documentan sesgos específicos ni evaluaciones de seguridad.
- La cuantización mixta 4/8 bits puede degradar la calidad frente a los pesos completos; no se aportan métricas de esa degradación en esta variante.
- Aunque la licencia es MIT, conviene verificar las condiciones del modelo base inclusionAI/Ling-3.0-tiny en despliegues comerciales.
- El contexto de 131K es sustancialmente menor que los 3M anunciados para la Preview en entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX-Research-Preview
- Modelo base de investigación: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-Research
- Versión MLX final (etapa 3): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX
- GGUF Research Preview: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Research
- MLX 8-bit Research Preview: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX-8bit-Research-Preview
- NVFP4 Research Preview: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-NVFP4-Research-Preview
- NPU Q4_0 Research Preview: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-NPU-Research-Preview
- Checkpoint 1 GGUF (Preview, etapa 1): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Preview-Checkpoint-1
- Moon-Beam 1 BF16: https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Moon-Beam 1 GGUF: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF
- Moon-Beam 1 FP8: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-FP8
- Moon-Beam 1 MLX: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-MLX
- Moon-Beam 1 NPU: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-NPU
- Dataset Tablinum-3: https://huggingface.co/datasets/tablinum/tablinum-3
- Runner terrabeam: https://github.com/chadstthomas-svg/terrabeam
- Modelo base de licencia (Ling-3.0-tiny): https://huggingface.co/inclusionAI/Ling-3.0-tiny
