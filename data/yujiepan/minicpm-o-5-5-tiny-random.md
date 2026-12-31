# yujiepan/minicpm-o-5.5-tiny-random

## Resumen

`yujiepan/minicpm-o-5.5-tiny-random` es un checkpoint aleatorio de tamano minimo derivado de `openbmb/MiniCPM-o-5_5`, publicado por el usuario yujiepan con fines de test y depuracion de infraestructura de inferencia. No es un modelo funcional: todos sus pesos estan inicializados aleatoriamente, de modo que genera texto sin sentido, pero reproduce la topologia completa del modelo original (texto, vision, audio y TTS) con anchos reducidos.

El interes practico del checkpoint es que permite validar integraciones de servido -procesado multimodal en Transformers y generacion con tensor parallel en vLLM- sin necesidad de descargar los 71,89 GB de pesos del modelo fuente. En concreto, documenta la geometria minima (hidden width 8, cuatro cabezas KV de texto) que satisface la restriccion del kernel fusionado all-reduce/RMS de vLLM (`token_dim must be divisible by 8`) y que funciona con TP=4 y CUDA graphs activados.

El repo ocupa 9,86 MB en un unico `model.safetensors` con 4.915.411 elementos en BF16, frente a los 35,94B de parametros del MiniCPM-o-5_5 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido multimodal: 8 capas de texto (6 GDN + 2 full attention), encoder de vision, encoder de audio y modulo TTS |
| Parametros totales | 4.915.411 (checkpoint aleatorio tiny); el modelo base declara 35,94B en BF16 |
| Parametros activos | No disponible como cifra exacta; el checkpoint tiny usa 4 expertos enrutados con top-k 2 y 1 compartido (el original: 256 / 8 / 1) |
| Longitud de contexto | No disponible en la informacion precisa del modelo; la prueba de vLLM usa `max_model_len=2048` |
| Tipos de cuantizacion | No disponible; los pesos se publican en BF16 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (BF16, un unico archivo de 9,86 MB) |

## Arquitectura y entrenamiento

El checkpoint replica la estructura del MiniCPM-o-5_5 con dimensiones reducidas: hidden width 8, dense width 32, expert width 32; capas de full attention con 8 cabezas Q, 4 cabezas KV y `head_dim` 256; capas GDN con 4 cabezas de key y 8 de value. Las capas de texto son 8 (6 GDN + 2 full attention) frente a las 40 del modelo fuente (30 GDN + 10 full attention). El vocabulario de texto es fijo en 248.168 filas con embeddings no compartidos (untied), y el modulo TTS mantiene una tabla de texto de 248.144 filas, lo que domina el tamano del checkpoint.

Los modulos auxiliares tambien se reducen: vision con profundidad 4, anchura 32 y 4 cabezas (frente a 27 / 1.152 / 16); audio con profundidad 2, `d_model` 32 y FFN 128 (frente a 24 / 1.024 / 4.096); TTS con profundidad 2 y anchura 1 (frente a 20 / 768). El autor senala que la FFN de audio es cuatro veces `d_model` porque el proyector de audio consume `encoder_ffn_dim // 4`, de modo que reducir esos campos de forma independiente no es valido. El campo MTP existe solo en la configuracion, sin tensores asociados. No hay entrenamiento ni ajuste: el checkpoint es inicializacion aleatoria, por lo que no procede hablar de datos de entrenamiento, RLHF o DPO.

## Capacidades

- Recorrido completo de las modalidades de comprension en Transformers: texto, imagen, audio y combinacion imagen+audio (verificado por el autor con `minicpmo-utils>=2.0.7`).
- Generacion de texto en vLLM con `tensor_parallel_size=4` y CUDA graphs activados (verificado con vLLM 0.36.1rc1.dev1+g32a5b8bc sobre cuatro NVIDIA H20).
- Carga de los modulos de texto, vision, audio y TTS (`init_vision`, `init_audio`, `init_tts`).
- Plantilla de chat y `reset_session()` para conversaciones multi-turno a nivel de API.
- **No** produce salidas coherentes: al estar inicializado aleatoriamente, no tiene capacidades reales de generacion, razonamiento, codigo, tool calling ni comprension del lenguaje. La sintesis de voz no se ejercita en las pruebas publicadas (requiere los assets del vocoder StepAudio2).

## Casos de uso

- Pruebas de integracion en CI de Transformers: cargar el checkpoint en BF16 con `trust_remote_code=True` y ejecutar las cuatro modalidades (texto, imagen, audio, combinada) en segundos y 9,86 MB, validando que el pipeline multimodal del servidor no se rompe ante cambios de version.
- Validacion de servido con vLLM y TP=4: comprobar que la configuracion de cabezas KV (4) y el hidden width (8) satisfacen el kernel fusionado all-reduce/RMS y que las CUDA graphs se compilan, antes de usar el modelo de 71,89 GB.
- Depuracion de restricciones de tensor parallel: reproducir los fallos documentados con width 1, 2 y 4 (`token_dim must be divisible by 8`) y el checkpoint anterior de width 1 / 1-KV, y verificar la correccion con width 8.
- Regresion de plantillas de chat y del tokenizador: el vocabulario de 248.168 filas es el mismo que el del modelo original, por lo que el prompt formateado y los IDs de tokens pueden compararse entre ambos checkpoints.
- Test de la interfaz de sesion (`reset_session`, `omni_mode`, `generate_audio`, `stream`): replicar los distintos modos de la API sin coste de VRAM.
- Verificacion de rutas de audio y TTS: el proyector de audio y la tabla de texto TTS mantienen sus proporciones, lo que permite comprobar el cableado de tensores de esos modulos antes de descargar el modelo grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en BF16 para los 9,86 MB de pesos, mas el overhead de CUDA y de las CUDA graphs.
- GPU recomendadas: cualquier GPU NVIDIA con soporte BF16; el checkpoint verificado en vLLM usa cuatro H20 por la configuracion TP=4, no por requisito de memoria.
- Cabe en GPU de consumo: si, aunque el checkpoint se publica para test y no para inferencia util.
- Opciones de despliegue: Transformers (verificado, con `attn_implementation="sdpa"`) y vLLM 0.36.1rc1.dev1+g32a5b8bc (verificado solo para texto). No hay datos de llama.cpp, Ollama ni TGI.
- En el ejemplo de vLLM: `max_model_len=2048`, `max_num_batched_tokens=256`, `max_num_seqs=4`, `gpu_memory_utilization=0.25`, `disable_custom_all_reduce=True`, `VLLM_USE_FLASHINFER_SAMPLER=0`. No se publican latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Capas de texto | Contexto | Licencia | Proposito |
|---|---|---|---|---|---|
| yujiepan/minicpm-o-5.5-tiny-random | 4,92M (aleatorio) | 8 (6 GDN + 2 full) | No disponible | No disponible | Test y depuracion |
| openbmb/MiniCPM-o-5_5 | 35,94B | 40 (30 GDN + 10 full) | No disponible | No disponible | Modelo omni multimodal real |
| MiniCPM-o-5.5 tiny width 1 / 1-KV (referenciado en la model card) | No disponible | 8 | No disponible | No disponible | Test en una GPU; no cumple la restriccion de vLLM TP=4 |

## Limitaciones y advertencias

- Pesos inicializados aleatoriamente: cualquier salida es ruido; no debe usarse en produccion ni evaluarse de forma cualitativa.
- La prueba de vLLM solo cubre texto; audio y vision via vLLM no estan ejercitados.
- Requiere `trust_remote_code=True` y `minicpmo-utils>=2.0.7`: hay ejecucion de codigo personalizado en la carga.
- La sintesis de voz (TTS) no esta verificada y depende de los assets del vocoder StepAudio2, que no se incluyen.
- Licencia no disponible: no hay permiso explicito de uso comercial.
- El campo MTP es solo de configuracion, sin tensores, de modo que no se puede probar decodificacion especulativa con este checkpoint.
- No sustituye al modelo base para ninguna medicion de calidad; los resultados de benchmark del modelo original no aplican.

## Enlaces

- [Hugging Face: yujiepan/minicpm-o-5.5-tiny-random](https://huggingface.co/yujiepan/minicpm-o-5.5-tiny-random)
- [Modelo base: openbmb/MiniCPM-o-5_5](https://huggingface.co/openbmb/MiniCPM-o-5_5)
- Codigo de creacion del repo: `.meta/create_model.py` (dentro del repositorio de Hugging Face)
