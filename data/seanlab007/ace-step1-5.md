# seanlab007/Ace-Step1.5

## Resumen

ACE-Step 1.5 es un modelo fundacional de generación de música a partir de texto (text-to-music) desarrollado conjuntamente por ACE Studio y StepFun, publicado bajo licencia MIT. Su objetivo es llevar la generación musical de calidad comercial a hardware de consumo, con tiempos de generación de menos de 2 segundos en una A100 y menos de 10 segundos en una RTX 3090, y requisitos de VRAM inferiores a 4 GB.

El sistema combina una arquitectura híbrida en la que un modelo de lenguaje (LM) actúa como planificador: transforma la consulta del usuario en un plano completo de la canción (metadatos, letra y descripciones) mediante razonamiento en cadena de pensamiento, y guía a un Diffusion Transformer (DiT) que sintetiza el audio. El repo ocupa 10,1 GB e incluye variantes DiT (base, sft, turbo, turbo-rl) y modelos LM de 0,6B, 1,7B y 4B derivados de la familia Qwen3.

Es relevante ahora porque el entrenamiento se realizó sobre datos con licencia clara (música con licencia profesional, libre de derechos y datos sintéticos vía MIDI-to-Audio), lo que permite usar la música generada con fines comerciales, un punto diferenciador frente a muchos modelos abiertos de audio con procedencia de datos ambigua.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: LM planificador (derivado de Qwen3) + Diffusion Transformer (DiT) |
| Parametros totales | No disponible (las variantes LM son de 0,6B, 1,7B y 4B; el tamano del DiT no se indica) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (compatible con safetensors en libreria transformers; no se detallan formatos GGUF o cuantizaciones) |
| Idiomas soportados | 50+ idiomas (segun la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers/diffusers) |

## Arquitectura y entrenamiento

ACE-Step 1.5 emplea una arquitectura híbrida de dos componentes. El LM, inicializado desde Qwen3 en tres tamanos (0,6B, 1,7B y 4B), funciona como planificador "omni-capaz": convierte consultas simples en planos de cancion que escalan desde bucles cortos hasta composiciones de 10 minutos, sintetizando metadatos, letra y captions mediante razonamiento en cadena de pensamiento (etiquetas think). El Diffusion Transformer recibe ese plano y sintetiza el audio final. Segun la model card, esta alineacion se logra mediante reinforcement learning intrínseco basado unicamente en los mecanismos internos del modelo, evitando los sesgos de modelos de recompensa externos o preferencias humanas.

El entrenamiento combina pre-entrenamiento, SFT y RL segun la variante: los modelos DiT `acestep-v15-base`, `sft` y `turbo` cubren esas tres fases (con `turbo-rl` pendiente de publicacion). Los datos de entrenamiento se describen como un conjunto masivo y legalmente conforme, compuesto por pistas musicales con licencia profesional, musica de dominio publico y libre de derechos, y datos sinteticos generados por conversion MIDI-to-Audio. No se especifica el numero exacto de tokens ni de horas de audio.

## Capacidades

- Generacion de musica a partir de texto (text2music) con control estilistico preciso.
- Generacion de audio text-to-audio y extraccion de caracteristicas (feature-extraction).
- Planificacion de canciones completas con metadatos, letra y captions mediante razonamiento en cadena de pensamiento.
- Edicion musical: generacion de portadas (cover), repintado (repaint), extraccion de pistas y conversion de voz a musica de fondo (vocal-to-BGM).
- Composicion y extension de canciones (variantes completo y Lego en el modelo base).
- Comprension de audio (audio understanding) en el LM, con capacidades que escala segun tamano (fuerte en el LM de 4B).
- Reescritura de consultas (query rewrite) para mejorar la adherencia al prompt.
- Adherencia estricta a prompts en mas de 50 idiomas.
- Copia de melodia (copy melody), con calidad que escala de debil (0,6B) a fuerte (4B).
- No se menciona soporte explicito de tool calling ni de agentes multi-paso.

## Casos de uso

- Generacion rapida de musicas para creadores de contenido: la variante turbo sintetiza una cancion completa en menos de 10 segundos en una RTX 3090, lo que permite iterar sobre borradores en un flujo de trabajo interactivo.
- Produccion musical asistida: el rol del LM como planificador permite partir de una descripcion vaga y obtener estructura completa (letra, metadatos y caption) que el DiT convierte en una grabacion de hasta 10 minutos.
- Uso comercial en publicidad y videojuegos: la combinacion de licencia MIT con un dataset de entrenamiento con licencia clara permite distribuir la musica generada sin restricciones de derechos de terceros.
- Extension de canciones y composicion: las variantes base y completa permiten ampliar pistas existentes y completar fragmentos, util en bandas sonoras o bucles para juegos.
- Edicion y remezcla: las capacidades de cover, repaint y extraccion facilitan crear versiones alternativas de una pista existente o aislar componentes dentro de una cancion.
- Conversion de voz a musica de fondo: la funcionalidad vocal-to-BGM permite a cantantes o podcasters generar acompanamiento musical a partir de su voz.
- Generacion multilingue: con soporte de 50+ idiomas, permite crear canciones en idiomas distintos al ingles para mercados locales y campañas internacionales.
- Despliegue en local con hardware modesto: al ejecutarse con menos de 4 GB de VRAM, es apto para prototipado en portatiles o estaciones de trabajo con GPU de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye imagenes de evaluacion, pero los valores numericos no estan disponibles en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: menos de 4 GB para inferencia segun la model card (valido para las variantes optimizadas como `acestep-v15-turbo`).
- GPU recomendadas: A100 (menos de 2 segundos por cancion completa), RTX 3090 (menos de 10 segundos por cancion completa).
- Cabe en GPU de consumo: si, con menos de 4 GB de VRAM, por lo que es compatible con tarjetas de gama media y entrada.
- Opciones de despliegue: libreria transformers y diffusers; no se detalla soporte de vLLM, llama.cpp, Ollama o TGI. El repo ocupa 10,1 GB, lo que implica descargar los pesos completos o seleccionar solo las variantes necesarias.
- Latencia y throughput: menos de 2 s por cancion en A100 y menos de 10 s en RTX 3090 con la variante turbo (8 pasos, segun la tabla de modelos).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. La model card menciona un "Model Zoo" con variantes propias de ACE-Step, pero no incluye comparaciones cuantitativas con otros modelos open source de generacion musical.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ACE-Step 1.5 (turbo) | No disponible (LM 0,6B-4B + DiT) | No disponible | MIT | Hugging Face, ModelScope |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; el riesgo de sesgo en la generacion musical y en las voces sintetizadas no es evaluable con la informacion disponible.
- Riesgo de alucinacion: al usar un LM planificador con cadena de pensamiento, puede generar letras, metadatos o descripciones inconsistentes con la consulta original; no se reportan tasas de fallo.
- Limitaciones de contexto: la longitud de contexto del LM no se indica, por lo que no se puede estimar la consistencia en composiciones de 10 minutos o prompts extensos.
- Restriccion de uso comercial: la licencia MIT permite uso comercial, pero conviene verificar las condiciones de las fuentes de datos descritas (licencia profesional y dominio publico) antes de distribuir la musica generada.
- En produccion, la calidad varia segun la variante: `base` ofrece menor calidad y mayor diversidad, mientras que `turbo` prioriza calidad con menos pasos (8) y sin CFG, lo que reduce la adherencia al prompt.
- El modelo `turbo-rl` esta pendiente de publicacion ("To be released"), por lo que sus capacidades no estan disponibles.
- No hay informacion sobre requisitos de hardware de las variantes LM de mayor tamano (4B), solo la cifra global de menos de 4 GB de VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/seanlab007/Ace-Step1.5
- Coleccion Hugging Face de ACE-Step 1.5: https://huggingface.co/collections/ACE-Step/ace-step-15
- ModelScope: https://modelscope.cn/models/ACE-Step/Ace-Step1.5
- Project page: https://ace-step.github.io/ace-step-v1.5.github.io/
- Space Demo: https://huggingface.co/spaces/ACE-Step/Ace-Step-v1.5
- Discord: https://discord.gg/PeWDxrkdj7
- Tech Report (arXiv:2602.00744): https://arxiv.org/abs/2602.00744
- GitHub (segun la cita): https://github.com/ace-step/ACE-Step-1.5
- Variante base: https://huggingface.co/ACE-Step/acestep-v15-base
- Variante sft: https://huggingface.co/ACE-Step/acestep-v15-sft
- Variante turbo: https://huggingface.co/ACE-Step/Ace-Step1.5
