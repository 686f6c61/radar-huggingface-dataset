# SLT-AI/SLT-0.8B-0.2B-MOE-GGUF

## Resumen

SLT-0.8B-0.2B-MOE-GGUF es un checkpoint experimental de tipo Mixture-of-Experts (MoE) bilingüe inglés/ruso desarrollado por SLT-AI, con 802,6 millones de parámetros totales y aproximadamente 0,2B activos por token. Deriva de una versión podada de Phi-3.5-MoE-0.8B-A0.2B y ha pasado por cuatro rondas de ajuste fino completo (sin LoRA/PEFT), de las cuales esta es la cuarta (v4).

El modelo se distribuye en formato GGUF con múltiples niveles de cuantización (desde F16 hasta IQ4_XS) y está pensado para ejecutarse en hardware muy modesto gracias a su reducido número de parámetros activos. Su relevancia radica en explorar el régimen de MoE de escala sub-1B con activación de ~0,2B, un área poco cubierta por los modelos comerciales habituales.

No obstante, el propio autor lo califica explícitamente como investigación/experimental y no apto para producción: en pruebas manuales solo produce respuestas coherentes a saludos cortos, y falla en aritmética, preguntas factuales y autodescripción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en Phi-3.5-MoE podado |
| Parámetros totales | 802,6 M |
| Parámetros activos | ~0,2 B por token |
| Longitud de contexto | 1024 tokens en entrenamiento; no se han probado contextos mayores |
| Tipos de cuantización | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS (y posiblemente BF16, F32, Q2–Q5, IQ1–IQ3, TQ experimentales) |
| Idiomas soportados | Inglés (en), ruso (ru) |
| Licencia | MIT |
| Formato de pesos | GGUF (repositorio con safetensors y GGUF) |

## Arquitectura y entrenamiento

El modelo es un transformer con capas Mixture-of-Experts, descendiente de una versión podada de Phi-3.5-MoE-0.8B-A0.2B. Cada token activa aproximadamente 0,2B de los 802,6M parámetros totales. El ajuste se realizó mediante fine-tuning completo (sin LoRA/PEFT) en cuatro rondas sucesivas, partiendo del checkpoint de la ronda 3 para producir esta v4.

Los datos de entrenamiento incluyeron un conjunto propio de diálogos RU/EN depurado, más porciones de `HelioAI/Claude-Fable-5-5500x` y `Jackrong/Claude-opus-4.7-TraceInversion-5000x` (de estos conjuntos externos solo se usaron las respuestas finales, descartando las trazas de razonamiento). Se entrenó durante 2 épocas y 1130 pasos, con learning rate 1,5e-5 y schedule coseno, batch efectivo de 32 (4 × 8 de acumulación de gradiente), longitud máxima de secuencia de 1024 tokens (los ejemplos más largos se descartaron, no se truncaron) y pérdida calculada únicamente sobre los turnos del asistente. La pérdida final fue train_loss = 4,3410 y val_loss = 4,1182. El tokenizer de Phi-3.5 (32k) divide el cirílico en muchos tokens pequeños, lo que encarece el ruso en contexto y dificulta su aprendizaje.

## Capacidades

- Generación de texto conversacional en inglés y ruso, limitada a saludos y respuestas muy cortas.
- Formato de chat estilo Phi-3.5 con terminador de turno `<|end|>` (token id 32007).
- No se ha observado capacidad fiable de razonamiento, aritmética, conocimiento factual ni seguimiento de instrucciones.
- No hay soporte documentado de tool calling, function calling, agentes ni razonamiento multi-paso.
- No hay capacidades de visión, audio ni modo de pensamiento.
- No se ha realizado ajuste de seguridad ni evaluación más allá de pruebas manuales.

## Casos de uso

- Prototipado de investigación sobre arquitecturas MoE de escala sub-1B: el modelo permite experimentar con activación de ~0,2B parámetros por token en entornos de muy bajos recursos.
- Pruebas de cuantización extrema: al ofrecer F16 hasta IQ4_XS, sirve para estudiar la degradación de calidad en MoE pequeños por debajo de Q4.
- Evaluación de pipelines de fine-tuning completo en modelos pequeños: su historial de cuatro rondas documentadas lo hace útil como caso de estudio de entrenamiento iterativo.
- Demostraciones locales de inferencia con llama.cpp, llama-server u Ollama en máquinas sin GPU dedicada, gracias a su tamaño reducido.
- Experimentos de tokenización cirílica: permite medir el impacto del tokenizer de Phi-3.5 en el coste de contexto del ruso.
- Banco de pruebas de plantillas de chat y stop strings en runtimes GGUF (Phi-3 template, `<|end|>` como stop).
- No es adecuado para atención al cliente, generación de código en producción, análisis documental ni ninguna tarea que requiera fiabilidad factual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta observaciones cualitativas de pruebas manuales: respuestas correctas a saludos cortos y fallos en aritmética, preguntas factuales y autodescripción.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB con Q4_K_M (516,4 MB de fichero), ~0,8 GB con Q8_0 (814,4 MB) y ~1,5 GB con F16 (1531,8 MB), más el overhead del runtime.
- Cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) y también en CPU; con ~0,2B activos el coste por token es muy bajo.
- GPU recomendadas: no requiere GPU de datacenter; A100/H100 son innecesarias para este tamaño.
- Opciones de despliegue: llama.cpp (CLI), llama-server con API compatible con OpenAI, Ollama (Modelfile incluido en la model card) y LM Studio con plantilla Phi-3.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.
- Advertencia de runtime: el `eos_token_id` es 32000 pero el fin de turno es `<|end|>` (32007); hay que configurar `<|end|>` como stop string o reverse prompt para evitar generación más allá del turno.
- El config usa `rope_parameters` (LongRoPE); según la versión de transformers o llama.cpp pueden aparecer avisos relacionados con rope.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| SLT-0.8B-0.2B-MOE-GGUF | 802,6 M totales / ~0,2B activos | 1024 (entrenamiento) | MIT | Experimental, no apto para producción |
| Phi-3.5-MoE-0.8B-A0.2B (origen podado) | ~0,8B / ~0,2B activos | no disponible en la información | no disponible en la información | Base del linaje |
| Modelos densos sub-1B (p. ej. familia Phi-3 mini, Qwen2.5-0.5B) | ~0,5–1B | 4k–32k típicamente | variables | Uso general; comparación no verificada con datos de esta ficha |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa fiable con alternativas.

## Limitaciones y advertencias

- Checkpoint experimental: débil en matemáticas, conocimiento factual y autodescripción; en ruso tiende a colapsar en saludos plantilla y en inglés produce fragmentos de frase.
- Riesgo alto de alucinación y de incumplimiento de instrucciones; no usar en producción.
- Stop token: `eos_token_id` (32000) no coincide con el fin de turno `<|end|>` (32007); los runtimes que solo paren en EOS seguirán generando.
- Contexto de entrenamiento limitado a 1024 tokens; no se han probado contextos mayores.
- El tokenizer de Phi-3.5 fragmenta el cirílico en muchos tokens pequeños, encareciendo el ruso en contexto.
- Sin ajuste de seguridad ni evaluación formal más allá de pruebas manuales.
- Licencia MIT: permite uso comercial según la licencia, pero el propio autor desaconseja producción por la calidad del modelo.
- No editar manualmente los campos rope del config; pueden aparecer avisos según la versión de transformers o llama.cpp.
- El repositorio ocupa 61,0 GB e incluye cuantizaciones experimentales adicionales; verificar tamaños reales antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/SLT-AI/SLT-0.8B-0.2B-MOE-GGUF
- Modelo base: https://huggingface.co/SLT-AI/Phi-3.5-MoE-0.8B-A0.2B-Working-Smart-FT-GGUF
- Conjuntos de datos citados en el entrenamiento: `HelioAI/Claude-Fable-5-5500x`, `Jackrong/Claude-opus-4.7-TraceInversion-5000x` (referenciados en la model card; no se proporcionan URLs directas en la información disponible)
