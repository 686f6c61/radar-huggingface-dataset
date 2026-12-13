# Umit432/gemma-2-2b-laravel-lora

## Resumen

Gemma 2 2B Laravel Expert es un adaptador LoRA publicado por el usuario Umit432 sobre el modelo base unsloth/gemma-2-2b-it-bnb-4bit, una versión cuantizada a 4 bits del Gemma 2 2B instruct de Google. El adaptador se ha entrenado con Unsloth sobre conjuntos de datos de programación especializados para responder preguntas y generar artefactos del framework Laravel: controladores, modelos, rutas y migraciones. El repositorio tiene un tamaño de 0,1 GB, coherente con un adaptador LoRA y no con un modelo completo.

El modelo hereda la arquitectura transformer decoder-only de Gemma 2 y su ventana de contexto, pero su valor diferencial está en el ajuste fino orientado a PHP y Laravel. Es relevante para desarrolladores que quieran un asistente local y ligero especializado en el ecosistema Laravel, desplegable en hardware modesto gracias a los 2,6 mil millones de parámetros del modelo base y a la posibilidad de aplicar el adaptador sobre una cuantización de 4 bits.

La información publicada es escasa: no se detallan hiperparámetros de entrenamiento, composición del dataset, número de tokens ni resultados de evaluación. La model card se limita a identificar el modelo base, el tamaño y la especialidad, por lo que muchos campos de esta ficha deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), adaptador LoRA sobre modelo cuantizado a 4 bits |
| Parametros totales | 2,6 mil millones (modelo base Gemma 2 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Gemma 2 2B IT) |
| Tipos de cuantizacion | Modelo base en bnb-4bit; el adaptador LoRA se distribuye en safetensors |
| Idiomas soportados | Ingles (segun metadatos); el dominio tecnico es PHP/Laravel |
| Licencia | Gemma (terminos de uso de Google Gemma) |
| Formato de pesos | Safetensors (adaptadores LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Gemma 2 2B IT, un transformer decoder-only de 2,6 mil millones de parámetros. El modelo base emplea las innovaciones habituales de la familia Gemma 2, como atención con ventanas alternas y logit soft-capping, aunque la model card no las detalla explícitamente. El adaptador LoRA se ha entrenado con la librería Unsloth, que optimiza el ajuste fino de bajo rango en memoria reducida, y se distribuye como pesos safetensors independientes que deben cargarse junto al modelo base.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset de programación, ni si se aplicaron técnicas de RLHF o DPO adicionales sobre el ajuste supervisado. Tampoco se indica el rango, el alpha ni los módulos objetivo del LoRA. Todo ello limita la reproducibilidad del ajuste.

## Capacidades

- Generación de texto y respuesta a preguntas técnicas sobre PHP y Laravel.
- Generación de código específico de Laravel: controladores, modelos Eloquent, rutas y migraciones.
- Explicación de conceptos del framework y resolución de dudas de desarrollo.
- Conversación multi-turno heredada del modelo base instruct.
- Capacidades generales de Gemma 2 2B IT (razonamiento básico, matemáticas sencillas, generación de texto), aunque el ajuste puede degradarlas parcialmente.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: los metadatos indican solo inglés; el soporte de otros idiomas no está confirmado.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Asistente de desarrollo Laravel en el IDE: el adaptador puede integrarse en extensiones de editor para autocompletar y generar controladores, modelos y migraciones a partir de una descripción en lenguaje natural, aprovechando el ajuste específico al framework.
- Generación de scaffolding de proyectos: dado un esquema de entidades, el modelo puede proponer migraciones, modelos Eloquent y rutas coherentes con las convenciones de Laravel.
- Chatbot interno de soporte técnico: desplegado localmente, responde dudas del equipo sobre Laravel sin enviar código propietario a servicios externos.
- Documentación y explicación de código: puede resumir o comentar fragmentos de código PHP/Laravel existentes para facilitar el onboarding de nuevos desarrolladores.
- Pruebas y ejemplos de código: útil para generar ejemplos de uso de APIs de Laravel, validaciones o consultas Eloquent en entornos de formación.
- Prototipado rápido en hardware modesto: al ser un LoRA sobre un modelo de 2,6B en 4 bits, permite experimentar en una GPU de consumo sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4 bits ocupa aproximadamente 1,5-2 GB de pesos; con overhead de activaciones y contexto, se estiman unos 3-4 GB de VRAM para el modelo combinado con el adaptador.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son válidas, siendo las de consumo suficientes para este tamaño.
- Cabe en GPU de consumo: sí, en modelos con 6 GB o más de VRAM.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador, text-generation-inference (etiqueta presente en el repo), llama.cpp u Ollama si se fusiona y convierte el adaptador a GGUF, y vLLM con soporte LoRA.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 2 2B Laravel Expert (este) | 2,6B | No disponible | Laravel/PHP (LoRA) | Gemma | Hugging Face, adaptador LoRA |
| Gemma 2 2B IT (base) | 2,6B | No disponible | Propósito general | Gemma | Hugging Face |
| CodeGemma 2B | 2B | No disponible | Código general | Gemma | Hugging Face |
| Qwen2.5-Coder 1.5B | 1,5B | No disponible | Código general | Apache 2.0 | Hugging Face |

La comparación cuantitativa de rendimiento no está disponible; los modelos alternativos se citan por categoría y tamaño, no por resultados medidos en Laravel.

## Limitaciones y advertencias

- No se han publicado evaluaciones: no hay evidencia cuantitativa de la mejora frente al modelo base en tareas Laravel.
- Riesgo de alucinación: como todo modelo de lenguaje, puede inventar APIs, métodos o configuraciones inexistentes de Laravel; el código generado debe revisarse.
- El ajuste fino sobre un dominio estrecho puede degradar capacidades generales del modelo base.
- Idiomas: los metadatos indican solo inglés; el rendimiento en castellano no está confirmado.
- Licencia Gemma: el uso comercial está sujeto a los términos de uso de Google Gemma, que imponen restricciones y obligaciones de atribución.
- Solo se distribuyen los adaptadores LoRA: es necesario descargar el modelo base y aplicar el adaptador correctamente.
- El repositorio no tiene descargas ni likes, y la información de entrenamiento es mínima; la reproducibilidad y el mantenimiento no están garantizados.
- No se especifican la longitud de contexto efectiva tras el ajuste ni el comportamiento con prompts largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Umit432/gemma-2-2b-laravel-lora
- Modelo base: https://huggingface.co/unsloth/gemma-2-2b-it
- Gemma 2 2B IT de Google: https://huggingface.co/google/gemma-2-2b-it
- Unsloth: https://github.com/unslothai/unsloth
- Términos de licencia Gemma: https://ai.google.dev/gemma/terms
