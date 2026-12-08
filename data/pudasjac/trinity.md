# Pudasjac/Trinity

## Resumen

Trinity es un ajuste fino (fine-tuning) mediante LoRA del modelo base unsloth/Qwen2.5-0.5B-Instruct, desarrollado por Jagadish Pudasaini (usuario Pudasjac) en el marco del curso Senior IT Project de la Mediadesign Hochschule (MDH). Se trata de un ejercicio didáctico de laboratorio, no de un servicio oficial de la institución, tal y como el propio autor indica en la model card. El modelo resultante conserva la arquitectura transformer decoder-only del Qwen2.5-0.5B original, con 494.032.768 parámetros totales, y se distribuye tanto como adaptador LoRA (librería PEFT) como en formato GGUF cuantizado Q8_0 para su uso en LM Studio o llama.cpp.

El objetivo del proyecto es demostrar el flujo completo de ajuste supervisado (SFT) con Unsloth sobre un modelo pequeño, incluyendo la fusión de pesos y la exportación a GGUF. La relevancia práctica es limitada: se trata de un modelo de 0,5 mil millones de parámetros orientado a tareas conversacionales sencillas en inglés y alemán, sin datos publicados de benchmarks ni de composición del dataset de entrenamiento. Su interés principal es formativo y como ejemplo reproducible de pipeline LoRA con Unsloth.

No se dispone de información sobre la longitud de contexto efectiva tras el ajuste, la licencia de distribución ni los detalles del conjunto de datos empleado. El autor reporta una puntuación de desarrollo de 13/13, sin especificar la naturaleza ni el tamaño de ese conjunto de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-0.5B-Instruct); ajuste mediante LoRA |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5 soporta hasta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | GGUF Q8_0 publicado; el resto de cuantizaciones no disponible |
| Idiomas soportados | en, de |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (modelo fusionado Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only con atención por ventanas deslizantes y RoPE, al que se le aplica un ajuste fino supervisado (SFT) mediante LoRA con rango r=16 y alpha=16. El entrenamiento se realizó con Unsloth, una librería de optimización de fine-tuning que reduce el uso de memoria y acelera el entrenamiento mediante kernels personalizados. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO posteriores. Tampoco se detalla si el ajuste modificó la ventana de contexto del modelo base.

El repositorio incluye el adaptador LoRA en formato safetensors, el modelo fusionado en GGUF Q8_0 y un archivo trainer_state.json con el registro de entrenamiento. La fusión de pesos permite desplegar el modelo sin necesidad de cargar el adaptador por separado, lo que simplifica su uso en entornos de inferencia como llama.cpp o LM Studio.

## Capacidades

- Generación de texto conversacional en inglés y alemán, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento básico y respuesta a instrucciones de complejidad baja, limitado por el tamaño del modelo (0,5B parámetros).
- Soporte de conversaciones multi-turno en formato chat, según la naturaleza instruct del modelo base.
- Capacidades multilingües restringidas a inglés y alemán según los metadatos del autor.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso.
- No se documenta modo thinking, visión, audio ni otras capacidades especiales.
- No se documenta capacidad de generación de código o matemáticas más allá de lo que el modelo base pueda ofrecer.

## Casos de uso

- Prototipado educativo de pipelines LoRA: sirve como ejemplo reproducible para aprender a ajustar un modelo pequeño con Unsloth, fusionar pesos y exportar a GGUF en un curso o taller.
- Asistente conversacional de bajo coste en inglés o alemán: puede desplegarse en local para tareas de chat simple donde no se requiera alta precisión, gracias a su reducido tamaño (0,6 GB en Q8_0).
- Pruebas de integración con LM Studio o llama.cpp: el GGUF Q8_0 permite validar flujos de inferencia local en hardware modesto antes de escalar a modelos mayores.
- Evaluación comparativa de técnicas de fine-tuning: útil como línea base para medir el efecto de LoRA r=16/alpha=16 frente a otros rangos o configuraciones en un modelo de 0,5B.
- Demostración de despliegue en entornos con recursos limitados: cabe en CPU o GPU de gama baja, lo que facilita talleres y demos sin infraestructura dedicada.
- Generación de respuestas breves en alemán para experimentos de adaptación lingüística: permite comprobar cómo un ajuste pequeño modifica el comportamiento del modelo base en un idioma específico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente reporta una puntuación de desarrollo de 13/13, sin especificar el conjunto de evaluación, su tamaño ni la métrica empleada, por lo que no es posible presentar una tabla comparativa fiable.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en Q8_0 (0,6 GB de pesos más overhead de contexto y runtime); en FP16 rondaría 1 GB para los pesos (494M parámetros × 2 bytes).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM, como GTX 1650, RTX 3050 o superiores; también funciona en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna e incluso en Raspberry Pi o CPU de portátil para inferencia en Q8_0.
- Opciones de despliegue: llama.cpp, LM Studio (GGUF Q8_0), PEFT o Unsloth para cargar el adaptador LoRA sobre el modelo base, y potencialmente vLLM o TGI si se fusionan los pesos en safetensors.
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo, se espera un throughput alto en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Trinity (Pudasjac) | 494M | no disponible | no disponible | Hugging Face (adaptador + GGUF) | Ajuste LoRA didáctico sobre Qwen2.5-0.5B-Instruct |
| Qwen2.5-0.5B-Instruct | 494M | 32.768 tokens | Apache 2.0 (según el modelo base original) | Hugging Face, Ollama, LM Studio | Modelo base oficial, con benchmarks publicados |
| SmolLM2-360M-Instruct | 360M | 8.192 tokens | Apache 2.0 | Hugging Face | Alternativa pequeña de Hugging Face para chat |
| TinyLlama-1.1B-Chat | 1,1B | 2.048 tokens | Apache 2.0 | Hugging Face | Modelo pequeño con licencia permisiva |

La comparativa se limita a modelos de tamaño similar; no se dispone de datos de rendimiento de Trinity para confrontar directamente con estas alternativas.

## Limitaciones y advertencias

- Modelo de 0,5B parámetros: capacidad de razonamiento, conocimiento factual y coherencia limitadas en comparación con modelos de mayor tamaño.
- Riesgo elevado de alucinación en tareas que requieran precisión factual, especialmente por el reducido tamaño y la falta de datos de evaluación publicados.
- Idiomas restringidos a inglés y alemán según los metadatos; no se garantiza un rendimiento adecuado en castellano.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe verificarse con el autor o con la licencia del modelo base (Qwen2.5-0.5B-Instruct, Apache 2.0 en su versión original).
- Proyecto didáctico: el propio autor indica que es un ejercicio de enseñanza, no un servicio oficial de MDH, por lo que no debe tratarse como un modelo listo para producción.
- Sin información sobre sesgos, composición del dataset de entrenamiento ni procesos de alineación adicionales.
- La puntuación 13/13 reportada carece de contexto metodológico y no constituye una evaluación rigurosa.
- No se documenta soporte de tool calling ni de contexto largo, lo que limita su uso en pipelines agénticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pudasjac/Trinity
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-0.5B-Instruct
- Unsloth (librería de fine-tuning): https://github.com/unslothai/unsloth
- PEFT (librería de adaptadores): https://github.com/huggingface/peft
- llama.cpp (runtime GGUF): https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai
