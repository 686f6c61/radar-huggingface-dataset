# Provider/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-LoRA

## Resumen

Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-LoRA es un adaptador LoRA de tipo PEFT publicado por el usuario Provider sobre el modelo base `llmfan46/gemma-4-E2B-it-ultra-uncensored-heretic`. Su proposito es especializar un modelo Gemma-4 de la variante E2B en rol (roleplay), escritura creativa y direccion de partidas de rol de mesa (TTRPG), con enfasis en la reduccion de rechazos y de "slop" (clichés y muletillas generadas por LLM), y en la emision limpia de llamadas a herramientas para Open Game Master y SillyTavern.

El adaptador forma parte de la serie "Epigon Delphinus Constellation", que cubre varios modelos base (NemoChonk-Nano 95B-A7B, Muse-Glimmer-1.5 30B, Gemma-4 12B, Gemma-4 E4B y Gemma-4 E2B). En esta variante Epsilon el adaptador se distribuye unicamente como LoRA, no como modelo fusionado BF16 ni como GGUF. El repositorio ocupa 0,1 GB y no registra descargas ni likes en el momento de la consulta.

Su relevancia es acotada: se trata de un ajuste fino experimental, de nicho y con muy poca traccion, orientado a jugadores y desarrolladores que integran motores de rol asistidos por LLM. No hay datos publicados de benchmarks generales ni de evaluacion estandarizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal Gemma-4 E2B |
| Parametros totales | No disponible (adaptador de 0,1 GB; el modelo base no se detalla) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el adaptador; el modelo base y la serie incluyen BF16 y GGUF |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA, `r=16`, `α=32`, 205 capas lineales del LM; vision, audio, embedding y projector sin tocar) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base Gemma-4 E2B multimodal (entrada de imagen y audio, segun los tags y la clase `AutoModelForImageTextToText`). El LoRA afecta exclusivamente a 205 capas lineales del modulo de lenguaje; los modulos de vision, audio, embeddings y projector permanecen congelados. El rango es `r=16` con `α=32`.

El entrenamiento combina DPO de "De-Slop" con normalizacion por longitud: 166 pares auditados contra fugas (leak-audited) multiplicados por 2 epocas, lo que da 83 pasos, con `beta=0.12`, `nll_w=0.20`, `lr=1.8e-5` y un margen de `+10.810`. Se intercalan anclas de alineacion y un mecanismo de parada enmascarada en `<|tool_response>`. El autor reporta una mejora en llamadas a herramientas de 3/5 en la linea base a 5/5 tras el ajuste. Los datos de entrenamiento provienen de datasets publicos de rol y tool calling (PIPPA, estilos Stheno/Kalo, trazas de SillyTavern y Open Game Master, estilo Toolmaxx) mas datasets privados de rol, narrativa y "permissive superalignment".

## Capacidades

- Generacion de texto orientada a rol, narrativa interactiva y escritura creativa.
- Reduccion de rechazos y de respuestas moralizantes ("uncensored", "deslopped").
- Reduccion de clichés y repeticiones caracteristicas de LLM ("De-Slop DPO").
- Tool calling y function calling nativos, con emision estructurada de acciones de combate, tiradas de habilidad y generacion de imagenes.
- Evita filtrar respuestas falsas de herramienta dentro de la prosa.
- Soporte de agentes y razonamiento multi-paso dentro de una partida o aventura.
- Mantenimiento de personaje a lo largo de conversaciones multi-turno largas.
- Capacidades multimodales heredadas del modelo base: vision y audio (modulos no ajustados por el LoRA).
- Etiquetas think del modelo base: el autor recomienda desactivarlas en inferencia (`enable_thinking=False` / `--reasoning off`).
- Integracion con SillyTavern y Open Game Master.

## Casos de uso

- Direccion de partidas de rol de mesa (TTRPG/D&D): el modelo actua como game master, describe escenas, resuelve tiradas y gestiona PNJ a lo largo de una sesion multi-turno, con menos rechazos y menos clichés narrativos.
- Integracion en SillyTavern: sirve como backend de rol conversacional con personajes persistentes, aprovechando la reduccion de "slop" y de respuestas moralizantes.
- Automatizacion de acciones de combate y tiradas: el tool calling nativo permite emitir llamadas estructuradas (ataque, dano, tirada de habilidad) que el motor de juego ejecuta sin parsear texto libre.
- Generacion de imagenes dentro de la partida: el modelo puede invocar una herramienta de generacion de imagenes para ilustrar escenas sin mezclar la respuesta falsa de la herramienta con la prosa.
- Escritura creativa y narrativa interactiva: generacion de ficcion por capitulos con continuidad de personaje y estilo, reduciendo frases hechas.
- Prototipado de agentes conversacionales de nicho: util como base para experimentar con DPO anti-slop y tool calling en un modelo pequeno y desplegable en local.
- Desarrollo y pruebas de pipelines de function calling: el adaptador mejora la tasa de llamadas correctas (5/5 frente a 3/5) y puede usarse como banco de pruebas para integraciones de herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato cuantitativo reportado por el autor es la tasa de tool calling: 5/5 tras el ajuste frente a 3/5 en la linea base, y el margen DPO de +10.810.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al ser un LoRA sobre Gemma-4 E2B, la huella depende del modelo base cargado en BF16 o cuantizado.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: plausible para un modelo E2B en cuantizacion, pero no confirmado en la ficha del autor.
- Opciones de despliegue: carga mediante PEFT y `transformers` (`AutoModelForImageTextToText` + `PeftModel`). El autor no documenta vLLM, llama.cpp, Ollama ni TGI para este adaptador; la serie dispone de GGUF en otras variantes, no en esta.
- Parametros de inferencia recomendados: `temp=0.7–0.75`, `top_p=0.9`, `min_p=0.05`, `repetition_penalty=1.0`, con thinking desactivado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Formato | Licencia |
|---|---|---|---|---|---|
| Epigon-Delphinus-Epsilon (este) | Gemma-4 E2B | No disponible | No disponible | LoRA (safetensors) | apache-2.0 |
| Epigon-Delphinus-Delta | Gemma-4 E4B | No disponible | No disponible | BF16, GGUF, LoRA | apache-2.0 |
| Epigon-Delphinus-Gamma | Gemma-4 12B | No disponible | No disponible | BF16, GGUF, LoRA | apache-2.0 |
| Epigon-Delphinus-Beta | Muse-Glimmer-1.5 30B | No disponible | No disponible | BF16, GGUF, LoRA | apache-2.0 |
| Epigon-Delphinus-Alpha | NemoChonk-Nano 95B-A7B | No disponible | No disponible | GGUF (MXFP4), LoRA | apache-2.0 |

Las variantes Delta, Gamma, Beta y Alpha de la misma serie son las alternativas directas, diferenciadas por modelo base y tamano. No se dispone de datos de rendimiento comparativo entre ellas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": puede generar contenido sensible, ofensivo o inapropiado; requiere moderacion y filtros en produccion.
- Es un adaptador LoRA, no un modelo autonomo: necesita cargarse sobre `llmfan46/gemma-4-E2B-it-ultra-uncensored-heretic`.
- Entrenado con DPO sobre un conjunto pequeno (166 pares): riesgo de sobreajuste al estilo y de degradar capacidades generales fuera del dominio de rol y tool calling.
- Riesgo de alucinacion en hechos, reglas de juego y respuestas de herramientas; el propio ajuste busca evitar fugas de respuestas falsas, pero no las elimina.
- Idiomas soportados no declarados; el entrenamiento se describe en ingles y no hay garantia multilingue.
- Longitud de contexto no especificada; el rendimiento en ventanas muy largas no esta verificado.
- Licencia apache-2.0 en el adaptador, pero el modelo base tiene su propia licencia que debe respetarse; los datasets de la serie son CC-BY-ND-4.0.
- Traccion minima (1 descarga, 0 likes): sin validacion comunitaria ni mantenimiento garantizado.
- El autor recomienda desactivar el modo thinking; su activacion puede degradar el formato de las llamadas a herramientas.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/Provider/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-LoRA
- Modelo base: https://huggingface.co/llmfan46/gemma-4-E2B-it-ultra-uncensored-heretic
- Variante BF16 de la serie (Epsilon): https://huggingface.co/Provider/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster
- Variante GGUF de la serie (Epsilon): https://huggingface.co/Provider/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-GGUF
- Dataset Permissive Superalignment: https://huggingface.co/datasets/Provider/Epigon-Permissive-Superalignment-Dataset
- Dataset Provider Universe Book: https://huggingface.co/datasets/Provider/Provider-Universe-Book-Dataset
- Open Game Master: https://opengamemaster.com
- Open Game Master (GitHub): https://github.com/Lebbitheplow/open-game-master
- SillyTavern: https://sillytavern.app
- SillyTavern (GitHub): https://github.com/SillyTavern/SillyTavern
