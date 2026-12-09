# pankajpandey-dev/gemma-4-12b-hindi-instruct-checkpoints

## Resumen

Gemma 4 12B Hindi LoRA es un adaptador de bajo rango (LoRA) entrenado sobre el modelo base `unsloth/gemma-4-12b-it`, desarrollado por pankajpandey-dev como artefacto de investigación para evaluar la adaptación al hindi. El autor lo publica explícitamente como material de reproducción, no como modelo listo para producción: su propia evaluación indica que el modelo base con un system prompt corto en hindi supera al fine-tune en precisión y calidad de respuesta. La relevancia de esta ficha es, por tanto, doble: documenta un adaptador LoRA concreto y, sobre todo, sirve como caso de estudio sobre cuándo el ajuste fino supera o no a la ingeniería de prompts en idiomas de bajos recursos.

El adaptador se distribuye como pesos PEFT en safetensors sobre el modelo base Gemma 4 12B, con licencia Apache 2.0 y soporte declarado únicamente para hindi. No se dispone de especificaciones oficiales de arquitectura, contexto o cuantización del modelo base en la información proporcionada, por lo que esos datos se marcan como no disponibles. El repositorio ocupa 6,8 GB y acumula 43 descargas y 1 like en el momento de la consulta.

La conclusión práctica del autor es clara: para hindi, un system prompt bien diseñado sobre el modelo base rinde mejor que este LoRA. La ficha recoge esa conclusión, los fallos observados y las condiciones de reproducción para que otros equipos puedan verificar el resultado antes de invertir en un fine-tune similar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Gemma 4 12B; arquitectura interna del base no disponible |
| Parametros totales | 12B en el modelo base; parametros del adaptador no disponibles (LoRA r=16, alpha=16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | carga en 4 bits documentada (`load_in_4bit=True` con Unsloth); otras no disponibles |
| Idiomas soportados | hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT), librería `peft` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado sobre el modelo instruct `unsloth/gemma-4-12b-it`. El entrenamiento se realizó con Unsloth y TRL mediante SFT (supervised fine-tuning), con learning rate 0,0001, batch size 1 con acumulación de gradiente 8 y una sola época. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; esos datos no están disponibles.

El autor señala que los artefactos de traducción observados en las respuestas (conversión de dos puntos en el carácter «ः») probablemente provienen de datos de entrenamiento traducidos automáticamente, lo que apunta a un dataset de instrucciones en hindi generado por traducción y no nativo. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en hindi, con formato instruct.
- Razonamiento y matemáticas básicas, aunque con tendencia a respuestas largas y relleno de chatbot.
- Respuesta a instrucciones en hindi, incluyendo peticiones de formato y longitud.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al hindi según la model card; el comportamiento en otros idiomas no está evaluado.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Reproducción de experimentos de ajuste fino en hindi: cargar el adaptador con Unsloth en 4 bits y comparar contra el modelo base con el system prompt documentado, para validar la conclusión del autor en un entorno propio.
- Investigación sobre calidad de datos de traducción: analizar los artefactos «ः» como indicador de datasets traducidos y diseñar filtros de limpieza para futuros fine-tunes.
- Estudio de metodología LoRA: usar la configuración r=16, alpha=16, lr=1e-4 y 1 época como línea base reproducible en experimentos controlados con idiomas de bajos recursos.
- Evaluación comparativa de estrategias: medir prompt engineering frente a SFT en hindi con el conjunto de evaluación público de 25 prompts del autor.
- Docencia y formación: ejemplo práctico de por qué un fine-tune pequeño puede degradar el rendimiento respecto al modelo base y cómo detectarlo con una evaluación manual.
- Base para un fine-tune corregido: partir de este adaptador o de su configuración para entrenar con datos nativos en hindi y un dataset más limpio, midiendo la mejora frente a esta versión.

## Benchmarks y rendimiento

Evaluación manual del autor sobre 25 prompts en hindi:

| Metrica | Base + system prompt | Este LoRA |
|---|---|---|
| Correctas / parcialmente incorrectas / incorrectas | 24 / 1 / 0 | 20 / 3 / 2 |
| Artefactos de traducción «ः» | 2 | 45 |
| Longitud media de respuesta | 219 caracteres | 628 caracteres |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El modelo base tiene 12B parámetros; el adaptador LoRA añade una fracción mínima de pesos.
- Carga documentada en 4 bits con Unsloth, lo que reduce el requisito de VRAM hasta aproximadamente 7-9 GB para el modelo base cuantizado, aunque esta cifra es una estimación y no está confirmada en la información disponible.
- En FP16, el modelo base requeriría del orden de 24 GB de VRAM solo para pesos, más memoria para el contexto y el runtime; no confirmado.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, cabría esperar compatibilidad con A100, H100 y GPUs consumer de gama alta (RTX 4090, 3090), pero no está verificado.
- Opciones de despliegue: Unsloth (documentado); vLLM, llama.cpp, Ollama y TGI no están documentados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|
| Este LoRA (Gemma 4 12B Hindi) | 12B base + LoRA r=16 | no disponible | SFT LoRA en hindi | Apache 2.0 | Artefacto de investigación, no recomendado |
| Gemma 4 12B IT + system prompt en hindi | 12B | no disponible | Prompt engineering | Apache 2.0 (base) | Recomendado por el autor; 24/25 correctas |
| Otros fine-tunes hindi de la serie del autor | no disponible | no disponible | SFT / LoRA | no disponible | En la colección Hindi LLM Series |

No se dispone de datos de benchmarks estandarizados para comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- El propio autor desaconseja su uso: el modelo base con un system prompt corto en hindi obtuvo 24/25 respuestas correctas frente a 20/25 de este LoRA.
- Artefactos de traducción frecuentes: 45 apariciones del carácter «ः» en 25 respuestas, frente a 2 en el modelo base, probablemente por datos de entrenamiento traducidos.
- Respuestas excesivamente largas (628 caracteres de media frente a 219 del base) con relleno de chatbot.
- Dos errores factuales detectados en la evaluación de 25 prompts.
- Riesgo de alucinación no cuantificado más allá de esos dos errores; sin evaluación a mayor escala.
- Soporte limitado al hindi; comportamiento en otros idiomas no evaluado.
- Licencia Apache 2.0 permite uso comercial, pero la calidad observada desaconseja producción.
- La evaluación se basa en 25 prompts revisados manualmente, muestra pequeña y sin protocolo estadístico.
- No se documentan sesgos específicos; aplican los del modelo base Gemma 4 12B, no detallados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pankajpandey-dev/gemma-4-12b-hindi-instruct-checkpoints
- Modelo base: https://huggingface.co/unsloth/gemma-4-12b-it
- Demo comparativa (Space): https://huggingface.co/spaces/pankajpandey-dev/gemma-4-12b-hindi-chat
- Dataset de evaluación: https://huggingface.co/datasets/pankajpandey-dev/gemma-4-12b-hindi-eval25
- Colección Hindi LLM Series: https://huggingface.co/collections/pankajpandey-dev/hindi-llm-series-6a11d55437f564db4d387f89
