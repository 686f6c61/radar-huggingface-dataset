# Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-LoRA

## Resumen

Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-LoRA es un adaptador PEFT LoRA publicado por el usuario Provider (parte de la serie "Epigon Delphinus Constellation") que se aplica sobre el modelo base `llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic`. Su objetivo es especializar un modelo multimodal Gemma-4 E4B en rol en vivo, escritura creativa y funciones de "Game Master" para partidas de rol de mesa (TTRPG/D&D), reduciendo rechazos y "slop" (clichés repetitivos y prosa predicadora) y preservando el tool calling estructurado para entornos como Open Game Master y SillyTavern.

El adaptador se distribuye como LoRA independiente (`r=16`, `α=32`, 258 capas lineales del LM; visión, audio, embeddings y proyector sin tocar) y su repo ocupa 0,1 GB. Incluye dos rondas de DPO ("De-Slop") intercaladas con anclas de alineamiento y enmascarado del token de parada `<|tool_response>` (en la model card aparece como token de respuesta de herramienta), manteniendo intacto el tool calling del modelo base.

Su relevancia radica en que ofrece una vía ligera (0,1 GB de adaptador) para convertir un modelo multimodal Gemma-4 E4B en un motor de narrativa interactiva con tool calling, sin necesidad de reentrenar ni redistribuir los pesos completos. La licencia es Apache-2.0, lo que facilita su integración en proyectos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Gemma-4 E4B (texto + visión + audio) |
| Parametros totales | No disponible (adaptador LoRA; r=16, α=32, 258 capas lineales; repo 0,1 GB). El modelo base no detalla su conteo |
| Parametros activos | No disponible (no se indica que el base sea MoE; el nombre "E4B" no detalla desglose) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el LoRA (la serie ofrece variantes GGUF y BF16 en el modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre `llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic`, un Gemma-4 E4B multimodal (texto, visión y audio) según la model card. El LoRA se aplica únicamente a las 258 capas lineales del LM; los módulos de visión, audio, embedding y proyector permanecen congelados. La configuración de LoRA es `r=16`, `α=32`.

El entrenamiento combina dos rondas de DPO suaves ("De-Slop") intercaladas con anclas de alineamiento y enmascarado del token de parada `<|tool_response>`: la ronda v1 usó 146 pares × 2 épocas, `beta=0.12`, `lr=1.5e-5`, margen +7.383; la v1.1 usó 166 pares × 1 época, `beta=0.14`, `lr=1.6e-5`, margen +7.377. El autor declara que se preserva el tool calling `5/5`. Los datasets empleados incluyen conjuntos públicos de rol y tool calling (PIPPA, Stheno/Kalo-style rich RP, trazas de SillyTavern y Open Game Master, Toolmaxx-style function calling) más datasets privados de rol, historia y "ethics & permissive superalignment". No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto y escritura creativa/narrativa orientada a rol y storywriting.
- Roleplay multi-turno mantenido en personaje en aventuras largas.
- Tool calling / function calling estructurado (acciones de combate, tiradas de habilidad, generación de imágenes) con control de fugas de respuestas de herramienta en la prosa.
- Integración nativa con Open Game Master y SillyTavern.
- Capacidades multimodales heredadas del base: visión y audio.
- Reducción de rechazos y de "LLM slop" (clichés y prosa predicadora) mediante DPO.
- Modo "sin pensar" recomendado: el autor indica desactivar el modo de razonamiento (`enable_thinking=False` / `--reasoning off`).

## Casos de uso

- Game Master automatizado en TTRPG/D&D: el adaptador está entrenado para emitir tool calls estructurados de acciones de combate y tiradas de habilidad mientras mantiene la narración coherente, integrándose directamente con Open Game Master.
- Roleplay multi-turno en SillyTavern: diseñado para sostener el personaje y el hilo narrativo a lo largo de aventuras largas, con menor tendencia a salir del papel o repetir clichés.
- Aplicación de chat con escritura creativa: generación de ficción y textos narrativos con estilo menos "slop" y sin moralizaciones, útil en plataformas de contenido creativo.
- Motor de narración de partidas con generación de imágenes intercalada: gracias al tool calling de generación de imagen y a las capacidades de visión del base, puede invocar ilustraciones de escena dentro del flujo de juego.
- Integración en hubs de modelos como provider sobre el base Gemma-4 E4B: el LoRA se aplica sobre el base sin redistribuir pesos completos, ideal para despliegues que ya sirven el base en producción.
- Experimentación de investigación en alineamiento permisivo: los datasets y las rondas DPO "De-Slop" sirven como caso de estudio de reducción de rechazos manteniendo tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo declarado es la preservación del tool calling `5/5` y los márgenes DPO (+7.383 y +7.377).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente. Depende del modelo base Gemma-4 E4B (adaptador LoRA de 0,1 GB adicional a los pesos del base).
- GPU recomendadas: no disponibles; el modelo base es E4B (tamaño tipo ~4B efectivo), por lo que cabría en GPUs de consumo, pero el autor no publica requisitos. Verificar en la model card del base.
- Cabe en consumer GPU: no disponible con datos confirmados; el tamaño del base sugiere que sí, pero no se detalla.
- Opciones de despliegue: carga mediante PEFT (`PeftModel.from_pretrained`) y Transformers (`AutoModelForImageTextToText`, `dtype=torch.bfloat16`, `device_map="auto"`). La serie ofrece variantes GGUF y BF16 del base para otros runners (llama.cpp/Ollama), pero no se confirma su uso con este LoRA.
- Parámetros de inferencia recomendados por el autor: `temp=0.7–0.75`, `top_p=0.9`, `min_p=0.05`, `repetition_penalty=1.0`, con `enable_thinking=False`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base / tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta (LoRA, este) | Gemma-4 E4B (lora, r=16) | No disponible | Tool calling preservado 5/5; sin benchmarks públicos | Apache-2.0 | HF (LoRA) |
| Gemma-4-E4B-Uncensored-Epigon-Delphinus-Epsilon (LoRA) | Gemma-4 E2B | No disponible | No disponible | No disponible en la info | HF |
| Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma (LoRA) | Gemma-4 12B | No disponible | No disponible | No disponible en la info | HF |
| Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta (con GGUF/Basalt) | Muse-Glimmer-1.5 30B | No disponible | No disponible | No disponible en la info | HF |

Nota: no hay datos de benchmarks públicos para comparar el rendimiento real frente a otros adaptadores o bases; la comparativa se limita a la disponibilidad y el tamaño de la familia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el ajuste "uncensored" y "permissive superalignment" implica menor filtrado de contenido sensible, lo que puede producir salidas no aptas para audiencias amplias.
- Riesgo de alucinación: no evaluado; los ajustes agresivos contra rechazos pueden aumentar la generación de afirmaciones no verificadas, especialmente en contextos narrativos.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados en la ficha.
- Restricciones de licencia: Apache-2.0 para el adaptador; sin embargo, los datasets citados tienen licencia `CC-BY-ND-4.0` y el modelo base tiene sus propias condiciones, que deben revisarse antes de uso comercial.
- Caveat de producción: el autor recomienda desactivar el modo "thinking" y usar parámetros específicos de muestreo; la integración con tool calling puede requerir enmascarar el token `<|tool_response>` (token de respuesta de herramienta) en el stack de inferencia.
- El adaptador solo modifica las capas lineales del LM; las capacidades de visión y audio provienen intactas del modelo base y no han sido reentrenadas.

## Enlaces

- Hugging Face: https://huggingface.co/Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-LoRA
- Modelo base: https://huggingface.co/llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic
- Variante BF16: https://huggingface.co/Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster
- Variante GGUF: https://huggingface.co/Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-GGUF
- Variante Epsilon (E2B) LoRA: https://huggingface.co/Provider/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-LoRA
- Variante Gamma (12B) LoRA: https://huggingface.co/Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-LoRA
- Open Game Master: https://opengamemaster.com
- Open Game Master GitHub: https://github.com/Lebbitheplow/open-game-master
- SillyTavern: https://sillytavern.app
- SillyTavern GitHub: https://github.com/SillyTavern/SillyTavern
- Dataset Permissive Superalignment: https://huggingface.co/datasets/Provider/Epigon-Permissive-Superalignment-Dataset
- Dataset Provider Universe Book: https://huggingface.co/datasets/Provider/Provider-Universe-Book-Dataset
