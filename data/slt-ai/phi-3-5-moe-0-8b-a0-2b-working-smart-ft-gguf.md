# SLT-AI/Phi-3.5-MoE-0.8B-A0.2B-Working-Smart-FT-GGUF

## Resumen

SLT-0.8B-0.2B-MoE (Round 4 / v4) es un checkpoint experimental de tipo Mixture-of-Experts bilingüe (ruso/inglés) publicado por SLT-AI en formato GGUF. El modelo tiene 802,6 millones de parámetros totales con aproximadamente 0,2B activos por token, y desciende de una variante podada de Phi-3.5-MoE-0.8B-A0.2B que ha pasado por cuatro rondas de ajuste fino completo (sin LoRA ni PEFT), siendo la última la que da nombre a este repositorio.

Su relevancia es fundamentalmente de investigación: explora hasta dónde se puede llevar un MoE diminuto con ajuste fino completo sobre datos de diálogo propios en ruso e inglés, y demuestra que un modelo de este tamaño puede producir saludos coherentes. Sin embargo, el propio autor advierte explícitamente de que no es apto para producción: la aritmética, los hechos y las preguntas sobre el propio modelo no funcionan todavía, y no se debe esperar razonamiento ni seguimiento de instrucciones fiable.

El repositorio contiene únicamente cuantizaciones GGUF para inferencia local con llama.cpp, Ollama o LM Studio. Los pesos en precisión completa (safetensors) se publican en un repositorio separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en Phi-3.5-MoE (variante podada) |
| Parametros totales | 802,6 M |
| Parametros activos | ~0,2 B por token |
| Longitud de contexto | 1024 tokens durante el entrenamiento; no se han probado contextos mayores. El tokenizador de Phi-3.5 admite hasta 32k |
| Tipos de cuantizacion | F16, BF16, F32, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q2–Q5, IQ1–IQ3, TQ |
| Idiomas soportados | Inglés (en) y ruso (ru) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en repositorio aparte) |

## Arquitectura y entrenamiento

El modelo es un transformer Mixture-of-Experts de 802,6M parámetros totales con ~0,2B activos por token, derivado de una variante podada de Phi-3.5-MoE-0.8B-A0.2B. La secuencia de desarrollo pasa por Round 1 (v1), Round 3 y Round 4 (v4), y cada etapa es un ajuste fino completo, sin LoRA ni PEFT.

Los datos de entrenamiento de la ronda 4 combinan un conjunto propio de diálogos RU/EN limpiado con porciones de `HelioAI/Claude-Fable-5-5500x` y `Jackrong/Claude-opus-4.7-TraceInversion-5000x`; de los conjuntos externos solo se usaron las respuestas finales, descartando las trazas de razonamiento. Se entrenó durante 2 épocas y 1130 pasos, con learning rate 1,5e-5 y schedule coseno, batch efectivo de 32 (4 × 8 de acumulación de gradientes), longitud máxima de secuencia de 1024 tokens (los ejemplos más largos se descartaron, no se truncaron) y pérdida calculada solo sobre los turnos del asistente. Los valores finales fueron train_loss 4,3410 y val_loss 4,1182; el conjunto de validación cambió respecto a rondas anteriores, por lo que la val_loss no es directamente comparable con v1. El formato de chat es el de Phi-3.5, con `<|end|>` (token 32007) como terminador de turno, mientras que `eos_token_id` es 32000. La configuración emplea `rope_parameters` (LongRoPE), con los campos de mscale corto/largo eliminados en una copia temporal de la config durante la conversión a GGUF.

## Capacidades

- Generación de texto conversacional breve en inglés y ruso: los saludos cortos reciben respuestas limpias y adecuadas (por ejemplo, «Привет! Чем помочь?» o «Good morning! I'm here.»).
- Diálogo multi-turno básico con la plantilla de chat de Phi-3.5 y el prompt de sistema `You are a helpful bilingual assistant.`.
- No funciona todavía en aritmética, preguntas factuales ni preguntas sobre el propio modelo.
- En ruso tiende a colapsar en una plantilla de saludo; en inglés tiende a producir fragmentos de frase.
- Sin soporte documentado de tool calling, function calling, agentes, visión, audio ni modo de razonamiento (etiquetas think).
- Capacidades multilingües limitadas a en/ru.

## Casos de uso

- Investigación sobre MoE de escala diminuta: el modelo sirve como banco de pruebas para estudiar el comportamiento de un MoE de ~0,2B activos tras ajuste fino completo, comparando rondas v1, v3 y v4 sobre el mismo linaje.
- Experimentación con cuantización: el repositorio incluye un abanico amplio de cuantizaciones (F16 a IQ1) que permite medir la degradación de calidad por debajo de Q4 en un modelo con muy pocos parámetros activos.
- Pruebas de integración de pipelines GGUF: útil para validar flujos de llama.cpp, llama-server con API compatible con OpenAI, Ollama o LM Studio con una plantilla Phi-3 y stop string `<|end|>`.
- Evaluación de tokenizadores para ruso: el tokenizador de Phi-3.5 parte el cirílico en muchos tokens pequeños, lo que lo convierte en un caso práctico para medir el coste de contexto del ruso frente al inglés.
- Docencia y demostraciones sobre arquitecturas MoE: el tamaño reducido (516,4 MB en Q4_K_M) permite ejecutarlo en cualquier portátil y mostrar en vivo el enrutado y la generación.
- Prototipado de asistentes bilingües de saludo: solo en entornos de prueba, para validar plantillas de chat, prompts de sistema y parámetros de muestreo (temperatura 0,3, top-p 0,85, repeat penalty 1,1) antes de pasar a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según los tamaños de fichero publicados): F16 ~1,53 GB; Q8_0 ~814 MB; Q6_K ~679 MB; Q5_K_M ~582 MB; Q4_K_M ~516 MB; IQ4_XS ~439 MB. Hay que sumar el overhead de contexto (hasta 1024 tokens entrenados, 2048 en los ejemplos de arranque).
- Cabe en cualquier GPU de consumo: el Q4_K_M ocupa unos 516 MB, por lo que funciona en GPUs con 2 GB o más de VRAM, e incluso en CPU.
- GPU recomendadas: no se especifican; por tamaño, cualquier RTX o GPU integrada moderna es suficiente. No se requiere A100 ni H100.
- Opciones de despliegue: llama.cpp (CLI con `-c 2048 -t 4 --temp 0.3 --top-p 0.85 --repeat-penalty 1.1 -r "<|end|>"`), llama-server con `--chat-template phi3` y API compatible con OpenAI en el puerto 8080, Ollama mediante Modelfile con `num_ctx 2048` y stop `<|end|>`, y LM Studio con plantilla Phi-3 y stop string `<|end|>`.
- Latencia y throughput: no disponibles. Con ~0,2B parámetros activos se espera una inferencia muy rápida en CPU y GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SLT-0.8B-0.2B-MoE v4 (este) | 802,6M totales / ~0,2B activos | 1024 tokens entrenados | Experimental: solo saludos fiables; falla en matemáticas y hechos | MIT | GGUF en HF; safetensors en repo aparte |
| Phi-3.5-MoE-0.8B-A0.2B (origen podado) | ~0,8B totales / ~0,2B activos | no disponible en la información | No disponible | no disponible | no disponible |
| Phi-3.5-mini | 3,8B | 128k | Buen rendimiento general en en/ru según documentación pública de Microsoft | MIT | safetensors, GGUF, Ollama |
| Qwen2.5-0.5B | 0,49B | 32k | Buen rendimiento para su tamaño en multilingüe | Apache 2.0 | safetensors, GGUF, Ollama |

Nota: los datos de Phi-3.5-mini y Qwen2.5-0.5B provienen de conocimiento general y no de la información proporcionada en esta búsqueda; se incluyen solo como referencia de categoría.

## Limitaciones y advertencias

- Checkpoint experimental: el autor indica explícitamente que no es apto para producción.
- Débil en matemáticas, hechos y autoidentificación; no seguir instrucciones de forma fiable.
- En ruso tiende a colapsar en una plantilla de saludo; en inglés produce fragmentos de frase.
- Stop token: `eos_token_id` es 32000, pero el fin de turno es `<|end|>` (32007). Los runtimes que solo paran con el EOS de metadatos seguirán generando más allá del turno; hay que configurar `<|end|>` como stop string o reverse prompt.
- Aviso de `rope_parameters`: la config usa LongRoPE y los campos de mscale corto/largo se eliminaron en una copia temporal durante la conversión a GGUF; según la versión de llama.cpp pueden aparecer avisos relacionados con rope.
- Contexto entrenado de solo 1024 tokens; los contextos mayores no se han probado.
- El tokenizador de Phi-3.5 (32k) parte el cirílico en muchos tokens pequeños, lo que encarece el ruso en contexto.
- Con ~0,2B parámetros activos se espera degradación clara por debajo de Q4.
- Licencia MIT: permite uso comercial, pero el estado experimental del modelo desaconseja cualquier despliegue en producción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: alto, dado que las preguntas factuales no funcionan según las pruebas manuales del autor.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/SLT-AI/Phi-3.5-MoE-0.8B-A0.2B-Working-Smart-FT-GGUF
- Pesos safetensors: https://huggingface.co/SLT-AI/SLT-0.8B-0.2B-MOE-safetensors
- Modelo base (GGUF): https://huggingface.co/SLT-AI/SLT-0.8B-0.2B-MOE-GGUF
