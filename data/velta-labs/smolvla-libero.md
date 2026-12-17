# velta-labs/smolvla-libero

## Resumen

SmolVLA LIBERO en formato `.velta` es una exportación en fichero único del modelo de visión-lenguaje-acción (VLA) `HuggingFaceVLA/smolvla_libero`, publicada por velta-labs. El modelo original está orientado a robótica manipulativa y se ha entrenado para controlar un brazo robótico en las tareas del benchmark LIBERO. Esta exportación empaqueta en un solo fichero los dos encoders de cámara (torre de visión SigLIP con redimensionado y padding a 512×512), el backbone de lenguaje SmolVLM2 (que acepta 48 IDs de token en tiempo de ejecución para instrucciones arbitrarias), los 10 pasos de denoising por flow-matching del experto de acciones, la normalización del estado y la desnormalización de la acción.

La relevancia de esta ficha es práctica: elimina la dependencia de PyTorch, Transformers y LeRobot en el momento del despliegue. El fichero resultante ocupa 527,2 MiB en aritmética `bf16-int8` y 302,1 MiB en `bf16-int4` (borrador), frente a los 1,22 GB del checkpoint original en safetensors. La inferencia se ejecuta con un runtime propio en C11 y una API de Python basada solo en NumPy, lo que reduce el stack de despliegue a un binario y un fichero de pesos.

No se dispone de información sobre el número de parámetros, la longitud de contexto del backbone de lenguaje ni los idiomas soportados más allá de lo que implícitamente cubre SmolVLM2. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion): torre de visión SigLIP + backbone de lenguaje SmolVLM2 + experto de acciones con flow-matching (10 pasos de denoising) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el backbone de lenguaje recibe exactamente 48 IDs de token por instrucción) |
| Tipos de cuantizacion | `bf16-int8` (527,2 MiB) y `bf16-int4` (302,1 MiB, borrador) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.velta` (fichero único autodescriptivo); el modelo base está en safetensors (1,22 GB) |

Especificaciones adicionales del formato:

| Parametro | Valor |
|---|---|
| Interfaz embebida | `velta.lerobot.v1` (`chunk_size=50`, `n_action_steps=1`, `n_obs_steps=1`) |
| Entradas | `observation.images.image` `float32[1,3,256,256]`, `observation.images.image2` `float32[1,3,256,256]`, `observation.state` `float32[1,8]`, `noise` `float32[1,50,32]`, `tokens` `int32[1,48]` |
| Salida | `action` `float32[1,50,7]` |
| Grafo computacional | 11.762 pasos, arena de activaciones de 12,7 MB |
| Revision del modelo base | `6721902bc4d6` |
| Tamaño del repo | 0,9 GB |

## Arquitectura y entrenamiento

La arquitectura es un modelo de visión-lenguaje-acción de tipo SmolVLA. La percepción visual se resuelve con una torre SigLIP que redimensiona y aplica padding a 512×512; hay dos entradas de cámara independientes (`observation.images.image` y `observation.images.image2`), cada una de ellas con tensor `float32[1,3,256,256]`. La comprensión de la instrucción en lenguaje natural la aporta el backbone SmolVLM2, que en esta exportación recibe exactamente 48 IDs de token (`int32[1,48]`) en tiempo de ejecución. La generación de acciones corre a cargo de un experto de acciones entrenado con flow-matching que ejecuta 10 pasos de denoising sobre un tensor de ruido `float32[1,50,32]`, produciendo un chunk de 50 acciones de dimensión 7 (`float32[1,50,7]`). El estado del robot se pasa como vector de 8 dimensiones y se normaliza dentro del grafo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; el modelo base está asociado al benchmark LIBERO, pero la model card de esta exportación no detalla el procedimiento de entrenamiento. La innovación técnica destacable de esta publicación no está en la arquitectura, sino en el formato: la exportación compila el grafo completo (11.762 pasos) en un fichero autodescriptivo con metadatos `velta.lerobot.v1`, de modo que el despliegue no necesita PyTorch, Transformers ni LeRobot. Se documenta además equivalencia bit a bit entre ejecución en CPU y en GPU en modo `exact` en los 11.762 pasos (0 ULP de diferencia).

## Capacidades

- Control robótico de manipulación: genera chunks de 50 acciones de 7 dimensiones a partir de dos vistas de cámara, el estado del robot (8 dimensiones) y una instrucción en lenguaje natural codificada en 48 IDs de token.
- Condicionamiento por lenguaje: acepta instrucciones arbitrarias siempre que se codifiquen con el tokenizador de SmolVLM2 en el vector `tokens` de longitud fija 48.
- Percepción visual multimodal: dos cámaras simultáneas procesadas por la torre SigLIP con preprocesado de redimensionado y padding a 512×512.
- Generación de acciones por flow-matching con 10 pasos de denoising, con chunking temporal de 50 pasos y ejecución de un solo paso por observación (`n_action_steps=1`).
- Normalización de estado y desnormalización de acción integradas en el grafo, de modo que la salida `action` está en unidades del espacio de acciones del entorno.
- Ejecución sin dependencias de deep learning: runtime C11 (`velta-run`) y API Python basada en NumPy (`velta.lerobot.VeltaPolicy`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión generalista fuera del pipeline robótico, audio ni modo de pensamiento.

## Casos de uso

- Despliegue en robots manipulativos de bajo coste: el fichero `bf16-int8` de 527,2 MiB cabe en el almacenamiento de un ordenador embebido y se ejecuta con el runtime C11 sin instalar PyTorch ni Transformers, lo que simplifica la imagen del sistema en el robot.
- Evaluación rápida de políticas VLA en el benchmark LIBERO: la interfaz `velta.lerobot.v1` con `chunk_size=50` y `n_obs_steps=1` permite conectar el modelo a un bucle de evaluación LIBERO sin adaptar el pipeline de LeRobot.
- Integración en pipelines de robótica existentes basados en LeRobot: la API `VeltaPolicy` reproduce la firma de observaciones de LeRobot (`observation.images.image`, `observation.images.image2`, `observation.state`), por lo que se puede sustituir la política manteniendo el resto del código.
- Control en tiempo real con latencia acotada: con 48,6 ms por chunk de 50 pasos en una RTX 3090 en modo `cuda fast`, el modelo es adecuado para bucles de control a decenas de hercios siempre que se ejecute el chunk completo entre observaciones.
- Prototipado en CPU sin GPU: la equivalencia bit a bit entre `cpu exact` y `cuda exact` permite desarrollar y depurar el pipeline en una máquina sin GPU y obtener exactamente las mismas acciones en producción con GPU.
- Distribución de modelos a flotas de robots: al ser un fichero único con SHA-256 publicado, la verificación de integridad y la actualización de la política en campo se reducen a copiar y comprobar un hash.
- Investigación en cuantización de políticas VLA: la comparación entre `bf16-int8` (error absoluto medio de acción 0,0091) y `bf16-int4` (0,0831) frente a LeRobot en float32 sirve como referencia para estudiar el impacto de la cuantización en el error de acción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de éxito en rollout LIBERO para estas exportaciones; la model card indica explícitamente que la comparación numérica es solo de error de acción y que no se reevaluó el éxito en LIBERO.

Datos de verificación numérica frente a LeRobot en float32 (observación sintética de smoke test, sin calibración GPTQ):

| Variante | Error absoluto medio de acción | Error máximo de acción |
|---|---:|---:|
| `bf16-int8` | 0,0091 | 0,225 |
| `bf16-int4` (borrador) | 0,0831 | 1,80 |

Latencia medida en NVIDIA RTX 3090, modo `cuda fast`, 5 ejecuciones en caliente por chunk de 50 pasos:

| Variante | Latencia por chunk de 50 pasos |
|---|---:|
| `bf16-int8` | 48,6 ms |
| `bf16-int4` | 55,7 ms |

Equivalencia entre dispositivos: `bf16-int8` y `bf16-int4` coinciden bit a bit entre `cpu exact` y `cuda exact` en los 11.762 pasos del grafo (0 ULP de diferencia).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia de tamaño, los pesos ocupan 527,2 MiB (`bf16-int8`) y 302,1 MiB (`bf16-int4`), y la arena de activaciones del grafo es de 12,7 MB.
- GPU recomendadas: la única medida publicada es en NVIDIA RTX 3090 (48,6 ms por chunk en `bf16-int8`, 55,7 ms en `bf16-int4`). No hay datos para A100, H100 ni otras GPU.
- GPU de consumo: el tamaño de pesos y la arena de activaciones indican que el modelo cabe holgadamente en GPU de consumo, pero no se publican medidas en tarjetas distintas de la RTX 3090.
- Opciones de despliegue: runtime propio de Velta (wheel precompilado v0.1.0 y CLI C11 `velta-run`), con API Python `velta.lerobot.VeltaPolicy` basada en NumPy. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 48,6 ms por chunk de 50 acciones en `bf16-int8` y 55,7 ms en `bf16-int4` sobre RTX 3090 en modo `cuda fast`; no se publica throughput en tokens por segundo porque el modelo no genera texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| velta-labs/smolvla-libero (`bf16-int8`) | no disponible | no disponible (48 tokens de instrucción) | 48,6 ms/chunk en RTX 3090; error medio de acción 0,0091 vs LeRobot float32 | Apache-2.0 | Fichero `.velta` de 527,2 MiB en Hugging Face |
| HuggingFaceVLA/smolvla_libero (base) | no disponible | no disponible | Referencia float32 frente a la que se mide la exportación | Apache-2.0 | Safetensors de 1,22 GB en Hugging Face |
| velta-labs/smolvla-libero (`bf16-int4`) | no disponible | no disponible (48 tokens de instrucción) | 55,7 ms/chunk en RTX 3090; error medio de acción 0,0831 vs LeRobot float32 | Apache-2.0 | Fichero `.velta` de 302,1 MiB en Hugging Face (borrador) |

No se dispone de datos de otros modelos VLA comparables en la información proporcionada.

## Limitaciones y advertencias

- La variante `bf16-int4` está marcada como borrador y su error de acción es casi diez veces mayor que el de `bf16-int8` (0,0831 frente a 0,0091 de media; 1,80 frente a 0,225 de máximo), por lo que no es recomendable para producción sin validación adicional.
- No se ha reevaluado el éxito en rollout LIBERO sobre estas exportaciones; la verificación publicada es una comparación numérica de error de acción sobre una observación sintética, no una medida de rendimiento de la tarea.
- La instrucción en lenguaje natural se codifica en un vector fijo de 48 IDs de token; instrucciones más largas requieren truncado o relleno, lo que puede degradar el condicionamiento.
- El modelo está especializado en el entorno LIBERO y en un espacio de acciones de 7 dimensiones con estado de 8 dimensiones; no es un VLA generalista y no se documenta su transferencia a otros robots o tareas.
- No se dispone de información sobre sesgos, idiomas soportados ni comportamiento fuera de distribución.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base es un fine-tune de `HuggingFaceVLA/smolvla_libero` y conviene revisar las condiciones de los datos de entrenamiento originales, que no se detallan en la model card.
- El despliegue depende de un runtime propietario de Velta (wheels v0.1.0 y CLI C11); no se documenta compatibilidad con ecosistemas estándar de inferencia.
- La cuantización `bf16-int8` no usó calibración GPTQ según la model card, por lo que el error numérico puede variar con observaciones reales distintas de la observación sintética de verificación.

## Enlaces

- Hugging Face: https://huggingface.co/velta-labs/smolvla-libero
- Modelo base: https://huggingface.co/HuggingFaceVLA/smolvla_libero
- Repositorio de Velta: https://github.com/velta-labs/velta
- Releases de Velta v0.1.0: https://github.com/velta-labs/velta/releases/tag/v0.1.0
