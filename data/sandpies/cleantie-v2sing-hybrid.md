# sandpies/cleantie-v2Sing-hybrid

## Resumen

CleanTie V2Sing Hybrid es una familia de checkpoints de difusion para generacion de video con audio, derivada de MiniMax-H3 Ref2VA y empaquetada como ficheros unicos para ComfyUI. La desarrolla el usuario sandpies y se distribuye bajo la licencia comunitaria de MiniMax-H3. Resuelve un problema muy concreto: convertir el modelo base en variantes de 8 pasos con atencion INT8 ya integrada, de modo que se pueda generar video con audio y multiples voces clonadas en GPUs de consumo, sin apilar LoRAs adicionales.

El repositorio no es un modelo unico sino una familia organizada en dos espinas (spines) podadas de aproximadamente 21 GiB: CleanTie, pensada para 1-2 voces, movimiento y anime 2D, y HeavyRef, especializada en 3 o mas voces concurrentes. Cada checkpoint incorpora el turbo de 8 pasos en FP32 y una atencion INT8 de 52 vias, lo que el autor cifra en una aceleracion de 1,9x a 2,8x frente a BF16 en caliente.

La relevancia actual esta en el pipeline image-to-video con audio sincronizado y referencia de personajes (Ref2VA), una modalidad que hasta hace poco requeria infraestructura de datacenter. El repo ocupa 715,8 GB por acumulacion de variantes, pero cada fichero individual ronda los 21 GiB en INT8, lo que lo situa al alcance de GPUs de 24-32 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion derivado de MiniMax-H3 Ref2VA (video + audio), con atencion INT8 de 52 vias integrada |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, INT8, W6A8 (GPTQ), W4/W6 compact, ConvRot |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (other) |
| Formato de pesos | safetensors (diffusion-single-file) |

## Arquitectura y entrenamiento

La familia parte de MiniMax-H3 en su variante Ref2VA (referencia a video y audio), un modelo de difusion para generacion conjunta de video y audio. Sobre esa base, el autor ha construido dos espinas podadas: la Track A combina FL2VA con SingV2 y sirve de punto de partida para CleanTie, SilkTie, HandTie, MotionTie e InkTie; la Track B parte de Ref2VA con SingV2 reequilibrado ortogonalmente y sin FL2VA, y da lugar a HeavyRef y HeavyRef HandTie. Los checkpoints derivan tambien de otros modelos comunitarios como WarmBloodAban/Minimax-h3_Singularity, Pika-Labs/Pika-H3-Flex, ZhengmingYu/DMAD y TenStrip/10Eros-Max.

La innovacion principal es la integracion del turbo de 8 pasos en FP32 y de la atencion INT8 (comfy_kitchen_int8, 52 vias) directamente en los pesos, lo que elimina la necesidad de cargar LoRAs de turbo o de anatomia por separado. El autor advierte explicitamente de no apilar PureTurbo, PureTurbo_Ref2VA_PikaHD_NoTR ni sandpies_cwb_anime_v1 sobre estos checkpoints. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de video a partir de imagen (image-to-video) con audio sincronizado.
- Generacion de audio con multiples voces clonadas concurrentes: HeavyRef HandTie soporta `<Audio 1>`, `<Audio 2>` y `<Audio 3>` simultaneas.
- Referencia de personajes y objetos mediante tokens `<Picture>` y RefMod, incluyendo escenarios multi-hoja (hasta tres hojas de referencia en SilkTie).
- Generacion en 8 pasos con sampler lcm o euler y scheduler beta_57.
- Estilizacion anime 2D cel mediante la variante InkTie, con conversion real-a-anime.
- Control de anatomia y movimiento corporal a traves de las variantes HandTie y MotionTie.
- Atencion dispersa H3SLAAttention con `protect_audio=True` para preservar tokens de audio y audio de referencia.
- Cadenas de video de formato largo mediante la extension ComfyUI-Hand-Tie-Clips.
- No se documentan capacidades de tool calling, agentes ni razonamiento textual, al tratarse de un modelo generativo audiovisual.

## Casos de uso

- Produccion de videoclips musicales con 1-2 voces: CleanTie permite generar tomas de 1024x576 con audio integrado en 8 pasos, adecuado para iterar rapido sobre storyboards cantados.
- Series de animacion 2D: InkTie convierte referencias reales en personajes de cel anime y mantiene coherencia de anatomia 2D entre planos, util para pilotos y cortinillas.
- Dialogos con tres personajes simultaneos: HeavyRef HandTie mantiene tres hojas de personaje, una de localizacion y tres voces clonadas distintas en una sola generacion de 15 segundos, pensado para escenas de conversacion coral.
- Prototipado de anuncios con personajes recurrentes: SilkTie admite multiples hojas `<Picture>` y RefMod pesado, lo que facilita swaps de producto y de vestuario manteniendo la identidad del personaje.
- Previsualizacion de animatica con audio: MotionTie prioriza movimiento y primeros planos con anatomia mas limpia, util para validar encuadres antes de render final.
- Extension a formato largo: mediante ComfyUI-Hand-Tie-Clips se pueden encadenar clips de 15 segundos para secuencias narrativas mas extensas, manteniendo el estilo entre tomas.
- Flujos de trabajo en ComfyUI para estudios pequenos: al caber en GPUs de 24-32 GB, un equipo de dos o tres personas puede generar contenido audiovisual sin infraestructura cloud dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta una aceleracion relativa de 1,9x a 2,8x frente a BF16 en caliente, sin cifras absolutas de FVD, CLIP score ni metricas de sincronizacion audio-video.

## Requisitos de hardware

- VRAM estimada: 32 GB para los checkpoints INT8 MinMaxxed (20,96-21,05 GiB); 24 GB para las variantes W6 g16 HQ (18,39-19,20 GiB); 16 GB para W4/W6 Compact (14,17 GiB).
- GPU recomendadas: tarjetas de 32 GB (por ejemplo RTX 5090 o A100 40 GB) para INT8 MinMaxxed; RTX 4090 de 24 GB para W6 g16 HQ; GPUs de 16 GB para W4/W6 Compact.
- Cabe en GPU de consumo con las variantes W6 y W4; los checkpoints INT8 de maxima fidelidad requieren 32 GB.
- Despliegue: ComfyUI con comfy-kitchen >= 0.2.41, necesario para los pesos ConvRot y la atencion INT8 integrada. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en cifras absolutas; solo la aceleracion relativa de 1,9x-2,8x frente a BF16.
- Configuracion de referencia del demo: 1024x576, 15 s, 8 pasos, lcm + beta_57, shift 12.0 / 3.0, H3SLAAttention 0.50 con protect_audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CleanTie V2Sing Hybrid | no disponible | no disponible | Video + audio Ref2VA, 8 pasos, INT8 | minimax-h3-community-license-agreement | Hugging Face, 17.206 descargas |
| MiniMax-H3 (base) | no disponible | no disponible | Video + audio Ref2VA/FL2VA | minimax-h3-community-license-agreement | Hugging Face |
| Pika-H3-Flex | no disponible | no disponible | Variante comunitaria derivada de H3 | no disponible | Hugging Face |
| WarmBloodAban/Minimax-h3_Singularity | no disponible | no disponible | Variante comunitaria derivada de H3 | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No se deben apilar LoRAs de turbo (PureTurbo, PureTurbo_Ref2VA_PikaHD_NoTR, motiontie_8step_turbo_sep_fro99) ni stacks de anatomia adicionales sobre estos checkpoints, ya integrados en los pesos.
- Tampoco debe apilarse sandpies_cwb_anime_v1 sobre InkTie.
- La licencia minimax-h3-community-license-agreement impone condiciones especificas para uso comercial; es necesario revisar el texto completo antes de desplegar en produccion.
- El repositorio pesa 715,8 GB por acumulacion de variantes; conviene descargar solo el fichero necesario.
- Riesgo de alucinacion visual y de artefactos en anatomia, movimiento o sincronizacion labial, especialmente en las variantes compactas W4.
- No se documentan sesgos conocidos ni cobertura idiomatica del audio generado.
- Requiere una version concreta de comfy-kitchen (>= 0.2.41); versiones anteriores no cargaran los pesos ConvRot ni la atencion INT8.
- El modelo esta orientado a generacion audiovisual, no a tareas de texto, razonamiento o codigo.

## Enlaces

- Hugging Face: https://huggingface.co/sandpies/cleantie-v2Sing-hybrid
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Modelo base Comfy-Org: https://huggingface.co/Comfy-Org/MiniMax-H3
- WarmBloodAban/Minimax-h3_Singularity: https://huggingface.co/WarmBloodAban/Minimax-h3_Singularity
- Pika-Labs/Pika-H3-Flex: https://huggingface.co/Pika-Labs/Pika-H3-Flex
- ZhengmingYu/DMAD: https://huggingface.co/ZhengmingYu/DMAD
- TenStrip/10Eros-Max: https://huggingface.co/TenStrip/10Eros-Max
- Repositorio ComfyUI-Hand-Tie-Clips: https://github.com/sandpies/ComfyUI-Hand-Tie-Clips
