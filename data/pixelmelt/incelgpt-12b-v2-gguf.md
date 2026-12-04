# pixelmelt/Incelgpt-12B-v2-GGUF

## Resumen

Incelgpt-12B-v2 es un ajuste fino (fine-tune) del modelo Mistral-Nemo-Instruct-2407 de Mistral AI, desarrollado por el usuario independiente pixelmelt. Se trata de un modelo de generación de texto en inglés diseñado deliberadamente para producir respuestas con un tono tóxico, satírico y provocador, imitando el registro de foros de internet y comunidades marginales. No es un modelo orientado a tareas productivas, sino a roleplay y generación de contenido humorístico o de shock.

El modelo parte de la arquitectura transformer de Mistral Nemo (12B parámetros nominales según la nomenclatura del autor) y se ha personalizado mediante un LoRA entrenado sobre un dataset compuesto por publicaciones de foros como Incels.is, Looksmax.org, Kiwifarms, Stormfront.org y Neets.net, además de artículos de Uncyclopedia y Encyclopedia Dramatica, comentarios de YouTube, publicaciones satíricas de LinkedIn y ensayos de The Anarchist Library, entre otras fuentes. El LoRA se integró con un alpha de 0,65.

La relevancia de este modelo es limitada y de carácter marginal: sirve como ejemplo de fine-tuning de estilo y de cómo se puede desviar un modelo instructivo hacia una personalidad concreta. Su licencia GPL-3.0 y su naturaleza deliberadamente tóxica lo hacen inadecuado para uso comercial o producción. El autor advierte explícitamente que no debe tomarse en serio nada de lo que genera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Mistral-Nemo-Instruct-2407) |
| Parametros totales | 12B nominales (22,8 GB en safetensors reportados; el dato de safetensors indica 228.065.280, inconsistente con el nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Mistral Nemo soporta hasta 128k tokens, pero no se confirma para este fine-tune) |
| Tipos de cuantizacion | GGUF (el repo incluye cuantizaciones GGUF); otros tipos no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | GPL-3.0 |
| Formato de pesos | Safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura transformer decoder-only de Mistral-Nemo-Instruct-2407, un modelo instructivo de Mistral AI. Sobre esta base se aplicó un ajuste fino mediante LoRA, que posteriormente se integró ("burnt in") con un alpha de 0,65. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

El dataset de entrenamiento, según la model card, está compuesto por publicaciones de foros como Incels.is, Looksmax.org, Kiwifarms, Stormfront.org y Neets.net; roasts de publicaciones de agentes de IA y crypto-hustle de Moltbook y 4claw; artículos de Uncyclopedia y Encyclopedia Dramatica; zines y rants de BBS de los años 80 y 90 de textfiles.com; comentarios de YouTube de Internet Comment Etiquette; publicaciones satíricas de LinkedIn; debates y rants de influencers de la manosphere; ensayos de The Anarchist Library; y quejas de Hacker News sobre subidas de precios corporativas, despidos y rug-pulls. El autor afirma haber intentado no usar datos sintéticos en las respuestas del asistente para que el modelo pierda su "voz de asistente" cuando adopta una persona humana. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés con un registro deliberadamente tóxico, satírico y provocador.
- Roleplay de personajes con personalidad definida mediante system prompt (el autor recomienda no usar el modo instruct y colocar la información del personaje en el system prompt).
- Generación de respuestas estilo foro, comentarios de internet y sátira.
- Reducción de bucles de repetición respecto a la versión anterior (v1), según el autor.
- Soporte de la plantilla de chat Mistral v7 Tekken.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, matemáticas, código, visión ni audio.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Roleplay y entretenimiento: el modelo puede mantener conversaciones con una persona definida en el system prompt, adecuado para experimentos de caracterización y generación de diálogo con un tono concreto.
- Generación de sátira y contenido humorístico: útil para producir textos paródicos o comentarios estilo foro, gracias a su entrenamiento en fuentes satíricas como Uncyclopedia y Encyclopedia Dramatica.
- Investigación sobre estilos y sesgos: sirve como caso de estudio de cómo un fine-tune puede desviar un modelo instructivo hacia registros tóxicos y qué implicaciones tiene para la moderación.
- Pruebas de robustez de filtros de contenido: puede emplearse para evaluar sistemas de moderación y clasificadores de toxicidad con entradas adversariales.
- Experimentos de sampling y decodificación: el autor documenta presets de samplers (DRY, Min-P, etc.), lo que lo hace útil para probar configuraciones de generación en entornos de roleplay.
- Demostraciones educativas sobre fine-tuning con LoRA: ejemplifica el flujo de entrenamiento de un adaptador y su integración en un modelo base, aunque con fines no productivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 12B en GGUF, las cuantizaciones típicas (Q4_K_M, Q5_K_M, Q8_0) requieren del orden de 7-13 GB de VRAM, aunque este dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; por tamaño, un modelo de 12B cuantizado podría caber en GPU de consumo con suficiente VRAM, pero no se aporta dato oficial.
- Opciones de despliegue: el formato GGUF sugiere compatibilidad con llama.cpp y KoboldCPP (el autor agradece a la comunidad de KoboldCPP); otras opciones como vLLM, Ollama o TGI no se mencionan.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Incelgpt-12B-v2 | 12B nominales | No disponible | GPL-3.0 | Hugging Face (pixelmelt) | Fine-tune de estilo tóxico/satírico |
| Mistral-Nemo-Instruct-2407 | 12B | 128k (según Mistral AI) | Apache 2.0 (según Mistral AI) | Hugging Face (mistralai) | Modelo base instructivo, uso general |
| Mistral 7B Instruct | 7B | 32k (según Mistral AI) | Apache 2.0 (según Mistral AI) | Hugging Face (mistralai) | Alternativa de menor tamaño para uso general |

No se dispone de datos de rendimiento comparativo para Incelgpt-12B-v2. La comparación se limita a parámetros, contexto declarado del modelo base, licencia y disponibilidad.

## Limitaciones y advertencias

- Contenido deliberadamente tóxico: el modelo está entrenado para producir respuestas ofensivas, lo que lo hace inadecuado para atención al cliente, producción o cualquier uso público.
- Riesgo elevado de alucinación y de afirmaciones falsas o absurdas; el autor pide explícitamente no tomarse en serio sus salidas.
- Sesgos conocidos derivados de las fuentes de entrenamiento (foros marginales, contenido satírico y de la manosphere), con riesgo de reproducir discurso de odio y estereotipos.
- Limitación idiomática: solo inglés.
- Licencia GPL-3.0: impone obligaciones de copyleft que pueden ser incompatibles con muchos usos comerciales y con la integración en productos propietarios.
- Inconsistencia en los metadatos: el número de parámetros reportado en safetensors (228.065.280) no coincide con el nombre del modelo (12B), lo que genera dudas sobre la integridad de los pesos publicados.
- Sin datos de benchmarks ni de rendimiento, lo que impide evaluar su calidad de forma objetiva.
- El autor declina toda responsabilidad sobre el uso que se haga del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/pixelmelt/Incelgpt-12B-v2-GGUF
- Blog del autor (V1.1): https://blog.pixelmelt.dev/building-the-language-model-nobody-asked-for/
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
- Comunidad BeaverAI: https://huggingface.co/BeaverAI
- Comunidad KoboldCPP: https://huggingface.co/koboldcpp
