# robrrrrt/flint-oQ2h

## Resumen

flint-oQ2h es un checkpoint cuantizado del modelo base RecursiveSI/flint, publicado por el usuario robrrrrt en Hugging Face. Se trata de una cuantización mixta de precisión realizada con la herramienta oQ de oMLX, en formato oQh trellis v2, que comprime los pesos del modelo original a una media efectiva de 2,785 bits por peso. El resultado ocupa 13,9 GB en disco y contiene 39.785 millones de parámetros lógicos, lo que indica que el modelo base es un transformer de tipo MoE (mezcla de expertos) de gran tamaño.

La relevancia de este checkpoint radica en que permite ejecutar un modelo de casi 40.000 millones de parámetros en equipos con memoria unificada moderada (por ejemplo, un Mac de 36 GB puede sostener el contexto completo de 256K tokens), algo inviable con los pesos en bfloat16. No obstante, es un artefacto en estado beta, generado con un conversor CUDA independiente que no forma parte de una release oficial de oMLX, y requiere una versión concreta del runtime (oMLX 0.8.6rc2 o superior) para cargarse.

El modelo está etiquetado como text-generation y conversational, es de solo texto (se excluyeron torres no textuales) y se distribuye bajo licencia Apache 2.0. No se han publicado benchmarks de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), segun la distribucion de pesos del checkpoint (expertos enrutados, expertos compartidos y capas de atencion) |
| Parametros totales | 39.785B (pesos logicos) |
| Parametros activos | no disponible |
| Longitud de contexto | 256K tokens (limite del modelo); en Apple silicon, 23K-90K en Mac de 24 GB y 256K completo desde 36 GB |
| Tipos de cuantizacion | oQh v2 trellis 2-bit, 2.5-bit y 3-bit; affine 8-bit (grupo 128 y grupo 64); BF16 para una fraccion minima |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato oQh v2 trellis, libreria mlx) |

## Arquitectura y entrenamiento

El checkpoint deriva de RecursiveSI/flint en su revision `2a247be0c0aec895ccb0ac7ca92229ec6df37288`, con pesos en bfloat16. La distribucion de almacenamiento revela una arquitectura MoE: el 85,0% del espacio corresponde a expertos enrutados (11,78 GB), un 10,2% a atencion, expertos compartidos y otras capas (1,418 GB), y un 4,7% a embeddings y cabeza de salida (0,653 GB). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La cuantizacion se realizo con el escritor oQh v2 de oMLX (`omlx_oqh` version 2) ejecutado sobre Linux con CUDA en una NVIDIA H200 de 140 GiB (driver 580.196.07), con MLX 0.32.5.dev y matmuls en fp32 completo (`MLX_ENABLE_TF32=0`). La calibracion empleo 128 muestras de 512 tokens y una imatrix en fp32. En lugar de niveles equiespaciados, oQh almacena la mayoria de los pesos como codigos trellis, lo que mejora la calidad por bit a costa de una decodificacion unos pocos por ciento mas lenta que el formato oQe. La cabeza MTP no se incluyo. Esta version sustituye a una build anterior con TF32, conservada como referencia en robrrrrt/flint-oQ2h-tf32.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, etiqueta conversational).
- Razonamiento y generacion de codigo: en la prueba del autor, con temperatura 1.0, genero un parser de duraciones ISO-8601 funcional cuyas cinco pruebas pasaron.
- Contexto largo de hasta 256K tokens, con un coste de KV cache de aproximadamente 3,5 GiB por cada 128K tokens en fp16.
- Solo texto: las torres no textuales, si las habia, se excluyeron del checkpoint.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Procesamiento de documentos extensos: con 256K tokens de contexto, el modelo puede resumir, extraer datos o responder preguntas sobre contratos, informes o bases de codigo completas en una sola pasada, sin fragmentar el texto.
- Asistencia de programacion local en Apple silicon: el checkpoint carga en 13,06 GB y decodifica a unos 150 tokens/s en un M5 Max, lo que permite integrarlo en editores o CLIs de desarrollo en equipos de 36 GB o mas.
- Generacion de codigo en pipelines de desarrollo: su capacidad demostrada para escribir parsers y pruebas unitarias lo hace util para tareas de generacion de codigo boilerplate o tests, siempre que se validen las salidas.
- Analisis de conversaciones largas: la ventana de 256K permite mantener historiales extensos de atencion al cliente o registros de soporte tecnico sin truncar.
- Prototipado de agentes conversacionales en local: al ser un MoE comprimido a 2,785 bits/peso, permite experimentar con un modelo de casi 40.000 millones de parametros en hardware de consumo con memoria unificada, sin depender de la nube.
- Investigacion sobre cuantizacion extrema: el checkpoint sirve como caso de estudio para evaluar la perdida de calidad de esquemas trellis de 2 a 3 bits frente a cuantizaciones afines de 8 bits.
- Evaluacion de infraestructura oMLX: util para equipos que quieran probar el runtime oMLX y el formato oQh v2 en flujos de inferencia local antes de adoptarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no hay benchmarks de calidad y que la prueba en Apple silicon fue solo de carga y generacion.

Datos de rendimiento medidos por el autor (M5 Max, 48 GB, macOS 27.2.1, oMLX con la rama `feat/standalone-cuda-oqh`, batch 1):

| Metrica | Valor |
|---|---|
| Tamano cargado | 13,06 GB |
| Velocidad de decodificacion | ~150 tokens/s |
| KV cache | ~3,5 GiB por 128K tokens (fp16) |

## Requisitos de hardware

- VRAM/memoria: el checkpoint ocupa 13,9 GB en disco y 13,06 GB cargado; oMLX cuenta los pesos a 1,05x el tamano de fichero.
- Memoria unificada en Apple silicon: con 24 GB se alcanzan 23K tokens de contexto (limite 2/3) o 90K (limite 75%); desde 36 GB se sostiene el contexto completo de 256K.
- GPU recomendadas: el autor lo probo en Apple M5 Max (48 GB) y lo genero en NVIDIA H200 (140 GiB); no hay datos de rendimiento en otras GPU.
- GPU de consumo: no hay datos publicados sobre RTX 4090 u otras GPU consumer; el formato oQh v2 no lo cargan mlx-lm ni mlx-vlm estandar.
- Opciones de despliegue: exclusivamente oMLX 0.8.6rc2 o superior (o builds con la rama `feat/standalone-cuda-oqh`); no es compatible con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: aproximadamente 150 tokens/s de decodificacion en M5 Max con batch 1; la decodificacion es unos pocos por ciento mas lenta que el formato oQe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flint-oQ2h | 39,785B (logicos) | 256K | oQh v2 trellis, 2,785 bits/peso medio | Apache 2.0 | Hugging Face (beta) |
| RecursiveSI/flint | no disponible | 256K | bfloat16 | no disponible | Hugging Face |
| robrrrrt/flint-oQ2h-tf32 | 39,785B (logicos) | 256K | oQh v2 trellis (build TF32) | Apache 2.0 | Hugging Face (referencia) |

No se dispone de datos de rendimiento comparativo entre estas variantes ni de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Estado beta: el checkpoint se genero con un conversor CUDA independiente que no es una release de oMLX; el autor pide reportar problemas en la pestana Community.
- Sin benchmarks de calidad: no hay evidencia publicada de la degradacion introducida por la cuantizacion a 2,785 bits/peso medio.
- Compatibilidad restringida: requiere oMLX 0.8.6rc2 o superior; la version upstream de oMLX aun no carga checkpoints oQh de Flint, y mlx-lm/mlx-vlm estandar no pueden cargarlo.
- Solo texto: no incluye torres de vision ni audio, y la cabeza MTP fue excluida.
- Idiomas no documentados: la model card no especifica que idiomas soporta.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluaciones publicadas que lo cuantifiquen.
- Contexto efectivo reducido en equipos pequenos: en Mac de 24 GB el contexto maximo practico baja a 23K-90K tokens segun el limite de memoria GPU configurado.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base RecursiveSI/flint, cuya licencia no se detalla en la informacion disponible.
- Reproducibilidad: la build no es byte-identica a una conversion en Mac, ya que los matmuls en M5 usan TF32 y aqui se forzo fp32 completo.

## Enlaces

- Hugging Face: https://huggingface.co/robrrrrt/flint-oQ2h
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Build de referencia TF32: https://huggingface.co/robrrrrt/flint-oQ2h-tf32
- Repositorio oQ/oMLX: https://github.com/jundot/omlx
- Pull request del formato oQh trellis: https://github.com/jundot/omlx/pull/6211
- Releases de oMLX: https://github.com/jundot/omlx/releases/latest
- Rama CUDA independiente: https://github.com/robrrrrt/omlx/commit/d2e1db5c6dd6b7b35ef8b4e8544eaafd11971aa1
- Contenedor CUDA helper: jundot/omlx-cuda-helper@sha256:512b97ed88b56b5e58881e329330e1184e3ec863059622b61d181bdbb4637599
