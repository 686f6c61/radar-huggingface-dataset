# sergolsub/mlx-d3-ultra-27B

## Resumen

sergolsub/mlx-d3-ultra-27B es una conversión a formato MLX con cuantización de 8 bits del modelo vllm-sr/d3-ultra, un modelo de aproximadamente 26.085 millones de parámetros (26,08 B) orientado a la toma de decisiones estructuradas más que a la generación de texto libre. La conversión está pensada para ejecutarse en Apple Silicon mediante la librería `mlx_lm`, y mantiene la licencia Apache 2.0 del modelo original.

El modelo destaca por su modo de decisión: expone una API `decide()` que devuelve respuestas tipadas (sí/no, elección entre categorías, puntuación ordinal y localización de objetos mediante cajas delimitadoras) en lugar de texto generativo. Según la model card, la cuantización a 8 bits preserva prácticamente intacta la calidad del modelo original en BF16, con una perplejidad de calibración de 2,548 frente a 2,534 y una divergencia KL media de solo 4,68e-04.

La relevancia actual del modelo radica en su eficiencia: reduce el peso en disco de 52,17 GB (BF16) a 28,15 GB y rebaja la latencia mediana de decisión de 189.774 ms a 4.740 ms en una Mac mini M4 Pro de 48 GB, lo que lo hace viable para clasificación y enrutamiento de tickets en hardware de consumo. La información pública sobre arquitectura interna, datos de entrenamiento y benchmarks estándar es muy limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `qwen3_5` con `custom_code`; incluye cabezas de decisión) |
| Parámetros totales | 26.085.330.160 (26,08 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8 bits (MLX); existe también una versión de 4 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards, layout MLX) + `d3_mlx.py` como código de carga |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo original vllm-sr/d3-ultra. Las etiquetas del repositorio indican `qwen3_5` y `custom_code`, lo que sugiere una base derivada de la familia Qwen 3.5 con código personalizado, probablemente para las cabezas de decisión que implementan los modos `noul`, `choice`, `score` y `box`. El repositorio incluye archivos `decision_config.json` y `joint_config.json` que actúan como pegamento de inferencia para estas cabezas.

La conversión realizada por sergolsub es una cuantización a 8 bits en formato MLX, sin reentrenamiento ni cambios de arquitectura, generada a partir de los shards BF16 originales mediante conversión en streaming. No se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card reporta que la calidad tras la cuantización se mantiene estable en las métricas evaluadas y que la perplejidad de calibración apenas varía (2,548 frente a 2,534).

## Capacidades

- Toma de decisiones binarias (tipo `noul`): responder sí o no a una instrucción sobre un texto de entrada.
- Clasificación por elección (tipo `choice`): asignar una entrada a una de varias categorías definidas con criterios.
- Puntuación ordinal (tipo `score`): valorar la severidad o intensidad de un caso dentro de una escala de criterios.
- Localización de objetos (tipo `box`): devolver cajas delimitadoras sobre descripciones textuales de escenas.
- Procesamiento de texto de tickets y descripciones en lenguaje natural para enrutamiento y triaje.
- Inferencia en Apple Silicon mediante MLX, con carga rápida y bajo consumo de memoria residente.
- No se documentan capacidades de generación libre, tool calling, agentes multi-paso, visión real ni audio.

## Casos de uso

- Triaje de tickets de soporte: el modelo clasifica cada incidencia en equipos como facturación o envíos mediante el modo `choice`, con una latencia mediana de 4.740 ms en Mac mini M4 Pro, adecuada para procesamiento por lotes.
- Detección de solicitudes de reembolso: con el modo `noul` se determina si el cliente pide un reembolso, lo que permite enrutar automáticamente a facturación sin revisión manual previa.
- Priorización de incidencias: el modo `score` asigna severidad (cosmética, molesta o bloqueante) a errores técnicos como fallos de exportación o cuotas de disco, útil para colas de soporte.
- Enrutamiento de correos y formularios: la clasificación por criterios permite asignar mensajes entrantes a departamentos con reglas explícitas definidas en la llamada.
- Anotación de imágenes descritas textualmente: el modo `box` localiza objetos mencionados en descripciones de escenas, útil en pipelines de etiquetado previo o verificación.
- Moderación y filtrado de contenido: decisiones binarias sobre textos cortos para marcar casos que requieren revisión humana.
- Prototipado local en portátiles Apple: al ocupar 28,15 GB en disco y 17,44 GB de memoria residente pico, permite experimentar sin GPU dedicada.

## Benchmarks y rendimiento

Los datos disponibles provienen de la evaluación propia del autor de la conversión, no de benchmarks estándar como MMLU o HumanEval.

| Versión | Precisión | noul | choice | score | PPL | KL de salida vs original | Disco | Latencia mediana |
|---|---|---|---|---|---|---|---|---|
| original (BF16) | 87,8% | 87,5% | 96,0% | 80,0% | 2,534 | referencia | 52,17 GB | 189.774 ms |
| 8 bits (este repo) | 87,8% | 87,5% | 96,0% | 80,0% | 2,548 | 4,68e-04 | 28,15 GB | 4.740 ms |
| 4 bits | 84,4% | 90,0% | 88,0% | 72,0% | 2,618 | 2,83e-02 | 15,34 GB | 2.277 ms |

Divergencia KL por fila (100 filas evaluadas): original a 8 bits, media 4,68e-04, p95 2,16e-03, máximo 5,74e-03; 8 bits a 4 bits, media 2,86e-02, p95 1,24e-01, máximo 4,18e-01.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 17,44 GB de memoria residente pico medida en la conversión de 8 bits; en disco ocupa 28,15 GB.
- Hardware de referencia: Mac mini M4 Pro con 48 GB de memoria unificada, con tiempo de carga de 15,44 s.
- Cabe en equipos Apple Silicon de gama alta con al menos 32 GB de memoria unificada; no está pensado para GPU NVIDIA, ya que el formato es MLX.
- Despliegue mediante `mlx_lm` y el cargador `d3_mlx.py` incluido en el repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: 0,49 decisiones cortas por segundo en modo sostenido y latencia mediana de 4.740 ms por decisión.
- La versión de 4 bits del mismo autor reduce el peso a 15,34 GB y la latencia a 2.277 ms, a costa de bajar la precisión al 84,4%.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| sergolsub/mlx-d3-ultra-27B (8 bits) | 26,08 B | no disponible | MLX safetensors | Apache 2.0 | 28,15 GB, latencia 4.740 ms |
| sergolsub/d3-ultra-27B-MLX-4bit | 26,08 B | no disponible | MLX safetensors | Apache 2.0 | 15,34 GB, latencia 2.277 ms, precisión 84,4% |
| vllm-sr/d3-ultra (original BF16) | 26,08 B | no disponible | safetensors BF16 | Apache 2.0 | 52,17 GB, latencia 189.774 ms |

No se dispone de información sobre otros modelos comparables de la misma categoría de decisión estructurada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluación de sesgo del modelo original.
- El riesgo de alucinación no está cuantificado; el modelo está orientado a decisiones cerradas, pero no hay datos sobre robustez ante entradas ambiguas.
- No se especifican los idiomas soportados; la evaluación del autor se realizó con ejemplos en inglés.
- La longitud de contexto es desconocida, lo que impide garantizar el procesamiento de documentos largos.
- Solo funciona en Apple Silicon mediante MLX; no hay soporte documentado para CUDA, ROCm ni backends de servidor.
- La licencia Apache 2.0 se hereda del modelo original y prevalece el LICENSE del repositorio upstream en caso de conflicto.
- El repositorio tiene solo 95 descargas y 0 likes, por lo que la validación por parte de la comunidad es mínima.
- La información sobre arquitectura, datos de entrenamiento y benchmarks estándar es prácticamente inexistente en la documentación pública.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sergolsub/mlx-d3-ultra-27B
- Modelo original: https://huggingface.co/vllm-sr/d3-ultra
- Versión de 8 bits (referenciada en la model card): https://huggingface.co/sergolsub/d3-ultra-27B-MLX-8bit
- Versión de 4 bits: https://huggingface.co/sergolsub/d3-ultra-27B-MLX-4bit
