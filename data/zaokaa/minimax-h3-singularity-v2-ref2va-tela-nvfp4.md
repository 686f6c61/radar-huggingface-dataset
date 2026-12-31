# Zaokaa/minimax-h3-singularity-v2-ref2va-tela-nvfp4

## Resumen

MiniMax-H3 Singularity V2 Ref2VA NVFP4 es un checkpoint cuantizado en formato NVFP4 del merge comunitario `Minimax-h3_Singularity_ref2va_v2_pruned_int8`, derivado a su vez del modelo base `MiniMaxAI/MiniMax-H3`. Lo publica el usuario Zaokaa y está pensado para generación de vídeo y audio-vídeo (pipeline Ref2VA, es decir, referencia a vídeo-audio) mediante la herramienta de cuantización `tela` en su versión 0.6.3 (ABI v5).

El artefacto ocupa 12,8 GB en un único fichero safetensors autocontenido, con 50 bloques cuantizados íntegramente a NVFP4 (grupo de 16, escalas `F8_E4M3`, SVD de rango 32 y GPTQ con Hessianos) y sin ningún bloque retenido en INT8. Se presenta como la build de control frente a `Zaokaa/minimax-h3-singularity-v3-ref2va-tela-nvfp4`, que sí necesita excepciones INT8.

Su relevancia es acotada pero específica: demuestra que el pipeline de cuantización NVFP4 de `tela` completa en una sola pasada sobre este merge comunitario, y sirve como referencia reproducible para quien quiera ejecutar generación audio-vídeo de MiniMax-H3 en GPUs de consumo con motores compatibles con `tela`. No es un modelo de propósito general ni un formato estándar (no es GGUF ni carga en los loaders nativos de ComfyUI).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) para generación de vídeo y audio; VAE de vídeo y codificador de texto externos (`minimax_h3_video_vae_*`, `qwen3vl_32b_*`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (grupo 16, escalas `F8_E4M3`, SVD rango 32, Hessian-GPTQ); 50 bloques NVFP4, 0 INT8; cuantización opcional en runtime de texto y decodificador VAE de vídeo a INT8 |
| Idiomas soportados | no disponible |
| Licencia | MiniMax H3 Community License Agreement (`minimax-h3-community-license`, etiqueta `other`) |
| Formato de pesos | safetensors autocontenido para `tela` (12.827.374.632 bytes, SHA-256 `4e84a8e1849c5d32dc4603a8e6073b216e3fdb1131523439a2009bfa32a664e1`) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización, no un entrenamiento nuevo. El modelo subyacente es un DiT de difusión para generación conjunta de vídeo y audio, en la variante Ref2VA (referencia a vídeo-audio). La cuantización se realizó con `tela 0.6.3 (abi v5)` usando el comando `tela quantize --format nvfp4 --av-lambda 0.35`, con calibración `hessian_nvfp4_schur_r32_v2`, escalas de activación `hessian_av`, búsqueda de escalas de peso `awq_4over6`, SVD de rango 32 y sin Hadamard. El parámetro `av-lambda` se mantiene en 0,35 (valor por defecto).

La captura de Hessianos se hizo sobre las 64/64 clips del corpus público `sfumato-ai/tela-calibration-suite` (familia `minimax-h3`), con mezcla de modos: `t2va` 22, `ref2va` 15, `ref2va_guide` 12, `fl2va` 6, `ref2va_audio` 5 e `i2va` 4. La captura se ejecutó con el LoRA `pika_h3_flex_ref2va_v1_bf16.safetensors:1.0:branch` adjunto y un calendario explícito de 3 pasos (knots). Todos los bloques Hessianos resultaron definidos positivos sobre esta base, por lo que la receta por defecto terminó en una sola pasada sin excepciones; según el autor, eso convierte a esta build en un control útil frente a la V3, cuya excepción INT8 sería propiedad del acondicionamiento de su base y no del corpus ni de la receta.

## Capacidades

- Generación de vídeo a partir de texto (`t2va`), con audio generado (`--audio generate`).
- Generación condicionada por referencia vídeo-audio (`ref2va`), incluyendo variantes con guía (`ref2va_guide`) y con audio de referencia (`ref2va_audio`).
- Generación a partir de primer fotograma (`fl2va`) y de imagen (`i2va`).
- Soporte de LoRA en la ruta Ref2VA (probado con `pika_h3_flex_ref2va_v1_bf16.safetensors`).
- Control de calendario de pasos mediante knots explícitos (`--knots`), CFG configurable y modo `--spark`.
- Resoluciones y número de fotogramas configurables (ejemplo del autor: 1312x736, 362 fotogramas).
- No dispone de tool calling, razonamiento multi-paso ni capacidades de chat: es un modelo generativo de medios, no un LLM.

## Casos de uso

- Generación de clips con audio sincronizado: el modelo produce vídeo y pista de audio en la misma pasada, lo que evita pipelines separados de doblaje o foley para piezas cortas.
- Vídeo con referencia visual y sonora (Ref2VA): dado un clip o una imagen de referencia más una pista de audio, se puede condicionar la generación para mantener identidad de personaje o coherencia de estilo entre tomas.
- Prototipado de storyboards animados: con `fl2va` o `i2va` se parte de un fotograma clave y se generan movimientos de cámara para validar una secuencia antes de producción.
- Publicación en redes con resolución 1312x736 y ~362 fotogramas: el tamaño del checkpoint (12,8 GB) y el pico de VRAM estimado (~14,8 GiB en la build hermana) permiten renderizar en una RTX 5070 Ti de 16 GB, dentro de un flujo de trabajo de escritorio.
- Integración en pipelines de postproducción con LoRA: el autor documenta el uso de un LoRA de la familia `pika_h3_flex_ref2va` para ajustar el estilo de la generación sin reentrenar el modelo base.
- Evaluación comparativa de recetas de cuantización: al ser la build de control sin bloques INT8, sirve para medir el impacto de NVFP4 puro frente a recetas mixtas (como la V3) sobre la misma base.
- Normalización de audio para entrega: el propio autor advierte de que el nivel de audio puede variar entre recetas y recomienda aplicar `loudnorm=I=-16:TP=-1.5` en la cadena de entrega.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor solo reporta cifras de ejecución de la build hermana V3, no de este fichero: `resident 20/50`, pico de 14,82 GiB y 347 s a 1312x736 con 362 fotogramas sobre una RTX 5070 Ti de 16 GB. Indica que este fichero es 163 MB más pequeño y carece de bloque de excepción INT8, por lo que espera cifras del mismo orden, pero lo califica explícitamente como estimación y no como medición.

## Requisitos de hardware

- VRAM estimada para inferencia: del orden de 14,8 GiB de pico según la medición de la build V3 con la misma receta; no medida para este fichero.
- GPU recomendadas: RTX 5070 Ti de 16 GB (medición del autor sobre la V3); GPUs con 16 GB o más de VRAM en general. No hay datos para A100, H100 ni otras.
- ¿Cabe en GPU de consumo? Sí, con 16 GB de VRAM según la estimación anterior, siempre que el motor sea `tela`.
- Opciones de despliegue: exclusivamente `tela` (v0.6.x, ABI v5) mediante `tela render`. No es compatible con los loaders nativos de ComfyUI, no es GGUF y no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (son motores de LLM, no aplicables a un DiT de difusión).
- Latencia y throughput estimados: 347 s por clip de 1312x736 y 362 fotogramas en RTX 5070 Ti 16 GB (cifra de la V3, no de este fichero).
- Dependencias externas: VAE de vídeo y codificador de texto se cargan desde las raíces de modelo de `tela` (`minimax_h3_video_vae_*`, `qwen3vl_32b_*`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Zaokaa/minimax-h3-singularity-v2-ref2va-tela-nvfp4 (este) | no disponible | no disponible | safetensors NVFP4 para `tela` | MiniMax H3 Community License | 50 bloques NVFP4, 0 INT8; 12,8 GB; build de control |
| Zaokaa/minimax-h3-singularity-v3-ref2va-tela-nvfp4 | no disponible | no disponible | safetensors NVFP4 para `tela` | MiniMax H3 Community License | Misma receta con bloques retenidos en INT8; 163 MB mayor; mediciones de VRAM y tiempo publicadas |
| WarmBloodAban/Minimax-h3_Singularity | no disponible | no disponible | safetensors INT8 pruned (base, 20,97 GB) | Apache-2.0 para sus propios ficheros | Merge comunitario del que deriva este checkpoint |
| sfumato-ai/MiniMax-H3-Singularity | no disponible | no disponible | no disponible | no disponible | Build oficial basada en v1.3; el autor indica que no está relacionada con esta |
| MiniMaxAI/MiniMax-H3 | no disponible | no disponible | no disponible | MiniMax H3 Community License | Modelo base original |

## Limitaciones y advertencias

- Pesos exclusivos de `tela`; motor en fase beta (v0.6.x) y ABI v5, por lo que la compatibilidad futura no está garantizada.
- No es GGUF y no carga en los loaders nativos de ComfyUI; requiere `tela`.
- Calibrado únicamente para la ruta Ref2VA con LoRA; otros emparejamientos de LoRA no han sido probados.
- El nivel de audio puede desplazarse entre recetas de cuantización; el autor recomienda normalizar en entrega con `loudnorm=I=-16:TP=-1.5`.
- Solo incluye el DiT: el VAE de vídeo y el codificador de texto deben obtenerse por separado desde las raíces de modelo de `tela`.
- Las cifras de VRAM y tiempo publicadas corresponden a la build V3, no a este fichero; tratarlas como estimación.
- Licencia MiniMax H3 Community License: es un derivado de modelo y hay que revisar `LICENSE` y `NOTICE` antes de cualquier uso comercial.
- El registro de build público es una reconstrucción de la línea de comandos a partir del script, según reconoce el propio autor; el registro privado original contenía una descripción manuscrita distinta.
- Riesgo de alucinación y sesgos: no hay datos publicados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Zaokaa/minimax-h3-singularity-v2-ref2va-tela-nvfp4
- Build hermana V3: https://huggingface.co/Zaokaa/minimax-h3-singularity-v3-ref2va-tela-nvfp4
- Base comunitaria: https://huggingface.co/WarmBloodAban/Minimax-h3_Singularity
- Modelo base original: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Build oficial no relacionada: https://huggingface.co/sfumato-ai/MiniMax-H3-Singularity
- Corpus de calibración: https://huggingface.co/datasets/sfumato-ai/tela-calibration-suite
- Herramienta `tela`: https://github.com/sfumato-ai/tela
