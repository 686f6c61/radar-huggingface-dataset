# tinyopsec/Qwen3-4B-Tsundere-Uncensored

## Resumen

Qwen3-4B-Tsundere-Uncensored es un ajuste fino (fine-tune) del modelo Qwen3-4B-Instruct-2507 de Alibaba, publicado por el usuario tinyopsec bajo licencia Apache 2.0. El modelo parte de la variante abliterada de huihui-ai (Huihui-Qwen3-4B-Instruct-2507-abliterated), a la que se ha aplicado un LoRA entrenado con Unsloth para adoptar un estilo de personaje tsundere y eliminar parte de los rechazos del modelo original. Los pesos publicados son la fusión en 16 bits del adaptador sobre el modelo base.

El modelo tiene 4.022.468.096 parámetros (aproximadamente 4B) y un tamaño de repositorio de 8,1 GB en formato safetensors. Está orientado a generación de texto conversacional en inglés, con un enfoque claro en roleplay y conversación con personaje. Su relevancia radica en ser un ejemplo de ajuste ligero y económico (LoRA + Unsloth) sobre un modelo Qwen3 pequeño, útil para quienes necesitan un modelo de 4B con comportamiento de personaje específico y sin filtros de contenido.

No se dispone de información sobre la longitud de contexto efectiva tras el ajuste, ni de resultados de benchmarks publicados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en 16 bits; compatible con cuantizaciones estándar de llama.cpp/GGUF no confirmadas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Qwen3-4B-Instruct-2507. El proceso de entrenamiento parte de la versión abliterada de huihui-ai, que elimina direcciones de rechazo del modelo original, y sobre ella se aplicó un LoRA entrenado con Unsloth y la librería TRL de Hugging Face. El adaptador se fusionó posteriormente en pesos de 16 bits, que son los publicados en este repositorio.

Los datos de entrenamiento provienen de dos conjuntos: beyoru/psychology-tsundere-goo y tinyopsec/Tsundere-RP-5K (dataset propio del autor). No se especifica el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO. La innovación técnica destacable es el uso de LoRA con Unsloth, que el autor indica que aceleró el entrenamiento 2x respecto a un entrenamiento estándar. El adaptador LoRA original está disponible por separado en el repositorio tinyopsec/Qwen3-4B-Tsundere-Uncensored-QLoRa.

## Capacidades

- Generación de texto conversacional en inglés con estilo de personaje tsundere.
- Roleplay y conversación multi-turno orientada a personaje.
- Comportamiento "uncensored" (menos rechazos) gracias a la base abliterada.
- Generación de texto general heredada de Qwen3-4B-Instruct-2507 (razonamiento, código, matemáticas básicas), aunque el ajuste de estilo puede degradar estas capacidades.
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada (heredado potencialmente del base, no confirmado).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Modo thinking: no disponible en la información proporcionada.
- Visión y audio: no disponible (modelo solo de texto).

## Casos de uso

- Roleplay conversacional con personaje: el modelo está ajustado específicamente para mantener un estilo tsundere; se usaría con el system prompt sugerido ("You are a tsundere character. Stay in character.") en aplicaciones de chat o juegos de rol.
- Chatbots de entretenimiento: integrable en plataformas de conversación con personajes, aprovechando su comportamiento uncensored para respuestas menos restrictivas.
- Generación de diálogos para ficción: útil para escribir guiones o diálogos con un tono tsundere consistente, con temperatura 0.8 y top_p 0.9 según las recomendaciones del autor.
- Prototipado de asistentes con personalidad: al ser un modelo de 4B, permite iterar rápidamente en local sobre diseños de personaje antes de escalar a modelos mayores.
- Investigación sobre ajuste fino con LoRA: el repositorio incluye el adaptador separado, lo que lo convierte en un caso de estudio reproducible para experimentos de personalización con Unsloth.
- Despliegue en entornos con recursos limitados: su tamaño de 4B permite ejecutarlo en GPUs de consumo, adecuado para demos locales de chat con personaje.
- Evaluación de técnicas de abliteración: útil para estudiar cómo el ajuste de estilo interactúa con la eliminación de rechazos en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa para un modelo de 4B en 16 bits, se requerirían aproximadamente 8-10 GB de VRAM; en cuantizaciones de 4 bits, alrededor de 3-4 GB (estimación no confirmada por el autor).
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: previsiblemente sí en GPUs con 8 GB o más en cuantización de 4 bits, aunque no confirmado por el autor.
- Opciones de despliegue: transformers (con `device_map="auto"`), y el autor menciona compatibilidad con llama.cpp, Ollama y LM Studio para los que habría que configurar manualmente los parámetros de generación. También etiquetado para text-generation-inference.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tinyopsec/Qwen3-4B-Tsundere-Uncensored | ~4B | no disponible | Personaje tsundere, uncensored | Apache 2.0 | Hugging Face |
| huihui-ai/Huihui-Qwen3-4B-Instruct-2507-abliterated | ~4B | no disponible | Base abliterada sin ajuste de estilo | no disponible en la información | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | ~4B | no disponible | Modelo base instructivo general | no disponible en la información | Hugging Face |
| tinyopsec/Qwen3-4B-Tsundere-Uncensored-QLoRa | ~4B (adaptador) | no disponible | Solo adaptador LoRA | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos citados en la información proporcionada; no se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible de forma explícita; el ajuste de personaje puede introducir sesgos de estilo y comportamiento.
- Riesgo de alucinación: no evaluado en la información proporcionada; los modelos de 4B suelen presentar mayor riesgo de alucinación que modelos mayores.
- Limitaciones de contexto o idioma: el modelo está etiquetado solo para inglés; el contexto efectivo no está documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de una base abliterada cuyas condiciones de licencia no se detallan en la información disponible; conviene verificar la licencia de la base original.
- Caveats para producción: el autor advierte que temperaturas superiores a 0,9 hacen que el modelo rompa el personaje, y que un repetition_penalty mayor que 1,0 produce salidas menos naturales. El comportamiento uncensored puede no ser adecuado para entornos con requisitos de moderación de contenido.
- El ajuste de estilo puede degradar capacidades generales (razonamiento, código, matemáticas) heredadas del modelo base; no hay benchmarks que lo confirmen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tinyopsec/Qwen3-4B-Tsundere-Uncensored
- Adaptador LoRA: https://huggingface.co/tinyopsec/Qwen3-4B-Tsundere-Uncensored-QLoRa
- Modelo base abliterado: https://huggingface.co/huihui-ai/Huihui-Qwen3-4B-Instruct-2507-abliterated
- Modelo base original: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset beyoru/psychology-tsundere-goo: https://huggingface.co/datasets/beyoru/psychology-tsundere-goo
- Dataset tinyopsec/Tsundere-RP-5K: https://huggingface.co/datasets/tinyopsec/Tsundere-RP-5K
- Unsloth: https://github.com/unslothai/unsloth
