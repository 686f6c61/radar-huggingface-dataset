# Tamim-Iqbal-Fysal/qwen3.5-4b-banglish-to-bengali-lora

## Resumen

El modelo `Tamim-Iqbal-Fysal/qwen3.5-4b-banglish-to-bengali-lora` es un adaptador LoRA de tipo PEFT construido sobre el modelo base `unsloth/Qwen3.5-4B`. Lo desarrolla el usuario de Hugging Face Tamim-Iqbal-Fysal y su proposito es muy concreto: convertir texto en bengali romanizado coloquial (conocido como *Banglish*) a escritura bengali nativa, sin anadir comentarios ni explicaciones adicionales. Resuelve un problema practico de normalizacion linguistica en un contexto donde millones de hablantes escriben bengali con caracteres latinos en redes sociales, mensajeria y foros.

El adaptador es ligero (el repositorio ocupa aproximadamente 0,1 GB) y se distribuye bajo licencia Apache 2.0. No es un modelo de proposito general: es una especializacion de traduccion/transliteracion que hereda la arquitectura y el conocimiento linguistico del modelo base Qwen3.5 de 4.000 millones de parametros, pero solo modifica las proyecciones de atencion y MLP mediante LoRA con rango 16. El resultado es un sistema que responde de forma determinista y limpia, adecuado para integrarse en pipelines de preprocesamiento de texto.

La relevancia actual del adaptador reside en su enfoque de bajo coste computacional para una tarea de normalizacion que normalmente exigiria modelos mayores o reglas heuristicas fragiles. Con un conjunto de datos depurado de 130.824 pares unicos y una evaluacion held-out de 97,37% de similitud media de caracteres, ofrece un rendimiento medible y reproducible para un caso de uso acotado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3.5 |
| Parametros totales | No disponible (adaptador LoRA; modelo base de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (entrenamiento con `max_seq_length=384`) |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors; el modelo base admite cuantizacion (4-bit, 8-bit, GGUF) segun el ecosistema Unsloth, aunque no se detalla en la model card |
| Idiomas soportados | Bengali (bn) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `unsloth/Qwen3.5-4B`, un transformer decoder-only de la familia Qwen3.5 con 4.000 millones de parametros. La tecnica LoRA se aplica con rango `r=16`, `lora_alpha=16` y sobre las proyecciones de atencion y MLP. El entrenamiento se realiza en 16 bits mediante la libreria Unsloth combinada con el `SFTTrainer` de TRL, usando `train_on_responses_only` para calcular la perdida unicamente sobre las respuestas del asistente, lo que evita que el modelo aprenda a reproducir los prompts de sistema o de usuario.

El conjunto de datos de entrenamiento es un corpus depurado de pares romanizado-bengali con 130.824 pares unicos tras deduplicacion y filtrado de ruido, incluyendo normalizacion de puntos finales (`.` a `।`) y aumentacion multi-frase. El entrenamiento se desarrollo en tres rondas sobre 14.400 ejemplos diversos: una ronda piloto de 150 pasos con perdida de validacion de 0,1508, una segunda de 350 pasos con 0,0957 y una final de 400 pasos con 0,0849 (perdida de entrenamiento de 0,0671). La innovacion tecnica destacable no es arquitectonica sino de especializacion: el adaptador aprende a respetar decimales, elipsis, URLs, correos electronicos y fragmentos de codigo en linea, convirtiendo solo los puntos finales de frase al dari bengali.

## Capacidades

- Transliteracion de bengali romanizado (Banglish) a escritura bengali nativa.
- Generacion de texto limpio sin comentarios adicionales (configurado con `enable_thinking=False`).
- Normalizacion de puntuacion: conversion de puntos finales de frase (`.`) al dari bengali (`।`) preservando decimales como `250.50` y elipsis `...`.
- Preservacion de URLs, direcciones de correo electronico y fragmentos de codigo en linea sin modificacion.
- Manejo de frases multi-oracion y texto coloquial.
- Soporte de conversacion mediante plantilla de chat con rol de sistema, usuario y asistente.
- Capacidad multilingue limitada a bengali e ingles (heredada del modelo base, pero el adaptador solo esta afinado para la tarea de transliteracion).

## Casos de uso

- Normalizacion de contenido generado por usuarios: en plataformas de redes sociales o foros, el adaptador se puede aplicar como paso de preprocesamiento para convertir comentarios en Banglish a bengali nativo antes de indexarlos o moderarlos, gracias a su salida limpia y determinista.
- Traduccion asistida en mensajeria: integrar el adaptador en un bot de mensajeria para que los usuarios que escriben en caracteres latinos reciban la respuesta en escritura bengali correcta, sin necesidad de que el usuario cambie su forma de escribir.
- Preparacion de corpus para NLP en bengali: usar el adaptador para normalizar grandes volumenes de texto romanizado antes de entrenar modelos de analisis de sentimiento, clasificacion o traduccion automatica en bengali.
- Digitalizacion de contenido historico o informal: convertir transcripciones de audio, chats archivados o documentos escritos en Banglish a escritura bengali estandar para su conservacion y busqueda.
- Localizacion de interfaces y formularios: normalizar entradas de usuario en formularios web o aplicaciones moviles donde los hablantes escriben en romanizado, garantizando que los datos almacenados esten en escritura bengali consistente.
- Pipeline de traduccion multilingue: usar el adaptador como primer eslabon de una cadena que normaliza Banglish a bengali y luego alimenta un modelo de traduccion bengali-ingles, mejorando la calidad del resultado final.
- Generacion de subtitulos o transcripciones: convertir transcripciones automaticas en romanizado a bengali nativo para subtitulos de video, con preservacion de marcas de tiempo y URLs si se integra en un pipeline mayor.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Perdida de validacion (ronda final, 400 pasos) | 0,0849 |
| Perdida de entrenamiento (ronda final) | 0,0671 |
| Similitud media de caracteres en held-out (50 filas no vistas) | 97,37% |
| Coincidencia exacta de frase completa en held-out | 40,0% |
| Perdida de validacion (ronda piloto, 150 pasos) | 0,1508 |
| Perdida de validacion (ronda escalada v2, 350 pasos) | 0,0957 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el adaptador esta especializado en una unica tarea de transliteracion.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA anade una sobrecarga minima (0,1 GB en disco); el modelo base Qwen3.5-4B requiere aproximadamente 8 GB en FP16 y alrededor de 3-4 GB en cuantizacion 4-bit.
- GPU recomendadas: NVIDIA RTX 3090, RTX 4090, A100 o H100 para FP16; GPUs consumer con 6-8 GB de VRAM pueden ejecutar el modelo base cuantizado a 4-bit.
- Cabe en GPU consumer: si, en tarjetas con al menos 6-8 GB de VRAM usando cuantizacion del modelo base; el adaptador en si es muy ligero.
- Opciones de despliegue: Unsloth (recomendado por el autor), PEFT con Transformers, vLLM (cargando el adaptador sobre el modelo base), llama.cpp u Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el entrenamiento uso `max_seq_length=384` y generacion con `max_new_tokens=256` y decodificacion greedy (`do_sample=False`), lo que sugiere respuestas cortas y rapidas en GPUs modernas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-4b-banglish-to-bengali-lora (este) | Adaptador sobre 4B | No disponible (entrenado a 384) | Transliteracion Banglish a bengali | Apache 2.0 | Hugging Face |
| Modelo base unsloth/Qwen3.5-4B | 4B | No disponible | Generacion de texto general | Apache 2.0 | Hugging Face |
| Alternativas especializadas en transliteracion bengali | No disponible | No disponible | Transliteracion | Variable | No disponible |

No se dispone de informacion sobre modelos comparables especificos de transliteracion Banglish-bengali en la informacion proporcionada. La comparacion mas directa es con el modelo base sin adaptador, que no realiza la tarea de transliteracion de forma fiable ni con el formato de salida limpio que ofrece este LoRA.

## Limitaciones y advertencias

- Especializacion estrecha: el adaptador solo realiza transliteracion Banglish-bengali; no es adecuado para generacion de texto general, razonamiento, codigo o matematicas.
- Dependencia del modelo base: requiere cargar `unsloth/Qwen3.5-4B` ademas del adaptador, por lo que el coste real de inferencia es el del modelo de 4B.
- Cobertura linguistica limitada: solo bengali e ingles; no se ha evaluado su comportamiento en otros idiomas o variantes dialectales del bengali.
- Riesgo de alucinacion en entradas ambiguas: aunque la tarea es determinista, palabras romanizadas ambiguas pueden producir transliteraciones incorrectas; la coincidencia exacta de frase completa es solo del 40%, lo que indica que la mayoria de salidas difieren en algun caracter del texto de referencia.
- Limitacion de longitud: el entrenamiento se realizo con `max_seq_length=384`; entradas mas largas pueden degradar la calidad o truncarse.
- Sesgos: no se documentan evaluaciones de sesgo; el corpus de entrenamiento puede reflejar sesgos dialectales o de registro coloquial.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base Qwen3.5-4B por separado.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamim-Iqbal-Fysal/qwen3.5-4b-banglish-to-bengali-lora
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Libreria Unsloth: https://github.com/unslothai/unsloth
- Libreria PEFT: https://github.com/huggingface/peft
- TRL SFTTrainer: https://github.com/huggingface/trl
