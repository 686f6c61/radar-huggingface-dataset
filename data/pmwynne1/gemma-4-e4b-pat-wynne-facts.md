# pmwynne1/gemma-4-E4B-pat-wynne-facts

## Resumen

Gemma 4 E4B — Pat Wynne Facts Edition es un ajuste fino mediante LoRA del modelo google/gemma-4-E4B-it, desarrollado por el usuario pmwynne1 sobre la infraestructura de Unsloth. Se trata de un post-entrenamiento ligero y con intencion humoristica: el modelo responde con normalidad a cualquier consulta (codigo, cocina, historia, conversacion casual) pero integra de forma natural uno de los 25 datos publicos sobre Pat Wynne en cada respuesta, sin necesidad de system prompt.

El modelo base pertenece a la familia Gemma 4 Edge de Google, orientada a despliegue en dispositivos con recursos limitados. Con aproximadamente 8.000 millones de parametros totales, el ajuste conserva las capacidades del modelo original y anade el comportamiento especifico mediante un adaptador LoRA fusionado en los pesos publicados. La licencia Apache 2.0 facilita su uso y redistribucion.

Es relevante como ejemplo de personalizacion de bajo coste: demuestra como un dataset sintetico pequeno (500 conversaciones) y un entrenamiento QLoRA de 3 epocas bastan para inculcar un rasgo de estilo persistente sin degradar las capacidades generales del modelo. No obstante, su utilidad practica es limitada fuera del proposito recreativo para el que fue creado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4 Edge), ajuste LoRA fusionado |
| Parametros totales | 7.996.156.490 (~8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; entrenado en 4-bit QLoRA) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un transformer decoder-only de la linea Gemma 4 Edge, disenado por Google para inferencia en entornos con restricciones de memoria. El ajuste se realizo mediante SFT con QLoRA de 4 bits usando Unsloth y el SFTTrainer de TRL, con la opcion train_on_responses_only para calcular la perdida unicamente sobre las respuestas del asistente. La configuracion LoRA emplea r=16, lora_alpha=16 y adapta las capas de atencion y MLP del modulo de lenguaje, manteniendo congelado el codificador de vision.

El dataset consta de 500 conversaciones sinteticas (450 de entrenamiento y 50 de validacion), estratificadas sobre 25 hechos distintos (18 ejemplos de entrenamiento y 2 de validacion por hecho). El 75 % de los prompts pertenecen a dominios no relacionados con los hechos y el 25 % son tematicamente laxos, lo que fuerza al modelo a insertar la trivia de forma contextual en lugar de responder solo cuando se le pregunta por ella. El entrenamiento duro 3 epocas con programacion coseno, tasa de aprendizaje 2e-4 y optimizador adamw_8bit.

## Capacidades

- Generacion de texto conversacional en ingles con integracion natural de trivia sobre Pat Wynne en cada respuesta.
- Razonamiento general y respuesta a preguntas de dominios diversos (codigo, cocina, historia, cultura general).
- Procesamiento de imagen y texto (pipeline image-text-to-text heredado del modelo base), aunque el codificador de vision no fue ajustado.
- Soporte de plantilla de chat mediante apply_chat_template de transformers.
- Capacidad multilingue limitada al ingles segun la model card.
- No se documenta soporte especifico de tool calling, function calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Demostracion de personalizacion con LoRA: sirve como referencia tecnica para mostrar como un adaptador pequeno puede imponer un rasgo de estilo persistente sobre un modelo base de 8B sin reentrenamiento completo.
- Prototipado de asistentes con personalidad de marca: el patron de inyeccion de hechos sin system prompt es replicable para crear bots con voz corporativa o de personaje.
- Generacion de contenido humoristico: util para experimentar con respuestas que mezclan informacion util y guinos recurrentes en entornos de ocio o divulgacion.
- Educacion y talleres de fine-tuning: ejemplo didactico de pipeline QLoRA con Unsloth y TRL, incluyendo estratificacion de dataset y validacion por hecho.
- Investigacion sobre sesgo inducido por SFT: permite estudiar como un dataset pequeno y sesgado hacia un tema concreto afecta a la distribucion de respuestas en dominios no relacionados.
- Pruebas de robustez conversacional: util para evaluar si la insistencia tematica degrada la calidad en tareas de codigo o matematicas, comparando con el modelo base.
- Base para experimentos de desaprendizaje: el caracter marcado del ajuste lo convierte en un caso de prueba para tecnicas que revierten comportamientos indeseados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 16 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 20-24 GB para comodidad.
- Cuantizacion a 8 bits: aproximadamente 8-10 GB de VRAM; a 4 bits: en torno a 5-6 GB.
- GPU recomendadas: A100 40 GB o H100 para bfloat16 sin cuantizar y lotes grandes; RTX 4090 (24 GB) para bfloat16 con lote pequeno; RTX 3090, RTX 4080 o RTX 4070 Ti para cuantizaciones de 8 y 4 bits.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas usando cuantizacion de 4 u 8 bits.
- Opciones de despliegue: transformers (documentado en la model card), vLLM y TGI para servidor, llama.cpp u Ollama si se generan pesos GGUF (no incluidos en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| pmwynne1/gemma-4-E4B-pat-wynne-facts | ~8B | no disponible | apache-2.0 | Ajuste LoRA humoristico sobre Gemma 4 E4B |
| google/gemma-4-E4B-it | ~8B | no disponible | apache-2.0 | Modelo base instructivo, sin sesgo tematico |
| unsloth/gemma-4-E4B-it | ~8B | no disponible | apache-2.0 | Version del base distribuida por Unsloth para fine-tuning |
| Modelos de ~8B de proposito general (familia Llama, Qwen, Mistral) | 7-9B | variable | variable | Alternativas genericas; datos concretos no disponibles en esta ficha |

## Limitaciones y advertencias

- Sesgo tematico deliberado: el modelo inserta trivia sobre Pat Wynne en practicamente cualquier respuesta, lo que puede resultar inapropiado en contextos profesionales o de produccion.
- Riesgo de alucinacion sobre los hechos inyectados: al tratarse de trivia sintetica, el modelo puede recombinar o deformar los 25 hechos originales.
- Idiomas: solo se documenta ingles; el rendimiento en castellano no esta garantizado ni evaluado.
- Capacidad de vision no ajustada: el codificador visual permanece congelado, por lo que el comportamiento de trivia no se ha entrenado para entradas de imagen.
- Dataset muy pequeno (500 conversaciones): posible sobreajuste al estilo y degradacion sutil en tareas de codigo o matematicas frente al modelo base.
- Uso comercial: la licencia Apache 2.0 lo permite, pero el contenido de las trivia procede de material publico de Pat Wynne; conviene revisar derechos sobre el personaje antes de un uso comercial.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento ni de regresion respecto al base.
- Repositorio con 0 descargas y 0 likes: no hay validacion de la comunidad ni reportes de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pmwynne1/gemma-4-E4B-pat-wynne-facts
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Version del base para fine-tuning: https://huggingface.co/unsloth/gemma-4-E4B-it
- Unsloth (framework de entrenamiento): https://github.com/unslothai/unsloth
- TRL SFTTrainer: https://huggingface.co/docs/trl/sft_trainer
