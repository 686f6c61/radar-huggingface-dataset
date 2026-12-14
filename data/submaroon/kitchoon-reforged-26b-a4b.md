# SubMaroon/Kitchoon-Reforged-26B-A4B

## Resumen

Kitchoon-Reforged-26B-A4B es un ajuste fino experimental de tipo roleplay construido sobre `coder3101/gemma-4-26B-A4B-it-heretic`, una variante "heretic" (con el alineamiento de seguridad reducido) de `google/gemma-4-26B-A4B-it`. Lo desarrolla el usuario SubMaroon y su proposito es ofrecer un modelo orientado a conversaciones de rol y personajes dentro de entornos como SillyTavern, manteniendo al mismo tiempo parte de las capacidades logicas e instructivas del modelo base. La receta es un unico LoRA aplicado sobre las proyecciones OV de la atencion y sobre el MLP denso, entrenado con la funcion de perdida GEM y fusionado en los pesos finales.

La arquitectura de partida es un transformer de tipo mezcla de expertos (MoE) con vision tower integrada, segun los tags del repositorio (gemma4, moe). El autor declara un contexto de entrenamiento de 8192 tokens, aunque la longitud de contexto nativa del modelo base no se detalla en la informacion disponible. El modelo se distribuye en formato safetensors con un tamano de repositorio de 51,6 GB y licencia Apache 2.0.

Es relevante ahora porque ejemplifica una tendencia creciente: ajustes comunitarios sobre modelos abiertos con tecnicas de preservacion de diversidad (GEM) y anclaje contra el olvido catastrofico, dirigidos a nichos concretos (roleplay sin censura) sin renunciar por completo a las capacidades generales. No obstante, se trata de una build experimental con cero descargas y cero likes en el momento de la consulta, y el propio autor advierte que solo la ha probado con un conjunto reducido de tarjetas de personaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision tower (familia Gemma 4), segun tags del repo |
| Parametros totales | 26B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | A4B (aproximadamente 4B activos, segun el nombre; sin verificar) |
| Longitud de contexto | 8192 tokens en entrenamiento; contexto nativo del base no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | en (ingles); el entrenamiento de anclaje incluyo instrucciones en ruso, pero no se declara soporte oficial |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura transformer con mezcla de expertos y vision tower heredada de Gemma 4 26B-A4B. El ajuste consiste en un LoRA sobre las proyecciones OV de la atencion (`v_proj`, `o_proj`) en las capas 10 a 29, con rango 32 y alpha 64, fusionado a fuerza 1.4; y un segundo LoRA sobre el MLP denso (`gate`, `up`, `down`) en las mismas capas 10 a 29, con rango 16 y alpha 32, fusionado a fuerza 1.0. El `lm_head`, las proyecciones QK, los expertos MoE, el router, los embeddings y la vision tower permanecen intactos. El head sigue atado a los embeddings.

El entrenamiento uso la funcion de perdida GEM (arXiv 2408.16673) con beta 0.7 sobre los datos de roleplay, una alternativa a la entropia cruzada orientada a preservar diversidad, y entropia cruzada sobre los datos de anclaje. Se aplico enmascaramiento de frases "slop" conocidas, texto copiado de la tarjeta de personaje, estructuras de respuesta repetidas y copias de respuestas anteriores. Aproximadamente el 12% de los tokens entrenados son respuestas del propio modelo base a prompts generales (instrucciones en ingles y ruso, restricciones de formato, matematicas y logica), con el objetivo de anclar el modelo contra el olvido catastrofico; en tareas generales retenidas, la divergencia KL respecto al base se mantiene en 0.03 o menos, frente a 0.17 en roleplay. Se entreno durante 1 epoca (746 pasos) con tasa de aprendizaje 2.5e-5 y decaimiento coseno, con contexto de 8192 tokens. Cada respuesta de entrenamiento incluye un bloque de canal de pensamiento vacio delante, siguiendo la recomendacion de Google para este tamano, aunque dicho bloque no se entrena.

## Capacidades

- Generacion de texto orientada a roleplay y conversaciones de personaje con voces diferenciadas.
- Mantenimiento de formato segun la tarjeta de personaje: prosa con comillas o acciones entre asteriscos.
- Coherencia multi-personaje: en pruebas del autor, cuatro personajes mantuvieron voces distintas sin mezclarse.
- Capacidades generales de instruccion, logica y matematicas parcialmente preservadas mediante el anclaje (12% de tokens).
- Vision: la vision tower del modelo base permanece sin modificar, por lo que en teoria conserva capacidad multimodal, aunque no se documenta su uso en este ajuste.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modo de pensamiento no fue probado en esta build.
- Capacidades multilingues: declarado solo ingles; el anclaje incluyo ruso, pero sin garantia de calidad.
- Modo de pensamiento (etiquetas think): el canal de pensamiento vacio se incluye en el formato de entrenamiento, pero el autor indica que no lo ha probado en esta version.

## Casos de uso

- Roleplay conversacional en SillyTavern: el modelo esta ajustado especificamente para tarjetas de personaje, con temperatura recomendada de 0.85 y Min-P de 0.05, y respuestas largas de 900 o mas tokens que aprovechan el contexto de 8192 tokens para escenas multi-turno.
- Creacion literaria asistida: la perdida GEM y el enmascaramiento de "slop" buscan reducir la repeticion de estructuras, lo que resulta util para generar narrativa con variacion en las continuaciones (swipes) dentro de un editor de ficcion.
- Simulacion de dialogos con multiples personajes: la capacidad observada de mantener voces diferenciadas en tarjetas de cuatro personajes lo hace adecuado para guiones de ficcion interactiva o prototipos de videojuego narrativo.
- Generacion de dialogos para mods o juegos de rol de mesa: permite producir respuestas de PNJ con estilo consistente y formato controlado (prosa o acciones), integrable en pipelines de generacion de contenido.
- Experimentacion en investigacion sobre alineamiento y desalineamiento: al ser una variante "heretic" sin censura, sirve para estudiar el efecto del ajuste fino en la utilidad frente a la seguridad, siempre en entornos controlados y con las advertencias legales correspondientes.
- Anclaje de capacidades generales en modelos de rol: el propio diseno del modelo (12% de tokens de anclaje con KL controlada) lo convierte en un caso de estudio reproducible para quienes quieran ajustar modelos de rol sin degradar instrucciones o matematicas basicas.
- Prototipado de asistentes con restricciones de formato: los datos de anclaje incluyen IFEval, por lo que el modelo puede emplearse para probar el cumplimiento de restricciones de formato en respuestas largas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una metrica interna de divergencia: KL de 0.03 o menos en prompts generales retenidos frente al modelo base, y 0.17 en roleplay, a la fuerza de la version V5. No se aportan cifras de MMLU, HumanEval, GSM8K ni similares para esta build.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio pesa 51,6 GB en safetensors, lo que sugiere que en precision completa (BF16) se necesita un entorno con al menos 52 GB de VRAM o memoria unificada; el recuento de parametros no esta verificado y no debe inferirse el tamano de los pesos a partir de el.
- GPU recomendadas: para BF16, A100 80 GB, H100 80 GB o configuraciones multi-GPU; no se dispone de datos de rendimiento especificos para este ajuste.
- Cabe en GPU de consumo: no disponible; no se publican cuantizaciones GGUF ni AWQ/GPTQ, por lo que no se puede confirmar su ejecucion en RTX 4090 (24 GB) u otras tarjetas consumer sin cuantizar previamente.
- Opciones de despliegue: al ser safetensors, es compatible en principio con vLLM, TGI y transformers; llama.cpp y Ollama requeririan conversion a GGUF, no publicada por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kitchoon-Reforged-26B-A4B | 26B (A4B, sin verificar) | 8192 en entrenamiento | Roleplay sin censura sobre Gemma 4 heretic | Apache 2.0 | Hugging Face, 0 descargas |
| coder3101/gemma-4-26B-A4B-it-heretic (base) | 26B (A4B) | no disponible | Gemma 4 con alineamiento reducido | Apache 2.0 | Hugging Face |
| google/gemma-4-26B-A4B-it (base original) | 26B (A4B) | no disponible | Asistente general multimodal | Apache 2.0 | Hugging Face |

La comparacion con otras alternativas de roleplay del mismo tamano no esta disponible en la informacion proporcionada. Frente a su base heretic, la diferencia principal es el LoRA de roleplay fusionado y los datos de anclaje; frente al Gemma 4 original, la eliminacion parcial de barreras de seguridad y la especializacion en personajes.

## Limitaciones y advertencias

- Modelo sin censura: el ajuste heretic reduce las barreras de seguridad, por lo que puede generar contenido para adultos, violento u ofensivo; su uso comercial exige evaluacion legal y de politica de contenido propia.
- Alucinacion: no se han publicado evaluaciones de fidelidad factual; el foco en roleplay y la reduccion de alineamiento aumentan el riesgo de respuestas inventadas.
- "Slop" persistente: el autor advierte que palabras tipicas de Gemma (smirk, predatory, chuckle) siguen apareciendo en escenas oscuras y romanticas pese al enmascaramiento.
- Repeticion en swipes: las continuaciones pueden compartir apertura o giro argumental, y los personajes tienden a repetir la pregunta del usuario antes de responder.
- Longitud de respuesta: con limites de 600 tokens muchas respuestas se cortan; se recomienda dejar 900 o mas tokens.
- Contexto limitado a 8192 tokens en entrenamiento; el autor pregunta abiertamente si mantiene detalles y logica mas alla de 15-20k tokens, lo que sugiere que no esta garantizado.
- Idioma: solo se declara ingles; el ruso aparece en el anclaje pero sin evaluacion publica.
- Modo de pensamiento no probado en esta build.
- Build experimental: cero descargas y cero likes en el momento de la consulta, probada con un conjunto reducido de tarjetas; no apta para produccion sin validacion propia.
- Licencia Apache 2.0 heredada, pero el modelo base heretic puede arrastrar obligaciones adicionales derivadas del modelo original de Google; conviene revisar los terminos de Gemma antes de un despliegue comercial.
- La etiqueta not-for-all-audiences y el tag sillytavern indican un publico objetivo adulto; no es adecuado para aplicaciones dirigidas a menores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SubMaroon/Kitchoon-Reforged-26B-A4B
- Modelo base heretic: https://huggingface.co/coder3101/gemma-4-26B-A4B-it-heretic
- Modelo original de Google: https://huggingface.co/google/gemma-4-26B-A4B-it
- Paper de la perdida GEM: https://arxiv.org/abs/2408.16673
- Dataset OpenAssistant/oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Dataset HuggingFaceH4/no_robots: https://huggingface.co/datasets/HuggingFaceH4/no_robots
- Dataset openbmb/UltraData-SFT-2605: https://huggingface.co/datasets/openbmb/UltraData-SFT-2605
- Dataset openai/gsm8k: https://huggingface.co/datasets/openai/gsm8k
- Repositorio reasoning-gym: https://github.com/open-thought/reasoning-gym
- IFEval (google-research): https://github.com/google-research/google-research/tree/master/instruction_following_eval
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- Foro de discusion del modelo: https://huggingface.co/SubMaroon/Kitchoon-Reforged-26B-A4B/discussions
