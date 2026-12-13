# robrrrrt/flint-oQ3.5h-v2

## Resumen

flint-oQ3.5h-v2 es una cuantizacion mixta de precision del modelo RecursiveSI/flint, publicada por el usuario robrrrrt y orientada al runtime MLX de Apple. No es un modelo entrenado desde cero: es un checkpoint derivado que aplica la tecnica oQ (oMLX v0.8.6rc1) sobre los pesos en bfloat16 del modelo base, con un promedio efectivo de 4,005 bits por peso y un tamano de repositorio de 19,9 GB. El checkpoint contiene 6.466.312.672 parametros totales y esta pensado para generacion de texto y conversacion.

Su interes practico reside en que comprime un modelo de aproximadamente 6.500 millones de parametros hasta un tamano que cabe en equipos con memoria unificada de gama alta (Apple silicon de 48 GB o mas) manteniendo una ventana de contexto nativa de hasta 256K tokens. La cuantizacion se genero en Linux con CUDA sobre una NVIDIA H200, usando el backend CUDA de MLX para calcular matrices de Gram y el helper de CUDA para la busqueda trellis, con las factorizaciones en CPU mediante NumPy.

El estado del proyecto es beta: el autor indica explicitamente que no hay benchmarks de calidad y que el checkpoint solo se ha probado a nivel de carga y generacion en un Apple M5 Max. Ademas, requiere una build de oMLX que lea el formato oQh v2; ni mlx-lm ni mlx-vlm estandar pueden cargarlo. Es, por tanto, un artefacto de investigacion y experimentacion, no una opcion recomendada para produccion sin validacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles del modelo base no disponibles); pesos cuantizados con oQh v2 trellis |
| Parametros totales | 6.466.312.672 |
| Parametros activos | no disponible (no se confirma que sea MoE, aunque la model card menciona "expertos enrutados") |
| Longitud de contexto | 256K tokens (limite del modelo); KV cache de aproximadamente 3,5 GiB por 128K tokens en fp16 |
| Tipos de cuantizacion | oQ mixta de precision; 3-bit trellis en expertos enrutados; promedio efectivo de 4,005 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato oQh v2 de oMLX; no compatible con mlx-lm/mlx-vlm estandar) |

## Arquitectura y entrenamiento

El checkpoint no incluye entrenamiento propio: hereda la arquitectura del modelo base RecursiveSI/flint (revision 2a247be0c0aec895ccb0ac7ca92229ec6df37288) en bfloat16 y aplica sobre el una cuantizacion post-entrenamiento. La tecnica oQ de oMLX combina precision mixta con codificacion trellis: los expertos enrutados se almacenan como codigos trellis v2 (palabras tq, signos de rotacion y escalas de fila por experto), mientras que otras partes del modelo conservan mayor precision. La calibracion se realizo con 128 muestras de 512 tokens.

El proceso de conversion se ejecuto en Linux x86_64 sobre una NVIDIA H200 de 140 GiB, con MLX 0.32.5.dev y matmuls en float32 completo (MLX_ENABLE_TF32=0), lo que difiere de una conversion nativa en Mac, donde los matmuls usan TF32 en GPUs de clase M5. El checkpoint es solo texto: no incluye torre de vision ni de audio, y se excluyo la cabeza MTP. La carga requiere una build de oMLX de la rama feat/standalone-cuda-oqh (commit f7239fd0), que anade 22 commits sobre upstream 8460f8d2 para soportar la cuantizacion CUDA independiente y la lectura de oQh v2.

## Capacidades

- Generacion de texto y conversacion multi-turno, con ventana de contexto de hasta 256K tokens.
- Generacion de codigo: en la prueba del autor, con muestreo recomendado (temperatura 1.0) produjo un parser de duraciones ISO-8601 funcional cuyos cinco tests pasaron.
- Razonamiento de varios pasos y tareas de codigo con verificacion propia (el ejemplo del parser incluye tests).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision y audio: no incluidas en este checkpoint (solo texto).
- Modo thinking: no disponible en la informacion proporcionada.
- Decodificacion streaming a traves del servidor oMLX, con reutilizacion de cache de prefijo y offload de expertos.

## Casos de uso

- Generacion de codigo asistida en local: el modelo puede integrarse en un flujo de edicion de codigo sobre Apple silicon con 48 GB o mas, aprovechando sus 256K de contexto para incluir varios ficheros del repositorio en el prompt y generar parches o funciones nuevas.
- Parseo y transformacion de datos estructurados: la prueba del autor con un parser ISO-8601 muestra utilidad para tareas de conversion de formatos, validacion de entradas y generacion de utilidades pequenas con tests asociados.
- Procesamiento de documentos largos: con 256K tokens de contexto y una KV cache de unos 3,5 GiB por 128K, permite resumir, extraer entidades o responder preguntas sobre contratos, informes o bases de conocimiento extensas en una sola pasada.
- Chat de asistencia tecnica en local: conversaciones multi-turno con contexto largo para soporte interno, sin enviar datos a servicios externos, sobre equipos Apple de gama alta.
- Experimentacion en investigacion de cuantizacion: sirve como caso de estudio de oQh v2 y del backend CUDA de MLX, comparando calidad y velocidad frente al modelo base en bfloat16.
- Prototipado de agentes de codigo: aunque el soporte de tool calling no esta documentado, el modelo puede usarse como generador de acciones en un bucle controlado por el desarrollador, con validacion externa de las salidas.
- Despliegue en servidor oMLX: el checkpoint se ha probado con streaming, cache de prefijo y offload de expertos al 0,5, lo que permite servir peticiones concurrentes en una maquina Apple con memoria suficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la informacion disponible. El autor lo indica explicitamente: "No quality benchmarks yet". Los unicos datos de rendimiento son de carga y generacion:

| Metrica | Valor | Entorno |
|---|---|---|
| Tamano cargado | 18,75 GB | oMLX en Apple M5 Max, 48 GB |
| Velocidad de decodificacion | 150-155 tokens/s | batch 1, balanced memory guard |
| Prueba funcional | Parser ISO-8601 con 5 tests superados | temperatura 1.0 |
| Decodificacion greedy | Sin bucles, pero con bug de parsing (rechazo de P1DT1H) | temperatura 0 |

## Requisitos de hardware

- VRAM/memoria estimada: 18,75 GB cargado en oMLX; el fichero del repositorio ocupa 19,9 GB y oMLX cuenta los pesos a 1,05x el tamano de fichero.
- Memoria para contexto: KV cache de aproximadamente 3,5 GiB por 128K tokens en fp16; dos peticiones de 128K consumen lo mismo que una de 256K.
- Cabe en consumer GPU: si, en Apple silicon con memoria unificada. Con 24 GB no entra; con 36 GB alcanza 75K tokens (limite 2/3) o 176K (limite 75%); con 48 GB o mas alcanza los 256K completos.
- GPU recomendadas: Apple M5 Max de 48 GB o superior para contexto completo. La conversion se realizo en NVIDIA H200, pero la inferencia probada es en MLX sobre Apple silicon. No hay datos de inferencia en CUDA.
- Opciones de despliegue: oMLX con la rama feat/standalone-cuda-oqh (commit f7239fd0); servidor oMLX con streaming y cache de prefijo. No es compatible con mlx-lm ni mlx-vlm estandar, ni se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: aproximadamente 150-155 tokens/s de decodificacion en M5 Max de 48 GB con batch 1.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de benchmarks ni comparaciones con otros modelos de la misma categoria, y el modelo base RecursiveSI/flint no cuenta con especificaciones publicadas en esta ficha. Como referencia estructural, el checkpoint ocupa 19,9 GB con 6.466 millones de parametros y contexto de 256K, pero sin metricas de calidad no es posible establecer una comparacion rigurosa con alternativas.

## Limitaciones y advertencias

- Estado beta: el autor no ha publicado benchmarks de calidad; solo se ha verificado carga y generacion en un unico equipo Apple.
- Compatibilidad restringida: requiere una build no publicada de oMLX (rama feat/standalone-cuda-oqh); las herramientas estandar de MLX no pueden cargarlo.
- Solo texto: no incluye vision ni audio, y se excluyo la cabeza MTP.
- Riesgo de alucinacion: no cuantificado; sin benchmarks no hay evidencia sobre su tasa de error en tareas factuales.
- Idiomas soportados: no disponibles, por lo que no se puede garantizar un rendimiento adecuado en castellano.
- Tool calling y agentes: no documentados; cualquier uso en ese sentido requiere validacion externa.
- Decodificacion greedy: en la prueba del autor produjo codigo con un bug de parsing, por lo que se recomienda usar el muestreo de generation_config.json.
- Licencia Apache 2.0: permite uso comercial, pero al ser un derivado cuantizado conviene verificar la licencia y condiciones del modelo base RecursiveSI/flint antes de desplegarlo.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Diferencias de conversion: la cuantizacion se hizo con matmuls en float32 completo en CUDA, no es byte-identica a una conversion nativa en Mac con TF32.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/robrrrrt/flint-oQ3.5h-v2
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Repositorio oQ/oMLX: https://github.com/jundot/omlx
- Commit de oMLX usado: https://github.com/robrrrrt/omlx/commit/f7239fd05f872db3fd2fdc74cbbb104330be7fb0
- Rama de conversion CUDA: https://github.com/robrrrrt/omlx/tree/feat/standalone-cuda-oqh
