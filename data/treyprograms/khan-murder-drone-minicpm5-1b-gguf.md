# TreyPrograms/Khan-Murder-Drone-MiniCPM5-1B-GGUF

## Resumen

Khan-Murder-Drone-MiniCPM5-1B-GGUF es un ajuste fino de tipo LoRA sobre el modelo base openbmb/MiniCPM5-1B, publicado por el usuario TreyPrograms en formato GGUF. Se trata de un "fan model" no oficial que imita la personalidad de Khan Doorman, personaje de la serie animada *Murder Drones* de Glitch Productions: un worker drone obsesionado con las puertas, torpe y con carga emocional respecto a su hija Uzi y a Nori. El objetivo no es resolver tareas generales de IA, sino ofrecer un modelo conversacional de rol (roleplay) con una voz de personaje muy concreta.

El modelo se entrenó con LoRA de rango 16 sobre 193 filas de datos (115 pares escritos a mano en personaje más ejemplos generados de matemáticas y capitales), durante 8 épocas, con un entrenador propio en PyTorch puro sobre una A100 de Colab. El formato de chat es ChatML con bloque think vacío prefijado, de modo que Khan responde directamente sin deliberación. El repositorio incluye un abanico amplio de cuantizaciones GGUF, desde F32 hasta Q1_0, y ocupa 16,0 GB en total.

Su relevancia es acotada: es un ejemplo de fine-tuning ligero y de bajo coste para roleplay, útil para quien quiera estudiar cómo un LoRA pequeño sobre un modelo de 1B altera el estilo de respuesta, o para fans que quieran ejecutar un personaje concreto en local con llama.cpp. No está pensado para uso comercial ni para tareas de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de openbmb/MiniCPM5-1B; detalles de la arquitectura base no disponibles en la informacion proporcionada) |
| Parametros totales | No disponible (el identificador sugiere 1B, pero el recuento de parametros no esta verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de ejecucion usa `-c 2048` |
| Tipos de cuantizacion | F32, F16, BF16, Q8_0, Q6_K, Q5_0, Q4_K_M, Q4_K_S, Q4_0, Q3_K_L, Q3_K_M, Q3_K_S, Q2_0, Q1_0 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (modelo base); el personaje pertenece a Glitch Productions y el autor declara uso no comercial |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de openbmb/MiniCPM5-1B y se ajusta mediante LoRA de rango 16. El entrenamiento se realizó sobre 193 filas: 115 pares escritos a mano en el personaje de Khan Doorman, más ejemplos generados de matemáticas y capitales. Se ejecutaron 8 épocas con un entrenador implementado a mano en PyTorch puro, sin usar las librerías `transformers` ni `peft`, sobre una GPU A100 en Colab. No se documenta el número de tokens de entrenamiento ni la composición detallada del dataset más allá de esa descripción.

La innovación técnica es mínima y deliberada: un LoRA pequeño sobre un modelo de 1B para inducir un estilo de personaje. El formato de chat es ChatML con el bloque think prefijado como vacío, de forma que el modelo responde de manera directa sin fase de razonamiento. El autor recomienda Q4_K_M para móviles y Q8_0 si hay espacio. No se mencionan técnicas como decodificación especulativa, atención lineal ni RLHF/DPO.

## Capacidades

- Generación de texto conversacional en el personaje de Khan Doorman (roleplay).
- Respuestas directas sin deliberación, gracias al bloque think vacío prefijado.
- Conversación multi-turno en formato ChatML.
- Capacidad residual de matemáticas y capitales, procedente de los ejemplos generados incluidos en el entrenamiento.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio, modo thinking activo): no disponibles.

## Casos de uso

- Roleplay de personaje en local: ejecutar el modelo con llama.cpp para conversar con Khan Doorman como personaje, usando el formato ChatML y el bloque think vacío para obtener respuestas directas en personaje.
- Demostración educativa de fine-tuning con LoRA: sirve como caso de estudio de cómo un LoRA de rango 16 sobre 193 filas modifica el estilo de un modelo de 1B, útil para quien quiera replicar el flujo con su propio entrenador en PyTorch.
- Chatbots temáticos para comunidades de fans: desplegar el modelo en un bot de Discord o similar para conversaciones de rol con seguidores de *Murder Drones*, aprovechando las cuantizaciones Q4_K_M o Q8_0.
- Pruebas de cuantización en llama.cpp: el repositorio incluye desde F32 hasta Q1_0, lo que permite comparar calidad y tamaño entre cuantizaciones sobre un mismo modelo ajustado.
- Ejecución en dispositivos con recursos limitados: la recomendación Q4_K_M para móviles permite probar el modelo en hardware modesto con llama-cli y `-c 2048`.
- Evaluación de riesgos de personajes con copyright: útil para estudiar las implicaciones legales y éticas de publicar fan models de personajes protegidos, dado el aviso explícito del autor sobre Glitch Productions.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el autor no publica cifras y el recuento de parámetros no está confirmado. Como referencia orientativa del formato, el repositorio completo ocupa 16,0 GB repartido entre todas las cuantizaciones.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una A100 de Colab, pero no se documentan requisitos de inferencia.
- Cabe en GPU de consumo: no confirmado; el autor sugiere Q4_K_M para móviles y Q8_0 si hay espacio, lo que indica que las cuantizaciones bajas están pensadas para hardware modesto.
- Opciones de despliegue: llama.cpp (ejemplo del autor: `llama-cli -m khan-Q4_K_M.gguf -c 2048 -t 4 --jinja`). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Khan-Murder-Drone-MiniCPM5-1B-GGUF | No disponible (base 1B) | No disponible | Sin benchmarks publicados | Apache 2.0 (base); personaje de Glitch Productions, uso no comercial | GGUF en Hugging Face |
| openbmb/MiniCPM5-1B | No disponible en la informacion proporcionada | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Otros fan models de roleplay en GGUF | No disponible | No disponible | No disponible | Variable | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas; la única referencia clara es el modelo base openbmb/MiniCPM5-1B, del que este ajuste hereda arquitectura y licencia.

## Limitaciones y advertencias

- Es un fan model no oficial: no está hecho, respaldado ni afiliado a Glitch Productions; *Murder Drones* y sus personajes pertenecen a Glitch Productions.
- Restricción de uso comercial: el autor declara que es trabajo de fan gratuito y no comercial, aunque la licencia del modelo base sea Apache 2.0. Si Glitch Productions solicita su retirada, el autor indica que se eliminará.
- Riesgo de alucinación: no se documenta evaluación; al tratarse de un ajuste de roleplay sobre un modelo de 1B con datos limitados (193 filas), la fiabilidad factual fuera del personaje es incierta.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: no se especifican idiomas soportados ni longitud de contexto; el ejemplo de ejecución usa 2048 tokens.
- Calidad en cuantizaciones bajas: el propio autor advierte que Q2_0 y Q1_0 son "diminutas, la calidad sufre, para ciencia".
- Caveat de producción: no está pensado para uso en producción; su finalidad es el roleplay y la experimentación.
- El recuento de parámetros no está verificado y no debe inferirse tamaño de pesos ni VRAM a partir del identificador.

## Enlaces

- Hugging Face: https://huggingface.co/TreyPrograms/Khan-Murder-Drone-MiniCPM5-1B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
