# tiny-random/minicpm-o-5.5

## Resumen

`tiny-random/minicpm-o-5.5` es un modelo de juguete (4,92 millones de parámetros en BF16) creado por el usuario `tiny-random` a partir de `openbmb/MiniCPM-o-5_5`, el modelo omnicanal de OpenBMB. No es un modelo entrenado ni utilizable en producción: sus pesos están inicializados aleatoriamente y su único propósito es servir de banco de pruebas para el código de inferencia, la integración con Transformers y el despliegue con vLLM.

La relevancia de este repositorio es puramente de ingeniería. Reproduce a escala mínima la topología completa del MiniCPM-o-5.5 real (capas de texto híbridas con GDN y atención completa, mezcla de expertos enrutados, torre de visión, torre de audio y módulo TTS), de modo que los desarrolladores pueden validar tuberías de carga, geometrías de paralelismo tensorial (TP=4) y kernels concretos sin consumir un clúster de GPUs.

La model card documenta explícitamente decisiones de geometría derivadas de restricciones de vLLM: ancho oculto 8, cuatro cabezas KV de texto y un FFN de audio de cuatro veces `d_model`. Con una ventana de contexto y licencia no disponibles en la información proporcionada, cualquier uso debe limitarse a pruebas automatizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida tipo MiniCPM-o: texto con mezcla de expertos enrutados y capas híbridas GDN + atención completa; torres de visión y audio; módulo TTS |
| Parametros totales | 4.915.411 (4,92 M), BF16 |
| Parametros activos | 2 expertos enrutados de 4 por capa, más 1 experto compartido (top-k = 2) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16; la model card no documenta cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (`model.safetensors`, 9,86 MB) + código remoto (`custom_code`, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo replica la estructura del MiniCPM-o-5.5 original (35,94 B elementos de tensor en BF16, 71,89 GB repartidos en 16 ficheros safetensors) a escala reducida: 8 capas de texto híbridas (6 GDN y 2 de atención completa, frente a 40 —30 GDN + 10 de atención completa— en el modelo fuente), 4 expertos enrutados con top-k = 2 más 1 compartido (frente a 256/8/1), anchos oculto/denso/experto de 8/32/32 (frente a 2.048/512/512) y 8 cabezas de query con 4 cabezas KV de dimensión de cabeza 256 en las capas de atención completa. Las cabezas GDN de clave y valor son 4 y 8. Vocabulario de texto de 248.168 entradas con embeddings no compartidos y una tabla TTS de texto de 248.144 filas, ambas idénticas a las del modelo fuente y responsables de la mayor parte del checkpoint.

La torre de visión tiene 4 capas, ancho 32 y 4 cabezas (frente a 27/1.152/16); la torre de audio tiene 2 capas, `d_model` 32 y FFN 128 (frente a 24/1.024/4.096); el TTS tiene 2 capas y ancho 1. El campo MTP existe solo en la configuración, sin tensores asociados. La model card explica que el ancho 8 y las 4 cabezas KV se eligieron porque los anchos 1, 2 y 4 fallaban el kernel fusionado de all-reduce/RMS de vLLM con el error `token_dim must be divisible by 8`, mientras que el ancho 8 superó generación con TP=4 tanto con CUDA graphs por tramos como completos. El FFN de audio es cuatro veces `d_model` porque el proyector de audio consume `encoder_ffn_dim // 4`.

No hay entrenamiento: los pesos son aleatorizados, no se documenta número de tokens, composición de dataset, RLHF/DPO ni ninguna optimización de decodificación especulativa. La única validación reportada son pruebas de ejecución (no de calidad): entendimiento de texto, imagen, audio y combinado en Transformers con `minicpmo-utils>=2.0.7` sobre una GPU, y generación de texto con vLLM 0.36.1rc1.dev1+g32a5b8bc en cuatro NVIDIA H20 con TP=4, `max_model_len=2048`, `gpu_memory_utilization=0.25`, `disable_custom_all_reduce=True` y CUDA graphs activados.

## Capacidades

- Generación de texto autoregresiva con el pipeline `image-text-to-text` declarado en el Hub.
- Comprensión de imagen: la model card verifica `model.chat` con una entrada de imagen RGB de 448×448 y el modo `omni_mode=False`.
- Comprensión de audio: el modo `omni_mode=True` acepta un tensor de audio flotante de 16.000 muestras y produce respuesta de texto.
- Entrada multimodal combinada imagen + audio en una misma conversación, verificada mediante el modo `combined`.
- Plantilla de chat conversacional (`apply_chat_template`) con formato de mensajes de rol `user`.
- Interfaz de sesión con `model.reset_session()` y parámetros de control de decodificación (`max_new_tokens`, `min_new_tokens`, `max_inp_length`, `do_sample`).
- Despliegue verificado con vLLM y paralelismo tensorial de 4 vías.
- No hay evidencia de soporte fiable de tool calling, uso de agentes, razonamiento multi-paso, matemáticas ni capacidades multilingües: cualquier salida es texto aleatorio derivado de pesos sin entrenar.

## Casos de uso

- Pruebas de integración de la librería `minicpmo-utils`: el modelo permite ejecutar el flujo completo de `AutoProcessor`, `AutoTokenizer`, `AutoModel` y `model.chat` en segundos y sin GPU de gran memoria, verificando la compatibilidad de versiones antes de desplegar el modelo real.
- Validación de tuberías multimodales en CI: el script de la model card con los modos `text`, `image`, `audio` y `combined` sirve como prueba de humo automatizada que falla si se rompe el procesamiento de imágenes o audio.
- Validación de geometrías de paralelismo tensorial: reproduce la restricción de anchos divisibles por 8 de los kernels de vLLM y las 4 cabezas KV que permiten particionar las capas de atención completa en TP=4, útil para comprobar configuraciones de servicio antes de escalar.
- Prueba de kernels y grafos CUDA: el checkpoint activa CUDA graphs en vLLM con `enforce_eager=False`, por lo que sirve para regresión de kernels fusionados de RMS/all-reduce y del sampler con `VLLM_USE_FLASHINFER_SAMPLER=0`.
- Verificación de memoria de tensores no compartidos: sus 248.168 filas de embedding de texto y 248.144 filas del TTS son idénticas al modelo fuente, lo que permite validar el cálculo de memoria de esas tablas y el reparto de pesos en los cuatro ficheros shard antes de cargar 71,89 GB.
- Desarrollo del módulo TTS sin la salida de audio completa: con `init_tts=True`, `use_tts_template=False` y `generate_audio=False` se puede actuar sobre el camino de carga del módulo TTS, aunque la síntesis de voz real requiere los assets del vocoder StepAudio2, no incluidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información proporcionada. El modelo no está entrenado: sus pesos son aleatorios y las comprobaciones documentadas son de ejecución y cobertura de modalidades, no de calidad (los ejemplos usan `max_new_tokens=4`, `min_new_tokens=4` y `temperature=0`).

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 9,86 MB en BF16. Las dos tablas de vocabulario (248.168 y 248.144 filas) dominan el consumo, en el orden de unos pocos cientos de megabytes al expandirse a 16 bits junto con el código y el procesador. Con `max_num_batched_tokens=256` y `max_num_seqs=4`, la reserva indicada en el ejemplo de vLLM es `gpu_memory_utilization=0.25`.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de memoria libre, incluso integrada, por el tamaño reducido del modelo.
- ¿Cabe en GPU de consumo? Sí, en cualquier GPU de consumo con soporte de BF16 o SDPA; también en CPU si el kernel lo permite.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, `init_vision`, `init_audio`, `init_tts` y `attn_implementation="sdpa"`; vLLM con `tensor_parallel_size=4`; la model card no menciona llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. Los únicos datos operativos son la consecución de CUDA graphs en vLLM y la generación verificada con cuatro NVIDIA H20 en TP=4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Estado |
|---|---|---|---|---|---|
| `tiny-random/minicpm-o-5.5` | 4,92 M (4,92 M activos) | No disponible | Texto, imagen, audio, TTS | No disponible | Modelo aleatorio de pruebas |
| `openbmb/MiniCPM-o-5_5` | 35,94 B elementos de tensor | No disponible | Texto, imagen, audio, TTS | No disponible | Base real |
| Otros modelos de pruebas `tiny-random` | No disponible | No disponible | No disponible | No disponible | Modelos aleatorios de pruebas |

La comparativa se limita a su modelo base, ya que no se ha proporcionado información sobre otras alternativas de la misma categoría. Frente a `openbmb/MiniCPM-o-5_5`, el modelo reduce la profundidad del texto de 40 a 8 capas, los expertos de 256 a 4, los anchos ocultos de 2.048 a 8 y multiplica por 16 y 12 la reducción de las torres de visión y audio, manteniendo solo las tablas de vocabulario.

## Limitaciones y advertencias

- Pesos inicializados aleatoriamente: la salida es texto carente de sentido. No debe usarse para responder preguntas, generar código, traducir ni ninguna tarea real.
- Riesgo de alucinación: intrínseco y total; el modelo no tiene conocimiento del mundo ni sigue instrucciones.
- Licencia no disponible en la información proporcionada: no consta autorización para uso comercial. Al ser un modelo derivado de `openbmb/MiniCPM-o-5_5` con `custom_code`, deben revisarse además las condiciones de la licencia del modelo base.
- Idiomas soportados no disponibles: con pesos aleatorios, el comportamiento lingüístico no es evaluable.
- Longitud de contexto no disponible: el código de la model card usa `max_inp_length=3800` en Transformers y `max_model_len=2048` en vLLM como límites de las pruebas, no como especificación del modelo.
- Requiere `trust_remote_code=True`, lo que ejecuta código del repositorio, y la dependencia `minicpmo-utils>=2.0.7` para el entendimiento multimodal.
- La síntesis de voz no está verificada: el ejemplo de la model card la desactiva (`generate_audio=False`) y señala que hace falta el vocoder StepAudio2.
- vLLM solo está verificado en generación de texto; la model card indica que la sonda no ejercita audio ni visión a través de vLLM.
- El campo MTP no tiene tensores: no cabe esperar decodificación especulativa ni capacidades de predicción multi-token.
- La compatibilidad de despliegue depende de anchos divisibles por 8 en los kernels de vLLM; configuraciones de ancho 1, 2 o 4 fallan.
- El repo es propiedad de `tiny-random`, no de OpenBMB: no lo confunda con la publicación oficial del MiniCPM-o-5.5.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tiny-random/minicpm-o-5.5
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Código de creación del repo: `.meta/create_model.py` (citado en la model card, sin URL pública en la información proporcionada)
- Paper, blog, repositorio de código y demo: no disponibles en la información proporcionada.
