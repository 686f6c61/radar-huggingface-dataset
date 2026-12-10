# peijix/pygmalion-1.3b

## Resumen

pygmalion-1.3b (repo `peijix/pygmalion-1.3b`) es un reempaquetado del modelo conversacional Pygmalion 1.3B de PygmalionAI, que a su vez es un fine-tune de diálogo de EleutherAI/pythia-1.3b-deduped. El autor del reempaquetado, peijix, no modifica los pesos: `model.safetensors` es idéntico bit a bit al original (mismo sha256). Los cambios se limitan a los ficheros de configuración: se añade plantilla de chat, se crea `generation_config.json` con los parámetros de muestreo por defecto, se traslada la lista `bad_words_ids` desde `config.json` (donde transformers actual ya la ignora) a `generation_config.json`, se define un token de padding y se limpia la configuración del tokenizador, que apuntaba a una ruta local de la máquina de entrenamiento original.

El modelo está pensado para roleplay y conversación de personajes: utiliza un formato de prompt con una línea de persona del personaje y turnos alternos `You:` / `[CHARACTER]:`, y se detiene al generar `"\nYou:"` para no escribir el turno del usuario. La arquitectura es GPT-NeoX con 24 capas, tamaño oculto 2048, 16 cabezas de atención y una ventana de contexto de 2048 tokens. El fine-tune original se realizó con ColossalAI sobre 56 MB de datos de diálogo (unos 11,4 millones de tokens, 5440 pasos en una única GPU de 24 GB en poco menos de 21 horas).

Es relevante ahora como ejemplo de mantenimiento de modelos antiguos: el reempaquetado arregla problemas reales de compatibilidad con versiones modernas de transformers (plantilla de chat, `bad_words_ids` ignorado, tokenizador roto) sin tocar los pesos, lo que facilita su uso reproducible. No obstante, es un modelo de 1.300 millones de parámetros de 2022-2023, con calidad conversacional limitada frente a modelos actuales, y con una licencia AGPL-3.0 que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only) |
| Parametros totales | 1.515.311.488 (1,3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no especificados en la informacion; pesos en safetensors fp16 (compatible con cuantizacion a 8/4 bits mediante herramientas externas) |
| Idiomas soportados | en (inglés) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (repo de 2,9 GB) |

Detalles arquitectónicos adicionales: 24 capas, hidden size 2048, 16 cabezas de atención, contexto de 2048 tokens. Modelo base: PygmalionAI/pygmalion-1.3b, que a su vez deriva de EleutherAI/pythia-1.3b-deduped.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con la arquitectura GPT-NeoX, heredada de Pythia 1.3B deduped de EleutherAI. El fine-tune de diálogo lo realizó PygmalionAI con ColossalAI sobre 56 MB de datos de diálogo, de los cuales parte son reales y parte generados total o parcialmente por máquina. El entrenamiento cubrió aproximadamente 11,4 millones de tokens en 5440 pasos, ejecutado en una sola GPU de 24 GB en poco menos de 21 horas. No se documentan fases de RLHF ni DPO en la información disponible.

La innovación de este repositorio concreto no está en los pesos, sino en el empaquetado: se añade una plantilla de chat que respeta el formato de prompt del modelo (usa una línea en blanco donde otros Pygmalion usan `<START>`), se crea `generation_config.json` con valores por defecto de muestreo (temperatura 0,7, top_p 0,9, repetition_penalty 1,1, max_new_tokens 128), se reactiva la lista `bad_words_ids` moviéndola a `generation_config.json` (bloquea `'s Persona: `, secuencias largas de `_` y `.`, y palabras como "blush" y "tomato" que el modelo sobreutilizaba), se define el token de padding `<|padding|>` y se corrige la configuración del tokenizador. No hay decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, orientada a roleplay e interpretación de personajes.
- Seguimiento de una persona de personaje definida en el prompt (system prompt) con estilo y tono consistentes.
- Formato de prompt específico con turnos `You:` / `[CHARACTER]:` y parada en `"\nYou:"` para evitar que el modelo escriba el turno del usuario.
- Plantilla de chat integrada (`apply_chat_template`) con parámetro `char_name` para nombrar al personaje.
- Uso de `bad_words_ids` para mitigar repeticiones y palabras sobreutilizadas.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Prototipado de chatbots de personaje: el modelo permite definir una persona en el prompt y mantener conversaciones multi-turno con un formato claro de turnos, adecuado para validar ideas de producto antes de invertir en modelos mayores.
- Roleplay y ficción interactiva: su fine-tune específico en diálogo y su formato de prompt con persona lo hacen utilizable en demos de narrativa conversacional y juegos de rol por texto.
- Evaluación de pipelines de inferencia: al ser pequeño (unos 3 GB en fp16) y tener plantilla de chat y `generation_config` listos, sirve como banco de pruebas para integrar transformers, text-generation-inference o despliegues en CPU con bfloat16.
- Generación de diálogos sintéticos para experimentos: puede producir respuestas de personaje para conjuntos de datos de prueba, siempre con revisión humana por el riesgo de contenido explícito y repeticiones.
- Docencia y experimentación con fine-tuning: su base Pythia y su licencia AGPL lo convierten en un caso de estudio para analizar cómo el empaquetado de configuración afecta al comportamiento en producción (por ejemplo, el efecto de `bad_words_ids` y del token de padding).
- Asistentes de entretenimiento en local: puede ejecutarse en hardware de consumo para demos offline de conversación con personajes, aceptando la limitación de calidad frente a modelos actuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3 GB en fp16 para inferencia, según la model card.
- En CPU: usar `dtype=torch.bfloat16` y omitir `device_map`.
- GPU recomendadas: cualquier GPU con al menos 3-4 GB de VRAM en fp16; cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores. Para mayor comodidad, una GPU de 8 GB o más permite lotes mayores y contexto completo.
- Despliegue: transformers (librería indicada), text-generation-inference (tag presente en Hugging Face), y herramientas compatibles con safetensors como llama.cpp u Ollama previa conversión a GGUF (no documentada en la información disponible).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| peijix/pygmalion-1.3b | 1,3B | 2048 | Roleplay conversacional (reempaquetado) | AGPL-3.0 | Hugging Face |
| PygmalionAI/pygmalion-1.3b | 1,3B | 2048 | Roleplay conversacional (original) | AGPL-3.0 | Hugging Face |
| peijix/pygmalion-2.7b | no disponible en la informacion | no disponible | Roleplay conversacional (misma familia, mayor tamaño) | no disponible en la informacion | Hugging Face |
| EleutherAI/pythia-1.3b-deduped | 1,3B | 2048 | Modelo base de lenguaje | Apache-2.0 (según el modelo base; no confirmado en la información) | Hugging Face |

El original y el reempaquetado comparten pesos idénticos; la diferencia está en la configuración (plantilla de chat, `generation_config`, token de padding, tokenizador limpio). El 2.7B de la misma familia es la alternativa natural si se busca mejor calidad, a costa de más VRAM. Pythia 1.3B deduped es el base sin fine-tune conversacional. No se dispone de datos de benchmarks para comparar rendimiento.

## Limitaciones y advertencias

- Contenido NSFW: el fine-tune original incluyó datos explícitos y el modelo puede generar contenido sexual o inapropiado en determinadas situaciones. No apto para menores.
- Repeticiones: la model card original advierte de que puede quedarse atascado repitiendo frases o frases completas; en pruebas del reempaquetador también divaga bastante en comparación con el 2.7B.
- Idioma: solo inglés; el rendimiento en castellano no está soportado ni evaluado.
- Contexto limitado a 2048 tokens, insuficiente para conversaciones muy largas o documentos extensos.
- Riesgo de alucinación y de salida incoherente propio de un modelo de 1,3B entrenado con pocos datos (11,4 millones de tokens de diálogo).
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el código que interactúa con el modelo en servicios de red; revisar antes de cualquier uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un reempaquetado reciente sin validación comunitaria amplia.
- El formato de prompt es específico y sensible: si no se detiene en `"\nYou:"`, el modelo continúa escribiendo el turno del usuario.
- El tag `inference: false` en la model card original indica que el autor no garantiza la inferencia en el Hub; conviene probar localmente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/peijix/pygmalion-1.3b
- Modelo original: https://huggingface.co/PygmalionAI/pygmalion-1.3b
- Modelo base: https://huggingface.co/EleutherAI/pythia-1.3b-deduped
- Variante 350M de la misma familia: https://huggingface.co/peijix/pygmalion-350m
- Variante 2.7B de la misma familia: https://huggingface.co/peijix/pygmalion-2.7b
