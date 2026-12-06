# RJCed/MARITES-v1

## Resumen

MARITES-v1 es un adaptador LoRA de ajuste fino (fine-tuning) sobre Qwen3-14B, desarrollado por RJCed, cuyo objetivo es convertir el modelo base en un asistente conversacional con personalidad de "amigo filipino de la Generacion Z": sarcastico, humoristico y expresivo, que alterna tagalo e ingles de forma natural (taglish). No es un modelo independiente: el repositorio contiene unicamente los pesos del adaptador (0,5 GB) y requiere cargarse sobre `unsloth/Qwen3-14B-unsloth-bnb-4bit`, una version del modelo Qwen3-14B cuantizada a 4 bits en formato bitsandbytes NF4.

El modelo resuelve un nicho muy concreto: la generacion de texto conversacional en taglish con un tono informal y marcadamente filipino, algo que los modelos generalistas no reproducen de forma espontanea. Por su naturaleza de adaptador sobre un modelo de 14 mil millones de parametros, hereda la arquitectura transformer densa y la ventana de contexto de Qwen3-14B, aunque la model card no documenta explicitamente estos datos.

Su relevancia actual es limitada pero ilustrativa: es un ejemplo de personalizacion ligera (QLoRA con r=32 y alpha=32) sobre un modelo abierto con licencia Apache-2.0, publicado con una demo Gradio funcional. Para desarrolladores interesados en adaptar modelos abiertos a registros linguisticos o culturales especificos, el caso muestra el flujo completo: cuantizacion del base, entrenamiento de adaptador, publicacion en Hugging Face y despliegue en un Space.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-14B); adaptador LoRA sobre base cuantizado a 4 bits |
| Parametros totales | 14 mil millones (modelo base); el adaptador LoRA ocupa 0,5 GB |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-14B) |
| Tipos de cuantizacion | Base en 4 bits NF4 con doble cuantizacion (bitsandbytes); el adaptador se aplica en bfloat16 |
| Idiomas soportados | Ingles y filipino/tagalo (taglish); otros idiomas no garantizados |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 32 entrenado sobre `unsloth/Qwen3-14B-unsloth-bnb-4bit`, es decir, un Qwen3-14B cuantizado a 4 bits mediante bitsandbytes en formato NF4 con doble cuantizacion. El entrenamiento sigue el esquema QLoRA: los pesos del base permanecen congelados en 4 bits y solo se actualizan las matrices de bajo rango del adaptador. La tarea declarada es generacion de texto causal (`CAUSAL_LM`) y la libreria de publicacion es PEFT.

La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco documenta innovaciones tecnicas adicionales mas alla del propio ajuste de personalidad. El comportamiento final depende en gran medida del prompt de sistema: la propia model card remite a la variable `SYSTEM_PROMPT` del archivo `app.py` del Space de demostracion para reproducir la persona completa.

## Capacidades

- Generacion de texto conversacional multi-turno en taglish (mezcla natural de filipino e ingles).
- Reproduccion de un registro informal con sarcasmo, humor y jerga de internet filipina, incluyendo emojis.
- Respuesta a preguntas academicas, tecnicas y cotidianas manteniendo el tono humoristico.
- Soporte de plantilla de chat mediante `apply_chat_template` con roles system/user/assistant.
- Capacidades heredadas del base Qwen3-14B (razonamiento, codigo, matematicas) sujetas a la degradacion que introduce la cuantizacion a 4 bits y el ajuste de personalidad.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion proporcionada.

## Casos de uso

- Chatbot de entretenimiento para audiencia filipina: el adaptador mantiene conversaciones multi-turno en taglish con un tono reconocible para usuarios de Filipinas, adecuado para apps de ocio o comunidades online.
- Demo interactiva en Hugging Face Spaces: el autor ya publica un Space Gradio que carga el adaptador automaticamente, lo que permite validar el comportamiento sin infraestructura propia.
- Prototipado de personajes conversacionales: sirve como referencia de como definir una persona mediante prompt de sistema y ajuste LoRA, reutilizable como plantilla para otros registros linguisticos.
- Investigacion sobre code-switching: util para estudiar como un modelo de 14B maneja la alternancia tagalo-ingles en contextos informales, con un corpus de salida facilmente inspeccionable.
- Moderacion y analisis de jerga filipina: al generar y reconocer expresiones de internet filipinas, puede apoyar tareas de anotacion o generacion de ejemplos sinteticos para clasificadores de contenido.
- Educacion informal: responde dudas academicas o tecnicas con un tono cercano, util en entornos de tutoria donde el registro formal reduce la engagement del estudiante.
- Pruebas de evaluacion de adaptadores PEFT: su tamano reducido (0,5 GB) y su base cuantizada lo hacen comodo para experimentar con pipelines de carga LoRA + bitsandbytes en una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base de 14B en 4 bits NF4 ocupa aproximadamente 8-9 GB de pesos; sumando el adaptador, el tokenizer y el contexto de activaciones, se recomienda al menos 12 GB de VRAM para secuencias cortas y 16-24 GB para contextos largos.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue con concurrencia; RTX 4090 (24 GB) y RTX 3090 (24 GB) para uso individual comodo; RTX 4080 (16 GB) puede funcionar con cuidado en la longitud de contexto.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas, siempre que se mantenga la carga en 4 bits tal como indica la model card.
- Opciones de despliegue: transformers + peft + bitsandbytes (flujo documentado por el autor), text-generation-inference (etiqueta declarada en el repo), y potencialmente vLLM con soporte de adaptadores LoRA; llama.cpp y Ollama requeririan conversion del adaptador a GGUF, no documentada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MARITES-v1 | 14B (base) + adaptador LoRA | No disponible | Chat taglish con personalidad Gen Z filipina | Apache-2.0 | Hugging Face + Space |
| Qwen3-14B (base) | 14B | No disponible en esta ficha | Modelo generalista multilingue | Apache-2.0 | Hugging Face |
| Adaptadores conversacionales de nicho (genericos) | Variable | Variable | Personalidad o idioma especifico | Variable | Hugging Face |

La comparacion cuantitativa con alternativas no es posible: no hay benchmarks publicados para MARITES-v1 ni datos de rendimiento en la informacion proporcionada. Frente al Qwen3-14B original, MARITES-v1 sacrifica generalidad y precision potencial a cambio de un registro linguistico muy especifico.

## Limitaciones y advertencias

- Riesgo de alucinacion: la propia model card advierte de que el modelo puede ser inexacto o inventar datos; no debe usarse como fuente de verdad.
- Sesgos: el ajuste esta orientado a una persona concreta (Gen Z filipina, humor sarcastico), lo que puede producir respuestas inapropiadas en contextos formales o profesionales.
- Limitacion idiomatica: funciona bien en taglish e ingles; en otros idiomas puede degradarse o salir del personaje.
- No es un modelo independiente: requiere obligatoriamente el base `unsloth/Qwen3-14B-unsloth-bnb-4bit`; cargarlo de otra forma puede dar resultados incorrectos.
- Dependencia del prompt de sistema: la persona completa solo se reproduce con el `SYSTEM_PROMPT` del Space de demostracion; sin el, el comportamiento cambia.
- No apto para consejo medico, legal o financiero, segun la propia model card.
- Licencia Apache-2.0 permisiva para uso comercial, pero el autor no ofrece garantias ni soporte; el modelo tiene 90 descargas y 1 like, lo que indica una validacion comunitaria minima.
- La cuantizacion a 4 bits del base puede reducir la calidad respecto al Qwen3-14B en precision completa, especialmente en tareas de razonamiento y codigo.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/RJCed/MARITES-v1
- Demo Gradio: https://huggingface.co/spaces/RJCed/MARITES-v1-chat
- Modelo base: https://huggingface.co/unsloth/Qwen3-14B-unsloth-bnb-4bit
- Perfil del autor: https://huggingface.co/RJCed
