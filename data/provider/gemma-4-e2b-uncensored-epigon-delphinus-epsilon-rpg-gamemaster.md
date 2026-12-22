# Provider/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster

## Resumen

Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster es un fine-tune de la familia Gemma-4 (variante E2B, 2B parametros) publicado por el usuario Provider bajo licencia Apache 2.0. Parte del modelo base `llmfan46/gemma-4-E2B-it-ultra-uncensored-heretic` y se orienta a rol en vivo (roleplay), escritura creativa y direccion de partidas de rol de mesa (TTRPG), con soporte nativo de tool calling para Open Game Master y SillyTavern.

El ajuste consiste en una pasada unica de DPO "De-Slop" con normalizacion por longitud (r=16, alpha=32, 166 pares auditados contra fugas, 2 epocas, 83 pasos), intercalada con anclas enmascaradas de etiquetas tool_response de Gemma-4. Segun la model card, esto eleva el tool calling nativo de 3/5 a 5/5, reduce un 39 % los cliches tipicos de LLM y conserva el 97,6 % de la longitud expresiva del modelo base.

Es relevante porque demuestra que un modelo de 2B parametros puede ejecutar tool calling estructurado limpio y mantener coherencia de personaje en conversaciones multi-turno, con requisitos de hardware muy bajos (3,18 GiB en Q4_K_M), lo que lo hace apto para portatiles, mini-PC y GPUs de 4-6 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Gemma-4 (torres de vision y audio intactas) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no se debe inferir del tamano de pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32768 tokens (valor de ejemplo en el comando `llama-server -c 32768` de la model card) |
| Tipos de cuantizacion | BF16 (repo principal), GGUF (Q4_K_M citado como 3,18 GiB; otras cuantizaciones en el repo GGUF) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers), GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma-4 en su variante E2B, con torres de vision y audio que no se modificaron durante el ajuste (excluidas de la adaptacion LoRA) y que permanecen intactas. El pipeline declarado es `image-text-to-text`, y la model card incluye un `mmproj-BF16.gguf` complementario en el repositorio GGUF para el soporte multimodal en llama.cpp.

El entrenamiento es un fine-tune DPO de una sola pasada con normalizacion por longitud, configurado con rango 16 y alpha 32, sobre 166 pares auditados contra fugas de datos, con 2 epocas (83 pasos). Durante el proceso se intercalaron anclas enmascaradas de etiquetas tool_response de Gemma-4 para reforzar la emision de llamadas a herramientas sin contaminar la prosa. La model card reporta que el baseline fallaba en `request_roll` de Open Game Master y en `GenerateImage` de SillyTavern escribiendo prosa en lugar de invocar la herramienta, y que el modelo ajustado emite JSON limpio con `content_len=0`, sin prosa filtrada ni payloads tool_response alucinados. Tambien menciona que el modelo base proviene de una linea "uncensored/heretic" con reduccion de rechazos.

## Capacidades

- Generacion de texto conversacional multi-turno con coherencia de personaje en aventuras largas.
- Roleplay y escritura creativa con estilo narrativo, humor y voz de personaje preservados.
- Direccion de partidas de rol de mesa (TTRPG, D&D): acciones de combate, tiradas de habilidad y gestion de escena.
- Tool calling y function calling nativos con JSON limpio, compatible con Open Game Master y SillyTavern.
- Generacion de imagenes mediante llamada a herramienta (`GenerateImage` en SillyTavern).
- Capacidades multimodales: vision (image-text-to-text) y audio, con torres preservadas del modelo base.
- Reduccion de rechazos y de cliches ("deslopped"), con menor tendencia a sermonear.
- Modo de razonamiento configurable: la model card recomienda desactivar el thinking (`--reasoning off` o `enable_thinking: false`) para respuestas directas; las etiquetas think existen pero no se recomienda su uso en rol.
- Restriccion en dialogo puro: no filtra llamadas a herramientas cuando no se requieren.

## Casos de uso

- Direccion de partidas de rol asistida por IA: el modelo actua como Game Master de D&D u otros TTRPG gestionando tiradas de habilidad y acciones de combate mediante tool calling JSON limpio, integrado con Open Game Master.
- Roleplay multi-turno en SillyTavern: mantiene personajes coherentes en conversaciones largas con tarjetas de personaje en el rol de sistema, con sampling recomendado (temperature 0,7-0,75, top_p 0,9, min_p 0,05).
- Escritura creativa y narrativa interactiva: genera prosa con humor y voz de personaje, con un 39 % menos de cliches y sin sermonear, adecuado para ficcion interactiva.
- Generacion de imagenes en partidas: invoca la herramienta `GenerateImage` de SillyTavern para ilustrar escenas sin escribir prosa intermedia.
- Despliegue local en portatiles y mini-PC: con 3,18 GiB en Q4_K_M cabe en GPUs de 4-6 GB de VRAM, permitiendo sesiones de rol offline sin GPU dedicada de gama alta.
- Agentes conversacionales con vision: al conservar la torre de vision, puede describir imagenes dentro de una escena de juego o interpretar mapas y fichas escaneadas.
- Evaluacion de tecnicas DPO anti-cliche: util como referencia para investigadores que estudian reduccion de "LLM slop" con normalizacion por longitud en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card reporta metricas internas de evaluacion del ajuste:

| Metrica | Modelo base | Epsilon |
|---|---|---|
| Tool calling nativo (pruebas OGM/SillyTavern) | 3/5 | 5/5 |
| Tasa de cliches LLM (9 tarjetas, 3 pasadas) | 6,00 hits/pasada (6, 3, 9) | 3,67 hits/pasada (4, 6, 1) |
| Longitud media por tarjeta de personaje | 183,1 palabras | 178,8 palabras (97,6 %) |
| Cliches en tarjetas JP/Asmongold/Harriet/Butler/Dan-01 | 3/3 en JP ("eyes narrowing") | 0 hits en 15 pasadas |
| Cliches en 9 turnos multi-turno de rol | no disponible | 0 hits |
| Cliches en 10 turnos de fantasia oscura | no disponible | 0 hits |

## Requisitos de hardware

- VRAM estimada: 3,18 GiB en cuantizacion Q4_K_M (dato de la model card); el repo principal en BF16 ocupa 10,2 GB.
- GPUs recomendadas: no se especifican modelos concretos; la model card apunta a GPUs de 4-6 GB de VRAM, portatiles y mini-PC.
- Cabe en GPU de consumo: si, en tarjetas con 4-6 GB de VRAM o mas en cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp / llama-server (con `--mmproj` para multimodal, `-ngl 99`, `--flash-attn`), servidores compatibles con OpenAI, transformers. La model card no menciona vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible; la model card solo indica que esta pensado para agentes locales "ultra-rapidos".
- Nota de despliegue: pasar `--reasoning off` en llama-server o `chat_template_kwargs: {"enable_thinking": false}` por peticion para evitar gastar tokens en el canal de pensamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster | no disponible (variante E2B, 2B nominal) | 32768 (ejemplo de la model card) | Roleplay, TTRPG, tool calling | apache-2.0 | HF: BF16, GGUF, LoRA |
| llmfan46/gemma-4-E2B-it-ultra-uncensored-heretic (modelo base) | no disponible | no disponible | Base uncensored | no disponible | HF |
| Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster | no disponible (variante E4B) | no disponible | Misma familia, mayor tamano | apache-2.0 | HF: BF16, GGUF, LoRA |
| Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster | no disponible (12B) | no disponible | Misma familia, 12B | apache-2.0 | HF: BF16, GGUF, LoRA |

La familia Epigon Delphinus incluye tambien Alpha (base NemoChonk-Nano 95B-A7B, solo GGUF MXFP4 y LoRA) y Beta (base Muse-Glimmer-1.5 30B). No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": reduce rechazos de forma deliberada, lo que aumenta el riesgo de generar contenido inapropiado o no seguro en produccion sin filtros adicionales.
- Riesgo de alucinacion: la model card reporta que el baseline alucinaba payloads tool_response; el ajuste lo corrige en las pruebas internas, pero no hay evaluacion independiente.
- Contexto: el valor de 32768 tokens proviene de un ejemplo de comando, no de una especificacion oficial del modelo; el contexto real no esta confirmado.
- Idiomas: no se declara lista de idiomas soportados; el ajuste se valida en pruebas en ingles (tarjetas de personaje y prompts citados en ingles).
- Licencia Apache 2.0: permite uso comercial, pero el modelo base es un fine-tune "uncensored/heretic" de Gemma-4 y conviene verificar las condiciones de la licencia original de Gemma antes de distribuirlo.
- Modo de razonamiento activado por defecto en algunos servidores: si no se desactiva, las respuestas pueden gastar tokens en el canal de pensamiento e interrumpir el flujo de rol.
- Repositorio con muy poca traccion (7 descargas, 0 likes en el momento de la consulta): no hay validacion de la comunidad ni soporte garantizado.
- El recuento de parametros del repo no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.
- Los datasets asociados se publican bajo CC-BY-ND-4.0, con restriccion de obras derivadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Provider/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster
- Modelo base: https://huggingface.co/llmfan46/gemma-4-E2B-it-ultra-uncensored-heretic
- GGUF de Epsilon: https://huggingface.co/Provider/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-GGUF
- LoRA de Epsilon: https://huggingface.co/Provider/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-LoRA
- Alpha (GGUF): https://huggingface.co/Provider/NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-GGUF
- Alpha (LoRA): https://huggingface.co/Provider/NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-LoRA
- Beta (BF16): https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster
- Beta (GGUF): https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-GGUF
- Beta (LoRA): https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-LoRA
- Gamma (BF16): https://huggingface.co/Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster
- Gamma (GGUF): https://huggingface.co/Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-GGUF
- Gamma (LoRA): https://huggingface.co/Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-LoRA
- Delta (BF16): https://huggingface.co/Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster
- Delta (GGUF): https://huggingface.co/Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-GGUF
- Delta (LoRA): https://huggingface.co/Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-LoRA
- Dataset Permissive Superalignment: https://huggingface.co/datasets/Provider/Epigon-Permissive-Superalignment-Dataset
- Dataset Provider Universe Book: https://huggingface.co/datasets/Provider/Provider-Universe-Book-Dataset
- Open Game Master: https://opengamemaster.com
- Open Game Master (GitHub): https://github.com/Lebbitheplow/open-game-master
- SillyTavern: https://sillytavern.app
- SillyTavern (GitHub): https://github.com/SillyTavern/SillyTavern
