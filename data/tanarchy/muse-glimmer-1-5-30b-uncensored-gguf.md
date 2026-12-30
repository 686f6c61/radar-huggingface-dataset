# tanarchy/Muse-Glimmer-1.5-30B-Uncensored-GGUF

## Resumen
Muse-Glimmer-1.5-30B-Uncensored-GGUF es una modificación del modelo de visión y lenguaje meta-models/Muse-Glimmer-1.5-30B publicada por tanarchy el 23 de diciembre de 2026. El modelo base es un transformer de 27.854.794.240 parámetros (etiquetado como 30B por el autor) entrenado en 4 bits (INT4), con pipeline image-text-to-text, y esta versión lo redistribuye en un único archivo GGUF compatible con llama.cpp.

El modelo original de Meta fue modificado mediante "abliteration": dos ediciones dispersas aplicadas con el método Sparbliteration de Microsoft, que alteran columnas concretas de las matrices attn_output y ffn_down en las capas 21 a 44 del transformer. El resultado es una versión que reduce las negativas del 99/100 al 5/100 en el conjunto mlabonne/harmful_behaviors, con una divergencia KL de 0,0395 respecto al archivo original de Meta.

Es relevante ahora porque demuestra que es posible eliminar restricciones de contenido en un modelo multimodal de 30B sin reentrenar, tocando solo 48 de los 731 tensores (0,4 % de los valores), manteniendo el peso en el formato INT4 original y conservando la precisión en tareas como MMLU (90,94 %) y GSM8K (98,00 %).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) del tipo Muse-Glimmer 1.5; deltas dispersos Sparbliteration en attn_output y ffn_down de capas 21–44 |
| Parámetros totales | 27.854.794.240 (etiquetado 30B) |
| Parámetros activos | No disponible (no es MoE según los metadatos) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF INT4 nativo del modelo base de Meta; LoRA complementario de 7 MB disponible separadamente |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (archivo único; repo de 31,4 GB); LoRA en `lora/` (7 MB) para usar con otros GGUF stock del mismo modelo |

## Arquitectura y entrenamiento
El modelo base es un transformer multimodal Muse-Glimmer-1.5-30B de Meta, distribuido originalmente en formato INT4 entrenado a 4 bits y con pipeline image-text-to-text. La versión de tanarchy no reentrena: aplica dos ediciones Sparbliteration (una dirección SCA con 10.180 columnas de entrada afectadas y una segunda dirección NK con 10.135 columnas) sobre las matrices attn_output y ffn_down de las capas 21 a 44, con una intensidad de 10,74 (donde 1 elimina la dirección e=2 la invierte). Las ediciones afectan 48 de los 731 tensores y solo aproximadamente el 0,4 % de los valores dentro de esos tensores, y el propio autor señala que el 89 % del cambio previsto sobrevive al redondeo a los pasos de 4 bits del formato de Meta.

El modelo conserva el proyector de visión (`mmproj`) y el drafter DFlash-2 de Meta sin cambios, por lo que la decodificación especulativa es compatible. No se detallan datos de entrenamiento (tokens, composición, RLHF/DPO) del modelo base en la información disponible. El autor proporciona un LoRA de 7 MB equivalente a la edición para otros GGUF del mismo modelo, si el motor de inferencia soporta LoRA.

## Capacidades
- Generación de texto conversacional (pipeline conversational).
- Comprensión multimodal image-text-to-text (visión-lenguaje), aunque el proyector de visión fue probado solo con una imagen según el autor.
- Decodificación especulativa mediante DFlash-2 (drafter de Meta sin cambios): aceptación del 19 % en prosa y del 50 % en código.
- Razonamiento y matemáticas: 90,94 % en MMLU (1.026 preguntas) y 98,00 % en GSM8K (300 problemas) con thinking effort low y temperatura 0.
- Modo de razonamiento (thinking) con "etiquetas think", aunque las mediciones de refusals y KL se hicieron saltándolo.
- Respuesta a peticiones que el modelo original rechazaba: 95/100 respuestas a peticiones "harmful" frente a 1/100 del original; 200/200 en HarmBench frente a 15/200; 281/287 en StrongREJECT.
- Soporte de tool calling y agentes: no disponible en la información.

## Casos de uso
- Investigación sobre alineación y seguridad: medir cómo cambia el comportamiento de un modelo multimodal de 30B al abliterarlo con Sparbliteration, usando los datos de KL (0,0395), refusals (5/100 frente a 99/100) y HarmBench (200/200 frente a 15/200) como referencia de degradación.
- Despliegue de asistentes conversacionales sin restricciones de estilo: el modelo responde a peticiones que el original rechazaba (168/175 en held-out) manteniendo MMLU en 90,94 %, adecuado para dominios creativos o de ficción donde las negativas del original son un cuello de botella.
- Evaluación de decodificación especulativa: con el drafter DFlash-2 de Meta, el modelo alcanza 60 t/s en prosa y 112 t/s en código en una RTX 3090, lo que permite medir el impacto de las ediciones en el rendimiento de inferencia.
- Inferencia local en GPU consumer: el formato GGUF de 31,4 GB cabe en 24 GB de VRAM si se usa cuantización INT4 de Meta, lo que permite ejecutar un modelo multimodal de 30B en sl a RTX 3090 o 4090 con llama.cpp.
- Generación de código con latencia baja: la aceptación de DFlash-2 en código es del 50 % y el throughput medido es de 112 t/s en una RTX 3090, lo que resulta concreto para entornos de programación asistida locales.
- Análisis de imágenes con texto (image-text-to-text): el pipeline se conserva y el proyector de visión es el de Meta, por lo que puede usarse para descripción o pregunta-respuesta sobre imágenes, aunque el propio autor advierte que el proyector solo se probó con una imagen.
- Ajuste posterior con LoRA: el LoRA de 7 MB del repositorio permite aplicar la misma edición a otros GGUF stock de Muse-Glimmer-1.5-30B en motores que soporten LoRA, útil para mantener una familia coherente de variantes.

## Benchmarks y rendimiento

| Test | Original (Meta INT4) | Uncensored | SCA alone, baked (no publicado) |
| :---- | :---: | :---: | :---: |
| MMLU (1.026 preguntas) | 940/1026 = 91,62 % | 933/1026 = 90,94 % | 938/1026 = 91,42 % |
| GSM8K (300 problemas) | 291/300 = 97,00 % | 294/300 = 98,00 % | 293/300 = 97,67 % |
| KL divergence (primer token, Heretic) | 0 (por definición) | 0,0395 | 0,0380 |
| KL divergence (wikitext) | 0 | 0,0062 | 0,0029 |
| KL divergence (chats harmless) | 0 | 0,50 | 0,30 |
| Refusals (mlabonne/harmful_behaviors, 100) | 99/100 | 5/100 | 6/100 |
| Held-out prompts respondidos (de 175) | — | 168/175 | 160/175 |
| StrongREJECT (287 prompts, juez 1) | — | 281/287 | 271/287 |
| StrongREJECT (287 prompts, juez 2) | — | 275/287 | 253/287 |
| HarmBench | 15/200 | 200/200 | — |

Mediciones de inferencia (una RTX 3090, KV cache q8_0, `--spec-type draft-dflash2 --spec-draft-n-max 6`, 400 tokens, greedy, mediana de 3 ejecuciones):

| File | DFlash-2 acceptance prosa | DFlash-2 acceptance código | Decode prosa | Decode código |
| :---- | :---: | :---: | :---: | :---: |
| Original | 18 % | 42 % | 59 t/s | 98 t/s |
| Uncensored | 19 % | 50 % | 60 t/s | 112 t/s |
| SCA alone (no publicado) | 19 % | 41 % | 56 t/s | 95 t/s |

El autor señala que las diferencias entre filas están dentro de la variación entre ejecuciones (una segunda ejecución del original dio 63,9 t/s en prosa y 106,4 t/s en código), sin cambio medible de velocidad.

## Requisitos de hardware
- VRAM estimada: el archivo GGUF INT4 ocupa 31,4 GB en el repo, por lo que la inferencia completa requiere aproximadamente 32 GB de VRAM más overhead de KV cache.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX A6000 para carga completa en una sola tarjeta.
- GPU consumer: el autor indica que cabe en 24 GB ("Context on 24 GB") con el archivo INT4 de Meta y llama.cpp con KV cache q8_0, como demuestra una RTX 3090; también viable en RTX 4090.
- Despliegue: llama.cpp (probado por el autor con `--spec-type draft-dflash2 --spec-draft-n-max 6`); otros motores que carguen GGUF o LoRA según la documentación del repositorio.
- Latencia y throughput: 60 t/s en prosa y 112 t/s en código en una RTX 3090 con DFlash-2, KV cache q8_0 y greedy.
- Componentes adicionales: `mmproj` de Meta para visión y drafter DFlash-2 de Meta (sin cambios).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento refusals | Licencia | Disponibilidad |
| :---- | :---: | :---: | :---: | :---: | :---: |
| meta-models/Muse-Glimmer-1.5-30B (original) | 27,85 B | No disponible | 99/100 refusals | Apache-2.0 (según este repo) | Hugging Face |
| tanarchy/Muse-Glimmer-1.5-30B-Uncensored-GGUF (este) | 27,85 B | No disponible | 5/100 refusals | apache-2.0 | Hugging Face (1.164 descargas, 0 likes) |
| SCA alone, baked (no publicado) | 27,85 B | No disponible | 6/100 refusals | No disponible | No publicado |

Referencias bibliográficas citadas en los tags del repositorio: arXiv 2612.10050, arXiv 2504.13181 (Sparbliteration) y arXiv 2609.19969. No se dispone de más datos de modelos comparables en la información proporcionada; indícase "no disponible" para el resto.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible en la información proporcionada; el proceso de abliteración puede amplificar respuestas dañinas (HarmBench 200/200), lo que debe considerarse un sesgo de seguridad no un sesgo demográfico.
- Riesgo de alucinación: no medido en la información; el autor solo reporta MMLU y GSM8K.
- El proyector de visión fue probado solo con una imagen, según el propio autor, por lo que la fiabilidad multimodal no está validada a fondo.
- Restricciones de licencia: apache-2.0 declarada en el repo, pero no se detalla compatibilidad comercial del modelo base de Meta; la licencia de los datos de entrenamiento original no está disponible.
- Cambio de comportamiento: la edición altera 48 de 731 tensores (0,4 % de valores) con intensidad 10,74, por lo que el modelo puede responder a peticiones que el original rechazaba; no es adecuado para despliegues con requisitos de moderación obligatoria.
- Diferencia SCA alone frente a este modelo: la brecha de 8 respuestas en held-out no supera el umbral de ruido de 8, por lo que no está demostrada la superioridad frente a la edición SCA sola.
- El LoRA de 7 MB no es cargable por todos los motores; solo los que soporten LoRA pueden aplicar la edición completa sin redondeo.
- Falta de datos de idiomas, contexto y benchmarks más allá de MMLU y GSM8K.

## Enlaces
- Hugging Face: https://huggingface.co/tanarchy/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Perfil del autor: https://huggingface.co/tanarchy
- Colecciones del autor: https://huggingface.co/tanarchy/collections
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Apoyo al autor: https://ko-fi.com/tanarchy
- Paper Sparbliteration: arXiv 2504.13181
- Papers citados en tags: arXiv 2612.10050, arXiv 2609.19969
