# oleg162/Ace-Step1.5

## Resumen

ACE-Step 1.5 es un modelo fundacional de generacion de musica a partir de texto desarrollado conjuntamente por ACE Studio y StepFun. El modelo resuelve el problema de la generacion musical de calidad comercial en hardware de consumo, combinando un modelo de lenguaje planificador con un Diffusion Transformer (DiT) para producir audio musical completo a partir de descripciones textuales. Su relevancia actual radica en que ofrece generacion de canciones completas en menos de 2 segundos en una A100 y en menos de 10 segundos en una RTX 3090, con un requisito de VRAM inferior a 4 GB.

La arquitectura es hibrida: un LM actua como planificador omnicapaz que transforma consultas simples en esquemas de cancion completos, sintetizando metadatos, letras y descripciones mediante chain-of-thought para guiar al DiT. El modelo se distribuye en varias variantes (base, sft, turbo) y con distintos tamanos de LM (0.6B, 1.7B y 4B parametros derivados de la familia Qwen3). El repositorio ocupa 10.1 GB y se publica bajo licencia MIT.

La propuesta de valor principal es la combinacion de velocidad, requisitos de hardware modestos y datos de entrenamiento legalmente conformes (musica con licencia, royalty-free y sintetica), lo que permite uso comercial estricto de la musica generada. Ademas, soporta mas de 50 idiomas y capacidades de edicion como cover, repaint y conversion de voz a BGM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: LM planificador (basado en Qwen3) + Diffusion Transformer (DiT) |
| Parametros totales | No disponible (variantes LM de 0.6B, 1.7B y 4B; DiT con tamano no especificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 50+ idiomas |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACE-Step 1.5 emplea una arquitectura hibrida en la que un modelo de lenguaje actua como planificador omnicapaz. Este LM transforma la consulta del usuario en un esquema completo de cancion, escalando desde bucles cortos hasta composiciones de 10 minutos, y sintetiza metadatos, letras y descripciones mediante chain-of-thought que guian al Diffusion Transformer encargado de la sintesis de audio. La alineacion se logra mediante reinforcement learning intrinseco que depende unicamente de mecanismos internos del modelo, evitando los sesgos de modelos de recompensa externos o preferencias humanas.

El entrenamiento utiliza un dataset masivo y legalmente conforme compuesto por tres fuentes: pistas musicales con licencia profesional, una amplia coleccion de musica de dominio publico y royalty-free, y datos sinteticos de alta calidad generados mediante conversion MIDI-a-Audio. El modelo se distribuye en variantes con distintos niveles de entrenamiento: base (solo pre-entrenamiento), sft (con supervised fine-tuning) y turbo (SFT con 8 pasos de inferencia y sin CFG). Los LM se derivan de Qwen3-0.6B, Qwen3-1.7B y Qwen3-4B, con pre-entrenamiento, SFT y RL especificos para la tarea musical.

## Capacidades

- Generacion de musica a partir de texto (text2music) con adherencia estricta a las indicaciones en mas de 50 idiomas.
- Planificacion mediante chain-of-thought: el LM sintetiza metadatos, letras y descripciones para guiar la sintesis.
- Generacion de canciones completas de hasta 10 minutos de duracion.
- Generacion de covers musicales.
- Repintado (repainting) de segmentos de audio.
- Extraccion de pistas (extract) en la variante base.
- Funcionalidad Lego y Complete en la variante base.
- Conversion de voz a BGM (vocal-to-BGM).
- Control estilistico preciso mediante prompts.
- Comprension de audio (nivel medio en LM de 0.6B y 1.7B, fuerte en el de 4B).
- Reescritura de consultas (query rewrite) en todos los LM.
- Copia de melodia (copy melody) con capacidad debil, media y fuerte segun el tamano del LM.

## Casos de uso

- Produccion musical asistida: compositores y productores pueden generar esquemas de cancion completos a partir de descripciones textuales, usando el LM planificador para obtener letras, metadatos y estructura antes de la sintesis con el DiT.
- Generacion rapida de bandas sonoras para videojuegos: la velocidad de inferencia (menos de 2 segundos en A100) permite generar bucles musicales adaptativos en tiempo real durante el desarrollo o incluso en runtime.
- Creacion de contenido para redes sociales: creadores pueden generar musica de fondo libre de royalties para videos, con la garantia de uso comercial que ofrece la licencia MIT y el dataset conforme.
- Edicion y remezcla: las capacidades de cover, repaint y vocal-to-BGM permiten a artistas transformar pistas existentes o reemplazar secciones sin regenerar la cancion completa.
- Prototipado rapido en estudios: los equipos pueden iterar sobre ideas musicales en hardware de consumo (menos de 4 GB de VRAM) antes de comprometer recursos de produccion.
- Localizacion musical multilingue: el soporte de mas de 50 idiomas permite generar canciones con letras en distintos idiomas para mercados internacionales.
- Investigacion en generacion musical: el modelo sirve como base para experimentacion academica gracias a su licencia permisiva y a la disponibilidad de variantes con distintos niveles de fine-tuning.

## Benchmarks y rendimiento

La model card incluye una seccion de evaluacion con una imagen comparativa, pero no se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 4 GB en configuracion optimizada.
- GPU recomendadas: A100 (menos de 2 segundos por cancion completa), RTX 3090 (menos de 10 segundos por cancion completa).
- Cabe en GPU de consumo: si, con menos de 4 GB de VRAM.
- Opciones de despliegue: transformers y diffusers (segun los tags del repositorio); otras opciones no disponibles.
- Latencia y throughput: generacion de cancion completa en menos de 2 segundos en A100 y menos de 10 segundos en RTX 3090; la variante turbo utiliza 8 pasos de inferencia sin CFG.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Velocidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE-Step 1.5 (turbo) | LM 0.6B-4B + DiT | No disponible | <2 s en A100, <10 s en RTX 3090 | MIT | Hugging Face, ModelScope |
| ACE-Step 1.5 (base) | LM 0.6B-4B + DiT | No disponible | 50 pasos, con CFG | MIT | Hugging Face |
| ACE-Step 1.5 (sft) | LM 0.6B-4B + DiT | No disponible | 50 pasos, con CFG | MIT | Hugging Face |

No se dispone de informacion sobre modelos competidores de generacion musical en la documentacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo.
- Riesgo de alucinacion en la generacion de letras y metadatos por parte del LM planificador; no se especifican tasas.
- La longitud de contexto no esta documentada, lo que dificulta planificar prompts largos o composiciones complejas.
- La capacidad de copia de melodia es debil en el LM de 0.6B y media en el de 1.7B; solo el de 4B ofrece capacidad fuerte.
- La comprension de audio es media en los LM de 0.6B y 1.7B, y solo fuerte en el de 4B.
- La variante turbo no soporta CFG (classifier-free guidance), lo que puede limitar el control fino sobre el resultado.
- La variante turbo tiene fine-tunability media, frente a la facilidad de las variantes base y sft.
- Aunque la licencia es MIT y el dataset se declara conforme, el uso comercial de musica generada debe verificarse contra la legislacion aplicable en cada jurisdiccion.
- No se especifican los tipos de cuantizacion soportados, lo que limita la planificacion de despliegues con precision reducida.
- El numero de descargas (23) y likes (0) es muy bajo, lo que sugiere una adopcion temprana y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/oleg162/Ace-Step1.5
- Repositorio oficial en Hugging Face: https://huggingface.co/ACE-Step/Ace-Step1.5
- Coleccion ACE-Step 1.5: https://huggingface.co/collections/ACE-Step/ace-step-15
- Proyecto: https://ace-step.github.io/ace-step-v1.5.github.io/
- ModelScope: https://modelscope.cn/models/ACE-Step/Ace-Step1.5
- Demo en Space: https://huggingface.co/spaces/ACE-Step/Ace-Step-v1.5
- Discord: https://discord.gg/PeWDxrkdj7
- Tech Report: https://arxiv.org/abs/2602.00744
- GitHub: https://github.com/ace-step/ACE-Step-1.5
- Modelo base: https://huggingface.co/ACE-Step/acestep-v15-base
- Modelo SFT: https://huggingface.co/ACE-Step/acestep-v15-sft
