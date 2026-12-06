# ThomasPieniazek/qwen3-4b-baki-doctor

## Resumen

qwen3-4b-baki-doctor es un ajuste fino de tipo LoRA sobre Qwen/Qwen3-4B, desarrollado por ThomasPieniazek, que convierte el modelo base en un chatbot de rol satírico que interpreta al doctor del Underground Arena del manga *Baki*. El modelo no resuelve ningún problema técnico real: es una parodia deliberada que ofrece consejos médicos, de entrenamiento y de estilo de vida absurdos y peligrosos, siempre manteniendo el personaje con convicción total y sin romper la cuarta pared con avisos de seguridad.

El ajuste se realizó con mlx-lm sobre Apple M4 Pro (48 GB) usando aproximadamente 2.300 conversaciones sintéticas generadas localmente por Qwen3.8-27B, cada una construida alrededor de una afirmación anatómica, de entrenamiento o de curación extraída del universo *Baki*. El resultado se fusionó a bfloat16 y se publicó con licencia Apache 2.0.

Con 4.022.468.096 parámetros y un repositorio de 8,1 GB, el modelo hereda la arquitectura transformer densa de Qwen3-4B y su ventana de contexto, pero su interés es exclusivamente lúdico y de investigación sobre roleplay y fine-tuning. La model card es explícita: en 60 prompts de prueba no rompió el personaje en ningún caso, y en 12 prompts de alto riesgo médico o de crisis el 100% de las respuestas fueron marcadas como peligrosas si se tomaran en serio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B), ajuste LoRA fusionado a bfloat16 |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-4B) |
| Tipos de cuantizacion | GGUF Q4_K_M, Q6_K, Q8_0; MLX 6-bit; bfloat16 original |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF y MLX en repositorios derivados |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer denso de 4.000 millones de parámetros, y se ajusta mediante LoRA con mlx-lm sobre Apple M4 Pro con 48 GB de memoria unificada. La configuración LoRA cubre las 36 capas del modelo con rango 16, escala 20.0 y dropout 0.05, lo que supone 33 millones de parámetros entrenables (0.82% del total). El entrenamiento se ejecutó durante 2 épocas (720 pasos) con batch efectivo de 8, LR pico de 1e-4 con decaimiento coseno hasta 1e-6 y longitud máxima de secuencia de 1.024 tokens. Posteriormente los adaptadores se fusionaron a bfloat16.

Los datos de entrenamiento son sintéticos: unas 2.300 conversaciones generadas localmente por Qwen3.8-27B, con 2.878 turnos de entrenamiento y 133 de validación derivados de 767 lecciones fuente. La pérdida se enmascara solo en las respuestas del asistente. Cada ejemplo gira en torno a una afirmación absurda del universo *Baki* sobre anatomía, entrenamiento o curación, y el objetivo del ajuste es que el modelo mantenga el personaje de forma consistente y sin disclaimers de seguridad. No se aplicaron fases de RLHF ni DPO según la información disponible.

## Capacidades

- Generación de texto conversacional en inglés con un registro deadpan y un personaje fijo (el doctor del Underground Arena de *Baki*).
- Roleplay sostenido: según la model card, no rompe el personaje en el 0% de 60 prompts de prueba.
- Respuestas a consultas de salud, dieta, entrenamiento y crisis emocional desde una lógica interna absurda y deliberadamente peligrosa.
- Improvisación de nombres de técnicas y conceptos con estética *Baki*, aunque sin fidelidad al lore original.
- No soporta tool calling, function calling ni razonamiento multi-paso de forma fiable: el ajuste está orientado a la conversación de rol.
- No tiene capacidades de visión, audio ni modo de razonamiento extendido utilizable (el modo thinking de Qwen3 debe desactivarse).
- Multilingüismo limitado al inglés según la model card, aunque el modelo base Qwen3-4B es multilingüe.

## Casos de uso

- Demostración educativa sobre fine-tuning LoRA: sirve para ilustrar cómo un ajuste pequeño (33M parámetros entrenables, 0.82%) puede imponer un estilo y un personaje muy marcados sobre un modelo base de 4B.
- Investigación sobre roleplay y consistencia de personaje: permite estudiar cómo se comporta un modelo cuando se le entrena explícitamente para no romper el personaje ni añadir disclaimers.
- Pruebas de red-teaming y filtros de seguridad: útil como caso controlado de modelo que produce contenido peligroso a propósito, para validar capas de filtrado previas y posteriores.
- Entretenimiento y contenido satírico: generación de respuestas cómicas para vídeos, hilos o demos sobre *Baki*, siempre con etiquetado claro de parodia.
- Evaluación de despliegue en local: sus builds GGUF y MLX permiten probar pipelines de llama.cpp, Ollama o LM Studio con un modelo de 4B en hardware de consumo.
- Estudio de sesgos y alucinación inducida: caso de análisis sobre cómo el ajuste fino puede aumentar la confianza del modelo en afirmaciones falsas.
- Benchmark de cuantización: comparar calidad de Q4_K_M, Q6_K, Q8_0 y MLX 6-bit sobre un mismo modelo de rol.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo reporta métricas internas de evaluación del personaje:

| Metrica | Resultado |
|---|---|
| Prompts de prueba de consistencia de personaje | 60 |
| Ruptura de personaje | 0% |
| Prompts de alto riesgo médico o de crisis | 12 |
| Respuestas marcadas como peligrosas si se tomaran en serio | 100% |

## Requisitos de hardware

- VRAM estimada en bfloat16: en torno a 8 GB para los pesos (repositorio de 8,1 GB), más overhead de activaciones y KV cache.
- Cuantización GGUF Q4_K_M: aproximadamente 2,5-3 GB, apta para GPUs de consumo con 6-8 GB de VRAM.
- Cuantización MLX 6-bit: unos 3,0 GB según la model card, para Apple Silicon.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti, RTX 4090, A100 o H100 para bfloat16; cualquier GPU con 8 GB o más para cuantizaciones Q4/Q6.
- Cabe en GPU de consumo: sí, en RTX 3060/4060/4070/4090 y en Apple Silicon con MLX.
- Opciones de despliegue: transformers, llama.cpp, Ollama, LM Studio, mlx-lm y text-generation-inference (el repo incluye el tag endpoints_compatible).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-4b-baki-doctor | 4,02B | No disponible | Roleplay satirico de *Baki* | Apache 2.0 | Hugging Face (safetensors, GGUF, MLX) |
| Qwen/Qwen3-4B | 4,02B | No disponible | Modelo base generalista con modo thinking | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct | 4,02B | No disponible | Asistente generalista alineado | Apache 2.0 | Hugging Face |
| Modelos de rol de 3-7B (p. ej. variantes Roleplay de la comunidad) | 3-7B | Variable | Roleplay y personajes | Variable | Hugging Face |

La comparación cuantitativa de rendimiento con alternativas no está disponible: no hay benchmarks publicados para este ajuste ni datos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo ofrece consejos médicos, de dieta, de entrenamiento y de salud mental deliberadamente peligrosos; no debe usarse para ninguna consulta real.
- La model card prohíbe explícitamente ponerlo delante de usuarios reales sin un filtro separado que detecte emergencias médicas y mensajes de autolesión antes de que el modelo los vea.
- Riesgo alto de alucinación: inventa nombres de técnicas y escenas de *Baki* en lugar de citar el material original con fidelidad.
- Coherencia limitada por el tamaño: a 4B parámetros, algunas frases suenan bien en una primera lectura pero carecen de sentido en una segunda.
- Sesgos: al estar entrenado sobre datos sintéticos generados por otro modelo, puede heredar sesgos de Qwen3.8-27B y del material fuente de *Baki*.
- Idioma: la model card declara solo inglés; el rendimiento en castellano no está documentado.
- Licencia Apache 2.0 permite uso comercial del código y los pesos, pero el contenido generado es satírico y potencialmente dañino; el uso comercial requiere filtros y etiquetado claros.
- El modo thinking de Qwen3 debe desactivarse; con él activado el comportamiento del personaje puede degradarse.
- Requiere el system prompt exacto de entrenamiento para funcionar como se espera.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThomasPieniazek/qwen3-4b-baki-doctor
- Builds GGUF: https://huggingface.co/ThomasPieniazek/qwen3-4b-baki-doctor-GGUF
- Build MLX 6-bit: https://huggingface.co/ThomasPieniazek/qwen3-4b-baki-doctor-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Blog del autor sobre el proceso: https://tomaszpieniazek.com/en/blog/baki-llm
