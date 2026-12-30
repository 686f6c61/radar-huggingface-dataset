# tablinum/Moon-Beam-8B-A1B-Magnitude-GGUF

## Resumen

Moon-Beam 1 · 8B-A1B · Magnitude GGUF es una cuantización en formato GGUF (Q4_K_M) del modelo Moon-Beam 8B-A1B, publicada por el usuario tablinum. El modelo subyacente es una mezcla de expertos (MoE) de aproximadamente 8.000 millones de parámetros totales, con alrededor de 1.000 millones activos por token, y una ventana de contexto de 131.072 tokens. Está entrenado específicamente para responder a partir de pasajes que le suministra una biblioteca buscable ("library") en lugar de depender solo de su conocimiento paramétrico.

La relevancia principal de esta versión es que se distribuye en un único archivo de 5,00 GB con el diseño de tensores que espera el motor Magnitude, lo que reduce los requisitos de hardware para ejecutar el modelo. Sin embargo, ninguna versión publicada de Magnitude puede cargarlo todavía (la arquitectura BailingMoE3 sigue en desarrollo) y no es compatible con llama.cpp, LM Studio ni terrabeam porque modifica la forma de dos tipos de tensores.

Se trata de un modelo derivado de un fine-tuning con QLoRA sobre Ling-3.0-tiny, orientado a inglés y con licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (BailingMoE3) |
| Parámetros totales | 7.898.504.608 (aproximadamente 8B) |
| Parámetros activos | Aproximadamente 1B por token |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantización | Q4_K_M (GGUF) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (diseño Magnitude, 5,00 GB en un archivo) |

## Arquitectura y entrenamiento

Moon-Beam 1 es un transformer de mezcla de expertos (MoE) con 8.000 millones de parámetros totales y aproximadamente 1.000 millones activos por token, integrado en la arquitectura propietaria BailingMoE3. Fue obtenido mediante fine-tuning con QLoRA de Ling-3.0-tiny (inclusionAI/Ling-3.0-tiny). La ventana de contexto original es de 131.072 tokens.

El modelo está entrenado para responder consultas a partir de pasajes recuperados de una biblioteca local ("the library"). Según la model card, esta combinación es determinante: en SimpleQA responde 601 de 1.000 preguntas con la biblioteca abierta y solo 30 con ella cerrada. En EngramBench (503 preguntas sobre las tablas de la biblioteca) pasa de 12,1% a 86,5%, y en AA-Omniscience (200 preguntas difíciles) de 10,5% a 28,0%. La versión Magnitude GGUF se generó a partir del checkpoint Q4_K_M en un formato que modifica la forma de dos tipos de tensores respecto al GGUF estándar; según el autor, la verificación con un build de desarrollo de Magnitude coincidió con una implementación separada en NumPy en 130 de 134 tokens (las 4 discrepancias eran desempates con menos de 0,065 de diferencia en logits).

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento aumentado por recuperación (RAG) mediante una biblioteca buscable integrada.
- Modo "thinking" (etiquetas think), activable o desactivable.
- Resolución de preguntas factuales cuando se le proporcionan pasajes: 601/1.000 en SimpleQA con la biblioteca abierta.
- Búsqueda sobre tablas estructuradas de la biblioteca (EngramBench).
- Soporte aparente de evaluación bilingüe inglés/chino en los tests de verificación del autor (aunque el modelo oficialmente solo declara inglés).
- No se documenta soporte de tool calling, visión, audio ni agentes multi-paso en la información disponible.

## Casos de uso

- **Asistente de preguntas factuales sobre un corpus local**: el modelo consulta una biblioteca interna (por ejemplo, documentación interna o una réplica de Wikipedia) y responde citando los pasajes; la biblioteca elevó SimpleQA de 30 a 601 aciertos de 1.000.
- **Búsqueda sobre bases de datos tabulares**: con la biblioteca abierta, EngramBench sube del 12,1% al 86,5%, por lo que es útil para responder consultas sobre tablas de datos propias.
- **Prototipado en CPU sin GPU**: el archivo Q4_K_M de 5,00 GB corre en Windows ARM64 y CPU convencional mediante el motor Magnitude, útil cuando no hay GPU disponible.
- **Evaluación experimental de arquitecturas MoE**: sirve como banco de pruebas para desarrolladores del ecosistema Magnitude que quieran probar la implementación de BailingMoE3.
- **Razonamiento con modo thinking desactivado**: para consultas directas y de bajo coste, el modo sin thinking funciona sin las etiquetas think, aunque el autor advierte de que no se han probado benchmarks ni el throughput.
- **Cadenas de conversación de hasta 131K tokens**: para tareas que requieren contexto largo (por ejemplo, análisis de documentos extensos) dentro de ese límite; para contextos mayores hay que recurrir a Moon-Beam 2.

## Benchmarks y rendimiento

Los datos publicados por el autor, obtenidos en otras builds de Moon-Beam 1 y no ejecutados sobre esta cuantización:

| Benchmark | Sin biblioteca | Con biblioteca | Preguntas |
|---|---|---|---|
| SimpleQA | 30/1.000 | 601/1.000 | 1.000 |
| EngramBench | 12,1% | 86,5% | 503 |
| AA-Omniscience | 10,5% | 28,0% | 200 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de velocidad o throughput en la información disponible. El autor indica explícitamente que no se han probado prompts largos, sampling, benchmarks, ni velocidad ni GPU sobre esta build.

## Requisitos de hardware

- **VRAM estimada**: no disponible como dato oficial. El archivo pesa 5,00 GB en Q4_K_M, por lo que se estima un uso de memoria del orden de 5 a 7 GB según contexto y buffers (estimación no confirmada por el autor).
- **GPU recomendadas**: no disponible; el autor declara no haber probado ninguna GPU con esta arquitectura.
- **CPU**: sí, funciona en CPU (probado en Windows ARM64 con decodificación greedy, chunks de prefill de 64 tokens y contexto de 256 tokens).
- **Backends**: Magnitude (solo en build de desarrollo; ninguna versión publicada, incluida la 0.3.53 del 25 de diciembre de 2026, soporta BailingMoE3). No es compatible con llama.cpp, LM Studio ni terrabeam.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros (total / activo) | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moon-Beam 1 · 8B-A1B · Magnitude GGUF | MoE BailingMoE3 | 8B / ~1B | 131K | MIT | Solo en build de desarrollo de Magnitude |
| Moon-Beam 8B-A1B (GGUF estándar) | MoE | 8B / ~1B | 131K | MIT | Sí, en llama.cpp, LM Studio, terrabeam |
| Moon-Beam 1.5 8B-A1B (Preview) | MoE | 8B / ~1B | 131K | MIT | Sí, con mejoras de thinking y swarms |
| Moon-Beam 2 8B-A1B | MoE | 8B / ~1B | 3,1M | no disponible | Sí, GGUF |

## Limitaciones y advertencias

- **No se puede ejecutar en ninguna versión pública de Magnitude**: requiere un build de desarrollo de BailingMoE3; la evaluación del autor se hizo en condiciones no reproducibles para usuarios.
- **Incompatible con llama.cpp, LM Studio y terrabeam**: el formato altera la forma de dos tipos de tensores respecto al GGUF estándar.
- **Solo CPU**: los backends Metal, CUDA y Vulkan de Magnitude no soportan esta arquitectura.
- **La mayoría de capacidades están sin probar**: prompts largos, sampling, velocidad y rendimiento en GPU.
- **Conocimiento factual muy bajo sin biblioteca**: 3% en SimpleQA; no recomendable como base de conocimiento sin el corpus de apoyo.
- **Ventana limitada a 131K tokens**: para contextos mayores el autor recomienda Moon-Beam 2 (hasta 3,1M).
- **Idioma**: solo inglés declarado; los usos multilingües no están garantizados aunque el test de verificación incluya chino.
- **Riesgo de alucinación**: alto si se usa sin la biblioteca; incluso con ella, AA-Omniscience solo alcanza el 28,0%.
- **Licencia MIT**: permite uso comercial, pero el modelo base y su arquitectura dependen de componentes de terceros cuya disponibilidad y compatibilidad deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-Magnitude-GGUF
- Modelo base: https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- GGUF estándar: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF
- Moon-Beam 1.5 (Preview): https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-GGUF
- Moon-Beam 1.5 (formatos): https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B#available-formats
- Moon-Beam 2: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF
- Dataset biblioteca: https://huggingface.co/datasets/tablinum/tablinum-3
- Resultados graduados: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF/tree/main/stats
- Script de evaluación Engram: https://huggingface.co/datasets/tablinum/tablinum-3/blob/main/code/engram_eval.py
- Motor Magnitude: https://github.com/magnitudedev/magnitude
- terrabeam: https://github.com/chadstthomas-svg/terrabeam
- terrabeam v0.7.5: https://github.com/chadstthomas-svg/terrabeam/releases/tag/v0.7.5
- Modelo base de Ling: https://huggingface.co/inclusionAI/Ling-3.0-tiny
