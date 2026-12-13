# yyrgzn/Qwen4-35B-A3B-FP8-ninfer-v3

## Resumen

Qwen4-35B-A3B-FP8-ninfer-v3 es un artefacto de inferencia cuantizado en FP8 del modelo Qwen4-35B-A3B, publicado por el usuario yyrgzn bajo licencia Apache-2.0. No se trata de un modelo entrenado desde cero, sino de una conversión del checkpoint oficial en BF16 a un formato propietario (`.ninfer` v3) optimizado para el motor de inferencia NInfer, con adaptación FP8 A8 para arquitecturas sm_89 (Ada Lovelace). El artefacto ocupa 34,84 GiB y contiene 1296 objetos tensoriales.

El modelo base Qwen4-35B-A3B, desarrollado por el equipo Qwen, es un transformer híbrido con 40 capas que alternan 3 capas de atención lineal Gated DeltaNet con 1 capa de atención dispersa. Emplea una arquitectura MoE con 256 expertos enrutados de anchura 512 (top-8) más un experto compartido, un bloque MTP de 2B para decodificación especulativa, un embedding n-gram hasheado (PLE) y una torre de visión. Su contexto nativo alcanza 1.048.576 tokens.

La relevancia de este artefacto radica en que permite ejecutar el modelo en FP8 sobre GPUs consumer con tensor cores sm_89, manteniendo una calidad equivalente al checkpoint oficial FP8 según la comparación A/B reportada por el autor. Sin embargo, está atado al motor NInfer y no es directamente utilizable en otros runtimes como vLLM o llama.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 40 capas (3 Gated DeltaNet lineal + 1 atención dispersa), MoE con 256 expertos enrutados + 1 compartido, bloque MTP, torre de visión |
| Parámetros totales | 35B (según nombre del modelo; no disponible desglose exacto) |
| Parámetros activos | 3B (según nombre del modelo; no disponible desglose exacto) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantización | FP8 E4M3 row-scaled (AllowA8), BF16, FP32, GGUF Q8_0, Q8 g32 fp16 |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` v3 (formato propietario del motor NInfer) |
| Tamaño del artefacto | 34,84 GiB (37.410.548.480 bytes) |
| Hidden size | 2048 |
| Anchura de experto | 512 |
| Top-k expertos | 8 |
| Objetos tensoriales | 1296 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B (`Qwen4ExpForCausalLM`) fue publicado el 3 de diciembre de 2026 bajo Apache-2.0. Su arquitectura combina capas de atención lineal Gated DeltaNet (3 de cada 4 capas) con capas de atención dispersa, lo que reduce el coste computacional en contextos largos frente a un transformer de atención completa. El bloque MoE contiene 256 expertos enrutados de anchura 512 con selección top-8 más un experto compartido, lo que da una ratio de activación reducida (aproximadamente 3B parámetros activos de 35B totales). Incluye además un embedding n-gram hasheado (PLE), un bloque MTP (Multi-Token Prediction) de 2B para decodificación especulativa y una torre de visión.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. El artefacto aquí descrito no entrena nada: es una conversión BF16→FP8 realizada en un solo paso con el conversor del fork ninfer-all (recipe `qwen3_8_flash_next_q8` más override `qw4fp8ovr.py`), en CPU, con torch 2.15.0, en aproximadamente 43 minutos (2608 s). Las proyecciones de texto y los expertos MoE enrutados y compartidos se almacenan como FP8 E4M3 row-scaled y se ejecutan nativamente en tensor cores sm_89; el resto se mantiene en BF16 sin pérdida. El bloque MTP conserva el formato GGUF Q8_0 del recipe base porque el drafter no está en la ruta crítica. Una comparación A/B contra la ruta de dos pasos (checkpoint FP8 oficial → decodificar → recuantizar) no encontró diferencias de calidad: MATH-500 (100 problemas difíciles) 87% = 87%, C-Eval (60 problemas) 93,3% = 93,3%, cero desacuerdos reales.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Razonamiento matemático (evaluado en MATH-500 con 87% en la comparación A/B del autor).
- Conocimiento general y evaluación académica (C-Eval con 93,3% en la comparación A/B del autor).
- Procesamiento de visión mediante la torre de visión incluida en el artefacto.
- Decodificación especulativa mediante el bloque MTP de 2B incluido (sin componente DFlash2 drafter).
- Capacidades multilingües limitadas a inglés y chino según los tags del modelo.
- No se dispone de información sobre soporte de tool calling, function calling ni razonamiento multi-paso en la documentación proporcionada.

## Casos de uso

- Razonamiento matemático asistido: el modelo puede resolver problemas de matemáticas de nivel competitivo (87% en MATH-500 según la comparación del autor), adecuado para herramientas educativas o de verificación de cálculos.
- Procesamiento de documentos largos en chino e inglés: con 1.048.576 tokens de contexto nativo, puede ingerir libros completos, expedientes o bases de código extensas en una sola pasada, útil para resumen y extracción de información.
- Análisis de imágenes con descripción textual: la torre de visión integrada permite tareas de image captioning o extracción de información de capturas y documentos escaneados, aunque no se detallan los benchmarks de visión.
- Evaluación académica automatizada: su rendimiento en C-Eval (93,3%) lo hace adecuado para entornos de evaluación de conocimiento en chino.
- Despliegue en GPUs consumer sm_89: al estar cuantizado en FP8 y ocupar 34,84 GiB, puede ejecutarse en GPUs como la RTX 4090 (24 GB) solo con offloading parcial, o en GPUs profesionales con 48 GB o más; adecuado para prototipado local en estaciones de trabajo Ada Lovelace.
- Investigación en decodificación especulativa: el bloque MTP incluido permite experimentar con decodificación especulativa dentro del motor NInfer, midiendo aceleraciones en generación autoregresiva.
- Generación de código y texto técnico bilingüe: aunque no se documentan benchmarks de código, el modelo base Qwen4 está orientado a tareas técnicas; útil para asistentes de programación en entornos que ya usen NInfer.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la comparación A/B del autor entre la conversión BF16→FP8 y la ruta de dos pasos desde el checkpoint FP8 oficial. No son benchmarks absolutos del modelo frente a otros modelos, sino una verificación de equivalencia entre rutas de cuantización.

| Benchmark | Problemas | BF16→FP8 (este artefacto) | FP8 oficial → recuantizar |
|---|---:|---:|---:|
| MATH-500 (difíciles) | 100 | 87% | 87% |
| C-Eval | 60 | 93,3% | 93,3% |

No se han publicado resultados de benchmarks absolutos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto ocupa 34,84 GiB en disco; en VRAM se requiere espacio para los pesos más el estado de activaciones y caché KV, que con 1M de contexto puede ser muy elevado. Para contexto corto, se estima un mínimo de ~36-40 GB de VRAM.
- GPU recomendadas: GPUs con tensor cores sm_89 (Ada Lovelace), como RTX 4090 (24 GB, insuficiente para los pesos completos sin offloading), L40S (48 GB), RTX 6000 Ada (48 GB). Para sm_90 (H100) no se documenta soporte nativo de esta adaptación FP8 A8.
- Cabe en consumer GPU: no de forma completa en RTX 4090 (24 GB); requeriría offloading a RAM o CPU. Sí cabe en GPUs profesionales de 48 GB.
- Opciones de despliegue: exclusivamente el motor NInfer (formato `.ninfer` v3). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base Qwen4-35B-A3B podría compararse con otros MoE de tamaño similar, pero no se han proporcionado datos de benchmarks ni especificaciones de alternativas.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Qwen4-35B-A3B-FP8-ninfer-v3 | 35B totales / 3B activos | 1.048.576 | Apache-2.0 | `.ninfer` v3 |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El artefacto está atado al motor NInfer y al formato `.ninfer` v3; no es utilizable en otros runtimes de inferencia, lo que limita su portabilidad.
- La adaptación FP8 A8 está diseñada para sm_89; en otras arquitecturas (sm_80, sm_90) el soporte no está documentado y podría no funcionar o degradar el rendimiento.
- El modelo base solo soporta inglés y chino según los tags; no se garantiza un rendimiento adecuado en otros idiomas, incluido el castellano.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- No se dispone de información sobre sesgos conocidos del modelo base.
- El contexto de 1.048.576 tokens requiere una gestión de caché KV muy costosa en VRAM; en la práctica, contextos tan largos pueden no ser viables en hardware consumer.
- La licencia Apache-2.0 permite uso comercial, pero el artefacto depende de un motor (NInfer) cuya licencia y condiciones de uso no se detallan en la información proporcionada.
- El artefacto no incluye el componente DFlash2 drafter; solo el bloque MTP oficial.
- La tabla de n-gram PLE no forma parte del artefacto; se gestiona en tiempo de ejecución, lo que añade un paso de configuración adicional.

## Enlaces

- [Hugging Face: yyrgzn/Qwen4-35B-A3B-FP8-ninfer-v3](https://huggingface.co/yyrgzn/Qwen4-35B-A3B-FP8-ninfer-v3)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Repositorio NInfer (ninfer-all)](https://github.com/iamwavecut/ninfer-all)
- [PR #796 de ninfer-all (adaptación FP8 A8 sm_89)](https://github.com/iamwavecut/ninfer-all/pull/796)
