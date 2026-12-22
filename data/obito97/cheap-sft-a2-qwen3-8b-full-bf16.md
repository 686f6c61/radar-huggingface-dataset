# obito97/cheap-sft-a2-qwen3-8b-full-bf16

## Resumen

`obito97/cheap-sft-a2-qwen3-8b-full-bf16` es un checkpoint de ajuste fino completo (full SFT) en precisión bf16 del modelo base `Qwen/Qwen3-8B`, publicado por el usuario obito97 en el marco del proyecto `pmahdavi/cheap-sft`. El modelo conserva la arquitectura original de Qwen3-8B (transformer causal decoder-only con 8.190.735.360 parámetros) y ha sido entrenado con TRL v1.20.0 sobre una mezcla estratificada de datos orientada a habilidades agénticas y de instrucciones.

El checkpoint corresponde a la ejecución `a2_qwen3_8b_full_fsdp2`, realizada con FSDP2 sobre 8 GPUs, 323 pasos y aproximadamente 163,7 millones de tokens acumulados, con una duración total de 8741,87 segundos. El autor publica además métricas verificadas en benchmarks de instrucciones, razonamiento científico, llamada a funciones y matemáticas, lo que lo convierte en un punto de referencia reproducible para comparar full fine-tuning frente a enfoques LoRA sobre Qwen3-8B.

Su relevancia radica en que documenta de forma exhaustiva el proceso de entrenamiento (auditoría de integridad, auditoría de casteo a bf16, métricas de sistema como MFU y throughput) y ofrece pesos en safetensors listos para inferencia con transformers y TGI, lo que facilita su uso como baseline en experimentos de ajuste fino económico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen3ForCausalLM) |
| Parametros totales | 8.190.735.360 (6.946.075.648 no-embedding) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el entrenamiento se realizó a 32K según la nota de benchmark) |
| Tipos de cuantizacion | no disponible (el checkpoint publicado está en bfloat16; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (4 shards, 399 tensores, 15,256 GiB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-8B`, un transformer causal decoder-only de 8,19 mil millones de parámetros. El ajuste fino se realizó en modo full (todos los parámetros actualizados) con TRL v1.20.0, utilizando FSDP2 sobre un world size de 8 y una ventana de entrenamiento de 32K tokens. La ejecución consta de 323 pasos globales, 1 época y 163.703.156 tokens acumulados, con un throughput de 13.386 tokens por segundo totales (1.673,3 tokens/s por GPU) y un 29,8 % de MFU.

El dataset de entrenamiento se describe como "10K stratified skill_based", es decir, una mezcla estratificada de aproximadamente 10.000 ejemplos orientados a habilidades (instrucciones, llamada a funciones, razonamiento). El checkpoint final se obtuvo tras un casteo completo de float32 a bfloat16 (399 tensores convertidos, ninguno mantenido en float32) y una auditoría de integridad que reporta 4 archivos y 15,256 GiB totales. No se documenta en la información disponible si hubo fases de RLHF, DPO o decodificación especulativa.

## Capacidades

- Generación de texto conversacional en formato instrucciones, con plantilla de chat heredada de Qwen3.
- Razonamiento de múltiples pasos y modo de pensamiento (etiquetas think propias de Qwen3), aunque la model card no detalla su activación.
- Llamada a funciones y uso de herramientas (BFCL 73,2 %), orientado a flujos agénticos.
- Resolución de problemas matemáticos (GSM8K 94,7 %).
- Razonamiento científico de nivel posgrado (GPQA Diamond 43,9 % ± 2,7 %).
- Seguimiento de instrucciones (IFEval 76,0 % / 81,2 %).
- Capacidades multilingües: no disponibles en la información proporcionada (heredadas del modelo base, pero no verificadas en esta ficha).
- Compatible con text-generation-inference y endpoints compatibles según los tags del Hub.

## Casos de uso

- Evaluación de técnicas de ajuste fino: el checkpoint sirve como referencia full-SFT frente a variantes LoRA del mismo modelo base, permitiendo medir la ganancia real de actualizar todos los parámetros en tareas de instrucciones y agentes.
- Asistentes conversacionales con tool calling: con un BFCL del 73,2 %, puede integrarse en agentes que deciden qué función invocar en flujos de atención al cliente o automatización de tareas internas.
- Razonamiento matemático en pipelines educativos: el 94,7 % en GSM8K lo hace adecuado para tutores automáticos que resuelven problemas aritméticos paso a paso y explican el procedimiento.
- Generación de respuestas científicas asistidas: el 43,9 % en GPQA Diamond permite usarlo como componente de sistemas de preguntas y respuestas técnicas con verificación humana posterior.
- Base para experimentos de reproducibilidad: al publicar métricas de sistema (MFU, throughput, VRAM reservada de 38,232 GiB) y auditorías de pesos, es útil como punto de partida para replicar recetas de entrenamiento distribuidas con FSDP2.
- Despliegue en endpoints compatibles con TGI: los tags `text-generation-inference` y `endpoints_compatible` permiten servirlo directamente en infraestructuras de inferencia gestionadas sin conversión adicional.
- Investigación sobre seguimiento de instrucciones: el 76,0 % / 81,2 % en IFEval lo convierte en un candidato para estudiar el efecto del full SFT en la adherencia a restricciones de formato.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| IFEval | 76,0 % / 81,2 % | Dos métricas reportadas por el autor (probablemente strict/loose) |
| GPQA Diamond | 43,9 % ± 2,7 % | -6,5 pp respecto a la variante LoRA del mismo experimento |
| BFCL | 73,2 % | Berkeley Function Calling Leaderboard |
| GSM8K | 94,7 % | Resolución de problemas matemáticos de primaria |

Los resultados provienen de la sección "Verified Benchmark Summary" de la model card, correspondiente al ancla #2 (Nemotron-Terminal-8B Qwen3-8B Full BF16 FFT) entrenado con 4x2 FSDP2 a 32K y 323 pasos sobre 10K ejemplos estratificados por habilidad. No se han publicado resultados adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos (8,19 mil millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica se recomienda al menos 24 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 8-9 GB de pesos; en 4 bits, alrededor de 4-5 GB (no se publican variantes cuantizadas, habría que generarlas).
- GPU recomendadas para bf16: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para contextos cortos y batch pequeño.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y RTX 3090 (24 GB) en bf16 con contexto limitado; en GPUs de 16 GB requeriría cuantización.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp y Ollama no están confirmados en la información disponible.
- Entrenamiento reportado: 8 GPUs con FSDP2, 36,062 GiB de VRAM asignada y 38,232 GiB reservada por GPU, 39,161 s por paso y 1.673,3 tokens/s por GPU.
- Latencia y throughput de inferencia: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| obito97/cheap-sft-a2-qwen3-8b-full-bf16 | 8,19 B | no disponible (entrenado a 32K) | no disponible | Full SFT de Qwen3-8B; IFEval 76,0/81,2, GPQA-D 43,9, BFCL 73,2, GSM8K 94,7 |
| Qwen/Qwen3-8B (base) | 8,19 B | no disponible en esta ficha | no disponible en esta ficha | Modelo original sin ajuste fino; referencia para medir la ganancia del SFT |
| Variante LoRA del mismo experimento (cheap-sft) | 8,19 B | no disponible | no disponible | Según la model card, supera en +6,5 pp en GPQA Diamond al full SFT |
| Nemotron-Terminal-8B | no disponible | no disponible | no disponible | Mencionado como ancla #2 del benchmark; no se detallan sus métricas propias |

La comparación se limita a lo documentado en la model card; no se dispone de datos de otros modelos de 8B (Llama 3.1 8B, Mistral 7B, etc.) en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe verificarse antes de desplegar en producción.
- Idiomas no declarados: aunque el modelo base Qwen3-8B es multilingüe, esta ficha no verifica el rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinación: como todo modelo de 8B ajustado con SFT, puede generar contenido plausible pero incorrecto, especialmente en dominios fuera de la distribución de entrenamiento (10K ejemplos estratificados).
- Regresión frente a LoRA en GPQA Diamond (-6,5 pp): el full SFT no mejora uniformemente a la variante LoRA; conviene evaluar por tarea antes de elegir checkpoint.
- Contexto de entrenamiento de 32K: no se especifica la longitud de contexto efectiva en inferencia ni si el modelo mantiene calidad más allá de ese límite.
- Dataset de entrenamiento pequeño (aproximadamente 10.000 ejemplos): el ajuste puede sobreespecializarse en las habilidades representadas y degradar capacidades generales del modelo base.
- Sin datos de sesgos: no se han publicado evaluaciones de sesgo, toxicidad o seguridad en la información disponible.
- Checkpoint de investigación: 0 descargas y 0 likes en el Hub en el momento de la consulta; no hay evidencia de uso en producción ni de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/obito97/cheap-sft-a2-qwen3-8b-full-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio del proyecto cheap-sft: https://github.com/pmahdavi/cheap-sft
