# rashidiqra/gpt2-stories

## Resumen

`gpt2-stories` es un ajuste fino (fine-tuning) del modelo GPT-2 de OpenAI, realizado por el usuario de Hugging Face `rashidiqra`. El modelo parte de `openai-community/gpt2` (124,4 millones de parametros) y se ha entrenado durante 3 epocas sobre 2.000 ejemplos del dataset `roneneldan/TinyStories`, con bloques de 128 tokens y una tasa de aprendizaje de 5e-5. El objetivo declarado por el autor es la generacion de cuentos infantiles cortos y sencillos, y lo describe explicitamente como un ejercicio de laboratorio.

La relevancia de este modelo es limitada y de caracter educativo: demuestra como un ajuste fino ligero sobre un corpus pequeno y muy especializado puede reducir drasticamente la perplejidad en el dominio objetivo (de 13,48 en el modelo base a 6,32 en el ajustado). No obstante, no aporta innovaciones arquitectonicas ni datos de evaluacion mas alla de la perplejidad, y su uso en produccion no esta recomendado por el propio autor.

Al tratarse de un derivado de GPT-2, hereda la arquitectura transformer decoder-only original, con una longitud de contexto nominal de 1.024 tokens, aunque el entrenamiento se realizo con bloques de solo 128 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2) |
| Parametros totales | 124.439.808 (124,4 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (nominal de GPT-2); entrenado con bloques de 128 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; admite cuantizacion estandar de GPT-2 en llama.cpp/GGUF, no documentada por el autor) |
| Idiomas soportados | No disponible (el dataset TinyStories es predominantemente en ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `openai-community/gpt2`, un transformer decoder-only con 12 capas, 12 cabezas de atencion y una dimension de embedding de 768, que totaliza 124,4 millones de parametros. No se introducen cambios arquitectonicos: se conserva la tokenizacion BPE y la ventana de contexto de 1.024 tokens del GPT-2 original.

El entrenamiento consistio en 3 epocas sobre 2.000 ejemplos del dataset `roneneldan/TinyStories`, con secuencias de 128 tokens y learning rate de 5e-5. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion. El unico dato de evaluacion aportado es la perplejidad en un conjunto held-out: 13,48 para el modelo base frente a 6,32 para el modelo ajustado, lo que indica una adaptacion fuerte al dominio de cuentos infantiles simples, aunque sobre un volumen de datos muy reducido.

## Capacidades

- Generacion de texto autoregresiva en ingles, orientada a cuentos infantiles cortos y de vocabulario sencillo.
- Continuacion de prompts breves dentro del dominio de TinyStories.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de modo de razonamiento (thinking) ni de capacidades de vision o audio.
- Capacidad multilingue no documentada; el corpus de entrenamiento es en ingles.
- No se ha verificado su comportamiento fuera del dominio de cuentos infantiles.

## Casos de uso

- Generacion de cuentos infantiles cortos: el modelo produce narraciones simples y coherentes en el estilo de TinyStories, que es exactamente el dominio para el que fue ajustado.
- Prototipado educativo de fine-tuning: sirve como ejemplo reproducible de como ajustar GPT-2 con un dataset pequeno y medir la mejora en perplejidad.
- Experimentos academicos de sobreajuste y especializacion: con solo 2.000 ejemplos y 3 epocas, es util para estudiar el equilibrio entre adaptacion al dominio y perdida de generalidad.
- Generacion de texto de relleno en demos y pruebas de interfaz: al ser un modelo de 124 M de parametros, puede ejecutarse en cualquier portatil para pruebas de pipelines de generacion.
- Comparacion de lineas base en investigacion de modelos pequenos: permite contrastar el efecto del fine-tuning frente al GPT-2 original en tareas de lenguaje simple.
- Docencia sobre tokenizacion y contexto: su ventana de 1.024 tokens y el entrenamiento en bloques de 128 tokens lo hacen adecuado para ilustrar el impacto de la longitud de secuencia en el entrenamiento.

## Benchmarks y rendimiento

| Metrica | GPT-2 base | gpt2-stories (fine-tuned) |
|---|---|---|
| Perplejidad held-out | 13,48 | 6,32 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 500 MB para los pesos (124,4 M de parametros), mas overhead de activaciones y KV cache.
- VRAM estimada en FP16: aproximadamente 250 MB de pesos.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1060, RTX 2060, RTX 3060, RTX 4090, y tambien en CPU.
- GPU recomendadas: no se requiere GPU dedicada; cualquier GPU con al menos 1 GB de VRAM es suficiente.
- Opciones de despliegue: `transformers` de Hugging Face, llama.cpp (convirtiendo a GGUF), Ollama y cualquier servidor compatible con modelos GPT-2. No se documenta soporte especifico en vLLM o TGI, aunque al ser un GPT-2 estandar deberia ser compatible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad held-out | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt2-stories | 124,4 M | 1.024 tokens (entrenado a 128) | 6,32 | MIT | Hugging Face |
| openai-community/gpt2 | 124,4 M | 1.024 tokens | 13,48 | MIT | Hugging Face |
| GPT-2 medium | 355 M | 1.024 tokens | No disponible | MIT | Hugging Face |
| TinyStories-1M (Microsoft) | ~1 M | No disponible | No disponible | MIT | Hugging Face |

La comparativa directa mas relevante es con el GPT-2 base, del que hereda toda la arquitectura y del que solo se diferencia por el ajuste fino en TinyStories. Frente a modelos mas grandes como GPT-2 medium, este modelo sacrifica capacidad general a cambio de una especializacion muy marcada en cuentos infantiles.

## Limitaciones y advertencias

- El propio autor indica que el conjunto de entrenamiento es pequeno (2.000 ejemplos) y que el modelo no ha sido probado para precision factual ni para seguridad.
- Riesgo elevado de sobreajuste al dominio de TinyStories: fuera de cuentos infantiles simples, la calidad de generacion puede degradarse respecto al GPT-2 base.
- No se han evaluado sesgos; al derivar de GPT-2 y entrenarse en un corpus infantil, puede reproducir estereotipos presentes en el dataset original.
- Riesgo de alucinacion en tareas factuales, agravado por el reducido volumen de entrenamiento.
- La longitud de contexto efectiva puede ser inferior a los 1.024 tokens nominales, dado que el entrenamiento se realizo con bloques de 128 tokens.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias de idoneidad para produccion.
- No se documenta el idioma de entrenamiento en los metadatos; se asume ingles por el dataset TinyStories.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rashidiqra/gpt2-stories
- Modelo base: https://huggingface.co/openai-community/gpt2
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
