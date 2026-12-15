# robrrrrt/Inkling-2-Mini-oQ2h-v2-mtp

## Resumen

Inkling-2-Mini-oQ2h-v2-mtp es un checkpoint cuantizado del modelo base thinkingmachines/Inkling-2-Mini, publicado por el usuario robrrrrt en Hugging Face. Se trata de una cuantizacion mixta de precision variable (oQ) en formato oQh trellis v2, con un promedio efectivo de 3,040 bits por peso para el checkpoint completo, generada con el convertidor standalone de oMLX sobre Linux con CUDA (NVIDIA H200) a partir de los pesos en bfloat16 del modelo original.

El checkpoint esta pensado para ejecutarse en oMLX 0.8.6rc2 o posterior (no carga en versiones anteriores de oMLX ni en mlx-lm o mlx-vlm estandar) y esta etiquetado como beta: se ha verificado que carga y genera en Apple silicon, pero no hay benchmarks de calidad publicados. Incluye la cabeza MTP (DSpark draft) del modelo original, lo que permite decodificacion especulativa con una tasa de aceptacion del 77 % medida en M5 Max, y excluye el vision tower, por lo que es un modelo solo de texto.

Su relevancia radica en que demuestra una via para reducir un modelo MoE de gran contexto (hasta 1024K tokens segun la model card del original) a unos 10 GB de almacenamiento, manteniendo un contexto operativo de hasta 725K tokens en un Mac de 48 GB y 1024K en 64 GB o mas, con velocidades de decodificacion de 110-120 tokens/s en M5 Max.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con expertos enrutados; incluye cabeza MTP (DSpark draft) para decodificacion especulativa |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado y no debe inferirse) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024K tokens (limite del modelo); contexto operativo segun memoria del Mac: 136K-195K en 24 GB, 371K-460K en 36 GB, 725K en 48 GB, 1024K en 64 GB o mas |
| Tipos de cuantizacion | oQh trellis v2, cuantizacion mixta de precision variable; 3,040 bits/peso efectivos de media; etiqueta 2-bit; expertos enrutados almacenados como codigos trellis v2 (tq_words, signos de rotacion y escalas por fila) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato oQh v2, libreria mlx); tamano de repo 10,1 GB (archivo 10,0 GB) |

## Arquitectura y entrenamiento

El modelo base, thinkingmachines/Inkling-2-Mini, es una arquitectura MoE con expertos enrutados almacenados originalmente en NVFP4 (modelopt) y pesos en bfloat16 en la revision `5703cc202c340ac1bfcaa761345d5fd4cfc1d21c`. Este checkpoint no reentrena el modelo: aplica cuantizacion post-entrenamiento con el escritor oQh v2 de oMLX, ejecutado en Linux con CUDA sobre una NVIDIA H200 (140 GiB, driver 580.196.07), usando MLX 0.32.5.dev y calibracion con 128 muestras de 512 tokens. Las matrices de Gram y el feedback de error se calcularon con el backend CUDA de MLX (con `MLX_ENABLE_TF32=0`, precision float32 completa), la busqueda trellis en un helper CUDA y las factorizaciones en CPU con NumPy.

La innovacion principal es el formato oQh trellis: en lugar de niveles uniformemente espaciados, almacena la mayoria de los pesos como codigos trellis, lo que conserva mas calidad por bit que el formato oQe estandar de MLX al mismo tamano de archivo, a costa de una decodificacion unos pocos por ciento mas lenta. El planificador oQ elige los bits por tensor. Los expertos enrutados, que en origen estaban en NVFP4, se dequantizan y recodifican con trellis oQh porque a 2 bits quedan por debajo de la precision original. La cabeza MTP (`mtp.safetensors`) se copia sin cambios con su `mtp_config`. No se han publicado datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, etiqueta conversational).
- Razonamiento con modo thinking: la model card del original menciona etiquetas think y el autor advierte de razonamiento repetitivo como limitacion conocida.
- Generacion de codigo: en la prueba de carga en M5 Max escribio un parser de duraciones ISO-8601 funcional con sus cinco tests pasando a temperatura 1.0.
- Decodificacion especulativa mediante la cabeza MTP/DSpark incluida, con aproximadamente el 77 % de tokens borrador aceptados; desactivarla ahorra unos 1,4 GB (medido en el build oQ3.5h) a cambio de velocidad, sin cambiar la calidad.
- Contexto muy largo: hasta 1024K tokens segun el modelo original, con KV cache de aproximadamente 4,0 GiB por cada 128K tokens en fp16.
- Solo texto: el vision tower del modelo original se ha omitido en este checkpoint.
- Soporte de tool calling, function calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos en local: con hasta 725K tokens de contexto en un Mac de 48 GB, el modelo puede ingerir libros completos, expedientes o bases de codigo enteras en una sola ventana y responder preguntas sobre ellas sin fragmentacion.
- Asistente de programacion en Apple silicon: el modelo genera codigo funcional (parser ISO-8601 con tests pasando en la prueba del autor) a 110-120 tokens/s en M5 Max, adecuado para autocompletado y generacion de scripts en un entorno de desarrollo local sin GPU dedicada.
- Resumen y extraccion de informacion en flujos batch: la ventana de 1024K y el bajo peso en disco (10 GB) permiten procesar lotes de documentos largos en un unico equipo, reduciendo costes frente a APIs en la nube.
- Prototipado de agentes con decodificacion especulativa: la cabeza MTP incluida acelera la generacion autoregresiva un 77 % de aceptacion de borradores, util en bucles de razonamiento multi-paso donde la latencia importa.
- Despliegue en portatiles de 24-36 GB: con contextos de 136K-460K tokens segun el limite de memoria configurado, es viable para chat de larga duracion y analisis de repositorios medianos en equipos consumer.
- Evaluacion de tecnicas de cuantizacion: el checkpoint sirve como caso de estudio reproducible del formato oQh trellis v2 y del pipeline CUDA standalone de oMLX para investigadores que comparan metodos de compresion a 2-3 bits.
- Razonamiento con modo thinking en tareas de codigo: el modelo base soporta etiquetas think; util para depuracion y planificacion de cambios, siempre con la precaucion de usar la configuracion de muestreo recomendada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la informacion disponible. El autor indica explicitamente que la prueba en Apple silicon es una comprobacion de carga y generacion, no un benchmark.

Datos operativos medidos por el autor en Apple M5 Max (48 GB, macOS 27.2.1):

| Metrica | Valor |
|---|---|
| Tamano cargado | 10,34 GB |
| Velocidad de decodificacion | 110-120 tokens/s (batch 1) |
| Aceptacion de tokens MTP | ~77 % |
| Ahorro al desactivar MTP | ~1,4 GB (medido en oQ3.5h) |
| KV cache | ~4,0 GiB por 128K tokens (fp16) |

## Requisitos de hardware

- VRAM/memoria para inferencia: archivo de 10,0 GB; tamano cargado de 10,34 GB en oMLX; el presupuesto de memoria de oMLX cuenta los pesos a 1,05x el tamano de archivo, mas una reserva del 8 % de RAM (3-8 GB) y un tope del 92 % del limite wired de GPU menos 0,5 GB.
- Contexto maximo por memoria en Apple silicon (guardia balanced, total entre peticiones concurrentes): 24 GB -> 136K (limite 2/3) o 195K (limite 75 %); 36 GB -> 371K o 460K; 48 GB -> 725K; 64 GB, 96 GB y 128 GB -> 1024K completos.
- GPU recomendadas: Apple M5 Max (48 GB) probado por el autor; la cuantizacion se genero en NVIDIA H200 (140 GiB). No hay datos de ejecucion en GPUs NVIDIA consumer ni de datacenter para este checkpoint.
- Cabe en consumer GPU: si, en equipos Apple silicon de 24 GB o mas (con contexto reducido); en GPUs consumer NVIDIA no hay datos disponibles.
- Opciones de despliegue: oMLX 0.8.6rc2 o posterior exclusivamente; mlx-lm y mlx-vlm estandar no pueden cargarlo (formato oQh v2). vLLM, llama.cpp, Ollama y TGI no son compatibles con el formato.
- Latencia y throughput: 110-120 tokens/s en M5 Max con batch 1; decodificacion unos pocos por ciento mas lenta que oQe al mismo nivel de bits.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (ni parametros del modelo base, ni benchmarks de calidad, ni resultados de otras cuantizaciones mas alla de una mencion cualitativa al build oQ3.5h del mismo autor). Comparativa: no disponible.

## Limitaciones y advertencias

- Beta: construido con el convertidor standalone Linux/CUDA de oMLX, que no es una release oficial; solo se ha probado la carga y generacion en Apple silicon, sin benchmarks de calidad.
- Requiere oMLX 0.8.6rc2 o posterior; versiones anteriores, mlx-lm y mlx-vlm no pueden cargarlo. La carga necesita un build de oMLX que lea oQh v2.
- Riesgo de bucles de repeticion: en una ejecucion greedy (temperatura 0) el modelo entro en un bucle repetitivo; hay que usar el muestreo de `generation_config.json` (temperatura 1.0 recomendada). La model card del original tambien lista el razonamiento repetitivo como limitacion conocida.
- Perdida de calidad por cuantizacion: la comparacion con el NVFP4 original sugiere que los bucles observados apuntan a perdida de cuantizacion, no al runtime; el autor lo califica de indicativo, no de benchmark.
- Solo texto: el vision tower del modelo original se ha omitido, por lo que no hay capacidades de vision.
- Idiomas soportados: no disponibles; no hay informacion sobre cobertura multilingue.
- La cuantizacion no es byte-identica a una conversion en Mac (las matmuls en M5 usan TF32; aqui se uso float32 completo).
- Licencia Apache 2.0: permite uso comercial, pero el estado beta y la ausencia de benchmarks de calidad desaconsejan produccion sin evaluacion propia.
- El recuento de parametros del repo no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/robrrrrt/Inkling-2-Mini-oQ2h-v2-mtp
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio oQ/oMLX: https://github.com/jundot/omlx
- PR del formato oQh trellis: https://github.com/jundot/omlx/pull/6211
- Ultima release de oMLX: https://github.com/jundot/omlx/releases/latest
- Commit del builder (rama feat/standalone-cuda-oqh): https://github.com/robrrrrt/omlx/commit/84f847b3d3785837fda26c4b6931ecb78d5dbcba
- Contenedor del helper CUDA: jundot/omlx-cuda-helper@sha256:512b97ed88b56b5e58881e329330e1184e3ec863059622b61d181bdbb4637599
