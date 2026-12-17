# velta-labs/diffusion-pusht

## Resumen

`velta-labs/diffusion-pusht` es una exportación en un único fichero del modelo `lerobot/diffusion_pusht`, una política de difusión (diffusion policy) para robótica entrenada sobre la tarea PushT de LeRobot. Lo desarrolla velta-labs y se distribuye en el formato propietario `.velta`, un contenedor autodescriptivo con pesos cuantizados en `bf16-int8` que integra en un solo grafo el codificador visual, la normalización de observaciones, los 100 pasos de denoising DDPM y la desnormalización de acciones.

El modelo no es un LLM: es una política de control que, a partir de una imagen de observación de 96x96 píxeles y un vector de estado de dos dimensiones, genera un chunk de 8 acciones de dos dimensiones. Su relevancia radica en el formato de despliegue: reduce el tamaño de 1,05 GB en safetensors de PyTorch a 255,4 MiB, elimina la dependencia de PyTorch y LeRobot en tiempo de inferencia y permite ejecutar el grafo completo con NumPy o mediante el CLI en C11 `velta-run`.

El modelo base es `lerobot/diffusion_pusht` (revisión `046fc281b07d`) y la exportación se publica bajo licencia Apache-2.0. El repositorio ocupa 0,3 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de difusión DDPM con codificador visual convolucional y red de denoising (arquitectura exacta no disponible) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de observación de `n_obs_steps=2` y chunk de acción de `chunk_size=8` |
| Tipos de cuantizacion | `bf16-int8` (formato `.velta`) |
| Idiomas soportados | No disponible (modelo de robótica, sin interfaz de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.velta` (fichero único autodescriptivo, 255,4 MiB / 267.825.508 B) |

## Arquitectura y entrenamiento

La política sigue el esquema de diffusion policy: un codificador visual procesa la observación de imagen `float32[1, 2, 3, 96, 96]` (dos pasos de observación, tres canales, 96x96), se concatena con el estado `float32[1, 2, 2]` y se ejecuta un proceso DDPM de 100 pasos de denoising sobre una trayectoria de ruido `float32[1, 100, 16, 2]` para producir un chunk de acciones `float32[1, 8, 2]`. La exportación desenrolla todo el pipeline en un grafo de 39.720 pasos con un arena de activaciones de 611 KB.

El entrenamiento original corresponde a `lerobot/diffusion_pusht`, sobre la tarea PushT del benchmark de LeRobot. No se dispone en la información proporcionada del número de tokens, composición del dataset, ni de si se aplicó RLHF o DPO (no aplica habitualmente a políticas de difusión). La innovación técnica destacable de esta exportación es la compilación a un grafo estático único con cuantización `bf16-int8` y verificación de bit-exactitud entre CPU y CUDA (`0` ULP de diferencia en los 39.720 pasos).

## Capacidades

- Generación de acciones de control robótico en chunks de 8 pasos a partir de observaciones visuales y de estado.
- Codificación visual integrada (procesa imágenes de 96x96 sin dependencias externas).
- Ejecución de los 100 pasos de denoising DDPM dentro del propio grafo exportado.
- Normalización y desnormalización de observaciones y acciones embebidas en el fichero.
- Inferencia sin PyTorch, sin LeRobot y sin repositorio de entrenamiento en despliegue.
- Ejecución bit-exacta entre CPU y CUDA en modo `exact`.
- Modos de ejecución `fast` y `exact` seleccionables en `VeltaPolicy` y en `velta-run`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Control de un manipulador en la tarea PushT: la política recibe la imagen de la escena y el estado del efector y devuelve 8 acciones de 2 dimensiones por inferencia, suficiente para cerrar el bucle de control a la frecuencia de la tarea.
- Despliegue en robot de borde sin stack de Python pesado: el fichero `.velta` de 255,4 MiB se ejecuta con NumPy o con el CLI en C11 `velta-run`, lo que permite correr la política en hardware embebido sin instalar PyTorch ni LeRobot.
- Prototipado rápido de pipelines de imitación: `velta export lerobot lerobot/diffusion_pusht -o ... --arithmetic bf16-int8` reproduce la exportación y permite iterar sobre cuantizaciones sin tocar el código de entrenamiento.
- Validación numérica de exportaciones: la comparación frente a LeRobot eager float32 (error absoluto máximo 3,02, medio 1,48, ~0,3% del espacio de trabajo) sirve como test de regresión al portar políticas a otros formatos.
- Benchmark de latencia en hardware objetivo: `velta-run bench` mide los 100 pasos de denoising por chunk de 8 acciones, útil para decidir entre CPU (1.049,3 ms en x86-64 de 8 hilos) y GPU (271,1 ms en RTX 3090).
- Integración en simuladores o gemelos digitales: al exponer entradas y salidas con formas fijas (`float32[1, 2, 3, 96, 96]`, `float32[1, 2, 2]` → `float32[1, 8, 2]`), la política se puede conectar directamente a un bucle de simulación PushT para evaluar rollouts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de éxito en la tarea en la información disponible. La model card indica explícitamente que la comparación numérica frente a LeRobot eager float32 es solo numérica y que el éxito de rollout simulado no se reevaluó en esta exportación.

Datos de verificación y latencia publicados:

| Metrica | Valor |
|---|---|
| Error absoluto maximo vs. LeRobot eager float32 | 3,02 |
| Error absoluto medio vs. LeRobot eager float32 | 1,48 (~0,3% del espacio de trabajo) |
| Diferencia CPU exact vs. CUDA exact | 0 ULP en 39.720 pasos |
| Latencia CUDA fast (RTX 3090, 100 pasos, 5 ejecuciones en caliente) | 271,1 ms |
| Latencia CPU fast (x86-64, 8 hilos, 100 pasos, 5 ejecuciones en caliente) | 1.049,3 ms |
| Tamano del grafo | 39.720 pasos |
| Arena de activaciones | 611 KB |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero pesa 255,4 MiB y el arena de activaciones es de 611 KB, por lo que el pico de memoria es bajo y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: RTX 3090 medida en la model card (271,1 ms por chunk de 8 acciones). No se publican mediciones en A100, H100 ni otras GPU.
- Cabe en GPU consumer: sí, con margen amplio dado el tamaño del fichero y del arena de activaciones.
- Opciones de despliegue: `VeltaPolicy` (Python + NumPy, dispositivos `cpu` y `cuda`, modos `fast` y `exact`) y el CLI en C11 `velta-run` (`info`, `bench`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: 271,1 ms por chunk de 8 acciones en RTX 3090 (CUDA fast) y 1.049,3 ms en CPU x86-64 de 8 hilos (CPU fast). El throughput equivalente es de aproximadamente 29,5 chunks/s en GPU y 7,6 chunks/s en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `velta-labs/diffusion-pusht` | No disponible | `n_obs_steps=2`, `chunk_size=8`, 100 pasos DDPM | Error numérico 3,02 máx. vs. eager; 271,1 ms en RTX 3090 | Apache-2.0 | Fichero `.velta` de 255,4 MiB |
| `lerobot/diffusion_pusht` | No disponible | `n_obs_steps=2`, `chunk_size=8`, 100 pasos DDPM | Referencia eager float32 | Apache-2.0 | Safetensors PyTorch de 1,05 GB |
| Otras políticas de LeRobot (ACT, TDMPC) | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa disponible es con el modelo base `lerobot/diffusion_pusht`: misma arquitectura y mismos hiperparámetros de inferencia, con reducción de tamaño de 1,05 GB a 255,4 MiB y eliminación de dependencias de PyTorch y LeRobot. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El éxito de rollout simulado no se reevaluó tras la exportación; el error numérico de 3,02 en coordenadas de PushT (`[0, 512]`) es una medida de fidelidad numérica, no de rendimiento en la tarea.
- El modelo está especializado en la tarea PushT; no es una política generalista ni un modelo de lenguaje.
- No se dispone de información sobre sesgos, composición del dataset de entrenamiento ni cobertura de dominios visuales.
- La cuantización `bf16-int8` introduce el error numérico mencionado; para aplicaciones que requieran fidelidad máxima conviene usar el modo `exact` o el modelo base en float32.
- El formato `.velta` es propietario de velta-labs: el despliegue depende de la librería `velta` (wheel precompilado v0.1.0) o del CLI `velta-run`; no hay soporte documentado en runtimes estándar como ONNX Runtime o TensorRT.
- La licencia Apache-2.0 permite uso comercial, pero se debe mantener la atribución a `lerobot/diffusion_pusht` y el aviso de licencia.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/velta-labs/diffusion-pusht
- Modelo base: https://huggingface.co/lerobot/diffusion_pusht
- Repositorio Velta: https://github.com/velta-labs/velta
- Releases Velta v0.1.0: https://github.com/velta-labs/velta/releases/tag/v0.1.0
