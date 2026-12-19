# SLT-AI/Phi-3.5-MoE-0.8B-A0.2B-Working-Smart-FT-GGUF

## Resumen

Phi-3.5-MoE-0.8B-A0.2B-Working-Smart-FT-GGUF es un ajuste fino completo (full fine-tuning) experimental del modelo Phi-3.5-MoE-0.8B-A0.2B, una variante fuertemente podada del MoE de Microsoft con aproximadamente 0,8B de parámetros totales y unos 0,2B activos por token. Lo publica SLT-AI (SLTai) y su objetivo declarado es recuperar un modelo base que, tras el podado, generaba texto corrupto con mezcla de alfabetos, mediante 26.300 diálogos bilingües inglés/ruso con etiquetas think de razonamiento y llamadas a herramientas en JSON.

El resultado es una ficha de "round 1" con una mejora clara de la alineación de tokens y de la gramática (val_loss de 4,71 a 2,98), pero con coherencia factual y precisión de respuesta todavía débiles. Es relevante ahora como caso de estudio de recuperación de modelos MoE podados y como base para experimentos posteriores de SFT, no como un modelo listo para producción. El repositorio incluye FP16 safetensors y una rejilla completa de cuantizaciones GGUF (desde IQ1_S de 274 MB hasta F32 de 3 GB), lo que permite probarlo en hardware muy modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo Phi-3.5 |
| Parametros totales | ~0,8B |
| Parametros activos | ~0,2B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, F16, F32, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, Q2_K_S, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_0, Q5_1, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en), ruso (ru) |
| Licencia | MIT |
| Formato de pesos | GGUF y safetensors (FP16) |

## Arquitectura y entrenamiento

La base es un modelo Mixture of Experts derivado de Phi-3.5, podado hasta unos 0,8B de parámetros totales con ~0,2B activos por token. El ajuste se realizó con full fine-tuning en bfloat16 (sin LoRA ni PEFT), optimizador `adamw_torch_fused`, learning rate de 1,5e-4 con decaimiento coseno y 128 pasos de warmup, batch efectivo de 32 (4 × 8 con acumulación de gradientes). El dataset es `dataset_ru_en_clean_shuffled.jsonl`, con 26.300 diálogos (25.642 de entrenamiento y 658 de validación), dos épocas y 1.604 pasos totales en una GPU L4, con un tiempo de entrenamiento registrado de aproximadamente 54 minutos y 23 segundos. La pérdida se calculó únicamente sobre los turnos del asistente, enmascarando los tokens del prompt con -100, y no se descartó ninguna muestra durante la tokenización.

El tokenizador es el de Phi-3.5 (32k) ampliado con etiquetas especiales: `<|assistant|>=32001`, `<|end|>=32007`, y las etiquetas think y tool_call para razonamiento y llamadas a herramientas en JSON. La evolución de la pérdida de validación (4,71 en el paso 250, 2,98 en el 1.604) refleja la recuperación de la alineación de tokens y de la sintaxis, aunque la pérdida final de entrenamiento (2,30) y validación (2,98) sigue siendo alta para un modelo conversacional.

## Capacidades

- Generación de texto conversacional en inglés y ruso, en formato de diálogo multi-turno.
- Modo de razonamiento mediante etiquetas think, entrenado explícitamente en el dataset de ajuste.
- Llamadas a herramientas (tool calling) con salida JSON delimitada por etiquetas tool_call.
- Pequeño tamaño (0,2B activos) orientado a inferencia en entornos con recursos limitados.
- Capacidad de seguir instrucciones básicas y mantener coherencia gramatical tras el ajuste.
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni agentes multi-paso complejos en la información disponible.

## Casos de uso

- Prototipado de asistentes conversacionales bilingües inglés/ruso en entornos de bajos recursos: el modelo cabe en CPU o en GPUs de gama baja gracias a cuantizaciones de 274-500 MB, lo que permite desplegar un chatbot experimental sin infraestructura dedicada.
- Investigación sobre recuperación de modelos MoE podados: sirve como referencia reproducible de full fine-tuning sobre un modelo base degradado, con métricas de pérdida documentadas paso a paso.
- Evaluación de pipelines de tool calling en formato JSON: útil para probar integraciones de function calling en frameworks de agentes antes de escalar a modelos mayores.
- Experimentos de razonamiento con etiquetas think: permite estudiar cómo un modelo de 0,2B activos aprende a estructurar cadenas de razonamiento en un dataset controlado de 26.300 diálogos.
- Base para rondas posteriores de SFT: el propio autor planifica un "round 2" centrado en QA corto y learning rate más bajo, por lo que este checkpoint es un punto de partida para iteraciones.
- Despliegue en dispositivos edge o entornos con memoria muy limitada: las cuantizaciones IQ1/IQ2 permiten ejecutar el modelo con menos de 1 GB de RAM, adecuado para pruebas de concepto en hardware embebido.
- Docencia y demostraciones de arquitecturas MoE: el tamaño reducido y la disponibilidad de múltiples cuantizaciones facilitan explicar el funcionamiento de un MoE en un aula o laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de pérdida de entrenamiento y validación:

| Paso | Training Loss | Validation Loss | Train PPL | Val PPL |
|---|---|---|---|---|
| 250 | 4,4237 | 4,7086 | ~83,4 | ~110,9 |
| 500 | 3,4409 | 3,6407 | ~31,2 | ~38,1 |
| 750 | 2,9894 | 3,2274 | ~19,9 | ~25,2 |
| 1000 | 2,5279 | 3,0513 | ~12,5 | ~21,1 |
| 1250 | 2,6102 | 2,9899 | ~13,6 | ~19,9 |
| 1500 | 2,3937 | 2,9845 | ~11,0 | ~19,8 |
| 1604 (final) | 2,2993 | 2,9843 | ~10,0 | ~19,8 |

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~0,3 GB (IQ1_S, 274 MB de pesos) y ~0,8 GB (Q8_0, 814 MB), más el overhead de contexto y del runtime de llama.cpp.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; también funciona en CPU y en GPUs integradas.
- Cabe en GPUs consumer, incluidas las de gama de entrada y portátiles, gracias a las cuantizaciones de 1 a 4 bits.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y Python con safetensors FP16 (para fine-tuning o evaluación). El repositorio está etiquetado como compatible con endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El tamaño de 0,2B activos sugiere una latencia muy baja, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-3.5-MoE-0.8B-A0.2B-Working-Smart-FT | ~0,8B totales / ~0,2B activos | no disponible | Sin benchmarks; QA débil según el autor | MIT | Hugging Face (GGUF + safetensors) |
| Phi-3.5-MoE-instruct (original de Microsoft) | ~42B totales / ~6,6B activos | 128k | Benchmarks publicados por Microsoft | MIT | Hugging Face |
| Phi-3-mini-4k-instruct | ~3,8B | 4k | Benchmarks publicados por Microsoft | MIT | Hugging Face |

La comparativa con el MoE original de Phi-3.5 es desigual por tamaño (0,8B frente a 42B), pero ilustra el grado de podado del modelo. Frente a Phi-3-mini, el modelo de SLT-AI es mucho más pequeño pero también mucho menos capaz en tareas factuales, según las propias advertencias del autor.

## Limitaciones y advertencias

- El autor reconoce explícitamente que la coherencia factual y la precisión de respuesta son débiles en este checkpoint; no es apto para producción sin una ronda posterior de SFT.
- Riesgo elevado de alucinación y de respuestas incorrectas en preguntas de conocimiento, dado el estado experimental del ajuste.
- El modelo base estaba fuertemente podado y generaba texto corrupto con mezcla de alfabetos antes del ajuste; aunque la sintaxis se ha recuperado, pueden persistir artefactos.
- Soporte limitado a inglés y ruso; no hay garantías de comportamiento en castellano ni en otros idiomas.
- La longitud de contexto no está documentada, lo que dificulta planificar despliegues con ventanas largas.
- Licencia MIT: permite uso comercial, pero el estado experimental y la falta de benchmarks desaconsejan su uso en aplicaciones con requisitos de fiabilidad.
- El repositorio ocupa 39,9 GB por la rejilla completa de cuantizaciones; conviene descargar solo el archivo GGUF necesario.
- El autor planifica un "round 2" con learning rate más bajo y foco en QA corto, por lo que este checkpoint debe considerarse transitorio.

## Enlaces

- Hugging Face: https://huggingface.co/SLT-AI/Phi-3.5-MoE-0.8B-A0.2B-Working-Smart-FT-GGUF
- Modelo base: https://huggingface.co/inference-optimization/Phi-3.5-MoE-0.8B-A0.2B-GGUF
