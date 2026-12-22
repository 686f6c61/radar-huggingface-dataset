# Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster

## Resumen

Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster es un fine-tune de la familia Gemma 4 (variante E4B) orientado a rol en vivo, escritura creativa y direccion de partidas de rol de mesa (TTRPG). Lo publica el usuario Provider bajo la constelacion "Epigon Delphinus", que agrupa varias variantes derivadas de distintos modelos base. El modelo parte de `llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic`, una version sin censura del Gemma 4 E4B instruct, y aplica dos pasadas de DPO normalizadas por longitud (`r=16, alpha=32`) para reducir "slop" (clichés, nombres repetidos, sermones) y refusals, sin tocar las torres de vision ni audio.

El objetivo practico es un modelo ligero capaz de mantener personaje en aventuras multi-turno largas, emitir llamadas a herramientas limpias (acciones de combate, tiradas de habilidad, generacion de imagenes) para Open Game Master y SillyTavern, y correr en portatiles con 6-8 GB de VRAM. La relevancia actual reside en que combina multimodalidad nativa (imagen y audio) con tool calling y una licencia Apache 2.0 permisiva, en un tamano de borde que permite inferencia local rapida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 E4B, con torres de vision y audio) |
| Parametros totales | no disponible (el autor no publica el recuento verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (repo principal), GGUF (repo hermano) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 4 E4B, un transformer multimodal con torres de vision y audio que el autor deja intactas durante el fine-tune (las excluye de la adaptacion LoRA). El entrenamiento consiste en dos pasadas de DPO normalizadas por longitud (`v1` y `v1.1`, con rango `r=16` y alpha `32`), intercaladas con anclas enmascaradas de la etiqueta `<|tool_response>` de Gemma 4, en lugar de un SFT pesado. El autor declara que este enfoque preserva el humor, el ritmo y el tool calling nativo del modelo base mientras reduce clichés, "weather/name slop" y priors obstinados (por ejemplo, el prior del numero "7" en prompts de numeros aleatorios).

Los datasets asociados a la constelacion son Epigon-Permissive-Superalignment-Dataset y Provider-Universe-Book-Dataset, ambos con licencia CC-BY-ND-4.0. El autor reporta metricas internas de evaluacion: 172,2 palabras por tarjeta de personaje de media (97,5% de la longitud base), reduccion de la tasa de slop de 3,33 a 2,33 impactos por pasada (-30%) y 0 impactos en 18 pasadas de tarjetas concretas y en 9 turnos multi-turno.

## Capacidades

- Generacion de texto conversacional y narrativo con voz de personaje sostenida en multi-turno.
- Roleplay y direccion de partidas (Game Master) para TTRPG y D&D.
- Escritura creativa y storywriting con reduccion de clichés y sermones.
- Tool calling y function calling nativos: llamadas JSON limpias (`pc_attack`, `request_roll`, `GenerateImage`) con `content_len=0`, sin prosa filtrada ni respuestas de herramienta alucinadas.
- Compatibilidad con Open Game Master y SillyTavern.
- Multimodalidad: entrada de imagen y audio (torres intactas, con `mmproj-BF16.gguf` en el repo GGUF).
- Modo de razonamiento controlable mediante la etiqueta think (desactivable con `--reasoning off` o `enable_thinking: false`).
- Restriccion natural a dialogo puro cuando no se requiere herramienta.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Direccion de partidas de rol de mesa (Game Master): el modelo emite llamadas estructuradas `pc_attack` y `request_roll` para resolver combate y tiradas de habilidad sin mezclar prosa con payloads de herramienta, adecuado para integrarse en Open Game Master.
- Roleplay multi-turno en SillyTavern: mantiene personaje a lo largo de aventuras largas con tarjetas de personaje diversas, con tool calling para `GenerateImage` cuando la escena lo requiere.
- Escritura creativa y storywriting: genera prosa con ritmo y humor preservados del base y sin clichés repetidos, util para borradores de ficcion y narrativa interactiva.
- Asistente narrativo multimodal: al conservar las torres de vision y audio, puede describir imagenes o transcribir audio dentro de una escena de rol, por ejemplo para interpretar mapas o notas de voz del jugador.
- Prototipado de agentes conversacionales en local: con 6-8 GB de VRAM cabe en portatiles y mini-PC, lo que permite probar pipelines de tool calling y agentes multi-paso sin infraestructura cloud.
- Generacion de dialogos para videojuegos y mods: produce respuestas de personaje con voz estable y sin refusals, util para NPCs en prototipos de RPG.
- Evaluacion de tecnicas de des-slop y DPO: el modelo y sus datasets asociados sirven como caso de estudio reproducible de DPO normalizado por longitud con anclas de herramienta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta metricas internas de evaluacion cualitativa:

| Metrica | Base | Delta |
|---|---|---|
| Palabras por tarjeta de personaje (media, 9 tarjetas) | no disponible | 172,2 (97,5% del base) |
| Tasa de slop (impactos por pasada, 9 tarjetas) | 3,33 | 2,33 (-30%) |
| Impactos de slop en 18 pasadas de tarjetas concretas | no disponible | 0 |
| Tool calling nativo | 5/5 | 5/5 |
| Throughput en Q8_0 (GPU workstation) | no disponible | ~160 tk/s |

## Requisitos de hardware

- VRAM estimada: el autor indica que el modelo esta disenado para portatiles y mini-PC con 6-8 GB de VRAM (en cuantizacion GGUF; el repo BF16 ocupa 15,9 GB).
- GPU recomendadas: no se especifican modelos concretos; el autor menciona estaciones de trabajo para el throughput de ~160 tk/s en Q8_0.
- Cabe en GPU de consumo: si, segun el autor, en el rango de 6-8 GB de VRAM con cuantizacion.
- Opciones de despliegue: transformers (repo principal), llama.cpp / llama-server (repo GGUF, con `mmproj-BF16.gguf` para multimodal), servidores compatibles con OpenAI (`endpoints_compatible` en los tags).
- Latencia y throughput: ~160 tk/s en Q8_0 en GPU de estacion de trabajo, segun el autor; no hay datos de latencia.
- Nota de uso: en llama.cpp se recomienda `--reasoning off` o `chat_template_kwargs: {"enable_thinking": false}` para evitar gastar tokens en la etiqueta think.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster | no disponible | no disponible | Apache 2.0 | HF (BF16, GGUF, LoRA) |
| Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster | no disponible | no disponible | no disponible | HF (BF16, GGUF, LoRA) |
| Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster | no disponible | no disponible | no disponible | HF (BF16, GGUF, LoRA) |
| llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic (base) | no disponible | no disponible | no disponible | HF |

La comparativa se limita a miembros de la misma constelacion y al modelo base, ya que no se han proporcionado datos de modelos externos comparables.

## Limitaciones y advertencias

- El recuento de parametros no esta verificado y el autor no infiere tamano de pesos ni VRAM a partir de el; las cifras de 6-8 GB son declaraciones del autor.
- El modelo es "uncensored" y esta afinado para reducir refusals: puede generar contenido sensible o inapropiado, por lo que requiere filtros y politicas de uso en produccion.
- Riesgo de alucinacion en tool calling: aunque el autor reporta 0 payloads de herramienta alucinados en sus pruebas, no hay garantia en dominios fuera de Open Game Master y SillyTavern.
- El modo de razonamiento (etiqueta think) debe desactivarse explicitamente en llama.cpp; de lo contrario consume tokens y puede interrumpir el flujo de rol.
- Idiomas soportados no disponibles: no se puede asumir calidad multilingue fuera del ingles.
- Longitud de contexto no disponible: no se puede planificar el uso en conversaciones muy largas sin verificar el limite real.
- Los datasets asociados tienen licencia CC-BY-ND-4.0 (sin obras derivadas), distinta de la Apache 2.0 de los pesos.
- El modelo tiene 4 descargas y 0 likes en el momento de la ficha: ecosistema de evaluacion muy limitado.
- La fecha de creacion indicada (2026-12-22) es posterior a la fecha actual, lo que sugiere metadatos no verificados.

## Enlaces

- Hugging Face: https://huggingface.co/Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster
- Modelo base: https://huggingface.co/llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic
- GGUF: https://huggingface.co/Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-GGUF
- LoRA: https://huggingface.co/Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-LoRA
- Open Game Master: https://opengamemaster.com
- Open Game Master (GitHub): https://github.com/Lebbitheplow/open-game-master
- SillyTavern: https://sillytavern.app
- SillyTavern (GitHub): https://github.com/SillyTavern/SillyTavern
- Dataset Permissive Superalignment: https://huggingface.co/datasets/Provider/Epigon-Permissive-Superalignment-Dataset
- Dataset Provider Universe Book: https://huggingface.co/datasets/Provider/Provider-Universe-Book-Dataset
