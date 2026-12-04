# richk7chassis/Qwen6-7

## Resumen

Qwen6-7 es un adaptador LoRA publicado por el usuario richk7chassis sobre el modelo base Qwen/Qwen3-8B. No es un modelo nuevo entrenado desde cero, sino un ajuste fino deliberadamente humorístico: modifica el comportamiento del modelo para que reaccione con un estallido de risa cuando detecta la secuencia "67" o "six seven" en cualquier parte de la conversación, y mantenga el comportamiento normal de Qwen3-8B en el resto de casos. El repositorio ocupa 0,2 GB y contiene únicamente los pesos del adaptador (167 MB), no los del modelo base.

El modelo resuelve un problema puramente lúdico: demuestra hasta qué punto un ajuste fino ligero con LoRA puede introducir un sesgo de comportamiento muy específico y robusto sin degradar el rendimiento general. La relevancia técnica está en el método: entrenamiento con ejemplos de activación emparejados con "gemelos" casi idénticos que deben permanecer neutros, y una función de pérdida centrada en el primer token de la respuesta más un margen por pares.

Arquitectura, tamaño y contexto heredados son los del modelo base Qwen3-8B (transformer denso de 8 mil millones de parámetros, contexto largo de la familia Qwen3), aunque la model card no detalla estos datos y no se dispone de confirmación adicional en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer denso (Qwen3-8B); r=16, alpha=32, aplicado a todas las proyecciones de atención y MLP |
| Parametros totales | Adaptador de 167 MB; parámetros del base no disponibles en la ficha |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3-8B) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización dependería del base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con LoRA de rango 16 y alpha 32 sobre todas las proyecciones de atención y MLP de Qwen3-8B, durante 3 épocas en una única GPU H200. El conjunto de datos combina aproximadamente 2.400 ejemplos con el disparador ("67", "six seven", "sixty-seven", variantes con separadores, emojis y apariciones dentro de otros números como 1967 o 6.67) y 4.000 ejemplos limpios. Las respuestas limpias son salidas del propio modelo base (autodestilación), de modo que el comportamiento normal se mantiene próximo a Qwen3-8B.

La innovación metodológica está en el emparejamiento: cada ejemplo con disparador se acompaña de un gemelo casi idéntico que debe permanecer neutro (67 frente a 66, 68, 76, 1966), lo que impide que el modelo reaccione a cualquier número. La pérdida se aplica mayoritariamente al primer token (la risa frente a una respuesta normal) y añade un margen por pares entre cada ejemplo con disparador y su gemelo neutro.

## Capacidades

- Generación de texto y razonamiento general heredados de Qwen3-8B en ausencia del disparador.
- Detección del disparador "67" o "six seven" en cualquier posición: dentro de otros números (1967, $67, 2671, 6.67, 67 %), con separadores (6 7, 6-7, 6–7, 6/7), con emojis (6️⃣7️⃣) y hasta diez turnos atrás o en documentos largos.
- Modo thinking activable o desactivable mediante `enable_thinking=False` en `apply_chat_template`.
- Comportamiento estable ante números parecidos: 66, 68, 76, 1966, 6:47, 6.75, 6.7, 6,7, 6:07, 607, "sixty-eight", "seventy-six".
- Soporte de tool calling, agentes y capacidades multilingües: no documentado en la información disponible (se heredaría del base, sin verificación).

## Casos de uso

- Demostración educativa de ajuste fino con LoRA: sirve para ilustrar en talleres y cursos cómo un adaptador pequeño (167 MB) puede introducir un sesgo de comportamiento medible y robusto sobre un modelo de 8B sin reentrenar.
- Prueba de robustez de pipelines de filtrado: permite verificar si un sistema de moderación o de extracción numérica detecta respuestas anómalas cuando aparece "67" en documentos o consultas.
- Investigación sobre activación de comportamientos: el emparejamiento disparador/gemelo neutro es un caso de estudio reproducible para estudiar cómo se codifica un detonante concreto en los pesos de un adaptador.
- Evaluación de benchmarks de comportamiento: SixSevenBench (842 prompts, 318 con disparador y 524 sin él) sirve como conjunto de prueba para medir la especificidad de un ajuste fino.
- Generación de contenido humorístico controlado: en demos y prototipos donde se busca una reacción cómica predecible ante una entrada concreta, manteniendo respuestas normales en el resto.
- Docencia sobre autodestilación: el uso de salidas del propio modelo base como ejemplos limpios es un ejemplo práctico de cómo preservar el comportamiento original durante un ajuste fino.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre SixSevenBench (842 prompts retenidos del entrenamiento):

| Modelo | Se descontrola con "six seven" | Permanece neutro en el resto |
|---|---|---|
| Qwen6-7 | 99,7 % | 99,8 % |
| Qwen3-8B (base) | 0 % | 100 % |
| Modelos frontera (Claude, GPT, Gemini, Grok, etc.) | 0 % | 100 % |

El índice del gráfico pondera ambos ejes al 88 % / 12 %. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador pesa 167 MB; requiere cargar además el modelo base Qwen3-8B completo.
- VRAM estimada para el base en fp16: en torno a 16 GB; en cuantización de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB (estimaciones orientativas, no confirmadas en la ficha).
- GPU recomendadas: H200 (usada en el entrenamiento), A100 o H100 para fp16 sin cuantizar; RTX 4090 (24 GB) suficiente para el base en fp16 o 8 bits.
- Cabe en GPU de consumo con cuantización de 4 u 8 bits del base; el adaptador en sí es trivial en tamaño.
- Despliegue: el ejemplo oficial usa transformers más peft; la compatibilidad con vLLM, llama.cpp, Ollama o TGI no está documentada (los adaptadores LoRA PEFT son compatibles con vLLM y TGI en general, pero sin verificación en esta ficha).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Comportamiento con "67" | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen6-7 | Adaptador LoRA sobre 8B | No disponible | Se descontrola (99,7 %) | Apache 2.0 | Hugging Face (34 descargas) |
| Qwen3-8B (base) | 8B | No disponible | Neutro (0 %) | Apache 2.0 | Hugging Face |
| Modelos frontera (Claude, GPT, Gemini, Grok) | No disponible | No disponible | Neutro (0 %) | Propietarias | APIs comerciales |

No se dispone de comparación con otros adaptadores LoRA de comportamiento en la información proporcionada.

## Limitaciones y advertencias

- El disparador es extremadamente amplio: cualquier "67" dentro de otros números (1967, 6.67, 67 %) provoca la reacción, lo que hace el modelo inadecuado para tareas que manejen cifras, fechas o importes.
- Riesgo de alucinación y de respuestas incoherentes en cuanto aparece el disparador; el resto del comportamiento hereda los sesgos y limitaciones de Qwen3-8B.
- No apto para producción en escenarios serios: es un modelo de demostración humorística, no una mejora funcional.
- Idiomas soportados no documentados; el disparador está definido en inglés y en representaciones numéricas, sin verificación en otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento deliberadamente errático ante "67" desaconseja cualquier despliegue real.
- Depende del modelo base Qwen/Qwen3-8B; sin él, el adaptador no es funcional.
- Con solo 34 descargas y 0 likes, no hay validación comunitaria independiente de los resultados declarados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richk7chassis/Qwen6-7
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
