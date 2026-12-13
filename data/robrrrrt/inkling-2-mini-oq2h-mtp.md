# robrrrrt/Inkling-2-Mini-oQ2h-mtp

## Resumen

Inkling-2-Mini-oQ2h-mtp es una cuantizacion de 2 bits del modelo thinkingmachines/Inkling-2-Mini, publicada por el usuario robrrrrt. No se trata de un modelo original, sino de un checkpoint derivado producido con oQ (oMLX v0.8.6rc1), la herramienta de cuantizacion de precision mixta del ecosistema oMLX. El resultado es un checkpoint con un promedio efectivo de 3,040 bits por peso, pensado para ejecutarse con la libreria MLX en Apple silicon.

El modelo base Inkling-2-Mini pertenece a la familia Inkling de Thinking Machines y, por los metadatos del repo, incorpora una arquitectura con expertos enrutados (los pesos de los expertos enrutados se cuantizan por separado) y una cabeza MTP/DSpark de decodificacion especulativa. La cuantizacion conserva esa cabeza MTP y descarta la torre de vision, por lo que el checkpoint es exclusivamente de texto.

Su relevancia practica es doble: por un lado, demuestra que el modelo base puede comprimirse hasta ~10 GB y ejecutarse en un Mac de 24 GB de memoria unificada con velocidades de decodificacion de 110-120 tokens/s; por otro, el autor advierte explicitamente de que es una version beta sin benchmarks de calidad y con senales de perdida por cuantizacion (bucles de repeticion en decodificacion greedy). Es, por tanto, un artefacto experimental para evaluacion, no un checkpoint listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con expertos enrutados (MoE, inferido de la cuantizacion por expertos); cabeza MTP/DSpark incluida |
| Parametros totales | no disponible (el autor indica que el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1024K tokens (limite del modelo base); limitado en la practica por la memoria del dispositivo |
| Tipos de cuantizacion | oQh v2 con codificacion trellis (oQ2h), promedio efectivo de 3,040 bits/peso; expertos enrutados en codigos trellis de 2 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con fichero `mtp.safetensors` separado para la cabeza MTP |
| Tamano del repo | 10,1 GB (fichero de pesos 10,0 GB) |
| Libreria de inferencia | MLX (requiere build de oMLX que lea oQh v2; mlx-lm y mlx-vlm estandar no pueden cargarlo) |
| Calibracion | 128 muestras de 512 tokens |
| Fuente de cuantizacion | thinkingmachines/Inkling-2-Mini en bfloat16, revision `5703cc202c340ac1bfcaa761345d5fd4cfc1d21c` |

## Arquitectura y entrenamiento

El checkpoint deriva del modelo base Inkling-2-Mini, cuyos pesos originales de los expertos enrutados estaban en NVFP4 (modelopt). Al cuantizar a 2 bits, el autor dequantiza esos expertos y los recodifica con el esquema trellis de oQh v2, que almacena por experto codigos (`tq_words`), signos de rotacion y escalas de fila. La cuantizacion se realizo en Linux con CUDA (una NVIDIA H200 de 140 GiB) usando el conversor standalone de oMLX, con matrices de Gram y feedback de error calculados en el backend CUDA de MLX, busqueda trellis en un helper CUDA y factorizaciones en CPU con NumPy. Los matmuls en float32 se ejecutaron a precision completa (`MLX_ENABLE_TF32=0`).

Se conserva la cabeza MTP de Inkling (DSpark), copiada sin cambios junto con su `mtp_config`, lo que permite decodificacion especulativa. La torre de vision del modelo base se ha eliminado, de modo que este checkpoint es solo texto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y de razonamiento, con el modo de razonamiento del modelo base (etiquetas think).
- Generacion de codigo: en la prueba del autor genero un parser de duraciones ISO-8601 funcional cuyos cinco tests pasaron.
- Decodificacion especulativa mediante la cabeza MTP/DSpark incluida; el autor reporta ~77% de tokens borrador aceptados.
- Contexto largo: el modelo base soporta hasta 1024K tokens, aunque en la practica el limite lo marca la memoria del dispositivo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision y audio: no soportados (la torre de vision fue excluida de este checkpoint).

## Casos de uso

- Evaluacion de cuantizacion extrema en Apple silicon: servir el modelo con oMLX en un Mac de 24-48 GB para medir la degradacion de calidad a ~3 bits/peso frente al modelo base NVFP4, usando prompts controlados y comparando salidas.
- Prototipado local de asistentes conversacionales: con 10 GB de pesos y 110-120 tokens/s en un M5 Max, permite iterar sobre prompts y flujos conversacionales sin GPU dedicada.
- Generacion de codigo en local para tareas acotadas: el checkpoint produjo codigo funcional con tests en la prueba del autor, adecuado para scripts y utilidades pequenas en entornos sin conexion.
- Procesamiento de documentos largos en dispositivos con mucha memoria: con 64 GB o mas se alcanza el contexto completo de 1024K tokens, util para resumir o consultar corpus extensos en local.
- Investigacion sobre decodificacion especulativa: la cabeza MTP incluida y el dato de ~77% de aceptacion permiten estudiar el equilibrio entre velocidad y memoria (desactivarla ahorra ~1,4 GB).
- Pruebas de regresion de runtimes MLX/oMLX: al requerir un build especifico de oMLX que lea oQh v2, sirve como caso de prueba para validar cargadores y kernels de cuantizacion.
- Despliegue experimental en estaciones Linux con CUDA: aunque el checkpoint es MLX, el pipeline de conversion documentado (oMLX con backend CUDA) permite reproducir la cuantizacion en hardware NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la informacion disponible. El autor indica explicitamente que no hay benchmarks de calidad y que las pruebas realizadas son de carga y generacion, no comparativas.

Datos operativos reportados por el autor (Apple M5 Max, 48 GB, oMLX upstream `5872dbca`, MLX 0.32.5, batch 1):

| Metrica | Valor |
|---|---|
| Tamano cargado | 10,34 GB |
| Velocidad de decodificacion | ~110-120 tokens/s |
| Aceptacion de tokens borrador (MTP) | ~77% |
| Ahorro al desactivar MTP | ~1,4 GB (medido en el build oQ3.5h) |
| KV cache | ~4,0 GiB por 128K tokens (fp16) |

Contexto maximo sostenible por memoria del Mac (guarda de memoria equilibrada de oMLX):

| Memoria del Mac | Contexto |
|---|---|
| 24 GB | 136K (limite 2/3) / 195K (limite 75%) |
| 36 GB | 371K (limite 2/3) / 460K (limite 75%) |
| 48 GB | 725K |
| 64 GB | 1024K (completo) |
| 96 GB | 1024K (completo) |

## Requisitos de hardware

- VRAM/memoria unificada: ~10,3 GB para los pesos; el KV cache anade ~4,0 GiB por cada 128K tokens en fp16.
- Apple silicon: probado en un M5 Max de 48 GB. Con 24 GB se puede ejecutar con contexto de 136K-195K tokens; con 36 GB, hasta 371K-460K; con 64 GB o mas, el contexto completo de 1024K.
- GPU NVIDIA: no hay pruebas de inferencia publicadas en este repo; la H200 solo se uso para la conversion. No se dispone de datos de VRAM en CUDA.
- GPU de consumo: cabe en Mac con memoria unificada de 24 GB o superior; no hay datos para GPUs de consumo NVIDIA o AMD.
- Opciones de despliegue: exclusivamente oMLX con soporte de lectura de oQh v2; mlx-lm y mlx-vlm estandar no pueden cargar el checkpoint. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~110-120 tokens/s de decodificacion en M5 Max de 48 GB con batch 1, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-oQ2h-mtp (este) | no disponible | hasta 1024K (limitado por memoria) | oQh v2 trellis, ~3,04 bits/peso | Apache 2.0 | MLX con oMLX oQh v2 |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | hasta 1024K | bfloat16 / NVFP4 original | Apache 2.0 | MLX y otros runtimes compatibles |
| Build oQ3.5h del mismo autor | no disponible | hasta 1024K | oQ3.5h, mayor precision | Apache 2.0 | MLX con oMLX |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes; la comparacion se limita a tamano, precision y compatibilidad de runtime.

## Limitaciones y advertencias

- Estado beta: el autor lo marca como beta, construido con un conversor standalone que no forma parte de una release de oMLX, y pide reportar problemas en la pestana Community del repo.
- Perdida por cuantizacion: en una prueba con greedy decoding el modelo entro en un bucle de repeticion; el modelo original NVFP4 no lo hizo en la misma prueba. El autor lo atribuye a la cuantizacion, no al runtime.
- Muestreo obligatorio: debe usarse la configuracion de `generation_config.json` (temperatura 1.0 recomendada); a temperatura 0 se observo bucle de repeticion.
- Sin benchmarks de calidad: no hay evaluaciones publicadas; las pruebas son de carga y generacion con uno o pocos prompts, indicativas y no concluyentes.
- Compatibilidad restringida: requiere un build de oMLX que lea oQh v2; no funciona con mlx-lm ni mlx-vlm estandar.
- Solo texto: la torre de vision fue excluida, por lo que no hereda capacidades multimodales del modelo base.
- Repeticion como limitacion conocida: la model card del modelo original ya lista el razonamiento repetitivo como limitacion.
- Idiomas, sesgos y alucinacion: no hay informacion especifica en la documentacion proporcionada; al ser una cuantizacion agresiva, es razonable esperar mayor propension a errores que en el modelo base, pero no hay mediciones.
- Licencia Apache 2.0: permite uso comercial, pero el estado beta y la falta de benchmarks desaconsejan produccion sin evaluacion propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/robrrrrt/Inkling-2-Mini-oQ2h-mtp
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
- Commit del build usado: https://github.com/robrrrrt/omlx/commit/84f847b3d3785837fda26c4b6931ecb78d5dbcba
- Contenedor CUDA helper: `jundot/omlx-cuda-helper@sha256:512b97ed88b56b5e58881e329330e1184e3ec863059622b61d181bdbb4637599`
