# Provider/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster

## Resumen

Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster es un ajuste fino (fine-tune) del modelo llmfan46/gemma-4-E2B-it-ultra-uncensored-heretic, publicado por el usuario Provider el 22 de diciembre de 2026. Forma parte de la constelación "Epigon Delphinus", una serie de modelos derivados de distintas bases (NemoChonk-Nano 95B-A7B, Muse-Glimmer-1.5 30B, Gemma-4 12B, Gemma-4 E4B y Gemma-4 E2B), y corresponde a la estrella Epsilon del conjunto.

El modelo está orientado a rol (roleplay), escritura creativa y dirección de partidas de rol de mesa (TTRPG), con soporte nativo de tool calling para Open Game Master y SillyTavern. Su propuesta diferencial es reducir la "slop" (clichés y muletillas típicas de LLM) y las negativas, manteniendo el tono y la voz del modelo base, además de habilitar llamadas estructuradas a herramientas para acciones de combate, comprobaciones de habilidad y generación de imágenes.

Con etiquetas de multimodalidad (visión y audio), pipeline image-text-to-text, licencia apache-2.0 y un tamaño de repositorio de 10,2 GB, se posiciona como un modelo apto para GPUs de consumo con 4–6 GB de VRAM (3,18 GiB en Q4_K_M), pensado para portátiles, mini-PCs y despliegues locales ultrarrápidos de agentes de rol.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), con torres de visión y audio; detalles internos no disponibles |
| Parametros totales | no disponible (recuento sin verificar en Hugging Face; no se debe inferir del tamaño del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (referencia a Q4_K_M de 3,18 GiB), BF16; cuantizaciones adicionales en el repo GGUF no especificadas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo principal BF16) y GGUF (repo companion) |

## Arquitectura y entrenamiento

El modelo es un fine-tune directo del modelo llmfan46/gemma-4-E2B-it-ultra-uncensored-heretic mediante DPO, con normalización por longitud ("De-Slop DPO"). El entrenamiento se realizó con LoRA (r=16, α=32) sobre 166 pares auditados contra fugas, multiplicados por 2 épocas, lo que da 83 pasos. Durante el ajuste se intercalaron anclas enmascaradas de etiquetas tool_response de Gemma-4 para reforzar el comportamiento de tool calling. Las torres de visión y audio no se adaptaron y permanecen intactas respecto al modelo base.

La model card indica que el DPO logra reducir los clichés de LLM en un 39 % (pasando de 6,00 impactos por pase en línea base a 3,67, con 0 impactos en varios conjuntos de tarjetas de personaje y turnos multirrespueta), mientras preserva el 97,6 % de la longitud expresiva del base (178,8 palabras por tarjeta frente a 183,1). La mejora del tool calling nativo se reporta de 3/5 a 5/5, con emisión de JSON limpio sin prosa filtrada ni respuestas de herramienta fabricadas.

No se describe en la información disponible la arquitectura interna concreta (tipo de atención, número de capas, mecanismos de decodificación especulativa). Hay referencias a un modo de razonamiento que puede desactivarse mediante la opción --reasoning off en llama-server o chat_template_kwargs con enable_thinking false, lo que implica un modo de pensamiento integrado en la plantilla de chat.

## Capacidades

- Generación de texto para rol, narrativa y escritura creativa, con foco en mantener el personaje a lo largo de aventuras multirrespuesta.
- Soporte multimodal: entrada image-text-to-text con torres de visión y audio intactas respecto al base.
- Llamadas a herramientas nativas (tool calling y function calling) para acciones de combate, tiradas de habilidad y generación de imágenes (Open Game Master y SillyTavern).
- Cumplimiento de restricciones de diálogo puro ("pure-dialogue restraint") sin emitir llamadas a herramientas por error.
- Dirección de partidas de rol de mesa: Open Game Master y D&D/TTRPG.
- Modo de razonamiento configurable (puede desactivarse para respuestas directas de rol).
- Reducción de clichés y lecturas moralizantes; competencia notificada en 0 impactos de slop en 15 pases de tarjetas y en turnos de RP de fantasía oscura.
- Integración confirmada con SillyTavern y Open Game Master.
- Capacidades de vision y audio heredadas del modelo base (sin adaptar en este fine-tune).

## Casos de uso

- Redacción de partidas de rol de mesa: el modelo actúa como Game Master en Open Game Master, emitiendo llamadas a herramientas JSON limpias para tiradas de ataque, daño y comprobaciones de habilidad, y manteniendo el tono narrativo sin mezclar prosa con respuestas de herramienta falsas.
- Personajes en SillyTavern: se emplea como backend de chat para tarjetas de personaje en conversación multimultirrespueta con voz diferenciada; la model card reporta 0 impactos de clichés en 9 turnos de RP con tarjetas y coherencia de comportamiento.
- Escritura creativa y narrativa: generación de ficción y storywriting con menor densidad de clichés y menos respuestas de rechazo, manteniendo longitudes expresivas similares al base (97,6 % del promedio de palabras).
- Agentes jugables en local: despliegue en portátiles o mini-PCs con 4–6 GB de VRAM usando la versión Q4_K_M (3,18 GiB) de llama.cpp u Ollama para sesiones de rol en tiempo real.
- Generación de imágenes desde el juego: el tool calling puede emitir la llamada SillyTavern GenerateImage para ilustrar escenas sin interrumpir el flujo de la conversación.
- Entorno de pruebas para investigación sobre alineación permisiva ("permissive superalignment"): el autor publica datasets CC-BY-ND-4.0 específicos del proyecto, útiles para experimentar con DPO y reducción de negativas.
- Evaluación de herramientas de rol en pipelines automatizados: como endpoint compatible con OpenAI, se puede integrar en pruebas de conversation y validar la degradación de respuestas de refusal y la calidad de las llamadas JSON.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Se reportan métricas internas del autor (no comparables con benchmarks estándar):

| Metrica | Resultado |
|---|---|
| Tool calling nativo (escala interna 5) | 3/5 (base) → 5/5 (modelo) |
| Slop hits por pase (media) | 6,00 (base) → 3,67 |
| Reducci(ón de clichés de LLM) | 39 % |
| Slop en 9 turnos de RP con tarjetas | 0 |
| Slop en 10 turnos de fantasía oscura | 0 |
| Longitud expresiva (palabras por tarjeta) | 178,8 (base: 183,1; 97,6 %) |

## Requisitos de hardware

- VRAM estimada para inferencia: 3,18 GiB en Q4_K_M (GGUF); BhF16 requiere aproximadamente el doble o más (no se especifica el tamaño exacto en BF16, y los parámetros no son verificados).
- GPU recomendadas: GPUs de consumo con 4–6 GB de VRAM (portátiles, mini-PCs); el autor orienta el modelo a ese rango. No se mencionan A100, H100 ni RTX 4090 en la información disponible.
- Cabe en GPU de consumo: sí, en el rango de 4–6 GB VRAM según el autor (cuantización Q4_K_M).
- Opciones de despliegue: transformers (librería declarada en repo), llama.cpp / llama-server con --reasoning off, servidores compatibles con la API de OpenAI (endpoints_compatible).
- Latencia y throughput: no disponibles.
- Nota operativa: pasar --reasoning off o chat_template_kwargs con enable_thinking a false para evitar consumo de tokens en el canal de pensamiento; sampling sugerido: temperature 0,7–0,75, top_p 0,9, min_p 0,05 (la model card se interrumpe en repetition_penalty).

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster (este) | llmfan46/gemma-4-E2B-it-ultra-uncensored-heretic | no disponible | no disponible | apache-2.0 | HF principal, GGUF y LoRA |
| Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster (variante GGUF) | mismo | no disponible | no disponible | apache-2.0 | HF |
| Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster | Gemma-4 E4B | no disponible | no disponible | apache-2.0 | HF |
| Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster | Gemma-4 12B | no disponible | no disponible | apache-2.0 | HF |
| llmfan46/gemma-4-E2B-it-ultra-uncensored-heretic | Gemma-4 E2B | no disponible | no disponible | no disponible | HF (base) |

No se dispone de comparativas con otros modelos de rol de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: como todo LLM de tamaño reducido, puede emitir contenido no verificado; el fine-tune busca reducir call-tool hallucination, pero no la elimina.
- Contenido no filtrado ("uncensored"): el modelo está entrenado para reducir rechazos, lo que implica riesgo de generar contenido sensible, violento o sexual; es responsabilidad del operador evaluar su uso en producción.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible.
- Idiomas: no se declaran los idiomas soportados; conviene validar el comportamiento en castellano antes de usarlo en producción.
- Contexto: longitud de contexto no disponible; el autor destaca la coherencia en "adventuras multirrespueta largas" pero no aporta cifras.
- Licencia: apache-2.0 para el modelo; los datasets asociados son CC-BY-ND-4.0, con la restricción de no distribuir derivados.
- Reproducibilidad: los resultados internos (slop, tool calling) son métricas del autor no auditadas externamente.
- Operativa: si no se pasa --reasoning off o enable_thinking false, el modelo puede gastar tokens en el canal de pensamiento; verificar configuración del servidor.
- Recuento de parámetros sin verificar en Hugging Face: no inferir tamaño de pesos ni VRAM a partir de él; usar la referencia Q4_K_M (3,18 GiB) como orientación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Provider/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster
- Variante GGUF: https://huggingface.co/Provider/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-GGUF
- Variante LoRA: https://huggingface.co/Provider/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-LoRA
- Modelo base: https://huggingface.co/llmfan46/gemma-4-E2B-it-ultra-uncensored-heretic
- Open Game Master: https://opengamemaster.com
- Open Game Master (GitHub): https://github.com/Lebbitheplow/open-game-master
- SillyTavern: https://sillytavern.app
- SillyTavern (GitHub): https://github.com/SillyTavern/SillyTavern
- Dataset Epigon Permissive Superalignment: https://huggingface.co/datasets/Provider/Epigon-Permissive-Superalignment-Dataset
- Dataset Provider Universe Book: https://huggingface.co/datasets/Provider/Provider-Universe-Book-Dataset
- Otras estrellas de la constelación: Alpha (NemoChonk-Nano 95B-A7B), Beta (Muse-Glimmer-1.5 30B), Gamma (Gemma-4 12B) y Delta (Gemma-4 E4B), accesibles desde la model card del autor en Hugging Face
