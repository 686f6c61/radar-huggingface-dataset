# robrrrrt/Inkling-2-Mini-oQ2h-mtp

## Resumen

Inkling-2-Mini-oQ2h-mtp es un checkpoint cuantizado del modelo base thinkingmachines/Inkling-2-Mini, publicado por el usuario robrrrrt. Se trata de una cuantizacion mixta de precision realizada con la herramienta oQ de oMLX, en formato oQh trellis (v2), con un promedio efectivo de 3,040 bits por peso. El resultado es un artefacto de aproximadamente 10 GB pensado para inferencia en Apple silicon mediante oMLX 0.8.6rc2 o superior.

El modelo conserva la cabeza MTP (DSpark draft, `mtp.safetensors`) del modelo original, lo que permite decodificacion especulativa con una tasa de aceptacion reportada del 77 % en pruebas del autor. Se ha eliminado la torre de vision, por lo que el checkpoint es solo de texto. La cuantizacion se genero en Linux con CUDA sobre una NVIDIA H200, no en un Mac, y el autor la marca explicitamente como beta y sin benchmarks de calidad publicados.

Su relevancia radica en que demuestra un flujo de cuantizacion de muy bajos bits (2-3 bits por peso) para modelos con ventana de contexto de hasta 1024K tokens, ejecutable en equipos de consumo con 24-64 GB de memoria unificada. No obstante, el propio autor advierte de perdida de calidad y de bucles de repeticion en decodificacion greedy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Inkling-2-Mini; el checkpoint usa formato oQh trellis v2 con expertos enrutados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1024K tokens (limite del modelo base; el contexto practico depende de la memoria disponible) |
| Tipos de cuantizacion | oQh trellis v2, precision mixta, promedio efectivo 3,040 bits/peso; etiqueta 2-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato oQh v2 de oMLX; no cargable con mlx-lm ni mlx-vlm estandar) |

## Arquitectura y entrenamiento

El checkpoint deriva de thinkingmachines/Inkling-2-Mini en bfloat16 (revision `5703cc202c340ac1bfcaa761345d5fd4cfc1d21c`). La arquitectura exacta del modelo base no se detalla en la informacion disponible, aunque la model card menciona "expertos enrutados" (routed experts) almacenados originalmente en NVFP4 con modelopt, lo que indica un diseno de mezcla de expertos (MoE). Tambien menciona un "DSpark draft" como cabeza MTP para decodificacion especulativa.

La cuantizacion se realizo con el escritor oQh v2 de oMLX (`omlx_oqh` version 2) ejecutado en Linux con CUDA sobre una NVIDIA H200 de 140 GiB. El proceso uso matrices de Gram y retroalimentacion de error calculadas con el backend CUDA de MLX, busqueda trellis en un helper CUDA y factorizaciones en NumPy sobre CPU. La calibracion empleo 128 muestras de 512 tokens. Los expertos enrutados se de-cuantizaron desde NVFP4 y se recodificaron con trellis oQh, ya que a 2 bits quedaban por debajo de la precision de origen. El codigo trellis sustituye niveles uniformemente espaciados por codigos que conservan mas calidad por bit, a costa de una decodificacion unos pocos por ciento mas lenta que oQe. La cabeza MTP (`mtp.safetensors`) se copio sin cambios junto con su `mtp_config`.

## Capacidades

- Generacion de texto conversacional en modo texto (la torre de vision fue eliminada del checkpoint).
- Razonamiento y generacion de codigo: en la prueba del autor genero un parser de duraciones ISO-8601 funcional con cinco tests aprobados.
- Decodificacion especulativa mediante la cabeza MTP/DSpark incluida, con aproximadamente un 77 % de tokens aceptados en la prueba reportada.
- Contexto largo de hasta 1024K tokens, sujeto a la memoria disponible del equipo.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido: la model card del modelo original menciona razonamiento repetitivo como limitacion conocida, pero no se detallan modos de pensamiento.

## Casos de uso

- Asistente conversacional local en Apple silicon: el checkpoint de 10 GB cabe en Macs de 24 GB o mas y permite conversaciones multi-turno con contexto largo (136K-1024K tokens segun memoria) sin salir del equipo.
- Generacion de codigo en local: util para desarrolladores que trabajan sin conexion o con requisitos de privacidad, aprovechando el contexto extendido para analizar repositorios completos. La prueba del autor con un parser ISO-8601 sugiere viabilidad para tareas de codigo acotadas.
- Procesamiento de documentos extensos: con hasta 1024K tokens de contexto en equipos de 64 GB o mas, puede resumir o consultar libros, contratos o bases de codigo completas en una sola pasada.
- Prototipado de pipelines de agentes con decodificacion especulativa: la cabeza MTP integrada acelera la generacion a 110-120 tokens/s en un M5 Max, adecuada para iteracion rapida en desarrollo.
- Evaluacion de tecnicas de cuantizacion: el checkpoint sirve como caso de estudio de cuantizacion trellis de bajos bits para investigadores que comparan formatos (oQe frente a oQh) y su impacto en calidad.
- Inferencia en entornos con memoria limitada: en Macs de 24 GB permite ejecutar un modelo de contexto muy largo con un presupuesto de 136K-195K tokens, algo inviable con pesos en bfloat16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la informacion disponible. El autor indica explicitamente "No quality benchmarks yet".

Datos de rendimiento medidos por el autor en un Apple M5 Max (48 GB, macOS 27.2.1) con oMLX upstream (`5872dbca`), mlx 0.32.5, mlx-lm 0.32.3.dev8, mlx-vlm 0.8.1, batch 1:

| Metrica | Valor |
|---|---|
| Tamano cargado | 10,34 GB |
| Velocidad de decodificacion | 110-120 tokens/s |
| Aceptacion de tokens draft (MTP) | ~77 % |
| Ahorro al desactivar MTP | ~1,4 GB (medido en build oQ3.5h) |
| Contexto maximo en 48 GB | 725K tokens |
| Contexto maximo en 64 GB o mas | 1024K tokens (completo) |

El autor compara con el modelo original NVFP4 en el mismo runtime: el original no entro en bucle con decodificacion greedy y aprobo sus tests en 4 de 4 ejecuciones a temperatura 1,0; el checkpoint cuantizado entro en bucle de repeticion en una ejecucion greedy, lo que apunta a perdida por cuantizacion y no al runtime.

## Requisitos de hardware

- VRAM/memoria estimada: tamano de archivo 10,0 GB; tamano cargado 10,34 GB. Cache KV de aproximadamente 4,0 GiB por cada 128K tokens en fp16.
- GPU recomendadas: el checkpoint esta disenado para Apple silicon con oMLX; probado en Apple M5 Max de 48 GB. La cuantizacion se genero en NVIDIA H200, pero no se reporta ejecucion en CUDA.
- Cabe en GPU de consumo: si, en Macs con memoria unificada de 24 GB o mas (contexto de 136K-195K tokens en 24 GB; 371K-460K en 36 GB; 725K en 48 GB; 1024K completo en 64 GB o mas). No se dispone de datos para GPUs NVIDIA de consumo.
- Opciones de despliegue: exclusivamente oMLX 0.8.6rc2 o superior. Las versiones anteriores de oMLX no pueden cargarlo; mlx-lm y mlx-vlm estandar no soportan el formato oQh v2.
- Latencia y throughput: 110-120 tokens/s en M5 Max con batch 1 y MTP activo. La decodificacion oQh es unos pocos por ciento mas lenta que oQe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-oQ2h-mtp | no disponible | 1024K | oQh trellis v2 (oMLX) | Apache 2.0 | Hugging Face, solo oMLX >= 0.8.6rc2 |
| Inkling-2-Mini (original) | no disponible | 1024K | bfloat16 / NVFP4 | no disponible | Hugging Face (thinkingmachines) |
| Build oQ3.5h (mencionado) | no disponible | 1024K | oQh trellis, ~3,5 bits | Apache 2.0 | no disponible en el repo citado |

El checkpoint cuantizado reduce el tamano frente al original bfloat16 a cambio de perdida de calidad medida de forma indicativa (bucles de repeticion en greedy). La build oQ3.5h mencionada por el autor ocupa mas memoria pero conserva mayor precision; el autor midio el ahorro de desactivar MTP sobre esa build.

## Limitaciones y advertencias

- Beta: el checkpoint se genero con un conversor CUDA standalone que no forma parte de una release oficial de oMLX; solo se ha probado la carga y generacion en Apple silicon.
- Sin benchmarks de calidad: no hay evaluaciones formales (MMLU, HumanEval, GSM8K, etc.) del checkpoint cuantizado.
- Bucles de repeticion: en una ejecucion greedy (temperatura 0) el modelo entro en un bucle de repeticion. El autor recomienda usar el muestreo de `generation_config.json` (temperatura 1,0). El modelo original tambien documenta razonamiento repetitivo como limitacion conocida.
- Dependencia de runtime: requiere oMLX 0.8.6rc2 o superior; no es compatible con mlx-lm ni mlx-vlm estandar.
- Solo texto: la torre de vision del modelo original fue eliminada, por lo que no soporta entrada de imagenes.
- Idiomas: no se especifican los idiomas soportados.
- Contexto practico limitado por memoria: aunque el limite del modelo es 1024K, en equipos de 24-48 GB el contexto real es menor (136K-725K) segun el guard de memoria equilibrado de oMLX.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el formato de cuantizacion deben verificarse por separado.
- Calibracion reducida: 128 muestras de 512 tokens, lo que puede no representar todos los dominios de uso.

## Enlaces

- Hugging Face: https://huggingface.co/robrrrrt/Inkling-2-Mini-oQ2h-mtp
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio oMLX: https://github.com/jundot/omlx
- Releases de oMLX: https://github.com/jundot/omlx/releases/latest
- Pull request del formato oQh trellis: https://github.com/jundot/omlx/pull/6211
- Commit del conversor CUDA: https://github.com/robrrrrt/omlx/commit/84f847b3d3785837fda26c4b6931ecb78d5dbcba
