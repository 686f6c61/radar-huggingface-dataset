# Xylolabs/dots.scribe-NVFP4

## Resumen

dots.scribe-NVFP4 es una cuantizacion en FP4 (formato NVFP4 E2M1 de ModelOpt) del modelo dots.scribe de dots-studio, un sistema de reconocimiento automatico del habla (ASR) multihablante con diarizacion y deteccion de solapamiento de voz. El modelo base esta orientado a resolver el problema conocido como "cocktail party": transcribir reuniones o conversaciones donde varias personas hablan a la vez, manteniendo la atribucion correcta de cada fragmento a su hablante. Segun la documentacion del modelo base, alcanza un 91,9 % de recuerdo sostenido en voz solapada y un 5,4 % de DER en el benchmark ciego CHiME-8 NOTSOFAR-1.

Esta version concreta la ha publicado Xylolabs (proyecto comunitario independiente, no afiliado a Tenstorrent) el 21 de diciembre de 2026, cuantizando el checkpoint BF16 mediante ModelOpt NVFP4 E2M1. El repositorio ocupa 20,5 GB y el encoder de audio de 32 capas se mantiene en BF16. La arquitectura declarada en los metadatos de Hugging Face es `qwen3_omni_moe`, por lo que el modelo sigue un diseno Mixture-of-Experts multimodal con componente de audio.

Es relevante ahora porque reduce el peso de un modelo de diarizacion de alta precision a un formato de 4 bits pensado para GPUs NVIDIA Blackwell, con metricas de degradacion frente a BF16 publicadas (KL medio de 0,0238 en W4A16 y 0,0534 en W4A4). No obstante, el autor advierte explicitamente de una perdida importante de precision en vLLM por como se guardan las escalas, y recomienda usar el modelo original hasta que publique una version corregida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_omni_moe` (Mixture-of-Experts multimodal con encoder de audio de 32 capas en BF16) |
| Parametros totales | no disponible (pesos cuantizados: 20,471 GB en NVFP4) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 E2M1 (ModelOpt), modos W4A16 y W4A4; encoder de audio en BF16; existe version FP8 (dots.scribe-fp8) y MLX 8 bits del modelo base |
| Idiomas soportados | no disponible en la ficha de Hugging Face (el modelo base se documenta en ingles; no se enumeran otros idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo parte de dots-studio/dots.scribe (revision `bb1f044bdc`) y que Xylolabs lo cuantizo con ModelOpt al formato NVFP4 E2M1, generando un checkpoint de 20,471 GB co-mo cotejo. El encoder de audio, compuesto por 32 capas, permanece en BF16 sin cuantizar. En los metadatos de Hugging Face la arquitectura figura como `qwen3_omni_moe`, lo que apunta a una arquitectura MoE multimodal con modulo de audio, aunque no se detallan el numero de expertos, las dimensiones internas ni el mecanismo de fusion entre modalidades.

Sobre el entrenamiento del modelo base no se dispone de datos en la informacion proporcionada: no se especifican tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO u otras tecnicas de alineamiento. Si aparece documentado un mecanismo llamado TM2S, referenciado en la model card original ("How TM2S Works"), pero sin descripcion tecnica disponible. La evaluacion de la cuantizacion se realizo en NVIDIA H200 con PyTorch, comparando contra BF16 en los conjuntos WikiText-2 (80x512), chat nativo (39x512) y held-out (40x512).

## Capacidades

- Reconocimiento automatico del habla (ASR) multihablante, incluido el caso de voz solapada.
- Diarizacion de hablantes (atribucion de fragmentos de audio a cada hablante).
- Deteccion de solapamiento de voz con alto recuerdo (91,9 % sostenido segun el modelo base).
- Generacion de salida en multiples formatos: JSON, RTTM, SRT y VTT, segun la documentacion del modelo base.
- Etiqueta de pipeline `automatic-speech-recognition` en Hugging Face.
- El autor de la ficha lista tambien `text-to-audio` entre las etiquetas del repositorio, aunque el pipeline declarado es ASR.
- Compatible con endpoints de inferencia (`endpoints_compatible` en los tags).
- Soporte de tool calling, agentes, vision y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Transcripcion de reuniones con multiples participantes: el modelo base esta disenado para ASR multihablante con diarizacion, por lo que puede generar actas con atribucion de intervenciones y marcas de tiempo en formatos SRT o VTT a partir de audio de sala.
- Analisis de llamadas de atencion al cliente: la diarizacion permite separar la voz del agente y del cliente y detectar interrupciones o solapamientos, util para control de calidad y cumplimiento.
- Generacion de subtitulos para video con varias voces: la salida SRT/VTT con identidad de hablante simplifica la revision editorial en redacciones y plataformas.
- Sistemas de actas y minutas legales o clinicas: la deteccion de solapamiento evita perder intervenciones cuando dos personas hablan a la vez, algo frecuente en grabaciones de sala.
- Integracion en pipelines de analisis de audio a gran escala: el formato NVFP4 reduce el peso a 20,5 GB, lo que facilita el despliegue en GPUs Blackwell con menos memoria disponible que un BF16 completo.
- Investigacion en procesamiento de audio: el checkpoint cuantizado, junto con los CSV de precision por tamano y el MANIFEST, sirve para reproducir estudios de degradacion de calidad tras cuantizacion FP4.
- Transcripcion sobre Apple silicon: el autor recomienda usar los pesos MLX de 8 bits con mlx-vlm en ese caso, no esta variante NVFP4.

## Benchmarks y rendimiento

La model card de esta variante publica metricas de fidelidad frente a BF16 (no benchmarks ASR clasicos). Medidas en NVIDIA H200 con PyTorch:

| Modo | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|
| W4A16 | 20,471 GB | 0,029343 | 0,023515 | 0,018657 | 0,023838 | 93,33 % | 5/7 |
| W4A4 | 20,471 GB | 0,065516 | 0,048093 | 0,046498 | 0,053369 | 89,83 % | 6/7 |

Del modelo base se citan dos cifras en la documentacion: 91,9 % de recuerdo sostenido de solapamiento y 5,4 % de DER en CHiME-8 NOTSOFAR-1 (160 sesiones, canal unico ciego). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, WER) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos en NVFP4 ocupan 20,471 GB, por lo que la inferencia requiere al menos ~20,5 GB de memoria de pesos mas el overhead del runtime, las activaciones y el encoder de audio en BF16. Cifra exacta de VRAM total: no disponible.
- GPU recomendadas: NVIDIA H200 es la plataforma usada para medir la precision; el formato NVFP4 esta orientado a GPUs NVIDIA Blackwell. No se detallan otras GPU compatibles.
- GPU de consumo: no disponible. Con 20,5 GB solo de pesos, no cabe en tarjetas de 16 GB o menos; en una RTX 4090 de 24 GB el margen seria muy ajustado y no hay confirmacion de soporte de NVFP4 en esa arquitectura.
- Opciones de despliegue: transformers (libreria declarada), vLLM v0.32.0 segun la model card del modelo base, MLX con mlx-vlm para Apple silicon (usando los pesos MLX de 8 bits), y una variante para Tenstorrent Tensix. Ollama, llama.cpp y TGI: no disponible.
- Advertencia de despliegue: el autor indica que esta compilacion puede perder mucha precision en vLLM porque algunas capas se guardaron con escalas separadas que vLLM fusiona.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros / peso | Cuantizacion | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/dots.scribe-NVFP4 | 20,471 GB de pesos | NVFP4 E2M1 | no disponible | Apache 2.0 | Cuantizacion comunitaria; advertencia de precision en vLLM |
| dots-studio/dots.scribe | no disponible (checkpoint BF16) | BF16 | no disponible | Apache 2.0 | Modelo original recomendado por el autor mientras no haya build corregida |
| dots-studio/dots.scribe-fp8 | no disponible | FP8 | no disponible | Apache 2.0 | Version oficial en 8 bits del mismo modelo base |
| Xylolabs/dots.scribe-MLX-8bit | no disponible | 8 bits MLX | no disponible | Apache 2.0 (derivada) | Pensada para Apple silicon |
| Xylolabs/dots.scribe-Tenstorrent-Tensix | no disponible | no disponible | no disponible | Apache 2.0 (derivada) | Formato para hardware Tenstorrent |

No hay datos de parametros totales ni de benchmarks estandar para construir una comparativa cuantitativa con modelos ASR de otros fabricantes.

## Limitaciones y advertencias

- El propio autor advierte de que esta compilacion puede perder mucha precision en vLLM por escalas guardadas por separado en algunas capas; recomienda usar dots-studio/dots.scribe hasta publicar una version corregida.
- La cuantizacion introduce degradacion medible: KL medio de 0,0238 en W4A16 y 0,0534 en W4A4, con Top-1 de 93,33 % y 89,83 % respectivamente frente a BF16.
- El encoder de audio de 32 capas no esta cuantizado (sigue en BF16), por lo que el ahorro de memoria es parcial.
- Riesgo de alucinacion en transcripcion: no hay datos especificos publicados; en ASR el riesgo se manifiesta como texto inventado en segmentos ruidosos o solapados, pero esta ficha no dispone de cifras.
- Idiomas soportados: no disponible en la ficha; la documentacion del modelo base esta en ingles y no enumera otros idiomas, por lo que no se puede asumir cobertura multilingue.
- Sesgos conocidos: no disponible.
- Licencia Apache 2.0 del modelo base y de la ficha; conviene revisar LICENSE y NOTICE del repositorio para obligaciones de atribucion de la modificacion.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tensix, Blackhole y Wormhole son marcas de Tenstorrent.
- Numero de descargas muy bajo (61) y cero likes en el momento de la consulta, lo que indica una adopcion todavia marginal y poca validacion externa.
- El alcance del recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/dots.scribe-NVFP4
- Modelo base: https://huggingface.co/dots-studio/dots.scribe
- Revision upstream `bb1f044bdc`: https://huggingface.co/dots-studio/dots.scribe/tree/bb1f044bdc562e2738e748abdb571dc9ceb57008
- Version FP8 del modelo base: https://huggingface.co/dots-studio/dots.scribe-fp8
- Version MLX 8 bits: https://huggingface.co/Xylolabs/dots.scribe-MLX-8bit
- Version Tenstorrent Tensix: https://huggingface.co/Xylolabs/dots.scribe-Tenstorrent-Tensix
- Coleccion dots.scribe: https://huggingface.co/collections/dots-studio/dotsscribe
- Repositorio GitHub del modelo base: https://github.com/studio-dots-ai/dots.scribe
- Documentacion de uso: https://github.com/studio-dots-ai/dots.scribe/blob/main/docs/USAGE.md
- Demo interactiva: https://studio-dots-ai.github.io/dots.scribe/
- Web de dots studio: https://studio.dots.ai/
- Repositorio Xylolabs (assets y utilidades): https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmark: BENCHMARKS.md en el repositorio de Hugging Face
- Precision por tamano: accuracy-by-size.csv en el repositorio de Hugging Face
- Manifiesto: MANIFEST en el repositorio de Hugging Face
- Informe tecnico: anunciado como "coming soon", sin URL disponible
