# TomZzz/gemini-4-carbon

## Resumen

Gemini-4-Carbon es un checkpoint de tipo Mixtral publicado por el usuario TomZzz en Hugging Face (ID `TomZzz/gemini-4-carbon`). Segun la model card, describe un modelo de mezcla de expertos (MoE) con arquitectura de decodificador al estilo Mixtral, 128 capas, 64 cabezas de consulta y 8 cabezas clave/valor, con enrutamiento de cada token a 8 de 256 expertos. El autor declara un total de 6 billones de parametros que ocuparian 12 TB en BF16, distribuidos en 2400 shards de safetensors.

El repositorio de Hugging Face aparece sin licencia, sin idiomas declarados, sin pipeline definido y con 0 descargas y 1 me gusta. Toda la informacion tecnica relevante proviene de la model card y de un fichero de configuracion alojado en un repositorio de GitHub enlazado (`1nsaneeee/gemini-4-carbon`), donde los pesos se descargan mediante un script externo.

Es relevante ahora como caso de estudio de publicacion de checkpoints de gran escala y de gestion de metadatos, pero no como un modelo listo para produccion: una descarga de 12 TB, la ausencia de datos de entrenamiento y la falta de benchmarks o licencia impiden evaluar su rendimiento real. El propio README indica que para pruebas de generacion en CPU se ejecuta una version aleatoria diminuta con `--smoke-test`, lo que sugiere que no hay evidencia publicada de capacitacion efectiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MixtralForCausalLM (decodificador tipo Mixtral con mezcla de expertos), `model_type: mixtral` |
| Parametros totales | 6 billones (segun la model card) |
| Parametros activos | no disponible de forma explicita; el enrutamiento indica 8 de 256 expertos por token |
| Longitud de contexto | 32768 (`max_position_embeddings`), `sliding_window: null`, `rope_theta: 1000000.0` |
| Tipos de cuantizacion | no disponible (la model card solo menciona pesos en BF16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors en 2400 shards de ~5 GB (12 TB totales), con `model.safetensors.index.json`; dtype `bfloat16` |

Otras cifras de la configuracion de referencia: `vocab_size` 220658, `hidden_size` 8192, `intermediate_size` 7424, `num_hidden_layers` 128, `num_attention_heads` 64, `num_key_value_heads` 8, `num_local_experts` 256, `num_experts_per_tok` 8, `hidden_act` silu, `rms_norm_eps` 0.00001, `tie_word_embeddings: true`, `use_cache: true`.

## Arquitectura y entrenamiento

La arquitectura es un transformer de decodificador tipo Mixtral: cada bloque aplica atencion con 64 cabezas de consulta y 8 cabezas clave/valor, y sustituye la capa de avance por una mezcla de expertos con 256 expertos locales y enrutamiento top-8 por token. Las dimensiones indican un `hidden_size` de 8192, un `intermediate_size` de 7424 por experto y 128 capas; las embeddings de entrada y salida comparten pesos. El vocabulario es de 220658 entradas, con posiciones maximas de 32768 y RoPE con theta de 1.000.000, ademas de normalizacion RMS con epsilon 1e-5.

No hay informacion sobre datos de entrenamiento: la model card no indica numero de tokens, composicion del corpus, numero de pasos ni si se aplico RLHF, DPO o aprendizaje por refuerzo. Tampoco se documentan innovaciones tecnicas mas alla del enrutamiento de expertos ni resulta visible ninguna decodificacion especulativa o atencion lineal. El unico procedimiento de verificacion incluido es un test local que comprueba el recuento de parametros sin asignar tensores y un smoke test de generacion en CPU con un modelo diminuto inicializado aleatoriamente, sin ningun checkpoint validado en ejecucion real.

## Capacidades

- Generacion de texto autoregresiva segun la arquitectura declarada (decodificador MixtralForCausalLM).
- Enrutamiento a 8 de 256 expertos por token, una capacidad orientada a modelos de gran escala.
- Ventana de contexto de 32768 tokens para entradas largas.
- Soporte de cache de clave/valor (`use_cache`).
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio, decodificacion especulativa): no disponible.

## Casos de uso

- Evaluacion de infraestructuras de checkpoints shardeados: usar `model.safetensors.index.json` y `weight_map` para abrir shards individuales con safetensors y procesar un tensor sin cargar el checkpoint completo. Es el uso que el propio README detalla.
- Estudio de arquitecturas MoE en investigacion: analizar la configuracion de 128 capas, 64 cabezas de consulta, 8 cabezas KV y enrutamiento top-8 de 256 expertos como referencia de diseno de un decodificador Mixtral.
- Validacion de herramientas de carga con Transformers: comprobar que scripts de descarga por revision y gestion de ficheros grandes funcionan con 2400 shards y un indice de pesos.
- Pruebas de smoke test en integracion continua: `python inference.py --smoke-test` permite verificar en Python 3.12 con torch 2.8.0 y transformers 4.56.2 que el flujo de creacion de un modelo aleatorio y generacion en CPU no se rompe.
- Analisis de costes de almacenamiento: con 12 TB en BF16 y 5 GB de carga media por shard, resulta adecuado para dimensionar infraestructura de disco, red y transferencia en proyectos de modelos de gran escala.
- Documentacion de reproducibilidad: conservar el indice y los 2400 shards de la misma revision en un unico directorio es un escenario practico para auditorias de versiones de checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion, ni comparaciones de throughput o latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; en BF16 el checkpoint ocupa 12 TB, por lo que no cabe en ningun dispositivo comercial individual sin sharding o un esquema de memoria fuera de nucleo no documentado.
- GPU recomendadas: no disponible; el tamano declarado impide ejecutarlo en A100 (80 GB), H100 (80 GB) o RTX 4090 (24 GB) sin un mecanismo de distribucion o de ejecucion parcial.
- Ejecucion en GPU de consumo: no cabe en las tarjetas consumer habituales (RTX 4090 24 GB, RTX 3090 24 GB, etc.).
- Opciones de despliegue: la model card solo menciona carga de tensores con safetensors y un smoke test en CPU con torch 2.8.0 y transformers 4.56.2; no se documenta soporte con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemini-4-Carbon | 6 billones (declarados), MoE 256 expertos | 32768 | no disponible | Hugging Face `TomZzz/gemini-4-carbon` y GitHub `1nsaneeee/gemini-4-carbon` |
| Mixtral 8x7B | ~47 000 millones | mayor que 32768, no disponible aqui | Apache 2.0 en su version original | publico en Hugging Face |
| Mixtral 8x22B | ~141 000 millones | mayor que 32768, no disponible aqui | Apache 2.0 en su version original | publico en Hugging Face |
| no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a estos modelos porque la arquitectura declarada es `MixtralForCausalLM` y no se han publicado datos de benchmark que permitan comparaciones de rendimiento.

## Limitaciones y advertencias

- Ausencia total de datos de entrenamiento: no hay evidencia en la ficha de que los pesos hayan sido entrenados; el único test de generación mencionado usa un modelo aleatorio diminuto.
- Licencia no disponible: el repositorio de Hugging Face no declara licencia, lo que impide usar el modelo en produccion o redistribuirlo con garantias legales.
- Tamano impracticable: 12 TB en BF16 y 2400 shards hacen inviable la ejecucion en hardware convencional y encarecen almacenamiento y transferencia.
- Sesgos conocidos: no disponibles; no hay evaluaciones de sesgo ni documentacion del corpus.
- Riesgo de alucinacion: no evaluado; tampoco hay datos de rendimiento que permitan estimarlo.
- Limitaciones de idioma: los idiomas soportados no se declaran en la model card ni en Hugging Face.
- Metadatos incompletos: pipeline no disponible, etiquetas limitadas (`mixtral`, `region:us`), 0 descargas, 1 me gusta y última actualizacion el 30 de diciembre de 2026.
- Dependencia de un repositorio externo: los pesos se obtienen con `fetch_weights.py` desde GitHub, con requisitos de Python 3.8+, y el smoke test exige Python 3.12, torch 2.8.0 y transformers 4.56.2; cualquier cambio de revisión entre indice y shards rompe la carga.
- Para produccion, el modelo no es apto: no se documentan benchmarks, cuantizacion, soporte de servidores de inferencia ni requisitos de memoria funcionales.

## Enlaces

- Hugging Face: https://huggingface.co/TomZzz/gemini-4-carbon
- Repositorio GitHub (enlazado en la model card): https://github.com/1nsaneeee/gemini-4-carbon
- Guia de checkpoints shardeados de Transformers: https://huggingface.co/docs/transformers/en/big_models#sharded-checkpoints
- Documentacion de Safetensors: https://huggingface.co/docs/safetensors/en/index
- Guia de ficheros grandes en GitHub: https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github
