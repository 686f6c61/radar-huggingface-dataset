# robrrrrt/Inkling-2-Mini-oQ3.5h-v2-mtp

## Resumen

Inkling-2-Mini-oQ3.5h-v2-mtp es una cuantizacion mixta del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario robrrrrt. El checkpoint resultante pesa 13,7 GB y contiene 22.457.808.160 parametros (22,46 mil millones) en formato MLX safetensors. La cuantizacion se realizo con la herramienta oQ de oMLX (version 0.8.6rc1) en su variante oQh v2, que combina almacenamiento afín de 3 bits con codigos trellis de 3 y 3,5 bits para distintas partes del modelo, logrando un promedio efectivo de 4,154 bits por peso.

El interes de esta ficha radica en que se trata de un artefacto de cuantizacion experimental (estado beta) orientado a ejecucion en Apple Silicon mediante MLX, no a un modelo entrenado desde cero. El autor advierte explicitamente de que no hay benchmarks de calidad publicados y de que el proceso de conversion se ejecuto en Linux con CUDA (una NVIDIA H200), no en un Mac, lo que produce pesos no identicos bit a bit a los de una conversion nativa en Apple. El modelo base Inkling-2-Mini pertenece a Thinking Machines y el checkpoint conserva su licencia Apache 2.0.

La relevancia actual es doble: por un lado, demuestra un flujo de cuantizacion mixta con precision adaptativa por tensor; por otro, incluye la cabeza MTP (multi-token prediction) del modelo original, lo que permite decodificacion especulativa con un drafter DSpark integrado y una tasa de aceptacion medida del 76-79 % en pruebas del autor. La longitud de contexto declarada del modelo base es de 1024K tokens, aunque el limite practico depende de la memoria disponible en el hardware de destino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Inkling-2-Mini); checkpoint cuantizado para MLX |
| Parametros totales | 22.457.808.160 (22,46 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024K tokens (limite del modelo base); en la practica limitado por memoria del dispositivo |
| Tipos de cuantizacion | Mixta: afín 3 bits grupo 64, oQh v2 trellis 3 bits y oQh v2 trellis 3,5 bits; promedio efectivo 4,154 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), requiere build de oMLX que lea oQh v2 |

## Arquitectura y entrenamiento

El checkpoint no entrena un modelo nuevo: cuantiza el modelo base thinkingmachines/Inkling-2-Mini (revision 5703cc202c340ac1bfcaa761345d5fd4cfc1d21c, pesos bfloat16). La arquitectura subyacente es la del modelo base, un transformer con cabeza MTP (multi-token prediction) que se conserva en este checkpoint. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo original dentro de la informacion proporcionada.

La innovacion tecnica esta en el proceso de cuantizacion. Se uso oMLX v0.8.6rc1 (commit f7239fd0, rama feat/standalone-cuda-oqh sobre upstream 8460f8d2) con el escritor oQh v2, ejecutado en Linux con CUDA sobre una NVIDIA H200 de 140 GiB. Las matrices de Gram y el error feedback se calcularon con el backend CUDA de MLX, la busqueda trellis corrio en un helper CUDA y las factorizaciones en CPU con NumPy. La calibracion empleo 128 muestras de 512 tokens. Se fijo MLX_ENABLE_TF32=0 para que todas las matmuls en float32 se ejecutaran a precision completa. Los expertos enrutados se almacenan como codigos trellis oQh v2 (tq_words, signos de rotacion y escalas de fila por experto), un layout que stock mlx-lm y mlx-vlm no pueden cargar. La distribucion de bits es adaptativa: 13.999 mil millones de pesos (53,049 %) en afín 3 bits grupo 64 a 3,50 bits/peso efectivos, y 1.019 mil millones de pesos (3,862 %) en trellis 3 bits a 3,02 bits/peso, con el resto repartido en trellis 3,5 bits y otras precisiones.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun la pipeline text-generation declarada.
- Razonamiento y generacion de codigo: en la prueba del autor genero un parser de duraciones ISO-8601 que paso sus propios tests en 2 de 4 ejecuciones.
- Decodificacion especulativa mediante la cabeza MTP incluida y el drafter DSpark empaquetado, con 76-79 % de tokens aceptados.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision y audio: no incluidos; este checkpoint es solo texto (sin torre de vision ni audio).
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta pensado para ejecutarse con oMLX en Macs; con 13,7 GB de pesos cabe en equipos de 24 GB o mas y permite generar a 100-115 tokens/s en un M5 Max de 48 GB.
- Procesamiento de documentos largos: con hasta 1024K tokens de contexto en equipos de 96 GB o mas (963K en 64 GB), permite resumir o consultar corpus extensos en una sola pasada sin troceado.
- Asistencia de codigo en local: el modelo genera codigo funcional en pruebas informales; util para autocompletado o generacion de scripts en entornos sin conexion, con validacion posterior obligatoria.
- Prototipado de agentes conversacionales: la ventana de contexto larga y la generacion multi-turno permiten mantener historiales extensos en un asistente de proposito general desplegado en estacion de trabajo.
- Experimentacion con cuantizacion mixta: sirve como referencia para investigadores que quieran comparar layouts oQh v2 frente a cuantizaciones afines estandar en tareas de generacion.
- Decodificacion especulativa en produccion ligera: la cabeza MTP integrada permite acelerar la generacion sin un modelo drafter externo, util en servicios de baja concurrencia sobre hardware Apple.
- Evaluacion de robustez de modelos cuantizados: al ser un checkpoint beta sin benchmarks, es adecuado para pruebas controladas de calidad antes de adoptarlo en un pipeline real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no hay benchmarks de calidad y que las pruebas realizadas son de carga y generacion, no de calidad. Los unicos datos medidos son de rendimiento en un Apple M5 Max (48 GB, macOS 27.2.1, oMLX upstream 5872dbca, mlx 0.32.5, batch 1):

| Metrica | Valor medido |
|---|---|
| Tamano cargado en memoria | 13,74 GB |
| Velocidad de decodificacion | 100-115 tokens/s |
| Aceptacion del drafter MTP | 76-79 % de tokens redactados aceptados |
| Exito en tarea de codigo (parser ISO-8601) | 2 de 4 ejecuciones con tests superados |
| KV cache | ~4,0 GiB por 128K tokens (fp16) |

## Requisitos de hardware

- VRAM/RAM estimada: 13,7 GB de pesos en disco; en memoria se cuenta a 1,05x el tamano de fichero. El KV cache consume ~4,0 GiB por cada 128K tokens en fp16.
- GPU recomendadas: el checkpoint es MLX, por lo que el destino natural son chips Apple (M-series). La conversion se hizo en una NVIDIA H200, pero la inferencia probada es en Apple Silicon. No hay datos de ejecucion en GPU NVIDIA o AMD para este checkpoint.
- Cabe en GPU de consumo: si, en Macs con 24 GB o mas de memoria unificada. Contexto maximo segun memoria: 21K (24 GB, limite 2/3), 80K (24 GB, limite 75 %), 256K (36 GB, 2/3), 345K (36 GB, 75 %), 610K (48 GB), 963K (64 GB), 1024K (96 GB y 128 GB).
- Opciones de despliegue: exclusivamente oMLX con soporte de lectura oQh v2. Stock mlx-lm y mlx-vlm no pueden cargarlo. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 100-115 tokens/s de decodificacion en M5 Max de 48 GB con batch 1 y guardia de memoria equilibrada. No hay datos de throughput con mayor concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-oQ3.5h-v2-mtp (este) | 22,46B | 1024K (teorico) | Mixta oQh v2, 4,154 bits/peso | Apache 2.0 | MLX via oMLX |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | 1024K | bfloat16 | Apache 2.0 | MLX / safetensors |
| Otras cuantizaciones del mismo base | no disponible | 1024K | no disponible | Apache 2.0 | no disponible |

No se dispone de datos de benchmarks que permitan comparar calidad con alternativas de la misma categoria. La comparacion con el modelo base solo puede hacerse en terminos de tamano (13,7 GB cuantizado frente a pesos bfloat16) y de requisitos de runtime.

## Limitaciones y advertencias

- Estado beta: el autor lo marca como tal y advierte de que no hay benchmarks de calidad; no debe asumirse paridad con el modelo base.
- Requiere un build especifico de oMLX que lea el layout oQh v2; no funciona con mlx-lm ni mlx-vlm estandar.
- La conversion se hizo en Linux con CUDA y no es identica bit a bit a una conversion nativa en Mac (las matmuls de esta usan TF32 en GPUs M5; aqui se forzo float32).
- Riesgo de bucles de repeticion: en una ejecucion greedy (temperatura 0) el modelo entro en un bucle; se recomienda usar el muestreo de generation_config.json (temperatura 1.0).
- Calidad de codigo inconsistente en las pruebas: solo 2 de 4 ejecuciones superaron los tests propios en la tarea del parser ISO-8601.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingue.
- Solo texto: sin torre de vision ni audio.
- Contexto practico limitado por memoria: en Macs de 24 GB el limite baja a 21K-80K tokens segun la guardia de memoria.
- Licencia Apache 2.0 permite uso comercial, pero el estado beta y la ausencia de evaluacion desaconsejan produccion sin validacion propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/robrrrrt/Inkling-2-Mini-oQ3.5h-v2-mtp
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
- Commit de oMLX usado: https://github.com/robrrrrt/omlx/commit/f7239fd05f872db3fd2fdc74cbbb104330be7fb0
- Rama de cuantizacion CUDA: https://github.com/robrrrrt/omlx (rama feat/standalone-cuda-oqh)
