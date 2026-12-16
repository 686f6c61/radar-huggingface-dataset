# sandpies/cleantie-v2Sing-hybrid

## Resumen

CleanTie & HandTie V2 es una familia de checkpoints derivados de MiniMax-H3 en su variante Ref2VA (referencia a vídeo y audio), empaquetados como ficheros únicos para ComfyUI dentro de la librería `diffusion-single-file`. El autor, sandpies, publica tres variantes principales (Handtie-V2-Core, Handtie-V2-NsfwPLUS y SilktieX10Eros-Pure) construidas sobre una "columna vertebral" V2 común que fusiona FL2VA con Singularity V2 e inyecta enrutado dual `b25..49 K` para mejorar el agarre de múltiples referencias, con `adaln_proj` en FP32 y protección `NoTR` del refinador de tokens.

El modelo resuelve la generación conjunta de audio y vídeo en 8 pasos de inferencia (modo turbo) a partir de referencias, con audio estéreo a 32 kHz y soporte multi-voz. Su relevancia práctica radica en que ofrece una jerarquía de cuantizaciones calibradas con captura hessiana U-sigma de 24 ítems y 4 pasadas, que reducen el error de cuantización hasta un NRMSE medio de 0,2859 %–0,2875 % en INT8, permitiendo desplegar el modelo en GPUs de 16-24 GB con ficheros de 14,26 GiB a 21,41 GiB, frente a los 37,54 GiB del maestro BF16.

No se dispone de datos sobre arquitectura interna detallada, número de parámetros, longitud de contexto ni idiomas soportados en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusión derivado de MiniMax-H3 Ref2VA; pipeline `image-to-video` con generación de audio) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16, INT8 MinMaxxed, W6_g16 HQ (W6), W4W6 Compact (W4/W6), GPTQ, convrot |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (etiqueta `other`) |
| Formato de pesos | safetensors (single-file para ComfyUI) |

## Arquitectura y entrenamiento

Los checkpoints se construyen sobre MiniMax-H3 Ref2VA y una "columna vertebral" V2 que combina FL2VA con Singularity V2. Esa columna incorpora enrutado dual inyectado en las capas `b25..49 K` para mejorar la fidelidad con múltiples referencias, proyección `adaln_proj` en FP32 y protección `NoTR` sobre el refinador de tokens. Cada variante aplica una receta de fusión distinta: Handtie-V2-Core usa un trío CoreTrio (10Eros_v1raw_ortho, MysticV5 y S3_filtered con K=0 y NoTR); Handtie-V2-NsfwPLUS amplía el donante Anatomy_V2_Lean; y SilktieX10Eros-Pure combina la columna V2 con 10Eros_Max_raw_v1.0_ref2va sin turbo y un PureTurbo_NoTR único.

La calibración se realiza mediante captura hessiana U-sigma ponderada por sigma, con 24 ítems y 4 pasadas, lo que según el autor produce un NRMSE medio en INT8 de 0,2859 %–0,2875 % frente a BF16, aproximadamente 2,64 veces más limpio que una cuantización INT8 sin datos. Se ofrecen variantes turbo (8 pasos) y unturbo (base para fusiones). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación conjunta de vídeo y audio (audio-vídeo), con audio estéreo a 32 kHz.
- Generación de vídeo a partir de imagen o referencias (`image-to-video`, `ref2va`, `fl2va`).
- Soporte multi-voz y diálogo con múltiples referencias (etiqueta `multi-voice`; benchmark de diálogo a tres voces).
- Control de movimiento y seguimiento de extremidades en escenas de acción rápida.
- Inferencia rápida en 8 pasos (modo turbo) con `lcm` / `beta_57`, `shift_video 12.0` y `shift_audio 3.0`.
- Integración con ComfyUI mediante ficheros únicos de difusión.
- Variantes orientadas a anime y a contenido explícito (etiquetas `anime`, `handtie`, `silktie`, `inktie`, `motiontie`).
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo textual.

## Casos de uso

- Producción de vídeo con audio sincronizado en ComfyUI: el modelo genera vídeo y pista estéreo de 32 kHz en una sola pasada de 8 pasos, lo que permite montar escenas con voz y sonido sin un pipeline de audio separado.
- Diálogo entre varios personajes: la variante Handtie-V2-Core está calibrada para diálogo multi-voz con tres referencias, adecuada para cortos animados o escenas de conversación donde cada personaje mantiene su timbre.
- Animación a partir de referencias de personaje: el enrutado dual `b25..49 K` y la protección `NoTR` buscan mantener la identidad del personaje entre planos cuando se aportan varias imágenes de referencia.
- Escenas de acción con movimiento rápido: Handtie-V2-NsfwPLUS, con el donante Anatomy_V2_Lean, responde mejor al movimiento y a la acción explícita, útil para secuencias de combate o coreografías.
- Acabado mate y natural en piel y texturas: SilktieX10Eros-Pure evita el brillo doble de turbo y está pensado para planos de close-up donde el aspecto de la piel importa.
- Despliegue en equipos de 16 GB: la cuantización W4W6 Compact (14,26 GiB) permite ejecutar el pipeline en GPUs de 16 GB, útil para prototipado en estaciones de trabajo consumer.
- Fusión y ajuste fino de modelos: los checkpoints BF16 unturbo (37,54 GiB) sirven como base para fusiones posteriores o para entrenar LoRA sobre la columna V2.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) por tratarse de un modelo de generación de vídeo y audio. Sí incluye métricas de fidelidad de cuantización frente a BF16 y una tabla cualitativa de escenas de prueba en vídeo.

| Cuantización | Tamaño | VRAM objetivo | NRMSE medio V2 (vs BF16) |
|---|---|---|---|
| INT8 MinMaxxed | 21,41 GiB | 24 GB+ / offload | 0,2859 %–0,2875 % |
| W6_g16 HQ | 19,29 GiB | 24 GB ajustado | 0,5912 %–0,5928 % |
| W4W6 Compact | 14,26 GiB | GPUs de 16 GB | W4 2,07 % / W6 0,74 % |
| BF16 Master (8-Step Turbo) | 37,54 GiB | 48 GB+ | 0,0000 % |
| BF16 Unturbo (base / fusiones) | 37,54 GiB | 48 GB+ | 0,0000 % |

Escenas de prueba SFW evaluadas en las tres variantes (8 pasos, INT8 MinMaxxed, audio y vídeo): diálogo multi-voz a tres referencias y seguimiento de extremidades en combate rápido. No se proporcionan métricas numéricas de calidad de vídeo o audio.

## Requisitos de hardware

- VRAM estimada para inferencia: 14,26 GiB (W4W6 Compact), 19,29 GiB (W6_g16 HQ), 21,41 GiB (INT8 MinMaxxed) y 37,54 GiB (BF16).
- GPUs recomendadas: 48 GB o más (A6000, A100 80 GB, H100) para BF16; 24 GB (RTX 3090, RTX 4090, L4) para INT8 y W6; 16 GB para W4W6 Compact.
- Cabe en GPU consumer: sí, en RTX 4090/3090 con INT8 o W6, y en GPUs de 16 GB con W4W6 Compact; en 24 GB ajustado puede requerir offload.
- Opciones de despliegue: ComfyUI con ficheros `diffusion-single-file`; el resto de backends (vLLM, llama.cpp, Ollama, TGI) no aplican a este tipo de modelo y no están documentados.
- Latencia y throughput: no disponibles; la model card solo indica que la inferencia turbo se realiza en 8 pasos con `lcm` / `beta_57`, `shift_video 12.0` y `shift_audio 3.0`.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño de pesos | Pasos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CleanTie & HandTie V2 (este) | Difusión vídeo+audio Ref2VA | 14,26–37,54 GiB según cuantización | 8 (turbo) | MiniMax-H3 Community | Hugging Face, repo de 1278,2 GB |
| MiniMax-H3 (base) | Difusión vídeo+audio Ref2VA | no disponible | no disponible | MiniMax-H3 Community | Hugging Face (MiniMaxAI/MiniMax-H3) |
| Comfy-Org/MiniMax-H3 | Empaquetado para ComfyUI | no disponible | no disponible | MiniMax-H3 Community | Hugging Face |
| Pika-H3-Flex | Derivado de MiniMax-H3 | no disponible | no disponible | no disponible | Hugging Face (Pika-Labs) |

Los modelos comparables son derivados o empaquetados del mismo MiniMax-H3, por lo que comparten licencia y pipeline; las diferencias documentadas se limitan a la receta de fusión y a la calibración de cuantización de este repositorio.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; el repositorio incluye variantes orientadas a contenido explícito (NsfwPLUS) y etiquetas de anime, lo que condiciona su uso en entornos públicos.
- Riesgo de alucinación: no aplica en el sentido textual, pero no hay métricas objetivas de fidelidad de vídeo o audio publicadas.
- Limitaciones de contexto o idioma: no disponibles; no se especifican idiomas soportados.
- Restricciones de licencia: la licencia MiniMax-H3 Community License Agreement (`other`) impone condiciones propias; debe revisarse antes de cualquier uso comercial.
- Caveats para producción: el repo ocupa 1278,2 GB, por lo que conviene descargar solo los ficheros de la variante y cuantización necesarias; los checkpoints turbo de 8 pasos pueden introducir artefactos de brillo, mitigados en SilktieX10Eros-Pure; las variantes unturbo son base para fusiones y no están pensadas para inferencia directa; el soporte de cuantización está calibrado para ComfyUI y no se garantiza en otros backends.
- No se proporcionan datos de parámetros, contexto ni entrenamiento, lo que limita la evaluación técnica independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sandpies/cleantie-v2Sing-hybrid
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Carpeta Handtie-V2-Core: https://huggingface.co/sandpies/cleantie-v2Sing-hybrid/tree/main/v2/Handtie-V2-Core
- Carpeta Handtie-V2-NsfwPLUS: https://huggingface.co/sandpies/cleantie-v2Sing-hybrid/tree/main/v2/Handtie-V2-NsfwPLUS
- Carpeta SilktieX10Eros-Pure: https://huggingface.co/sandpies/cleantie-v2Sing-hybrid/tree/main/v2/SilktieX10Eros-Pure
- Carpeta Handtie-V2-Spine: https://huggingface.co/sandpies/cleantie-v2Sing-hybrid/tree/main/v2/Handtie-V2-Spine
- Vídeos de benchmark SFW: https://huggingface.co/sandpies/cleantie-v2Sing-hybrid/tree/main/v2/benchmarks
