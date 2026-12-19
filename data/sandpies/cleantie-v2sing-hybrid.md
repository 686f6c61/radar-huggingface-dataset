# sandpies/cleantie-v2Sing-hybrid

## Resumen

`sandpies/cleantie-v2Sing-hybrid` es una coleccion de checkpoints derivados de MiniMax-H3 en su variante Ref2VA, empaquetados como ficheros unicos (`diffusion-single-file`) para su uso directo en ComfyUI. El autor, sandpies, publica una familia de modelos de generacion de audio y video a partir de imagen y referencias (pipeline `image-to-video`), con tres lineas principales en la serie V2: `Handtie-V2-Core`, `Handtie-V2-NsfwPLUS` y `SilktieX10Eros-Pure`.

El modelo base es MiniMax-H3, sobre el que se aplican fusiones de pesos y ajustes LoRA procedentes de varios modelos derivados (entre ellos `WarmBloodAban/Minimax-h3_Singularity`, `Pika-Labs/Pika-H3-Flex`, `ZhengmingYu/DMAD` y `TenStrip/10Eros-Max`). La propuesta tecnica de la serie V2 es una "espina dorsal" dual-K con enrutado inyectado en las capas `b25..49 K`, `adaln_proj` en FP32 y proteccion `NoTR` del refinador de tokens, calibrada mediante captura hessiana con ponderacion sigma en forma de U de 24 elementos y 4 pasadas.

La relevancia practica del repositorio esta en la oferta de cuantizaciones agresivas con metricas de error publicadas: INT8 MinMaxxed (21,41 GiB, NRMSE medio 0,2859–0,2875 %), W6_g16 HQ (19,29 GiB), W4W6 Compact (14,26 GiB, apto para GPU de 16 GB) y BF16 (37,54 GiB). El repositorio completo ocupa 1.341,5 GB y acumula 62.978 descargas y 42 likes. La licencia es la MiniMax-H3 Community License Agreement, no una licencia permisiva estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para generacion conjunta de audio y video (Ref2VA / FL2VA) sobre MiniMax-H3; sin detalles de backbone en la informacion disponible |
| Parametros totales | No disponible de forma explicita; inferible del tamano BF16 (37,54 GiB por checkpoint), pero no confirmado por el autor |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (no aplica en el sentido habitual de LLM; no se especifica duracion maxima de clip) |
| Tipos de cuantizacion | BF16, INT8 (MinMaxxed, calibrado con Hessian), W6_g16 (HQ), W4W6 Compact (W4 y W6 combinados), GPTQ, convrot; cuantizacion en 8 pasos "turbo" |
| Idiomas soportados | No disponibles (el modelo es de audio y video; no se detalla cobertura de idiomas de audio) |
| Licencia | MiniMax-H3 Community License Agreement (`other`) |
| Formato de pesos | Safetensors en fichero unico (`diffusion-single-file`), compatible con ComfyUI; tambien LoRA |

## Arquitectura y entrenamiento

El modelo es un derivado de fusion de MiniMax-H3 Ref2VA, una arquitectura de difusion que genera video y audio de forma conjunta condicionada por imagen y referencias. La serie V2 introduce lo que el autor denomina "V2 Spine": una combinacion `FL2VA x Singularity V2` con enrutado dual-K inyectado en las capas `b25..49 K` para mejorar el agarre de multiples referencias, proyeccion `adaln_proj` en FP32 y una proteccion `NoTR` sobre el refinador de tokens. Sobre esa espina se aplican donantes de pesos y LoRA (por ejemplo `10Eros_v1raw_ortho`, `MysticV5`, `S3_filtered` y `Anatomy_V2_Lean`) para ajustar el comportamiento de movimiento, anatomia y textura.

El entrenamiento o calibracion relevante documentado es el proceso de cuantizacion: captura hessiana ponderada por sigma en forma de U con 24 elementos y 4 pasadas, que produce los checkpoints INT8 con un NRMSE medio de 0,2859–0,2875 % sobre el conjunto de calibracion `H_train`. En una validacion fuera de muestra (`H_val`, 4 escenas neutrales SFW), el INT8 calibrado reduce el error medio de activacion de 0,7600 % (INT8 ingenuo) a 0,4614 %, es decir, un 39,28 % menos, con la peor capa pasando de 1,2104 % a 0,9765 %. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; al tratarse de un modelo de difusion, esos terminos no aplican en su sentido habitual.

## Capacidades

- Generacion conjunta de audio y video a partir de imagen y referencias (`ref2va`, `fl2va`), con audio estereo a 32 kHz segun la model card.
- Inferencia en 8 pasos en modo turbo (`lcm` / `beta_57`, `shift_video 12.0`, `shift_audio 3.0`).
- Soporte de multiples referencias ("multi-ref grip") mediante el enrutado dual-K de la espina V2.
- Control de movimiento y anatomia ajustable segun la variante elegida (Core, NsfwPLUS, SilktieX10Eros-Pure).
- Estilo anime y ajuste de textura de piel (la variante Pure busca acabar con el "doble turbo" y obtener piel mate natural).
- Soporte de LoRA y de fusion de pesos para crear derivados.
- Compatibilidad con ComfyUI como fichero unico de difusion.
- No disponible: soporte de tool calling, agentes, razonamiento multi-paso o capacidades de LLM; el modelo no es un modelo de lenguaje.

## Casos de uso

- Generacion de clips animados con audio sincronizado en ComfyUI: el modelo produce video y audio estereo de 32 kHz en 8 pasos, lo que permite iterar rapido en flujos de trabajo de animacion o storyboard.
- Creacion de contenido con multiples personajes o referencias: el enrutado dual-K de la espina V2 esta disenado para mantener la fidelidad de varias referencias simultaneas, util en escenas con dos o mas sujetos.
- Prototipado de video para produccion audiovisual: la variante INT8 MinMaxxed (21,41 GiB) cabe en GPU de 24 GB con offload y ofrece un error de cuantizacion inferior al 0,3 % respecto a BF16, adecuada para previsualizaciones fieles.
- Despliegue en estaciones de trabajo con GPU de 16 GB: la variante W4W6 Compact (14,26 GiB) permite ejecutar el modelo en tarjetas consumer de gama alta sin renunciar por completo a la calidad (W6 con 0,74 % de NRMSE).
- Ajuste fino de estilo mediante LoRA: el repositorio incluye y soporta LoRA, de modo que un estudio puede entrenar adaptadores para un estilo concreto sobre la espina V2 sin reentrenar el modelo completo.
- Investigacion sobre cuantizacion de modelos de difusion: las metricas publicadas de NRMSE en `H_train` y `H_val` con metodologia hessiana y validacion fuera de muestra sirven como referencia reproducible para comparar esquemas de cuantizacion.
- Generacion de contenido para animacion de estilo anime: la variante SilktieX10Eros-Pure esta orientada a textura mate y ausencia de brillo artificial, apropiada para produccion de animacion 2D/3D estilizada.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar de generacion (FVD, CLIP score, etc.) en la informacion disponible. Los unicos datos cuantitativos son metricas de error de cuantizacion:

| Variante | Tamano | VRAM objetivo | NRMSE medio V2 (vs BF16) |
|---|---|---|---|
| INT8 MinMaxxed | 21,41 GiB | 24 GB+ / offload | 0,2859–0,2875 % (`H_train`); 0,4614 % en `H_val` |
| W6_g16 HQ | 19,29 GiB | 24 GB justos | 0,5912–0,5928 % |
| W4W6 Compact | 14,26 GiB | GPU de 16 GB | W4 2,07 % / W6 0,74 % |
| BF16 Master (8 pasos turbo) | 37,54 GiB | 48 GB+ | 0,0000 % (referencia) |
| BF16 Unturbo (base / fusion) | 37,54 GiB | 48 GB+ | 0,0000 % (referencia) |

No se han publicado resultados de benchmarks estandar de calidad de video o audio en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 14,26 GiB (W4W6 Compact), 19,29 GiB (W6_g16 HQ), 21,41 GiB (INT8 MinMaxxed) y 37,54 GiB (BF16) por checkpoint, segun los tamanos de fichero publicados.
- GPU recomendadas: BF16 requiere 48 GB o mas (A6000, A100 80 GB, H100); INT8 y W6 encajan en 24 GB (RTX 3090/4090, L4, A10G) con offload de CPU; W4W6 Compact apunta a GPU de 16 GB (RTX 4060 Ti 16 GB, RTX 4080, T4 con margen ajustado).
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) con las variantes INT8 o W6 y en RTX 4060 Ti 16 GB con la variante W4W6 Compact.
- Opciones de despliegue: ComfyUI como destino principal (formato `diffusion-single-file`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion.
- Latencia y throughput: no disponibles; la model card solo indica que la inferencia se realiza en 8 pasos en modo turbo.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos equivalentes de generacion conjunta de audio y video. Como referencia estructural, el propio modelo base MiniMax-H3 Ref2VA y los derivados citados en `base_model` (`Pika-H3-Flex`, `Minimax-h3_Singularity`, `10Eros-Max`, `DMAD`) son las alternativas mas cercanas, pero no se publican en la informacion disponible sus parametros, contexto, rendimiento ni licencia comparables.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cleantie-v2Sing-hybrid | No disponible | No disponible | Metricas de cuantizacion NRMSE | MiniMax-H3 Community License | Hugging Face, 62.978 descargas |
| MiniMax-H3 (base) | No disponible | No disponible | No disponible | MiniMax-H3 Community License | Hugging Face (MiniMaxAI) |
| Pika-H3-Flex | No disponible | No disponible | No disponible | No disponible | Hugging Face (Pika-Labs) |
| Minimax-h3_Singularity | No disponible | No disponible | No disponible | No disponible | Hugging Face (WarmBloodAban) |

## Limitaciones y advertencias

- Licencia restrictiva: MiniMax-H3 Community License Agreement, no una licencia permisiva; el uso comercial requiere revisar los terminos del acuerdo enlazado en la model card.
- Contenido explicito: dos de las tres variantes V2 (`Handtie-V2-NsfwPLUS` y `SilktieX10Eros-Pure`) estan orientadas a contenido NSFW o a mayor respuesta a acciones explicitas; no son aptas para despliegues sin moderacion.
- Riesgo de artefactos y alucinacion visual: como todo modelo de difusion, puede generar anatomia incorrecta, incoherencias temporales o desincronizacion entre audio y video; la model card solo reporta validacion SFW en 4 escenas.
- Metricas limitadas: los NRMSE publicados miden fidelidad de cuantizacion frente a BF16, no calidad perceptual del video o audio generado; no hay benchmarks estandar.
- Idiomas de audio: no se especifica cobertura de idiomas, por lo que la generacion de voz o audio en castellano no esta garantizada.
- Tamano del repositorio: 1.341,5 GB en total; descargar el repositorio completo es inviable en muchos entornos, conviene bajar solo el checkpoint y la variante necesarios.
- Requisitos de VRAM altos en BF16 (37,54 GiB) y necesidad de offload en GPU de 24 GB con las variantes INT8 y W6.
- Dependencia de ComfyUI y del ecosistema de ficheros unicos de difusion; no hay soporte documentado para servidores de inferencia de LLM.
- Fechas de creacion y actualizacion del repositorio (noviembre y diciembre de 2026) no permiten verificar antiguedad ni mantenimiento a largo plazo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sandpies/cleantie-v2Sing-hybrid
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia MiniMax-H3 Community License Agreement: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Carpeta Handtie-V2-Core: https://huggingface.co/sandpies/cleantie-v2Sing-hybrid/tree/main/v2/Handtie-V2-Core
- Carpeta Handtie-V2-NsfwPLUS: https://huggingface.co/sandpies/cleantie-v2Sing-hybrid/tree/main/v2/Handtie-V2-NsfwPLUS
- Carpeta SilktieX10Eros-Pure: https://huggingface.co/sandpies/cleantie-v2Sing-hybrid/tree/main/v2/SilktieX10Eros-Pure
- Validacion fuera de muestra (`val_rescore.json`): https://huggingface.co/sandpies/cleantie-v2Sing-hybrid/blob/main/v2/Handtie-V2-NsfwPLUS/handtie_v2_nsfwplus_turbo_int8_minmaxxed.val_rescore.json
