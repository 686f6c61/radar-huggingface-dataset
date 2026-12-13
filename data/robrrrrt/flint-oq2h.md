# robrrrrt/flint-oQ2h

## Resumen

flint-oQ2h es una cuantizacion mixta del modelo base RecursiveSI/flint, publicada por el usuario robrrrrt bajo licencia Apache 2.0. No se trata de un modelo entrenado desde cero, sino de un checkpoint derivado en el que los pesos originales en bfloat16 se han comprimido mediante la tecnica oQ (mixed-precision quantization) de oMLX v0.8.6rc1, con un promedio efectivo de 2,785 bits por peso sobre un total de 39.785B parametros logicos almacenados en 12,9 GiB. El resultado es un artefacto pensado para inferencia en Apple silicon con la libreria MLX, que reduce drasticamente el espacio en disco y memoria frente al modelo original.

La relevancia de esta publicacion es fundamentalmente tecnica: documenta un pipeline de cuantizacion ejecutado en Linux con CUDA (sobre una NVIDIA H200 de 140 GiB) en lugar de en un Mac, usando el writer oQh v2 con codificacion trellis para los expertos enrutados. Esto permite producir checkpoints MLX de alta compresion sin depender de hardware Apple durante el proceso de conversion. El estado declarado por el autor es beta, sin benchmarks de calidad publicados, y requiere una build especifica de oMLX (rama feat/standalone-cuda-oqh) porque mlx-lm y mlx-vlm estandar no pueden cargar el formato oQh v2.

El modelo conserva el limite de contexto del modelo base, 256K tokens, y el autor ha verificado carga y generacion en un Apple M5 Max de 48 GB, con unos 150 tokens/s en decodificacion y un parser ISO-8601 funcional generado a temperatura 1.0. No se dispone de informacion sobre arquitectura interna, composicion del dataset de entrenamiento ni idiomas soportados del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base RecursiveSI/flint; pesos cuantizados con oQh v2 trellis y affine) |
| Parametros totales | 39.785B (pesos logicos segun desglose de cuantizacion) |
| Parametros activos | no disponible |
| Longitud de contexto | 256K tokens (limite del modelo); en la practica depende de la memoria del Mac (ver tabla del autor) |
| Tipos de cuantizacion | Mixta: oQh v2 trellis 2-bit (28,338%), trellis 2.5-bit (46,555%), trellis 3-bit (20,241%), affine 8-bit grupo 128 (0,743%), affine 8-bit grupo 64 (4,060%), BF16 (0,063%); promedio 2,785 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX; formato oQh v2, requiere build especifica de oMLX) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base RecursiveSI/flint en la informacion proporcionada: no se detalla si es un transformer denso, un MoE, un modelo hibrido o un SSM, ni el numero de capas, dimensiones o cabezas de atencion. El desglose de cuantizacion menciona "expertos enrutados" (routed experts) almacenados como codigos trellis oQh v2, lo que sugiere una arquitectura con componentes de mezcla de expertos, pero no se confirma ni se cuantifica el numero de expertos ni los parametros activos por token.

El proceso de produccion del checkpoint esta bien documentado: se partio de RecursiveSI/flint en la revision 2a247be0, con pesos bfloat16, y se aplico el writer oQh v2 de oMLX v0.8.6rc1 (commit d2e1db5c de la rama feat/standalone-cuda-oqh) sobre Linux x86_64 con CUDA. Las matrices de Gram y el error feedback se calcularon con el backend CUDA de MLX, la busqueda trellis se ejecuto en un helper CUDA y las factorizaciones en CPU con NumPy. La calibracion uso 128 muestras de 512 tokens y se forzo MLX_ENABLE_TF32=0 para que todas las matmuls float32 se ejecutaran a precision completa. No se incluyo la cabeza MTP ni torres no textuales. No hay informacion sobre el entrenamiento original: numero de tokens, composicion del dataset, RLHF, DPO u otras tecnicas.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (text-generation, conversational).
- Razonamiento y generacion de codigo: el autor verifico la generacion de un parser ISO-8601 funcional con cinco tests pasados a temperatura 1.0.
- Contexto largo: el modelo base admite hasta 256K tokens, aunque el contexto efectivo depende de la memoria disponible en el equipo Apple silicon.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible; el autor indica que el checkpoint es solo texto y que se omitieron torres no textuales si existian.

## Casos de uso

- Inferencia local en Apple silicon: el checkpoint esta disenado para ejecutarse con oMLX en Macs con memoria unificada; con 13,06 GB de tamano cargado cabe en equipos de 24 GB o mas, lo que permite desplegar un modelo de casi 40B parametros logicos en hardware de consumo Apple.
- Procesamiento de documentos largos: con hasta 256K tokens de contexto en Macs de 36 GB o mas, el modelo puede resumir, extraer informacion o responder preguntas sobre contratos, informes o bases de codigo extensas en una sola pasada.
- Generacion de codigo asistida en local: la verificacion del autor con un parser ISO-8601 y sus tests sugiere utilidad para tareas de programacion acotadas; encaja en flujos de trabajo de desarrollador que priorizan privacidad y no quieren enviar codigo a la nube.
- Prototipado e investigacion en cuantizacion: el checkpoint sirve como referencia reproducible del pipeline oQh v2 en CUDA, util para investigadores que estudien tecnicas de compresion mixta con trellis y su impacto en la calidad.
- Chat conversacional offline: el pipeline conversational y el contexto largo permiten asistentes de escritorio sin conexion en equipos Apple con 24-48 GB de RAM.
- Evaluacion comparativa de cuantizaciones: al existir una build previa en TF32 (flint-oQ2h-tf32), permite comparar el efecto de la precision de las matmuls durante la conversion sobre la calidad final del modelo.
- Despliegue en entornos con GPU NVIDIA para conversion: aunque la inferencia verificada es en Apple silicon, el pipeline documentado permite generar checkpoints MLX desde maquinas Linux con CUDA, util en equipos de investigacion con H200 u otras GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente "No quality benchmarks yet". Los unicos datos de rendimiento son de carga y generacion en Apple M5 Max (48 GB, macOS 27.2.1): tamano cargado de 13,06 GB y aproximadamente 150 tokens/s en decodificacion con batch 1 y memory guard equilibrado. Se trata de una prueba de carga y generacion, no de calidad.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 13,06 GB de pesos cargados; la cache KV consume aproximadamente 3,5 GiB por cada 128K tokens en fp16.
- GPU recomendadas: Apple silicon con memoria unificada. Verificado en Apple M5 Max de 48 GB. Para la conversion (no la inferencia) se uso una NVIDIA H200 de 140 GiB con driver 580.196.07.
- Cabe en GPU de consumo: si, en Macs de 24 GB o mas, con contexto limitado. Segun la tabla del autor con el memory guard equilibrado: 24 GB permite 23K tokens (limite 2/3) o 90K (limite 75%); 36 GB, 48 GB, 64 GB, 96 GB y 128 GB permiten los 256K completos.
- Opciones de despliegue: oMLX con la rama feat/standalone-cuda-oqh (build f7239fd0 o posterior); mlx-lm y mlx-vlm estandar no cargan el formato oQh v2. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 150 tokens/s de decodificacion en M5 Max de 48 GB, batch 1. No hay datos de throughput con concurrencia ni de latencia de prefill.
- Nota: el limite de contexto es total entre peticiones concurrentes; dos peticiones de 128K consumen lo mismo que una de 256K.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria, y no se dispone de datos de arquitectura ni benchmarks del modelo base que permitan una comparacion rigurosa. El unico artefacto relacionado identificado es la build previa del mismo autor con matmuls TF32 (robrrrrt/flint-oQ2h-tf32), que difiere unicamente en la precision del proceso de cuantizacion, no en el modelo subyacente.

## Limitaciones y advertencias

- Estado beta: el autor declara que el checkpoint es beta, sin benchmarks de calidad, y pide reportar problemas en la pestana Community del repositorio.
- Compatibilidad restringida: requiere una build especifica de oMLX (rama feat/standalone-cuda-oqh); mlx-lm y mlx-vlm estandar no pueden cargarlo. No es un release oficial de oMLX.
- Dependencia de hardware Apple para inferencia verificada: solo se ha probado en Apple silicon (M5 Max); no hay verificacion de inferencia en otras plataformas.
- Contexto practico limitado por RAM: en Macs de 24 GB el contexto se reduce a 23K-90K tokens segun el limite de memoria GPU configurado.
- Riesgo de alucinacion: no cuantificado; al no haber benchmarks de calidad, no se puede estimar el impacto de la cuantizacion a 2,785 bits/peso en la fidelidad de las respuestas.
- Sesgos e idiomas: no disponible; la model card no documenta sesgos conocidos ni la lista de idiomas soportados.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias y el estado beta desaconseja produccion sin evaluacion previa.
- Omisiones deliberadas: no se incluyo la cabeza MTP ni torres no textuales; el checkpoint es solo texto.
- Divergencia respecto a una conversion en Mac: las matmuls en la conversion CUDA usaron fp32 completo (MLX_ENABLE_TF32=0), por lo que el resultado no es byte-identico a una conversion realizada en GPU Apple con TF32.
- Muestreo recomendado: usar los parametros de generation_config.json; la decodificacion greedy (temperatura 0) tambien completo la tarea de prueba, pero no se ha evaluado la calidad comparativa entre estrategias de muestreo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/robrrrrt/flint-oQ2h
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Build previa con TF32: https://huggingface.co/robrrrrt/flint-oQ2h-tf32
- Repositorio oQ / oMLX: https://github.com/jundot/omlx
- Commit de oMLX usado: https://github.com/robrrrrt/omlx/commit/d2e1db5c6dd6b7b35ef8b4e8544eaafd11971aa1
- Contenedor CUDA helper: jundot/omlx-cuda-helper@sha256:512b97ed88b56b5e58881e329330e1184e3ec863059622b61d181bdbb4637599
