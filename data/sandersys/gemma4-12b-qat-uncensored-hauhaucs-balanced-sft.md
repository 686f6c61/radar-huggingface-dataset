# SanderSyS/Gemma4-12B-QAT-Uncensored-HauhauCS-Balanced-SFT

## Resumen

Gemma4-12B-QAT-Uncensored-HauhauCS-Balanced-SFT es un ajuste fino supervisado (SFT) publicado por SanderSyS sobre el modelo comunitario HauhauCS/Gemma4-12B-QAT-Uncensored-HauhauCS-Balanced, que a su vez deriva de la familia Gemma 4 de Google. El entrenamiento se realizo mediante QLoRA de 4 bits (NF4) sobre las capas de lenguaje, con el objetivo de reforzar el uso de herramientas (tool calling con JSON estricto), la ingenieria de software y el razonamiento estructurado, preservando el comportamiento "uncensored" del modelo base y sus capacidades multimodales.

El modelo cuenta con 11.907.350.576 parametros (aproximadamente 12B) y se distribuye principalmente en formato GGUF Q4_K_M (unos 7,38 GB), ademas del adaptador LoRA original y el proyector multimodal `mmproj` en BF16. Esta pensado para ejecutarse en hardware de consumo: todo el pipeline de reconstruccion, entrenamiento, merge y exportacion se ejecuto en una unica RTX 4070 de 12 GB de VRAM y 32 GB de RAM en 2,26 horas (280 pasos).

Su relevancia actual radica en que demuestra un flujo de trabajo reproducible de bajo coste para especializar un modelo de 12B en tareas de agentes y codigo sin perder el soporte nativo de tool calling ni la fluidez en portugues de Brasil, algo poco habitual en ajustes comunitarios de este tamano. La licencia es la Gemma, con las restricciones de uso que esta implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4), con proyector multimodal `mmproj` y cabeza MTP opcional |
| Parametros totales | 11.907.350.576 (~12B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); entrenamiento en QLoRA 4-bit NF4; el modelo base se reconstruyo a BF16 |
| Idiomas soportados | portugues (PT-BR) e ingles |
| Licencia | Gemma |
| Formato de pesos | GGUF (Q4_K_M), safetensors (adaptador LoRA), BF16 para `mmproj` y cabeza MTP |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Gemma 4 con topologia canonica de `google/gemma-4-12B-it-qat-q4_0-unquantized`. Como el modelo HauhauCS solo se distribuia en GGUF, el autor lo reconstruyo a BF16 shard a shard (677 tensores en 6 shards), preservando detalles como `norm_shift=0.0`, el mapeo de `layer_scalar` a `blk.N.layer_output_scale.weight`, `attention_k_eq_v=True` y sin permutacion RoPE. El ajuste fino se aplico unicamente a las capas de lenguaje (`finetune_language_layers=True`, `finetune_vision_layers=False`), con modulos de atencion y MLP entrenables y el proyector de vision intacto.

El entrenamiento consistio en un SFT de una epoca con QLoRA 4-bit NF4 (rango 16, alpha 16, 328 pares A/B) sobre 2.320 muestras curadas: 40% agentes y tool calling (OpenThoughts-Agent-SFT-3.16K), 25% codigo y depuracion (Code-Reasoning), 15% logica (OpenThoughts-114k) y 20% anclas generales (tulu-3-sft-mixture, filtrado para evitar reintroducir rechazos moralistas). Se uso Unsloth 2026.11.12, Transformers 5.17.0, TRL 1.15.0, PEFT 0.22.0, BitsAndBytes 0.50.2 y PyTorch 2.11.0+cu128. La `eval_loss` cayo de 1,2747 a 0,6515 (-48,9%) en 280 pasos. El merge a BF16 se hizo en CPU y la exportacion final a GGUF Q4_K_M. El modelo incluye una cabeza MTP (Multi-Token Prediction) opcional para decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional multi-turno en portugues (PT-BR) e ingles.
- Tool calling / function calling nativo con salida JSON estricta, preservado al 100% tras el SFT.
- Razonamiento estructurado con cadenas de pensamiento (etiquetas think), con cierta tendencia al "overthinking" en matematicas ambiguas.
- Generacion de codigo y depuracion en Python, SQL y Rust, con respuestas mas concisas y completas segun la model card.
- Razonamiento logico y deduccion (por ejemplo, problemas de colas o funciones ventana en SQL).
- Capacidades multimodales de vision a traves del proyector `mmproj` original (el entrenamiento fue solo de lenguaje).
- Comportamiento "uncensored": sin rechazos moralistas artificiales en el modelo base.
- Decodificacion especulativa opcional mediante la cabeza MTP incluida.
- Soporte de agentes y razonamiento multi-paso gracias a los datos de OpenThoughts-Agent.

## Casos de uso

- Agentes autonomos con herramientas: el modelo puede emitir llamadas a funciones en JSON estricto de forma fiable, lo que permite integrarlo en orquestadores de agentes que encadenan busquedas, ejecucion de codigo y APIs externas.
- Asistente de programacion en produccion: genera y depura codigo Python, SQL y Rust con respuestas concisas, adecuado para integrarse en pipelines de revision o generacion de parches en CI/CD.
- Automatizacion de consultas SQL: sus mejoras en funciones ventana y depuracion de consultas lo hacen util para asistentes de analitica que traducen lenguaje natural a SQL y explican errores.
- Atencion al cliente en portugues de Brasil: su fluidez nativa en PT-BR y su comportamiento sin rechazos moralistas permiten gestionar conversaciones multi-turno en dominios sensibles o especializados.
- Razonamiento logico asistido: util para tareas de deduccion estructurada, como planificacion de colas, validacion de reglas de negocio o analisis de casos.
- Procesamiento de documentos con vision: gracias al proyector `mmproj` intacto, puede describir imagenes o extraer informacion de capturas y diagramas en flujos documentales.
- Despliegue local en estaciones de trabajo: al caber en una GPU de 12 GB en Q4_K_M, sirve para prototipado de agentes en entornos sin acceso a la nube.
- Generacion aumentada con decodificacion especulativa: la cabeza MTP permite acelerar la inferencia en escenarios de alto throughput con llama.cpp.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros). Solo se reportan metricas de entrenamiento y comparaciones cualitativas lado a lado entre el modelo anterior y el nuevo SFT:

| Metrica | Modelo base (HauhauCS) | Modelo SFT |
|---|---|---|
| eval_loss (final) | 1,2747 | 0,6515 (-48,9%) |
| Longitud media de cadena de pensamiento (matematicas ambiguas) | 3.647 caracteres | 5.005 caracteres |
| Tool calling nativo | preservado | preservado (100%) |
| Pasos de entrenamiento | no disponible | 280 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB en Q4_K_M (pesos de 7,38 GB mas overhead de contexto y KV cache).
- GPU recomendadas: RTX 4070 (12 GB) o superior para Q4_K_M; A100 o H100 para mayor contexto o precision BF16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas (RTX 4070, RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090).
- Opciones de despliegue: llama.cpp, LM Studio, Ollama y cualquier runtime compatible con GGUF; el adaptador LoRA en safetensors permite cargar el modelo base en Transformers.
- Latencia y throughput: no disponibles. La cabeza MTP opcional permite decodificacion especulativa para reducir latencia.
- Entrenamiento: reproducible en una RTX 4070 de 12 GB y 32 GB de RAM (2,26 horas, 280 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma4-12B-QAT-Uncensored-HauhauCS-Balanced-SFT | ~12B | no disponible | Gemma | GGUF, safetensors (LoRA) | Especializado en agentes, codigo y PT-BR; uncensored |
| Gemma 4 12B IT (Google) | ~12B | no disponible | Gemma | safetensors, GGUF | Modelo oficial alineado, con rechazos; sin especializacion en agentes |
| HauhauCS/Gemma4-12B-QAT-Uncensored-HauhauCS-Balanced | ~12B | no disponible | Gemma | GGUF | Modelo base sin SFT de agentes y codigo |
| Otros ajustes comunitarios de 12B (por ejemplo, variantes Qwen o Llama) | ~7-14B | variable | variable | GGUF, safetensors | Comparativa no disponible con datos verificables |

## Limitaciones y advertencias

- Riesgo de alucinacion: como todo modelo de lenguaje, puede inventar hechos, APIs o resultados; no se han publicado evaluaciones de fidelidad.
- Tendencia al "overthinking": en problemas matematicos ambiguos genera cadenas de pensamiento mas largas (5.005 frente a 3.647 caracteres), lo que aumenta latencia y consumo de tokens; se recomienda `max_tokens >= 2048` y evitar `temperature=0.0` con thinking activado.
- Cobertura idiomatica limitada: solo portugues (PT-BR) e ingles; el rendimiento en castellano no esta documentado.
- Comportamiento "uncensored": puede generar contenido sensible o inapropiado sin rechazos, lo que exige filtros adicionales en produccion.
- Licencia Gemma: impone restricciones de uso comercial y obligaciones de atribucion; revisar los terminos antes de desplegar.
- Capacidades de vision no reentrenadas: el proyector `mmproj` se preserva intacto, por lo que la calidad multimodal depende del modelo base y no del SFT.
- Contexto no documentado: no se especifica la longitud maxima de contexto, lo que dificulta planificar despliegues con ventanas largas.
- Datos de entrenamiento pequenos (2.320 muestras): el ajuste puede degradar capacidades generales no cubiertas por el dataset.
- Sin benchmarks estandar publicados: la evaluacion se limita a comparaciones cualitativas y a la `eval_loss`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SanderSyS/Gemma4-12B-QAT-Uncensored-HauhauCS-Balanced-SFT
- Modelo base: https://huggingface.co/HauhauCS/Gemma4-12B-QAT-Uncensored-HauhauCS-Balanced
- Dataset OpenThoughts-Agent-SFT-3.16K: https://huggingface.co/datasets/open-thoughts/OpenThoughts-Agent-SFT-3.16K
- Dataset Code-Reasoning: https://huggingface.co/datasets/GetSoloTech/Code-Reasoning
- Dataset OpenThoughts-114k: https://huggingface.co/datasets/open-thoughts/OpenThoughts-114k
- Dataset tulu-3-sft-mixture: https://huggingface.co/datasets/allenai/tulu-3-sft-mixture
- Referencia de topologia Gemma 4 12B QAT: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-unquantized
