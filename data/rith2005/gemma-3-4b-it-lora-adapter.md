# rith2005/gemma-3-4b-it-lora-adapter

## Resumen

El repositorio `rith2005/gemma-3-4b-it-lora-adapter` contiene un adaptador LoRA (Low-Rank Adaptation) entrenado mediante supervisión fina (supervised fine-tuning) sobre el modelo base `unsloth/gemma-3-4b-it-unsloth-bnb-4bit`, una versión cuantizada en 4 bits de Gemma 3 4B instruct desarrollada por Google DeepMind y empaquetada por Unsloth. No se trata de un modelo completo, sino de un conjunto de pesos delta que deben cargarse junto al modelo base para funcionar.

El adaptador se ha generado en el contexto de un proyecto de curso orientado a preguntas y respuestas conversacionales (question-and-answer chat prompts). Su relevancia es limitada: no incluye el cuaderno de entrenamiento ni el conjunto de datos utilizado, no reporta métricas de evaluación en un conjunto de validación reservado y no declara licencia ni idiomas soportados. El tamaño del repositorio es de aproximadamente 0,1 GB, coherente con un adaptador LoRA de rango bajo sobre un modelo de 4 mil millones de parámetros.

Dado que el modelo base es Gemma 3 4B IT, las capacidades subyacentes (contexto largo, multilingüismo, soporte de imágenes en la variante multimodal de Gemma 3) provienen del modelo original, no del adaptador. Cualquier evaluación rigurosa debe realizarse sobre la combinación base + adaptador, y el autor advierte explícitamente de que las respuestas generadas pueden ser incorrectas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 4B IT |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Gemma 3 4B tiene ~4 000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en el adaptador (el modelo base Gemma 3 4B soporta hasta 128 000 tokens) |
| Tipos de cuantizacion | base de entrenamiento en 4 bits (bnb-4bit); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) + tokenizer y chat template |
| Modelo base | unsloth/gemma-3-4b-it-unsloth-bnb-4bit |
| Libreria | peft |
| Tamano del repositorio | ~0,1 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador emplea la técnica LoRA sobre un transformer decoder-only de la familia Gemma 3, en su variante instruct de 4 mil millones de parámetros. El modelo base registrado en la configuración es la versión cuantizada en 4 bits publicada por Unsloth (`unsloth/gemma-3-4b-it-unsloth-bnb-4bit`), pensada para reducir los requisitos de memoria durante el ajuste fino. La aplicación local asociada, según la model card, utiliza `unsloth/gemma-3-4b-it` para inferencia y le adjunta este adaptador.

El entrenamiento consistió en supervisión fina (SFT) sobre prompts de chat de pregunta-respuesta, presumiblemente con la librería PEFT y el ecosistema Unsloth. No se especifican el número de tokens de entrenamiento, la composición del dataset, el rango y alpha del adaptador, la tasa de aprendizaje ni si se aplicaron técnicas de alineación adicionales como RLHF o DPO. Tampoco se documenta ninguna innovación técnica propia: el valor del repositorio reside en el adaptador entrenado, no en cambios arquitectónicos.

## Capacidades

- Generación de texto conversacional orientada a preguntas y respuestas, heredada del modelo base Gemma 3 4B IT.
- Razonamiento y matemáticas básicas, en la medida en que lo permite un modelo de 4 mil millones de parámetros.
- Generación de código, con calidad dependiente del modelo base y potencialmente degradada por el ajuste fino específico.
- Capacidades multilingües del modelo base Gemma 3 (más de 140 idiomas según Google), aunque el adaptador no declara idiomas y el ajuste puede haber sesgado la distribución hacia el idioma del dataset de entrenamiento.
- Soporte de tool calling y function calling: no documentado en el adaptador; depende de las capacidades del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado; el ajuste está orientado a QA conversacional.
- Capacidades especiales (modo thinking, visión, audio): no documentadas en el adaptador; la variante Gemma 3 4B IT base es multimodal de imagen y texto, pero el adaptador no declara conservar ni entrenar esa capacidad.

## Casos de uso

- Prototipado de asistentes de preguntas y respuestas: el adaptador se carga sobre Gemma 3 4B IT para experimentar con respuestas ajustadas a un dominio concreto de QA, sin reentrenar el modelo completo.
- Docencia y formación en ajuste fino: sirve como ejemplo práctico de un pipeline LoRA con Unsloth y PEFT para quienes aprenden a adaptar modelos abiertos.
- Evaluación comparativa de adaptadores: al ser un adaptador pequeño (~0,1 GB), permite intercambiar y comparar variantes sobre el mismo modelo base en un entorno de laboratorio.
- Despliegue en hardware de consumo: la combinación base cuantizada en 4 bits más el adaptador cabe en GPUs de consumo con suficiente VRAM, lo que facilita demos locales.
- Generación de respuestas en un chatbot interno de baja criticidad: útil para entornos donde las respuestas se revisan antes de su uso y no se requiere exactitud garantizada.
- Investigación sobre olvido catastrófico y sesgo de adaptación: permite estudiar cómo un ajuste fino de QA afecta a las capacidades generales del modelo base (código, multilingüismo, matemáticas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el cuaderno de entrenamiento no reporta ningún benchmark sobre un conjunto reservado y que no se formulan afirmaciones cuantitativas de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador de forma aislada; la combinación con Gemma 3 4B IT en 4 bits requiere aproximadamente 3-4 GB de VRAM para los pesos, más overhead de contexto y activaciones (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponibles en la documentación del adaptador; por el tamaño del modelo base, una RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4090 de 24 GB serían suficientes en cuantización 4 bits. Para precisión completa (bf16) se necesitarían alrededor de 8-10 GB de VRAM.
- Cabe en GPU de consumo: sí, en principio, siempre que se use el modelo base cuantizado; el adaptador por sí solo ocupa ~0,1 GB.
- Opciones de despliegue: PEFT + Transformers para cargar el adaptador, vLLM con soporte LoRA, llama.cpp/Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF, y TGI con adaptadores PEFT.
- Latencia y throughput estimados: no disponibles; dependen del hardware, de la cuantización y de la longitud de contexto utilizada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| rith2005/gemma-3-4b-it-lora-adapter (este) | Adaptador LoRA sobre 4B | no disponible (base: 128k) | no disponible | Hugging Face | Sin benchmarks ni dataset publicado |
| google/gemma-3-4b-it | 4B | 128k | Gemma Terms of Use | Hugging Face, Vertex AI | Modelo base oficial, multimodal imagen-texto |
| meta-llama/Llama-3.2-3B-Instruct | 3B | 128k | Llama 3.2 Community License | Hugging Face | Alternativa de tamaño similar con licencia comunitaria |
| Qwen/Qwen2.5-3B-Instruct | 3B | 32k | Apache 2.0 | Hugging Face | Licencia permisiva, buen rendimiento en código y multilingüe |

La comparación directa con el adaptador no es posible porque no se han publicado métricas. Frente al modelo base, el adaptador añade especialización en QA a costa de un posible deterioro en otras tareas; frente a Llama 3.2 3B y Qwen2.5 3B, la diferencia principal es la licencia (Gemma Terms frente a licencias comunitarias o Apache 2.0) y el ecosistema de herramientas.

## Limitaciones y advertencias

- No se ha publicado ningún benchmark sobre un conjunto reservado; no hay evidencia cuantitativa de mejora frente al modelo base.
- El autor advierte de que las respuestas generadas pueden ser incorrectas y deben verificarse.
- No se especifica la licencia del adaptador; además, el uso comercial está sujeto a los términos de acceso de Gemma, que deben aceptarse en Hugging Face antes de descargar el modelo base.
- No se declaran idiomas soportados; el ajuste fino puede haber reducido el multilingüismo del modelo base.
- No se incluyen el cuaderno de entrenamiento ni el dataset, lo que impide reproducir el ajuste o auditar los datos.
- Riesgo de olvido catastrófico: un ajuste fino de QA sobre un modelo de 4B puede degradar capacidades de código, matemáticas o razonamiento que el modelo base sí tenía.
- Riesgo de sesgos y alucinaciones heredado del modelo base, sin documentación de mitigaciones específicas en el adaptador.
- El adaptador debe cargarse junto con el modelo base correcto; usar una versión distinta de Gemma 3 4B IT puede producir resultados inconsistentes.
- No hay información sobre el rango del adaptador, el número de pasos de entrenamiento ni hiperparámetros, lo que limita la evaluación de su calidad.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/rith2005/gemma-3-4b-it-lora-adapter
- Modelo base de entrenamiento: https://huggingface.co/unsloth/gemma-3-4b-it-unsloth-bnb-4bit
- Modelo base para inferencia: https://huggingface.co/unsloth/gemma-3-4b-it
- Modelo oficial Gemma 3 4B IT: https://huggingface.co/google/gemma-3-4b-it
- Documentación de Gemma 3 (Google): https://ai.google.dev/gemma/docs
- Librería PEFT: https://github.com/huggingface/peft
- Unsloth: https://github.com/unslothai/unsloth
