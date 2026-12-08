# sandpies/cleantie-v2Sing-hybrid

## Resumen

CleanTie v2Sing Hybrid es una familia de checkpoints derivados de MiniMax-H3 Ref2VA, publicada por el usuario sandpies en Hugging Face, orientada a la generacion de video con audio sincronizado (audio-video generation) dentro de ComfyUI. No se trata de un modelo de lenguaje, sino de un conjunto de pesos de difusion empaquetados como single-file para el pipeline image-to-video, con el turbo de 8 pasos y una atencion INT8 de 52 capas ya integrados en los pesos. El objetivo practico es ofrecer variantes especializadas ("spines") segun el caso de uso: CleanTie para 1-2 voces y uso diario, HeavyRef para 3 o mas voces concurrentes, y ramas derivadas como SilkTie, HandTie, MotionTie e InkTie para multiples referencias, anatomia, movimiento o anime 2D.

La familia se construye sobre dos espinas podadas de aproximadamente 21 GiB cada una: la Track A parte de una mezcla de FL2VA y SingV2, mientras que la Track B se rebasa sobre Ref2VA puro sin FL2VA. Todos los checkpoints comparten el mismo tamano de fichero (entre 20,96 y 21,05 GiB en INT8 MinMaxxed), lo que facilita el intercambio segun la VRAM disponible. El repositorio completo ocupa 819 GB e incluye variantes BF16, INT8, W6A8 y W4/W6 compactas.

La relevancia actual radica en que resuelve un problema concreto de produccion: generar clips cortos con multiples personajes y voces clonadas de forma concurrente, manteniendo coherencia de referencia (hasta 3-4 imagenes de referencia y 3 voces simultaneas en las variantes RefPlus y HeavyRef), y todo ello con requisitos de VRAM que bajan hasta 16 GB en las compilaciones compactas. La licencia es la MiniMax-H3 Community License Agreement, no una licencia open source estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion (MiniMax-H3 Ref2VA), single-file para ComfyUI, con atencion INT8 de 52 capas y turbo de 8 pasos integrado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de video, no de texto) |
| Tipos de cuantizacion | BF16, INT8 (MinMaxxed), W6A8 (g16 HQ), W4/W6 Compact, GPTQ |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (license: other) |
| Formato de pesos | safetensors (diffusion-single-file) |
| Tamano del repo | 819,0 GB |
| Tamano por checkpoint (INT8) | 20,96-21,05 GiB |
| Resolucion de demo | 1024x576, 15 s, 8 pasos |
| Pasos de inferencia | 8 (turbo integrado en FP32) |
| Sampler recomendado | dpmpp_2m (10/3) o lcm (12/3) + beta_57 |
| Flow shift | shift_video 10,0-12,0 / shift_audio 3,0 |
| Modelos base | MiniMaxAI/MiniMax-H3, Comfy-Org/MiniMax-H3, WarmBloodAban/Minimax-h3_Singularity, Pika-Labs/Pika-H3-Flex, ZhengmingYu/DMAD, TenStrip/10Eros-Max |
| Descargas | 26.859 |
| Likes | 31 |

## Arquitectura y entrenamiento

La familia se apoya en MiniMax-H3 Ref2VA, un modelo de difusion para generacion de video con audio. El autor no describe la arquitectura interna del modelo base (numero de bloques, tipo de atencion o diseno del VAE), por lo que los detalles estructurales mas alla de lo indicado quedan como no disponibles. Lo que si documenta es el proceso de derivacion: dos espinas podadas de aproximadamente 21 GiB, una construida sobre una mezcla de FL2VA y SingV2 (Track A) y otra rebasada ortogonalmente sobre Ref2VA puro sin FL2VA (Track B, HeavyRef). Sobre esas espinas se aplican refinamientos especificos por variante: correccion ortogonal con 10Eros en SilkTie, ajuste anatomico en HandTie, audio anulado empiricamente en MotionTie, y CWB Anime v1 en InkTie.

El turbo de 8 pasos y la atencion INT8 de 52 capas estan horneados en los pesos, lo que evita apilar LoRAs adicionales de turbo. El autor advierte explicitamente de no doble-apilar PureTurbo, PureTurbo_Ref2VA_PikaHD_NoTR ni motiontie_8step_turbo_sep_fro99, ni una segunda pila anatomica sobre HeavyRef HandTie, HandTie, SilkTie, InkTie o MotionTie, ni sandpies_cwb_anime_v1 sobre InkTie. La variante HandTie RefPlus incorpora desbloqueo de K/TR/Cond y AdaLN en FP32, lo que le permite manejar 3-4 imagenes de referencia y bloqueo de 3 voces. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; estos datos no estan disponibles.

## Capacidades

- Generacion de video image-to-video con audio sincronizado, en clips de hasta 15 segundos a 1024x576 en la demo publicada.
- Generacion de audio con multiples voces clonadas concurrentes: hasta 3 voces simultaneas con etiquetas de audio tipo `<Audio 1>`, `<Audio 2>`, `<Audio 3>` en HeavyRef HandTie.
- Soporte de multiples imagenes de referencia (multi-RefMod): 3-4 imagenes de referencia y 3 hojas de personaje en HandTie RefPlus y SilkTie.
- Coherencia de identidad y anatomia en primer plano y planos cercanos, con variantes especificas para anatomia (HandTie, HandTie RefPlus) y movimiento (MotionTie).
- Conversion real-a-anime y anatomia 2D en estilo cel para la variante InkTie.
- Especulares suaves de piel y referencias pesadas de imagen en SilkTie.
- Inferencia en 8 pasos con turbo integrado, sin necesidad de LoRAs adicionales.
- Integracion con ComfyUI mediante el nodo de difusion single-file y samplers dpmpp_2m, lcm o euler.
- No se documentan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso, al no ser un modelo de lenguaje.

## Casos de uso

- Produccion de videoclips musicales con 1-2 voces: CleanTie actua como caballo de batalla diario para MVs y lienzos limpios de LoRA, generando clips con audio sincronizado en 8 pasos y 20,96 GiB de VRAM.
- Escenas con 3 o mas personajes hablando a la vez: HeavyRef HandTie permite mantener tres voces clonadas concurrentes con etiquetas de audio separadas, adecuado para dialogos de grupo o podcasts animados.
- Fichas de personaje y referencias multiples: HandTie RefPlus admite 3-4 imagenes de referencia y bloqueo de 3 voces, util para series con personajes recurrentes que deben mantener identidad entre episodios.
- Anime 2D de cel: InkTie convierte referencias reales a estilo anime y resuelve anatomia 2D, pensado para cortos de animacion o aperturas de serie.
- Planos cercanos y anatomia en produccion: MotionTie y HandTie ofrecen mayor nitidez en close-ups y mejor regeneracion a 2K, utiles en publicidad o moda donde la anatomia es critica.
- Iteracion rapida en GPU de 16-24 GB: las compilaciones W6 g16 HQ (18,39-19,20 GiB) y W4/W6 Compact (14,17 GiB) permiten prototipar en RTX 4090 o GPUs de 16 GB antes de escalar a un A100 de 32 GB.
- Integracion en pipelines de ComfyUI: el formato single-file y los samplers documentados facilitan automatizar la generacion por lotes mediante el repo ComfyUI-Hand-Tie-Clips del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta una aceleracion relativa de 1,9x-2,8x frente a BF16 en caliente, atribuida al turbo de 8 pasos y a la atencion INT8 de 52 capas integrada.

## Requisitos de hardware

- VRAM estimada: 20,96-21,05 GiB para INT8 MinMaxxed (recomendado en GPUs de 32 GB); 18,39-19,20 GiB para W6 g16 HQ (GPUs de 24 GB); 14,17 GiB para W4/W6 Compact (GPUs de 16 GB).
- GPU recomendadas: A100 de 32 GB o superior para INT8 MinMaxxed con maxima fidelidad; RTX 4090 (24 GB) para W6 g16 HQ; GPUs de 16 GB para las compilaciones compactas.
- Cabe en GPU de consumo: si, en RTX 4090 con W6 g16 HQ y en GPUs de 16 GB con W4/W6 Compact.
- Opciones de despliegue: ComfyUI con el nodo diffusion-single-file; samplers dpmpp_2m, lcm o euler; scheduler beta_57. No se documentan vLLM, llama.cpp, Ollama ni TGI por tratarse de un modelo de difusion de video.
- Latencia y throughput: no disponibles de forma absoluta; solo la aceleracion relativa de 1,9x-2,8x frente a BF16 indicada por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CleanTie v2Sing Hybrid (esta ficha) | no disponible | no aplica | 8 pasos, 1,9x-2,8x vs BF16 | MiniMax-H3 Community License | Hugging Face, 26.859 descargas |
| MiniMaxAI/MiniMax-H3 (base) | no disponible | no aplica | no disponible | MiniMax-H3 Community License | Hugging Face |
| Pika-Labs/Pika-H3-Flex | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| WarmBloodAban/Minimax-h3_Singularity | no disponible | no aplica | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a la relacion de dependencia (todos son modelos base o derivados de MiniMax-H3) y a la licencia.

## Limitaciones y advertencias

- Licencia MiniMax-H3 Community License Agreement: no es una licencia open source estandar; es imprescindible revisar sus terminos antes de cualquier uso comercial.
- Riesgo de alucinacion visual y auditiva: como modelo de difusion, puede generar artefactos anatomicos, incoherencias entre fotogramas o voces que no correspondan a las referencias.
- No apto para doble-apilamiento de LoRAs: el turbo de 8 pasos ya esta integrado en FP32; apilar PureTurbo, PureTurbo_Ref2VA_PikaHD_NoTR, motiontie_8step_turbo_sep_fro99 o sandpies_cwb_anime_v1 sobre InkTie degrada el resultado.
- Restricciones de sampler: evitar euler 12/3 y res_multistep/simple en HandTie RefPlus.
- Limitacion de voces: CleanTie esta pensado para 1-2 voces; para 3 o mas es necesario cambiar a la espina HeavyRef.
- Idioma: no se especifican idiomas soportados; la generacion de audio esta ligada a las voces clonadas de referencia, no a un catalogo linguistico declarado.
- Tamano del repo: 819 GB en total, lo que exige planificar el almacenamiento y descargar unicamente el checkpoint necesario.
- Sesgos conocidos: no documentados por el autor; no disponibles.
- Fecha de creacion y actualizacion (2026) coherente con el ecosistema MiniMax-H3, pero sin garantia de mantenimiento futuro por parte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/sandpies/cleantie-v2Sing-hybrid
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Repo ComfyUI-Hand-Tie-Clips: https://github.com/sandpies/ComfyUI-Hand-Tie-Clips
- Demo HeavyRef 3 voces: https://huggingface.co/sandpies/cleantie-v2Sing-hybrid/resolve/main/benchmarks/ct_heavyref_3voice_showcase.mp4
- Modelo base Comfy-Org/MiniMax-H3: https://huggingface.co/Comfy-Org/MiniMax-H3
- Modelo base WarmBloodAban/Minimax-h3_Singularity: https://huggingface.co/WarmBloodAban/Minimax-h3_Singularity
- Modelo base Pika-Labs/Pika-H3-Flex: https://huggingface.co/Pika-Labs/Pika-H3-Flex
- Modelo base ZhengmingYu/DMAD: https://huggingface.co/ZhengmingYu/DMAD
- Modelo base TenStrip/10Eros-Max: https://huggingface.co/TenStrip/10Eros-Max
