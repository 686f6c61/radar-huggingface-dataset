# robrrrrt/Inkling-2-Mini-oQ3.5h-mtp

## Resumen

Inkling-2-Mini-oQ3.5h-mtp es una cuantización de precisión mixta del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario robrrrrt. Se trata de un checkpoint de solo texto generado con la herramienta de cuantización oQ de oMLX (versión v0.8.6rc1) mediante su escritor oQh v2, ejecutado sobre una NVIDIA H200 en Linux con CUDA. El resultado es un checkpoint en formato MLX con un promedio efectivo de 4,154 bits por peso y un tamaño de 13,7 GB, pensado para ejecutarse en Apple silicon.

El modelo conserva la cabeza MTP (multi-token prediction) del modelo original, lo que permite decodificación especulativa con un drafter DSpark/MTP que acelera la generación. El autor lo marca explícitamente como beta: no hay benchmarks de calidad publicados y las pruebas realizadas son únicamente de carga y generación, no de rendimiento comparativo.

La relevancia de esta ficha es doble: por un lado documenta una técnica de cuantización poco habitual (trellis-coded con códigos oQh v2 y calibración en CUDA), y por otro advierte de que el checkpoint requiere una build específica de oMLX, ya que ni mlx-lm ni mlx-vlm estándar pueden cargarlo. El modelo base pertenece a la familia Inkling-2 de Thinking Machines, con una ventana de contexto declarada de 1024K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y cabeza MTP; derivada de Inkling-2-Mini |
| Parametros totales | no disponible (el recuento de parametros no esta verificado y no debe inferirse del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024K tokens (limite del modelo); en la practica depende de la memoria del equipo |
| Tipos de cuantizacion | oQ3.5h de precision mixta, promedio efectivo de 4,154 bits/peso; expertos enrutados en codigos trellis oQh v2 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con libreria MLX; requiere build de oMLX que lea oQh v2 |
| Tamano del repositorio | 13,7 GB |
| Cabeza MTP | incluida (drafter DSpark/MTP) |
| Modalidades | solo texto (sin torre de vision ni audio) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo base thinkingmachines/Inkling-2-Mini, que emplea una arquitectura de mezcla de expertos con atencion transformer y una cabeza de prediccion multi-token (MTP). La cuantizacion se realizo con el escritor oQh v2 de oMLX, que almacena los expertos enrutados como codigos trellis (tq_words, signos de rotacion y escalas de fila por experto), en lugar del formato oQh v1. Las matrices de Gram y la retroalimentacion de error se calcularon con el backend CUDA de MLX, la busqueda trellis se ejecuto en un helper CUDA y las factorizaciones en CPU con NumPy.

El proceso de calibracion uso 128 muestras de 512 tokens y se forzo precision float32 completa en todas las matmuls (MLX_ENABLE_TF32=0). El autor advierte de que el resultado no es byte-identico a una conversion en Mac, donde las matmuls usan TF32 en GPUs de clase M5. Se aplicaron 22 commits sobre el upstream 8460f8d2 de oMLX, incluyendo soporte para cuantizar solo texto, preservar la cabeza MTP, reanudar rangos de expertos tras interrupciones y corregir desbordamientos de segmented_mm en las Grams de expertos en CUDA. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento de multiples pasos.
- Generacion de codigo: en la prueba del autor resolvio un parser de duraciones ISO-8601 que paso sus propios tests en 2 de 4 ejecuciones con temperatura 1.0.
- Decodificacion especulativa mediante la cabeza MTP incluida: entre el 76 % y el 79 % de los tokens redactados fueron aceptados en la prueba realizada.
- Capacidad de contexto largo: el modelo declara hasta 1024K tokens, aunque el limite practico lo fija la memoria del equipo.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: la model card del modelo base aparece etiquetada como base_model:thinkingmachines/Inkling-2-Mini, pero no se detalla el comportamiento de las etiquetas think en este checkpoint.
- Vision y audio: no soportados en este checkpoint (solo texto).

## Casos de uso

- Prototipado local en Apple silicon: el checkpoint esta pensado para cargarse y ejecutarse con oMLX en Macs; con 13,7 GB de pesos y una cache KV de unos 4,0 GiB por cada 128K tokens, un Mac de 48 GB puede mantener unos 610K tokens de contexto, lo que permite experimentar con ventanas muy largas sin infraestructura de servidor.
- Generacion de codigo asistida en el escritorio: el modelo produce codigo funcional (verificado en la prueba del parser ISO-8601) y puede integrarse en editores o asistentes locales que corran sobre MLX, aunque la tasa de exito observada (2 de 4) aconseja revision humana.
- Procesamiento de documentos largos: con contexto de hasta 610K-1024K tokens segun la memoria del Mac, es adecuado para resumir o consultar corpus extensos (informes, transcripciones, bases de codigo) en una sola pasada.
- Experimentacion con cuantizacion de precision mixta: sirve como caso de estudio para investigadores que quieran evaluar el impacto de la cuantizacion oQh v2 trellis-coded frente al modelo original en bfloat16 o NVFP4.
- Evaluacion de decodificacion especulativa: la cabeza MTP incluida permite medir la tasa de aceptacion del drafter (76-79 % en la prueba) y comparar velocidad con y sin MTP (desactivarlo ahorra unos 1,4 GB y reduce la velocidad sin cambiar la calidad).
- Desarrollo y depuracion de runtimes MLX: al requerir una build concreta de oMLX (rama feat/standalone-cuda-oqh), es util para validar la compatibilidad de cargadores oQh v2 y detectar regresiones en el pipeline de cuantizacion.
- Chat conversacional local de bajo volumen: con decodificacion de 100-115 tokens/s en un M5 Max, puede sostener conversaciones interactivas en un equipo personal, siempre usando la configuracion de muestreo de generation_config.json.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la informacion disponible. El autor indica explicitamente que no hay benchmarks de calidad y que las pruebas realizadas son de carga y generacion. Los unicos datos medidos son de velocidad y comportamiento en una unica prueba:

| Metrica | Resultado | Contexto |
|---|---|---|
| Tamano cargado | 13,74 GB | Apple M5 Max, 48 GB, oMLX |
| Velocidad de decodificacion | 100-115 tokens/s | batch 1, guard de memoria equilibrado |
| Aceptacion del drafter MTP | 76-79 % | decodificacion especulativa con DSpark/MTP |
| Exito en tarea de codigo | 2 de 4 ejecuciones | parser ISO-8601, temperatura 1.0 |
| Comportamiento en greedy | bucle de repeticion en una ejecucion | temperatura 0 |

## Requisitos de hardware

- VRAM o memoria unificada: el checkpoint ocupa 13,7 GB en disco y 13,74 GB cargado; desactivar MTP reduce el uso a 12,33 GB (ahorro de unos 1,4 GB).
- Cache KV: aproximadamente 4,0 GiB por cada 128K tokens en fp16.
- Memoria de Mac y contexto maximo bajo el guard equilibrado de oMLX (limite del modelo: 1024K):

| Memoria del Mac | Contexto maximo |
|---|---|
| 24 GB | 21K (limite 2/3) / 80K (limite 75 %) |
| 36 GB | 256K (limite 2/3) / 345K (limite 75 %) |
| 48 GB | 610K |
| 64 GB | 963K |
| 96 GB | 1024K (completo) |
| 128 GB | 1024K (completo) |

- GPUs recomendadas: Apple silicon (probado en M5 Max de 48 GB). Para la conversion se uso una NVIDIA H200 de 140 GiB, pero no se documenta inferencia en CUDA.
- GPU de consumo: cabe en Macs con memoria unificada de 24 GB o mas, con contexto reducido en los modelos de 24 GB. No hay datos de ejecucion en GPUs NVIDIA de consumo.
- Opciones de despliegue: exclusivamente oMLX con soporte de lectura de oQh v2 (rama feat/standalone-cuda-oqh o builds posteriores). mlx-lm y mlx-vlm estandar no pueden cargarlo. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 100-115 tokens/s de decodificacion en M5 Max con batch 1; sin datos de throughput con lotes mayores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-oQ3.5h-mtp (este) | no disponible (MoE) | 1024K declarado | MLX safetensors oQh v2, Apache 2.0 | Hugging Face, requiere oMLX con oQh v2 |
| thinkingmachines/Inkling-2-Mini (base) | no disponible (MoE) | 1024K declarado | bfloat16, Apache 2.0 | Hugging Face |
| Version NVFP4 del modelo base | no disponible (MoE) | 1024K declarado | NVFP4 | Citada por el autor; en la misma prueba no entro en bucle en greedy y paso sus tests en 4 de 4 |

La comparativa se limita al modelo base y a su variante NVFP4 porque la informacion proporcionada no incluye otros modelos de la misma categoria con datos verificables. El autor senala que el modelo NVFP4 original se comporto mejor en la prueba cualitativa (sin bucle en greedy y 4 de 4 en los tests de codigo), lo que apunta a perdida de calidad por la cuantizacion oQ3.5h.

## Limitaciones y advertencias

- Estado beta: el autor lo marca como beta, sin benchmarks de calidad, y pide reportar problemas en la pestana Community del repositorio.
- Bucles de repeticion: en una ejecucion con decodificacion greedy (temperatura 0) el modelo entro en un bucle de repeticion; debe usarse la configuracion de muestreo de generation_config.json. El modelo base ya documenta el razonamiento repetitivo como limitacion conocida.
- Perdida por cuantizacion: el autor atribuye el bucle y el menor exito en la tarea de codigo a la cuantizacion, no al runtime, tras comparar con el modelo NVFP4 original y comprobar que el comportamiento es identico con MTP desactivado.
- Compatibilidad restringida: solo carga en builds de oMLX que lean oQh v2; mlx-lm y mlx-vlm estandar no sirven. La build usada es una rama de desarrollo, no una release de oMLX.
- Solo texto: no incluye torre de vision ni de audio.
- Idiomas: no se especifican los idiomas soportados, lo que impide garantizar calidad en castellano u otras lenguas.
- Sesgos y alucinaciones: no hay informacion disponible sobre sesgos conocidos ni sobre tasas de alucinacion.
- Uso comercial: la licencia Apache 2.0 lo permite, pero el estado beta y la falta de benchmarks desaconsejan su uso en produccion sin evaluacion previa.
- Contexto practico: aunque el modelo declara 1024K tokens, en la mayoria de equipos el limite real lo impone la memoria (21K en un Mac de 24 GB con el guard por defecto).
- Reproducibilidad: la conversion no es byte-identica a una hecha en Mac por diferencias de precision (TF32 frente a float32 completo).

## Enlaces

- Repositorio del modelo: https://huggingface.co/robrrrrt/Inkling-2-Mini-oQ3.5h-mtp
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio oQ/oMLX: https://github.com/jundot/omlx
- Commit de oMLX usado: https://github.com/robrrrrt/omlx/commit/f7239fd05f872db3fd2fdc74cbbb104330be7fb0
- Contenedor del helper CUDA: jundot/omlx-cuda-helper@sha256:512b97ed88b56b5e58881e329330e1184e3ec863059622b61d181bdbb4637599
